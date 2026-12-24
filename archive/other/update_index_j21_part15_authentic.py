# -*- coding: utf-8 -*-
import json

with open("gen_data_j21_part15.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

profile_count = len(gen_data)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–14: skany 1–350 z 606):</strong><br>"
new_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–15: skany 1–375 z 606):</strong><br>"
assert old_header in html, "Brak naglowka J21 w index.html"
html = html.replace(old_header, new_header, 1)

old_tail = "oraz bójki w gospodach Żydów <strong>Heliasza</strong> i <strong>Mośka</strong> (#342, #348–#350)."
new_tail = "oraz bójki w gospodach Żydów <strong>Heliasza</strong> i <strong>Mośka</strong> (#342, #348–#350).<br>\n              • Akta jesieni 1682 r. (skany 351–375): sprawa szl. <strong>J. Porębowskiego</strong> przeciw <strong>M. Sitarskiej</strong> (#354–#357), wielki proces kryminalny Żyda <strong>Xendra</strong> przeciw <strong>Andrzejowi Macalowi</strong> przed połączonym sądem radziecko-wójtowskim z wyrokiem tortur (#360–#373) oraz kwitacja na Podlesiu (#373–#374)."
assert old_tail in html, "Brak koncowki J21 w index.html"
html = html.replace(old_tail, new_tail, 1)

old_scans = "<li><span>📄</span> <strong>350</strong> / 606 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>375</strong> / 606 skanów archiwalnych</li>"
assert old_scans in html, "Brak licznika skanow J21 w index.html"
html = html.replace(old_scans, new_scans, 1)

old_prof = "<li><span>👥</span> <strong>1050</strong> unikalnych profili</li>"
new_prof = f"<li><span>👥</span> <strong>{profile_count}</strong> unikalnych profili</li>"
assert old_prof in html, "Brak licznika profili J21 w index.html"
html = html.replace(old_prof, new_prof, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html: 375/606 skanow, {profile_count} profili.")
