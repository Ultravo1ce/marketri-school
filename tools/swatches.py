from re import sub


SAMPLES = (
    ("mapa_burl", "Кап чёрного тополя", "Black poplar burl", "Populus nigra",
     "Светло-бежевый фон с небольшими тёмными «глазками».",
     "A pale beige ground dotted with small dark eyes."),
    ("olive_ash_burl", "Кап оливкового ясеня", "Olive ash burl", "Fraxinus excelsior",
     "Золотистый фон с переплетением волокон и тёмных прожилок.",
     "A golden ground with swirling grain and dark streaks."),
    ("figured_eucalyptus", "Эвкалипт фигурный", "Figured eucalyptus", "Eucalyptus spp.",
     "Розовато-бежевый шпон с частыми поперечными волнами.",
     "Pinkish-beige veneer with closely spaced waves across the grain."),
    ("elm_burl", "Кап вяза", "Elm burl", "Ulmus spp.",
     "Рыже-коричневый фон с плотным рисунком из завитков и «глазков».",
     "A russet-brown ground with densely packed swirls and eyes."),
    ("sapele_pommele", "Сапели поммеле", "Sapele pommele", "Entandrophragma cylindricum",
     "Красновато-коричневый шпон с округлыми переливами.",
     "Reddish-brown veneer with rounded patches of shimmer."),
    ("walnut_cluster", "Грецкий орех кластер", "Walnut cluster", "Juglans regia",
     "Тёмно-коричневый шпон с волнистыми линиями и группами завитков.",
     "Dark brown veneer with wavy lines and clusters of swirls."),
)


def replace_swatches(html, english=False):
    prefix = "../" if english else ""
    items = []
    for file, ru, en, latin, ru_description, en_description in SAMPLES:
        name, description = (en, en_description) if english else (ru, ru_description)
        items.append(f'<li><img class="swatch" src="{prefix}img/swatches/{file}.jpg" alt="{name}" '
                     f'width="245" height="410" loading="lazy" decoding="async">'
                     f'<h3>{name}</h3><p class="latin">{latin}</p><p>{description}</p></li>')
    chart = "https://www.evolution-pd.com/resources/natural_veneer_chart.php"
    credit = "Veneer photographs" if english else "Фотографии шпона"
    return sub(r'<ul class="woods">.*?</ul>(?:\s*<p class="swatch-credit">.*?</p>)?',
               lambda _: '<ul class="woods">' + "".join(items) + '</ul>'
               f'\n<p class="swatch-credit">{credit} · <a href="{chart}">Evolution Panels &amp; Doors</a></p>',
               html, count=1, flags=16)
