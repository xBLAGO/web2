"""Check the tracked static site offline without any third-party packages."""
from collections import defaultdict
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import struct
import subprocess
from urllib.parse import unquote, urljoin, urlsplit
from urllib.robotparser import RobotFileParser
import xml.etree.ElementTree as ET

import build_site

ROOT = Path(__file__).resolve().parents[1]
BASE = "c16079670f83707070b65f504192ae027181a092"
ORIGIN = "https://xblago.space"
SITEMAP = ORIGIN + "/sitemap.xml"


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.links, self.ids, self.canonicals, self.structured = [], [], [], []
        self.alternates, self.meta = {}, defaultdict(list)
        self.lang = self.csp = self.capture = None
        self.h1 = self.titles = 0
        self.title = ""
        self.in_head = False
        self.feed((ROOT / path).read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        assert not any(key.startswith("on") for key in d), self.path
        assert tag not in ("form", "iframe", "object", "embed", "base"), self.path
        if "id" in d:
            self.ids.append(d["id"])
        if tag == "html":
            self.lang = d["lang"]
        if tag == "head":
            self.in_head = True
        if tag == "h1":
            self.h1 += 1
        if tag == "img":
            assert d.get("alt", "").strip(), self.path
        if tag in ("title", "link", "meta"):
            assert self.in_head, (self.path, tag)
        if tag == "title":
            self.titles += 1
            self.capture = "title"
        if tag == "meta":
            key = d.get("name") or d.get("property")
            if key:
                self.meta[key].append(d["content"])
            if d.get("http-equiv", "").lower() == "content-security-policy":
                self.csp = d["content"]
        if tag == "link" and d.get("rel") == "canonical":
            self.canonicals.append(d["href"])
        if tag == "link" and d.get("rel") == "alternate":
            assert d["hreflang"] not in self.alternates, self.path
            self.alternates[d["hreflang"]] = d["href"]
        if tag == "script":
            if "src" in d:
                assert urljoin(ORIGIN + "/" + self.path, d["src"]) == ORIGIN + "/js/demo.js", self.path
            else:
                assert self.in_head and d == {"type": "application/ld+json"}, self.path
                self.capture = "json"
                self.structured.append("")
        for attr in ("href", "src"):
            if attr in d:
                self.links.append(d[attr])

    def handle_data(self, data):
        if self.capture == "title":
            self.title += data
        elif self.capture == "json":
            self.structured[-1] += data

    def handle_endtag(self, tag):
        if tag == "head":
            self.in_head = False
        if tag in ("script", "title"):
            self.capture = None

    def one(self, key):
        values = self.meta[key]
        assert len(values) == 1 and values[0].strip(), (self.path, key, values)
        return values[0]


def check_links(page, pages):
    for link in page.links:
        u = urlsplit(urljoin(ORIGIN + "/" + page.path, link))
        if u.netloc != "xblago.space":
            assert u.scheme == "https", (page.path, link)
            continue
        assert u.scheme == "https" and not u.query, (page.path, link)
        target = unquote(u.path[1:])
        if u.path.endswith("/"):
            target += "index.html"
        assert (ROOT / target).is_file(), (page.path, link)
        if u.fragment:
            assert unquote(u.fragment) in pages[target].ids, (page.path, link)


def check_metadata(p, expected):
    robots = p.one("robots").split(", ")
    if p.path == "404.html":
        assert "noindex" in robots and not (p.canonicals or p.alternates or p.structured)
        assert all(link.startswith(("/", "#", "https://")) for link in p.links)
        return
    assert "index" in robots and "noindex" not in robots and "follow" in robots
    assert p.canonicals == [expected] and p.one("og:url") == expected, p.path
    assert p.alternates[p.lang] == expected and p.alternates["x-default"] == p.alternates["ru"]
    assert set(p.alternates) == {"ru", "en", "hi", "x-default"}
    assert p.one("og:locale").split("_")[0] == p.lang
    assert {v.split("_")[0] for v in p.meta["og:locale:alternate"]} == {"ru", "en", "hi"} - {p.lang}
    desc = p.one("description")
    assert p.one("og:title") == p.one("twitter:title") == p.title
    assert p.one("og:description") == p.one("twitter:description") == desc
    assert p.one("twitter:card") == "summary_large_image"
    image = p.one("og:image")
    assert image == p.one("twitter:image") == f"{ORIGIN}/img/share-{p.lang}.png"
    assert p.one("og:image:alt") == p.one("twitter:image:alt")
    raw = (ROOT / urlsplit(image).path[1:]).read_bytes()
    assert raw.startswith(b"\x89PNG\r\n\x1a\n")
    dimensions = tuple(int(p.one("og:image:" + key)) for key in ("width", "height"))
    assert struct.unpack(">II", raw[16:24]) == dimensions == (1200, 630)
    assert len(p.structured) == 1
    data = json.loads(p.structured[0])
    assert data["@context"] == "https://schema.org"
    items = {item["@id"]: item for item in data["@graph"]}
    web = items[expected + "#webpage"]
    assert web["url"] == expected and web["name"] == p.title and web["description"] == desc
    assert web["inLanguage"] == p.lang and web["image"] == image
    site = items[web["isPartOf"]["@id"]]
    project = items[web["about"]["@id"]]
    assert site["@type"] == "WebSite" and site["url"] == ORIGIN + "/"
    assert site["publisher"]["@id"] == project["@id"] and "Organization" in project["@type"]
    assert (ROOT / urlsplit(project["logo"]).path[1:]).is_file()
    assert "https://medium.com/@xblago" in project["sameAs"], p.path


def check_project_links(p, kind):
    if kind not in ("home", "description"):
        return
    links = {urljoin(ORIGIN + "/" + p.path, link) for link in p.links}
    docs = "https://github.com/xBLAGO/docs"
    assert "https://medium.com/@xblago" in links, p.path
    assert (docs + "/blob/main/README.ru.md" if p.lang == "ru" else docs) in links, p.path
    if kind == "description" or p.lang != "hi":
        template = "ru" if p.lang == "ru" else "en"
        assert "feedback" in p.ids and f"{docs}/issues/new?template=idea-{template}.md" in links, p.path
    if p.lang != "hi":
        if kind == "home":
            assert ORIGIN + "/img/earth.svg" in links, p.path
            assert p.ids.index("why") < p.ids.index("demo") < p.ids.index("about"), p.path
        else:
            assert "https://xblago.medium.com/blago-meta-space-a5094eafde76" in links, p.path


def check_indexes(canonicals):
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    tree = ET.parse(ROOT / "sitemap.xml")
    urls = [e.text for e in tree.findall(f"{ns}url/{ns}loc")]
    assert len(urls) == len(set(urls)) == 12 and set(urls) == canonicals
    robots = RobotFileParser()
    robots.parse((ROOT / "robots.txt").read_text().splitlines())
    assert robots.site_maps() == [SITEMAP]
    for agent in ("Googlebot", "YandexBot", "bingbot", "OAI-SearchBot", "Claude-SearchBot", "PerplexityBot"):
        for target in urls + [SITEMAP, ORIGIN + "/llms.txt", ORIGIN + "/img/share-ru.png"]:
            assert robots.can_fetch(agent, target), (agent, target)
    guide = (ROOT / "llms.txt").read_text(encoding="utf-8")
    assert guide.startswith("# BLAGO") and "\n> " in guide
    linked = re.findall(r"^- \[[^\]]+\]\((https://[^)]+)\)", guide, re.M)
    assert {url for url in linked if url.startswith(ORIGIN + "/")} == canonicals
    assert "openai-business-profile" not in guide


def main():
    def git(*args):
        return subprocess.check_output(["git", *args], cwd=ROOT)

    old = git("ls-tree", "-r", "--name-only", BASE).decode().splitlines()
    profiles = [name for name in old if name.startswith("openai-business-profile-")]
    assert profiles
    for name in ["CNAME", *profiles]:
        assert (ROOT / name).read_bytes() == git("show", BASE + ":" + name), name
    for name, content in build_site.output_files():
        assert (ROOT / name).read_bytes() == content.encode(), (name, "run python3 tools/build_site.py")
    pages = {name: Page(name) for name in build_site.ROUTES}
    ignored = {".git", "docs", "node_modules", "test-results", "playwright-report", ".preview"}
    actual = {f.relative_to(ROOT).as_posix() for f in ROOT.rglob("*.html")
              if not ignored.intersection(f.relative_to(ROOT).parts)}
    assert actual == set(pages) | set(profiles), actual.symmetric_difference(set(pages) | set(profiles))
    assert {name for name in old if name.endswith(".html")} <= actual
    aliases = {"ru/": "", "ru/ru_home/": "", "en/en_home/": "en/", "in/in_home/": "in/"}
    canonical_pages = {}
    for name, p in pages.items():
        assert p.h1 == p.titles == 1 and p.title.strip() and p.lang in ("ru", "en", "hi"), name
        assert len(p.ids) == len(set(p.ids)), name
        for rule in ("connect-src 'none'", "form-action 'none'", "script-src 'self'"):
            assert rule in p.csp, name
        for forbidden in ("mc.yandex", "googletagmanager", "webvisor", "fonts.googleapis", "user-scalable=no"):
            assert forbidden not in (ROOT / name).read_text(), name
        check_links(p, pages)
        route = name.removesuffix("index.html")
        canonical = ORIGIN + "/" + aliases.get(route, route)
        check_metadata(p, canonical)
        check_project_links(p, build_site.ROUTES[name][1])
        if name != "404.html" and route not in aliases:
            canonical_pages[canonical] = p

    for p in pages.values():
        for code, href in p.alternates.items():
            alternate = canonical_pages[href]
            assert alternate.lang == ("ru" if code == "x-default" else code)
            assert p.alternates == alternate.alternates, (p.path, href)
    assert len({p.title for p in canonical_pages.values()}) == len(canonical_pages)
    assert len({p.one("description") for p in canonical_pages.values()}) == len(canonical_pages)
    check_indexes(set(canonical_pages))
    js = (ROOT / "js/demo.js").read_text()
    for sink in ("localStorage", "sessionStorage", "indexedDB", "document.cookie", "sendBeacon",
                 "XMLHttpRequest", "WebSocket", "fetch(", "URLSearchParams", "history.", "location."):
        assert sink not in js, sink
    print(json.dumps({"status": "PASS", "pages": len(pages), "canonical": len(canonical_pages),
                      "home_aliases": len(aliases), "old_routes": len(actual.intersection(old)) - len(profiles),
                      "domain_and_verification": "byte identical", "discovery": "PASS"}))


if __name__ == "__main__":
    main()
