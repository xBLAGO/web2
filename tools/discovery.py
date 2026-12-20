"""Static public URLs and localized metadata for the GitHub Pages site."""
import html
import json
from xml.etree import ElementTree as ET

ORIGIN = "https://xblago.space"
LANGUAGES = {"ru": "ru_RU", "en": "en_GB", "hi": "hi_IN"}
HOME = {"ru": "index.html", "en": "en/index.html", "hi": "in/index.html"}
SUFFIX = {"description": "description", "access": "log", "finance": "investors"}
SOURCE = "https://github.com/xBLAGO/space"
VISION = SOURCE + "/blob/e707a19b0b98324ffd914a28b08601237cd6aea2/BLAGO_VISION.md"
RESEARCH = "https://huggingface.co/datasets/xBLAGO/research-evidence"
ARCHIVE_LABEL = {"ru": "Архив исследований", "en": "Research archive", "hi": "शोध संग्रह"}

# Titles and descriptions describe what is available at each destination today.
COPY = {
    "ru": {
        "home": (
            "БЛАГО (BLAGO) — взаимопомощь и личный ИИ-агент",
            "БЛАГО — проект добровольной взаимопомощи. На примере ремонта велосипеда попробуйте составить просьбу и увидеть, что прочтёт сосед. Без регистрации и отправки.",
        ),
        "description": (
            "Как устроен проект БЛАГО — люди, знания и ресурсы",
            "Зачем БЛАГО разрабатывает личного ИИ-агента, как человек выбирает текст и адресатов просьбы и почему помощь остаётся добровольной.",
        ),
        "access": (
            "Как попробовать БЛАГО без регистрации",
            "Откройте демонстрацию БЛАГО, измените просьбу и проверьте карточку глазами соседа. Узнайте, чем этот пример отличается от закрытых испытаний.",
        ),
        "finance": (
            "Токен xBLAGO и ранние материалы проекта БЛАГО",
            "Почему прежние предложения о переводе криптовалюты устарели и как устроена нефинансовая взаимопомощь в БЛАГО. На сайте нет продажи токенов.",
        ),
    },
    "en": {
        "home": (
            "BLAGO — mutual aid and a personal AI assistant",
            "BLAGO is a voluntary mutual aid project. Try drafting a bicycle repair request and preview what a neighbour would see. No sign-up or real messages.",
        ),
        "description": (
            "How BLAGO connects people, skills and resources",
            "Explore the goals of BLAGO, the proposed role of a personal AI assistant and how people decide what to share, who sees a request and whether to help.",
        ),
        "access": (
            "How to try BLAGO without an account",
            "Edit a fictional bicycle repair request and review it from a neighbour’s perspective. Learn how the public demo differs from closed tests.",
        ),
        "finance": (
            "The xBLAGO token and earlier project materials | BLAGO",
            "Earlier requests for cryptocurrency transfers are obsolete. Learn about BLAGO’s focus on voluntary, nonfinancial help. This site does not sell tokens.",
        ),
    },
    "hi": {
        "home": (
            "BLAGO — स्वैच्छिक आपसी मदद का प्रोजेक्ट",
            "BLAGO का हिंदी परिचय पढ़ें। साइकिल की मरम्मत के उदाहरण से जानें कि मदद का अनुरोध कैसे तैयार होता है। पूरा डेमो रूसी और अंग्रेज़ी में है।",
        ),
        "description": (
            "BLAGO का उद्देश्य और आपसी मदद के सिद्धांत",
            "जानें कि BLAGO में लोग अपनी ज़रूरतें, कौशल और संसाधन कैसे साझा कर सकते हैं और कौन उनका अनुरोध देख सकता है। साझा करने का निर्णय आपका है।",
        ),
        "access": (
            "बिना पंजीकरण के BLAGO का डेमो कैसे देखें",
            "रूसी या अंग्रेज़ी में BLAGO का काल्पनिक उदाहरण देखें। जानें कि बिना खाते वाला डेमो और सीमित दायरे में होने वाले परीक्षण कैसे अलग हैं।",
        ),
        "finance": (
            "xBLAGO टोकन और निवेश की पुरानी जानकारी",
            "BLAGO की पुरानी निवेश सामग्री अब लागू नहीं है। यह साइट टोकन नहीं बेचती और पैसे नहीं लेती। यहाँ स्वैच्छिक मदद का उदाहरण दिया गया है।",
        ),
    },
}
IMAGE_ALT = {
    "ru": "БЛАГО — помощь начинается с разговора. Детский велосипед.",
    "en": "BLAGO — help begins with a conversation. A child’s bicycle.",
    "hi": "BLAGO — एक-दूसरे की मदद। बच्चों की साइकिल।",
}


def page_path(lang, kind):
    if kind == "home":
        return HOME[lang]
    directory = "in" if lang == "hi" else lang
    return f"{directory}/{directory}_{SUFFIX[kind]}/index.html"


PAGES = {page_path(lang, kind): (lang, kind)
         for lang in LANGUAGES for kind in ("home", *SUFFIX)}


def url(lang, kind):
    return ORIGIN + "/" + page_path(lang, kind).removesuffix("index.html")


def graph(lang, kind, title, description, image):
    root = ORIGIN + "/"
    canonical = url(lang, kind)
    project = {
        "@type": ["Organization", "Project"], "@id": root + "#project",
        "name": "BLAGO", "alternateName": ["БЛАГО", "xBLAGO"], "url": root,
        "logo": root + "img/newLOGO.png", "sameAs": ["https://github.com/xBLAGO"],
    }
    site = {
        "@type": "WebSite", "@id": root + "#website", "url": root,
        "name": "BLAGO", "alternateName": ["БЛАГО", "xBLAGO"],
        "inLanguage": list(LANGUAGES), "publisher": {"@id": project["@id"]},
    }
    page = {
        "@type": "AboutPage" if kind == "description" else "WebPage",
        "@id": canonical + "#webpage", "url": canonical, "name": title,
        "description": description, "inLanguage": lang, "image": image,
        "isPartOf": {"@id": site["@id"]}, "about": {"@id": project["@id"]},
    }
    return {"@context": "https://schema.org", "@graph": [project, site, page]}


def metadata(lang, kind):
    if kind == "notfound":
        return ('<title>Страница не найдена | БЛАГО</title>\n'
                '<meta name="robots" content="noindex, follow">')
    canonical = url(lang, kind)
    title, description = COPY[lang][kind]
    image = f"{ORIGIN}/img/share-{lang}.png"
    lines = [
        f"<title>{html.escape(title)}</title>",
        f'<meta name="description" content="{html.escape(description)}">',
        '<meta name="robots" content="index, follow, max-image-preview:large">',
        f'<link rel="canonical" href="{canonical}">',
    ]
    for code in (*LANGUAGES, "x-default"):
        target = url("ru" if code == "x-default" else code, kind)
        lines.append(f'<link rel="alternate" hreflang="{code}" href="{target}">')

    og = [
        ("type", "website"), ("site_name", "BLAGO"), ("url", canonical),
        ("title", title), ("description", description), ("locale", LANGUAGES[lang]),
        *(("locale:alternate", locale) for code, locale in LANGUAGES.items() if code != lang),
        ("image", image), ("image:type", "image/png"), ("image:width", "1200"),
        ("image:height", "630"), ("image:alt", IMAGE_ALT[lang]),
    ]
    twitter = [
        ("card", "summary_large_image"), ("title", title), ("description", description),
        ("image", image), ("image:alt", IMAGE_ALT[lang]),
    ]
    lines.extend(f'<meta property="og:{key}" content="{html.escape(value)}">' for key, value in og)
    lines.extend(f'<meta name="twitter:{key}" content="{html.escape(value)}">' for key, value in twitter)
    data = json.dumps(graph(lang, kind, title, description, image), ensure_ascii=False, indent=2)
    # Keep JSON in a non-executable data block, even if future text contains </script>.
    lines.append('<script type="application/ld+json">\n' + data.replace("<", r"\u003c") + "\n</script>")
    return "\n".join(lines)


def sitemap():
    root = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for lang, kind in PAGES.values():
        ET.SubElement(ET.SubElement(root, "url"), "loc").text = url(lang, kind)
    ET.indent(root, space="  ")
    return '<?xml version="1.0" encoding="UTF-8"?>' + "\n" + ET.tostring(root, encoding="unicode") + "\n"


def directory_files():
    return {
        "sitemap.xml": sitemap(),
        "robots.txt": f"User-agent: *\nAllow: /\n\nSitemap: {ORIGIN}/sitemap.xml\n",
        "llms.txt": f"""# BLAGO (БЛАГО, xBLAGO)

> БЛАГО — проект добровольной взаимопомощи. Люди сами решают, что рассказать о своей потребности, кому показать просьбу и готовы ли они помочь другому.

Цель проекта — децентрализованное сообщество равноправных участников. Личный ИИ-агент разрабатывается для помощи в формулировке просьб. Сайт показывает вымышленный пример ремонта велосипеда без вызова модели, регистрации или отправки сообщения. Приём денег и продажа токенов на сайте отсутствуют.

BLAGO is a mutual aid project in development. The public demo is scripted. Closed tests with fictional participants do not establish public access to the application.

## По-русски

- [БЛАГО]({url("ru", "home")}): от личного разговора к просьбе о помощи.
- [Принципы проекта]({url("ru", "description")}): роль ИИ и решения человека.
- [Как попробовать]({url("ru", "access")}): демонстрация и границы доступа.
- [Ранние материалы]({url("ru", "finance")}): статус упоминаний токена xBLAGO.

## English

- [BLAGO]({url("en", "home")}): try a fictional bicycle repair request.
- [Project goals]({url("en", "description")}): voluntary participation and the proposed AI assistant.
- [Access]({url("en", "access")}): public demo and closed tests.
- [Earlier materials]({url("en", "finance")}): obsolete token proposals.

## हिंदी

- [BLAGO का परिचय]({url("hi", "home")}): हिंदी में संक्षिप्त जानकारी।
- [उद्देश्य]({url("hi", "description")}): आपसी मदद के सिद्धांत।
- [डेमो]({url("hi", "access")}): रूसी और अंग्रेज़ी में उदाहरण।
- [पुरानी जानकारी]({url("hi", "finance")}): टोकन और निवेश की स्थिति।

## Sources

- [Project principles]({VISION}): Russian-language vision document.
- [Source code]({SOURCE}): development repository.
- [Interface proposal]({SOURCE}/issues/55): the bicycle example and planned behaviour.
- [Research archive]({RESEARCH}): synthetic evidence and test limitations.
""",
    }
