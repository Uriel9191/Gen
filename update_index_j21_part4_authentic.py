# -*- coding: utf-8 -*-
import json

with open("gen_data_j21_part4.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

profile_count = len(gen_data)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–3: skany 1–75 z 606):</strong><br>"
new_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–4: skany 1–100 z 606):</strong><br>"
assert old_header in html, "Brak naglowka J21 w index.html"
html = html.replace(old_header, new_header, 1)

old_tail = "oraz obdukcja poddanych z <strong>Krężnicy</strong> (#74)."
new_tail = "oraz obdukcja poddanych z <strong>Krężnicy</strong> (#74).<br>\n              • Zima–wiosna 1672 r. (skany 76–100): zawieszenie sądów przez żołnierzy (#79), proces gardłowy o <strong>podpalenie</strong> i egzekucja <strong>Agnieszki Łazenkowskiej</strong> na Koronie (#81–#83), bójka szablą i obuchem w izbie pani wójtowej (#84–#88), proces o pożar z zeznaniami Żydów <strong>Marka Chai</strong> i <strong>Moszka Skolnika</strong> (#91, #96, #99) oraz manifestacja Żyda <strong>Lejzora</strong> (#100)."
assert old_tail in html, "Brak koncowki J21 w index.html"
html = html.replace(old_tail, new_tail, 1)

old_scans = "<li><span>📄</span> <strong>75</strong> / 606 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>100</strong> / 606 skanów archiwalnych</li>"
assert old_scans in html, "Brak licznika skanow J21 w index.html"
html = html.replace(old_scans, new_scans, 1)

old_prof = "<li><span>👥</span> <strong>219</strong> unikalnych profili</li>"
new_prof = f"<li><span>👥</span> <strong>{profile_count}</strong> unikalnych profili</li>"
assert old_prof in html, "Brak licznika profili J21 w index.html"
html = html.replace(old_prof, new_prof, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html: 100/606 skanow, {profile_count} profili.")
