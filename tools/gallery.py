from html import escape
from pathlib import Path
import random
import re

from swatches import replace_swatches


def collections(english):
    works = []
    # Keep distinct views and process shots, skipping copies and alternate crops.
    extras = {
        "34": ("Панно в мастерской", "Panel in the workshop"),
        "37": ("За работой над столешницей", "Working on a tabletop"),
        "42": ("Эскиз медальона", "Medallion sketch"),
        "45": ("Набор медальона", "Assembling the medallion"),
        "64": ("Столешница крупным планом", "Tabletop detail"),
        "65": ("Основание стола", "Table base"),
        "66": ("Фрагмент орнамента столешницы", "Tabletop ornament detail"),
        "68": ("Центральная розетка", "Central rosette"),
        "41": ("Лотосы на столешнице", "Lotuses on the tabletop"),
        "36": ("Деталь цветочного бордюра", "Floral border detail"),
        "79": ("Фрагмент геометрического набора", "Geometric veneer detail"),
        "23": ("Блюда с рисунками птиц", "Dishes with bird motifs"),
        "24": ("Декоративные блюда с цветами", "Decorative floral dishes"),
    }
    for line in Path(__file__).with_name("gallery.txt").read_text(encoding="utf-8").splitlines():
        if "|" in line:
            numbers, ru, en = line.split("|")
            works.append((int(numbers.split()[0]), en if english else ru))
    works.extend((int(n), labels[english]) for n, labels in extras.items())
    random.Random(38491).shuffle(works)
    students = [1, 6, 11, 13, 15, 19, 7, 16, 20, 12, 21, 14, 8, 22, 9, 10, 18, 17, 2, 3, 4]
    return works, [(n, ("Student photo " if english else "Фото учеников № ") + str(i))
                   for i, n in enumerate(students, 1)]


def carousel(items, folder, english):
    prefix = "../" if english else ""
    slides = []
    for number, label in items:
        path = f"img/{folder}/{number:02d}"
        preview = path + "-preview.webp"
        if not (Path(__file__).resolve().parents[1] / preview).is_file():
            preview = path + ".webp"
        slides.append(f'<a href="{prefix}{path}.webp" data-slide><img src="{prefix}{preview}" alt="{escape(label, quote=True)}" loading="lazy"></a>')
    previous, following = ("Previous photo", "Next photo") if english else ("Предыдущее фото", "Следующее фото")
    return (f'<div class="photo-carousel"><div class="photo-stage"><a class="photo-open"><img alt=""></a>'
            f'<button type="button" class="prev" aria-label="{previous}">‹</button>'
            f'<button type="button" class="next" aria-label="{following}">›</button>'
            '<span class="photo-count" aria-live="polite"></span></div>'
            '<div class="photo-strip">' + "".join(slides) + '</div></div>')


def replace_gallery(html, name, english=False):
    if name not in ("index.html", "galereya.html"):
        return html
    home = name == "index.html"
    works, students = collections(english)
    heading = "Student work and the creative process" if english else "Работы учеников и рабочий процесс"
    lead = ("See students at work in the studio and explore their finished marquetry pieces." if english else
            "Посмотрите, как ученики работают со шпоном в мастерской и какие работы у них получаются.")
    prefix = "../" if english else ""
    def section_body(html, anchor, content):
        start = html.index(anchor)
        end = html.index("</section>", start)
        inner = re.search(r'<div class="(?:gallery|photo-carousel)', html[start:end])
        return html[:start + inner.start()] + content + "\n</div>\n" + html[end:]
    if home:
        html = replace_swatches(html, english)
        anchor = html.index('id="gal"')
        intro = ("Marquetry brings wood grain and colour to pictures, furniture and interiors." if english else
                 "Маркетри раскрывает цвет и рисунок дерева в картинах, мебели и отделке интерьера.")
        html = html[:anchor] + re.sub(r'(<p\b[^>]*>).*?(</p>)', lambda m: m[1]+intro+m[2], html[anchor:], count=1, flags=re.S)
        html = section_body(html, 'id="gal"', carousel(works[:6], "works", english))
    else:
        start = html.index("</p>", html.index("</h1>", html.index("<main"))) + 4
        end = re.search(r'<section[^>]*id="by-students"', html[start:]).start() + start
        label = "Work by the artist" if english else "Работы мастера"
        html = (html[:start] + f'</div></div><section class="section" id="works"><div class="wrap"><h2>{label}</h2>'
                + carousel(works, "works", english) + '</div></section>\n' + html[end:])
    key = "students" if home else "by-students-t"
    html = re.sub(f'(<h2 id="{key}">).*?(</h2>)', lambda m: m[1]+heading+m[2], html, count=1)
    start = html.index(f'id="{key}"')
    html = html[:start] + re.sub(r'(<p\b[^>]*>).*?(</p>)', lambda m:m[1]+lead+m[2], html[start:], count=1, flags=re.S)
    html = section_body(html, f'id="{key}"', carousel(students[:6] if home else students, "students", english))
    html = html.replace("galereya.html?r=students", "galereya.html#by-students")
    html = re.sub(r'<link[^>]*href="[^"]*assets/css/gallery.css[^"]*"[^>]*>\s*', '', html)
    html = re.sub(r'<script[^>]*src="[^"]*assets/js/gallery.js[^"]*"[^>]*></script>\s*', "", html)
    return html.replace("</head>", f'<link rel="stylesheet" href="{prefix}assets/css/gallery.css?v=carousel2">\n<script src="{prefix}assets/js/gallery.js?v=carousel2" defer></script>\n</head>')
