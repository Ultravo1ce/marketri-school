from html import escape
from pathlib import Path

CATEGORIES = {
    "panno": ("Панно и картины", "Panels and pictures"),
    "mebel": ("Мебель и интерьер", "Furniture and interiors"),
    "dekor": ("Цветы и декоративные работы", "Flowers and decorative pieces"),
}

WORKS = {key: [] for key in CATEGORIES}
for line in Path(__file__).with_name("gallery.txt").read_text(encoding="utf-8").splitlines():
    if line in WORKS:
        category = line
    else:
        numbers, ru, en = line.split("|")
        WORKS[category].extend((number, (ru, en)) for number in numbers.split())


def gallery_content(english=False, home=False):
    lang = int(english)
    prefix = "../" if english else ""
    all_works, students, previous, following, close, zoom_out, zoom_in, reset = (
        ("All work", "Student work and the creative process", "Previous photo", "Next photo", "Close", "Zoom out", "Zoom in", "Fit to screen")
        if english else
        ("Все работы", "Работы учеников и рабочий процесс", "Предыдущее фото", "Следующее фото", "Закрыть", "Уменьшить", "Увеличить", "Вписать в окно")
    )

    def asset(number, preview=False):
        suffix = "-preview" if preview else ""
        return f"{prefix}img/works/{int(number):02d}{suffix}.webp"

    def image(number):
        preview = f"img/works/{int(number):02d}-preview.webp"
        has_preview = (Path(__file__).resolve().parents[1] / preview).is_file()
        return f'<img src="{asset(number, has_preview)}" alt="" loading="lazy" decoding="async">'

    if home:
        featured = ("9", "82", "55", "84", "81", "59")
        by_number = {number: (key, labels) for key, works in WORKS.items() for number, labels in works}
        return '<div class="gallery work-grid">' + "".join(
            f'<a class="rubric work-card" href="galereya.html?r={key}#work-{int(number):02d}"><figure>{image(number)}'
            f'<figcaption><b>{escape(labels[lang])}</b></figcaption></figure></a>'
            for number in featured for key, labels in [by_number[number]]
        ) + '</div>'

    nav = [(key, labels[lang]) for key, labels in CATEGORIES.items()]
    links = [("all", all_works), *nav, ("students", students)]
    aria = "Gallery categories" if english else "Рубрики галереи"
    result = [f'<nav aria-label="{aria}"><ul class="rubrics">']
    for key, label in links:
        query = "" if key == "all" else f"?r={key}"
        current = ' aria-current="true"' if key == "all" else ""
        result.append(f'<li><a href="galereya.html{query}" data-r="{key}"{current}>{label}</a></li>')
    result.append('</ul></nav>\n</div></div>')
    for key, label in nav:
        result.append(f'<section class="section" id="{key}" data-rubric="{key}" aria-labelledby="{key}-t"><div class="wrap">')
        result.append(f'<h2 id="{key}-t">{label}</h2>')
        if key == "mebel":
            descriptions = (
                "Выполняем наборы любой сложности: столешницы, кессонные потолки, фасады, бордюры, стеновые панели, орнаменты и др., а также панно больших размеров.",
                "We create marquetry of any complexity for tabletops, coffered ceilings, cabinet fronts, borders, wall panelling and ornaments. We also make large decorative panels.",
            )
            result.append(f'<div class="section-copy"><p>{descriptions[lang]}</p></div>')
        result.append('<div class="gallery work-grid">')
        for number, labels in WORKS[key]:
            title = escape(labels[lang])
            src = asset(number)
            result.append(f'<a class="rubric work-card" id="work-{int(number):02d}" href="{src}" data-photos="{src}"><figure>'
                          f'{image(number)}<figcaption><b>{title}</b></figcaption></figure></a>')
        result.append('</div></div></section>')
    result.append(f"""<dialog class="work-viewer" aria-labelledby="work-viewer-title">
      <div class="work-viewer-bar"><h2 id="work-viewer-title"></h2><button type="button" data-action="close" aria-label="{close}" autofocus>×</button></div>
      <div class="work-viewer-stage" tabindex="0"><img alt=""></div>
      <div class="work-viewer-bar work-viewer-controls">
        <button type="button" data-action="previous" aria-label="{previous}">←</button>
        <span class="work-viewer-count" aria-live="polite"></span>
        <button type="button" data-action="next" aria-label="{following}">→</button>
        <button type="button" data-action="out" aria-label="{zoom_out}">−</button>
        <button type="button" data-action="reset" aria-label="{reset}">100%</button>
        <button type="button" data-action="in" aria-label="{zoom_in}">+</button>
      </div>
    </dialog>
    <script src="{prefix}assets/js/gallery.js?v=student-series" defer></script>""")
    return "\n".join(result)


STUDENT_ORDER = (1, 6, 11, 13, 15, 19, 16, 20, 12, 21, 14, 8, 22, 9, 10, 18, 17, 2, 3, 4)


def student_grid(english, home=False):
    prefix = "../" if english else ""
    label = "Student work and the creative process" if english else "Работы учеников и рабочий процесс"
    cards = []
    for position, number in enumerate(STUDENT_ORDER[:6] if home else STUDENT_ORDER, 1):
        image = f"{prefix}img/students/{number:02d}"
        href = f"galereya.html?r=students#student-{position}" if home else f"{image}.webp"
        attributes = "" if home else f' id="student-{position}" data-student-photo data-album="{label}"'
        alt = f"Photo {position}" if english else f"Фото {position}"
        cards.append(f'<a class="rubric work-card" href="{href}"{attributes}><figure>'
                     f'<img src="{image}-preview.webp" alt="{alt}" loading="lazy" decoding="async"></figure></a>')
    if not home:
        title = ("Реставрация столика (этажерка), автор — ученик Андрей.", "Restoration of a tiered side table by Andrey, a student.")[int(english)]
        base = f"{prefix}img/students/andrey-table"
        for number in range(1, 5):
            src = f"{base}-{number}.webp"
            card_id = "student-andrey-table" if number == 1 else f"student-andrey-table-{number}"
            cards.append(f'<a class="rubric work-card" href="{src}" id="{card_id}" '
                         f'data-student-photo data-album="{title}"><figure>'
                         f'<img src="{src}" alt="" loading="lazy" decoding="async">'
                         f'<figcaption><b>{title}</b></figcaption></figure></a>')
    return '<div class="gallery work-grid student-grid">' + "".join(cards) + '</div>'


def replace_gallery(html, name, english=False):
    """Refresh gallery markup on a generated home or gallery page."""
    import re

    if name in ("index.html", "porody-shpona-dlya-marketri.html"):
        from swatches import replace_swatches

        html = replace_swatches(html, english)
        if name != "index.html":
            return html

    if name == "index.html":
        anchor = html.index('id="gal"')
        start = html.index('<div class="gallery', anchor)
        end = html.index("</section>", start)
        html = html[:start] + gallery_content(english, home=True) + "\n  </div>\n" + html[end:]
    elif name == "galereya.html":
        main = html.index('<main')
        start = html.index("<nav", html.index("</h1>", main))
        end = re.search(r'<section[^>]*id="by-students"', html[start:]).start() + start
        html = html[:start] + gallery_content(english) + "\n" + html[end:]
    else:
        return html
    anchor = html.index('id="students"' if name == "index.html" else 'id="by-students"')
    first, second = (("Student work", "and the creative process") if english else
                     ("Работы учеников", "и рабочий процесс"))
    heading = f"{first} {second}" if name == "index.html" else f"{first} <span>{second}</span>"
    lead = ("See students at work in the studio and explore their finished marquetry pieces." if english else
            "Посмотрите, как ученики работают со шпоном в мастерской и какие работы у них получаются.")
    heading_id = "students" if name == "index.html" else "by-students-t"
    html = html[:anchor] + re.sub(rf'(id="{heading_id}">).*?(</h2>.*?<p\b[^>]*>)[^<]*(</p>)',
                                  lambda m: m[1] + heading + m[2] + lead + m[3],
                                  html[anchor:], count=1, flags=re.S)
    html = html[:anchor] + html[anchor:].replace('class="lead"', 'class="lead student-gallery-lead"', 1)
    start = html.index('<div class="gallery', anchor)
    end = html.index("</section>", start)
    html = html[:start] + student_grid(english, home=name == "index.html") + "\n  </div>\n" + html[end:]
    if "assets/css/gallery.css" not in html:
        prefix = "../" if english else ""
        html = html.replace("</head>", f'<link rel="stylesheet" href="{prefix}assets/css/gallery.css?v=centered-captions">\n</head>', 1)
    return html
