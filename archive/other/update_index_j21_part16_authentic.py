# -*- coding: utf-8 -*-
import json

with open("gen_data_j21_part16.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

profile_count = len(gen_data)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–15: skany 1–375 z 606):</strong><br>"
new_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–16: skany 1–400 z 606):</strong><br>"
assert old_header in html, "Brak naglowka J21 w index.html"
html = html.replace(old_header, new_header, 1)

old_tail = "oraz kwitacja na Podlesiu (#373–#374)."
new_tail = "oraz kwitacja na Podlesiu (#373–#374).<br>\n              • Akta przełomu 1682–1683 r. (skany 376–400): uwolnienie <strong>Andrzeja Macala</strong> po wytrzymaniu tortur i apelacja do <strong>Doroty Zamoyskiej</strong> (#382–#383), testament <strong>Marianny Szafrankowej</strong> (#388), podróże furmanów do <strong>Wrocławia</strong> (#389), otwarcie roku 1683 (#392) oraz proces o <code>110 złp</code> z <strong>Opola</strong> (#396–#398)."
assert old_tail in html, "Brak koncowki J21 w index.html"
html = html.replace(old_tail, new_tail, 1)

old_scans = "<li><span>📄</span> <strong>375</strong> / 606 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>400</strong> / 606 skanów archiwalnych</li>"
assert old_scans in html, "Brak licznika skanow J21 w index.html"
html = html.replace(old_scans, new_scans, 1)

old_prof = "<li><span>👥</span> <strong>1093</strong> unikalnych profili</li>"
new_prof = f"<li><span>👥</span> <strong>{profile_count}</strong> unikalnych profili</li>"
assert old_prof in html, "Brak licznika profili J21 w index.html"
html = html.replace(old_prof, new_prof, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html: 400/606 skanow, {profile_count} profili.")
