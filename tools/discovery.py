"""Static public URLs and localized metadata for the GitHub Pages site."""
import html
import json
from xml.etree import ElementTree as ET

ORIGIN = "https://xblago.space"
LANGUAGES = {"ru": "ru_RU", "en": "en_GB", "hi": "hi_IN"}
HOME = {"ru": "index.html", "en": "en/index.html", "hi": "in/index.html"}
SUFFIX = {"description": "description", "access": "log", "finance": "investors"}
SOURCE = "https://github.com/xBLAGO/space"
DOCS = "https://github.com/xBLAGO/docs"
MEDIUM = "https://medium.com/@xblago"
ESSAY = "https://xblago.medium.com/blago-meta-space-a5094eafde76"
ENVIRONMENT = "https://telegra.ph/Well-being-environment-02-24"
VISION = SOURCE + "/blob/02b90d9956638ef5c0725771eeccfd048df4e883/BLAGO_VISION.md"
RESEARCH = "https://huggingface.co/datasets/xBLAGO/research-evidence"
ARCHIVE_LABEL = {"ru": "Архив исследований", "en": "Research archive", "hi": "शोध संग्रह"}

# Titles and descriptions describe what is available at each destination today.
COPY = {
    "ru": {
        "home": (
            "БЛАГО (BLAGO) — мы все соседи на Земле",
            "БЛАГО — проект всемирного сообщества равных. Мы исследуем, как личные ИИ-агенты помогут людям из разных стран делиться знаниями, временем и ресурсами.",
        ),
        "description": (
            "Зачем БЛАГО создаёт децентрализованное сообщество",
            "Замысел Романа Малоева, добровольная помощь и коллективная память. Как люди могут принимать общие решения и удовлетворять потребности без денежных расчётов.",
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
            "BLAGO — We are all neighbours on Earth",
            "BLAGO aims to build a global community of equals. Explore how personal AI assistants could help people share time, knowledge and resources across borders.",
        ),
        "description": (
            "Why BLAGO is building a decentralised global community",
            "Explore Roman Maloev’s vision for BLAGO, voluntary cooperation and shared decisions. How could people meet everyday needs without money changing hands?",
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
            "BLAGO — हम सब इस धरती पर पड़ोसी हैं",
            "BLAGO का लक्ष्य दुनिया भर के लोगों को समान अधिकारों के साथ जोड़ना है ताकि वे अपना समय, ज्ञान और संसाधन स्वेच्छा से साझा कर सकें।",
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
    "ru": "БЛАГО. Мы все соседи на Земле. Земной шар без границ.",
    "en": "BLAGO. We are all neighbours on Earth. A globe without borders.",
    "hi": "BLAGO। हम सब इस धरती पर पड़ोसी हैं। बिना सीमाओं की पृथ्वी।",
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
        "logo": root + "img/newLOGO.png", "sameAs": ["https://github.com/xBLAGO", MEDIUM],
        "description": COPY[lang]["home"][1],
        "founder": {"@type": "Person", "name": "Roman Maloev", "alternateName": "Роман Малоев"},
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

> БЛАГО — проект всемирного децентрализованного сообщества равноправных людей. Мы исследуем, как вместе удовлетворять потребности без обязательных денежных расчётов, делиться знаниями и создавать общие ресурсы.

Автор замысла — Роман Малоев. Личный ИИ-агент задуман как помощник в планировании и добровольном сотрудничестве. Навык, разрешение обратиться, согласие на конкретное дело и результат различаются. Участники сами определяют правила. Размер вклада не даёт преимуществ.

BLAGO aims to build a decentralised global community of equals. People could share time, knowledge and resources across borders. Permission to ask can be withdrawn. Each task requires a separate choice. Personal AI assistants and collective decision-making are under development.

Сайт показывает вымышленную просьбу о ремонте велосипеда. Регистрации, вызова ИИ, поиска участников, сбора намерений и отправки сообщений нет. BLAGO is a project in development. Its scripted demo does not connect real people, raise money, sell tokens or offer investments. Early publications document the evolution of the idea.

## По-русски

- [БЛАГО]({url("ru", "home")}) — от личной потребности к общему делу людей из разных стран.
- [Принципы проекта]({url("ru", "description")}) — роль ИИ и решения человека.
- [Как попробовать]({url("ru", "access")}) — демонстрация и границы доступа.
- [Ранние материалы]({url("ru", "finance")}) — статус упоминаний токена xBLAGO.

## English

- [BLAGO]({url("en", "home")}) — global vision and a fictional example of mutual help.
- [Project goals]({url("en", "description")}) — voluntary participation and the proposed AI assistant.
- [Access]({url("en", "access")}) — public demo and closed tests.
- [Earlier materials]({url("en", "finance")}) — obsolete token proposals.

## हिंदी

- [BLAGO का परिचय]({url("hi", "home")}) — हिंदी में संक्षिप्त जानकारी।
- [उद्देश्य]({url("hi", "description")}) — आपसी मदद के सिद्धांत।
- [डेमो]({url("hi", "access")}) — रूसी और अंग्रेज़ी में उदाहरण।
- [पुरानी जानकारी]({url("hi", "finance")}) — टोकन और निवेश की स्थिति।

## Sources

- [BLAGO overview]({DOCS}) — project principles, status and public discussion in English and Russian.
- [Medium]({MEDIUM}) — publication archive, including historical proposals.
- [Founding essay]({ESSAY}) — Roman Maloev’s December 2021 vision.
- [Well-being environment]({ENVIRONMENT}) — a proposal for a self-governing community.
- [Project principles]({VISION}) — Russian-language vision document.
- [Source code]({SOURCE}) — development repository.
- [Interface proposal]({SOURCE}/issues/55) — the bicycle example and planned behaviour.
- [Research archive]({RESEARCH}) — synthetic evidence and test limitations.
""",
    }
