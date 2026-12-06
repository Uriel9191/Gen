# -*- coding: utf-8 -*-
import json

with open('gen_data_j25_part6.json', 'r', encoding='utf-8') as f:
    gen_data = json.load(f)

profile_count = len(gen_data)

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

replacements = [
    (
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–5: skany 1–125 z 179):</strong><br>",
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–6: skany 1–150 z 179):</strong><br>"
    ),
    (
        "oraz sprzedaż roli <strong>Wawrzyńca Dukietki</strong> za <code>70 zł</code> (#125).",
        "oraz sprzedaż roli <strong>Wawrzyńca Dukietki</strong> za <code>70 zł</code> (#125).<br>\n"
        "              • <em>Luty–maj 1690 (Partia 6, fol. 59v–72r, skany 126–150)</em>: cesja <strong>Kłopotowej</strong> (#126), proces prepozyta <strong>Kępskiego</strong> z arendarzem <strong>Knotkiem</strong> (#128), Wielki Sąd Gajony z 7 IV <strong>1690 r.</strong> i sprawa wójta <strong>Sado</strong> z <strong>Robakiem</strong> (#129, #132–#133), niwy <strong>Nawrockiego</strong> za <code>250 zł</code> (#136), obdukcja Żyda cyrulika <strong>Moszka</strong> i gość z Węgier <strong>Iwan Węgier</strong> (#137), inwestycje rajcy <strong>Guckiego</strong> i obligacja <strong>Grymużka</strong> na <code>260 zł</code> (#140–#144), wyderkaf ks. <strong>Rudnickiego</strong> (#147) oraz działy spadkowe <strong>Kępka–Bębik</strong> i <strong>Łopatka–Siwcowa</strong> (#149–#150)."
    ),
    (
        "<li><span>📄</span> <strong>125</strong> / 179 skanów archiwalnych</li>",
        "<li><span>📄</span> <strong>150</strong> / 179 skanów archiwalnych</li>"
    ),
    (
        "<li><span>👥</span> <strong>550</strong> unikalnych profili</li>",
        f"<li><span>👥</span> <strong>{profile_count}</strong> unikalnych profili</li>"
    ),
]

for old, new in replacements:
    assert old in html, f"Nie znaleziono kotwicy w index.html: {old}"
    html = html.replace(old, new, 1)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print(f"Zaktualizowano index.html dla J25 Partia 6 (150/179 skanów, {profile_count} profili).")
