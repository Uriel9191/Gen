# -*- coding: utf-8 -*-
import json

with open('gen_data_j25_part5.json', 'r', encoding='utf-8') as f:
    gen_data = json.load(f)

profile_count = len(gen_data)

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

replacements = [
    (
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–4: skany 1–100 z 179):</strong><br>",
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–5: skany 1–125 z 179):</strong><br>"
    ),
    (
        "oraz protestacja wdowy <strong>Maryny Krzcińskiej</strong> (#100).",
        "oraz protestacja wdowy <strong>Maryny Krzcińskiej</strong> (#100).<br>\n"
        "              • <em>Listopad 1689 – luty 1690 (Partia 5, fol. 46r–59r, skany 101–125)</em>: ciąg dalszy sprawy wilkołaskiej <strong>Serminka</strong> z <strong>Latasem</strong> (#102, #106), czynsze <strong>Szpitala Św. Ducha</strong> (#106), wywód o przedawnieniu <code>120 zł</code> w sprawie <strong>Łopatka–Zasa</strong> (#112), ugoda cechów szewskich <strong>Janowa i Kraśnika</strong> o wolny handel na jarmarkach (#114–#115), <strong>Elekcja Magistratu na 1690 r.</strong> (#116), proces o bójkę na weselu <strong>Macieja Siwca</strong> (#117, #120–#123), długi żydowskie <strong>Wigdora</strong> i <strong>Judki Szłomowicza</strong> (#124) oraz sprzedaż roli <strong>Wawrzyńca Dukietki</strong> za <code>70 zł</code> (#125)."
    ),
    (
        "<li><span>📄</span> <strong>100</strong> / 179 skanów archiwalnych</li>",
        "<li><span>📄</span> <strong>125</strong> / 179 skanów archiwalnych</li>"
    ),
    (
        "<li><span>👥</span> <strong>434</strong> unikalnych profili</li>",
        f"<li><span>👥</span> <strong>{profile_count}</strong> unikalnych profili</li>"
    ),
]

for old, new in replacements:
    assert old in html, f"Nie znaleziono kotwicy w index.html: {old}"
    html = html.replace(old, new, 1)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print(f"Zaktualizowano index.html dla J25 Partia 5 (125/179 skanów, {profile_count} profili).")
