# -*- coding: utf-8 -*-
import json

with open("gen_data_j21_part14.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

profile_count = len(gen_data)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–13: skany 1–325 z 606):</strong><br>"
new_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–14: skany 1–350 z 606):</strong><br>"
assert old_header in html, "Brak naglowka J21 w index.html"
html = html.replace(old_header, new_header, 1)

old_tail = "oraz oblata dekretu kasztelana <strong>S. D. Borkowskiego</strong> z 1682 r. (#322–#324)."
new_tail = "oraz oblata dekretu kasztelana <strong>S. D. Borkowskiego</strong> z 1682 r. (#322–#324).<br>\n              • Akta 1682 r. (skany 326–350): spór <strong>St. Kawrockiego</strong> z <strong>J. Wardęgą</strong> o konie (#327–#328), <em>Limitatio Causarum</em> na żniwa (#334), sprzedaż ogrodu na Podlesiu (#337), proces konwentu z rajcą <strong>M. Sitarskim</strong> o czapkę z zakrystii (#343–#346) oraz bójki w gospodach Żydów <strong>Heliasza</strong> i <strong>Mośka</strong> (#342, #348–#350)."
assert old_tail in html, "Brak koncowki J21 w index.html"
html = html.replace(old_tail, new_tail, 1)

old_scans = "<li><span>📄</span> <strong>325</strong> / 606 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>350</strong> / 606 skanów archiwalnych</li>"
assert old_scans in html, "Brak licznika skanow J21 w index.html"
html = html.replace(old_scans, new_scans, 1)

old_prof = "<li><span>👥</span> <strong>956</strong> unikalnych profili</li>"
new_prof = f"<li><span>👥</span> <strong>{profile_count}</strong> unikalnych profili</li>"
assert old_prof in html, "Brak licznika profili J21 w index.html"
html = html.replace(old_prof, new_prof, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html: 350/606 skanow, {profile_count} profili.")
