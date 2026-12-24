# -*- coding: utf-8 -*-
import json

with open('gen_data_j25_part4.json', 'r', encoding='utf-8') as f:
    gen_data = json.load(f)

profile_count = len(gen_data)

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

replacements = [
    (
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–3: skany 1–75 z 179):</strong><br>",
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–4: skany 1–100 z 179):</strong><br>"
    ),
    (
        "oraz pobicie rajcy <strong>Grzegorza Guckiego</strong> przez <strong>Jana Błędowskiego</strong> (#75).",
        "oraz pobicie rajcy <strong>Grzegorza Guckiego</strong> przez <strong>Jana Błędowskiego</strong> (#75).<br>\n"
        "              • <em>Październik–listopad 1689 (Partie 4, fol. 34r–45v, skany 76–100)</em>: spory przedmiejskie <strong>Derak–Jesionek</strong> i <strong>Kępa–Pezyk</strong> (#76–#82), sprzedaż zagrody <em>Lubiechowskiej</em> za <code>150 zł</code> przez <strong>Jadwigę Buśkową</strong> rajcy <strong>Stanisławowi Grymuzie</strong> (#83–#84, dublet <code>fol. 37v</code>), pożar po jarmarku w Urzędowie (#88), proces <strong>Bębika</strong> ze <strong>Skatką</strong> (#91–#92), <em>remissa</em> z Wilkołaza w sprawie <strong>Stanisława Latasa</strong> przeciw parobkowi <strong>Janowi Sernikowi</strong> o kradzież <code>285 zł</code> (#98) oraz protestacja wdowy <strong>Maryny Krzcińskiej</strong> (#100)."
    ),
    (
        "<li><span>📄</span> <strong>75</strong> / 179 skanów archiwalnych</li>",
        "<li><span>📄</span> <strong>100</strong> / 179 skanów archiwalnych</li>"
    ),
    (
        "<li><span>👥</span> <strong>340</strong> unikalnych profili</li>",
        f"<li><span>👥</span> <strong>{profile_count}</strong> unikalnych profili</li>"
    ),
]

for old, new in replacements:
    assert old in html, f"Nie znaleziono kotwicy w index.html: {old}"
    html = html.replace(old, new, 1)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print(f"Zaktualizowano index.html dla J25 Partia 4 (100/179 skanów, {profile_count} profili).")
