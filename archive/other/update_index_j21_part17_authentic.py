# -*- coding: utf-8 -*-
import json

with open("gen_data_j21_part17.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

profile_count = len(gen_data)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–16: skany 1–400 z 606):</strong><br>"
new_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–17: skany 1–425 z 606):</strong><br>"
assert old_header in html, "Brak naglowka J21 w index.html"
html = html.replace(old_header, new_header, 1)

old_tail = "oraz proces o <code>110 złp</code> z <strong>Opola</strong> (#396–#398)."
new_tail = "oraz proces o <code>110 złp</code> z <strong>Opola</strong> (#396–#398).<br>\n              • Akta wiosny 1683 r. (skany 401–425): podwójna redakcja testamentu <strong>Anny Dubielowej</strong> i protestacja spadkobierców (#410–#411, #415–#416), proces sukcesyjny po archidiakonie <strong>S. Wężykowskim</strong> (#414) oraz dekrety działowe rodzin <strong>Biernatków</strong> i <strong>Peoników</strong> (#420–#421, #424–#425)."
assert old_tail in html, "Brak koncowki J21 w index.html"
html = html.replace(old_tail, new_tail, 1)

old_scans = "<li><span>📄</span> <strong>400</strong> / 606 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>425</strong> / 606 skanów archiwalnych</li>"
assert old_scans in html, "Brak licznika skanow J21 w index.html"
html = html.replace(old_scans, new_scans, 1)

old_prof = "<li><span>👥</span> <strong>1157</strong> unikalnych profili</li>"
new_prof = f"<li><span>👥</span> <strong>{profile_count}</strong> unikalnych profili</li>"
assert old_prof in html, "Brak licznika profili J21 w index.html"
html = html.replace(old_prof, new_prof, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html: 425/606 skanow, {profile_count} profili.")
