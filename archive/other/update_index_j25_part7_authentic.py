# -*- coding: utf-8 -*-
import json

with open('gen_data_j25_part7.json', 'r', encoding='utf-8') as f:
    gen_data = json.load(f)

profile_count = len(gen_data)

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

replacements = [
    (
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–6: skany 1–150 z 179):</strong><br>",
        "<strong>Kluczowe akta i tematyka badawcza (Partie 1–7: skany 1–179 z 179 — 100%):</strong><br>"
    ),
    (
        "oraz działy spadkowe <strong>Kępka–Bębik</strong> i <strong>Łopatka–Siwcowa</strong> (#149–#150).",
        "oraz działy spadkowe <strong>Kępka–Bębik</strong> i <strong>Łopatka–Siwcowa</strong> (#149–#150).<br>\n"
        "              • <em>Maj–wrzesień 1690 (Partia 7, fol. 72v–85v, metryka końcowa, skany 151–179 — 100%)</em>: obdukcja żołnierza dragonii <strong>Jana Wiśniowskiego</strong> z regimentu kasztelana krakowskiego <strong>Andrzeja Potockiego</strong> (#151–#153), oczyszczenie rajcy <strong>Stanisława Nawrockiego</strong> z zarzutu <strong>Zofii Maroszkowej</strong> (#158, #160), wyrok chłosty pod pręgierzem i banicji <strong>Krzysztofa Zarzyckiego</strong> (#159, #161), ugody <strong>Jasieńców</strong> i <strong>Bębików</strong> (#162–#165), dobra <strong>Konwentu</strong> i <strong>Szpitala Św. Ducha</strong> (#165, #167, #171), pozew gromadzki przedmieszczan (#169), protestacja Żyda <strong>Sendera</strong> przeciw <strong>Synagodze</strong> (#173), <strong>plaga szarańczy z 19 VIII 1690 r.</strong> (#175), proces o tymfa (#177–#178) oraz metryka końcowa (#179)."
    ),
    (
        "<li><span>📄</span> <strong>150</strong> / 179 skanów archiwalnych</li>",
        "<li><span>📄</span> <strong>179</strong> / 179 skanów (100% ukończono)</li>"
    ),
    (
        "<li><span>👥</span> <strong>665</strong> unikalnych profili</li>",
        f"<li><span>👥</span> <strong>{profile_count}</strong> unikalnych profili</li>"
    ),
]

for old, new in replacements:
    assert old in html, f"Nie znaleziono kotwicy w index.html: {old}"
    html = html.replace(old, new, 1)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print(f"Zaktualizowano index.html dla J25 Partia 7 (179/179 skanów — 100%, {profile_count} profili).")
