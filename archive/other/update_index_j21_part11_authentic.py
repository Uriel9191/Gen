# -*- coding: utf-8 -*-
import json

with open("gen_data_j21_part11.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

profile_count = len(gen_data)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–10: skany 1–250 z 606):</strong><br>"
new_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–11: skany 1–275 z 606):</strong><br>"
assert old_header in html, "Brak naglowka J21 w index.html"
html = html.replace(old_header, new_header, 1)

old_tail = "oraz kradzież koni z Wyżnicy do Turobina (#246–#247)."
new_tail = "oraz kradzież koni z Wyżnicy do Turobina (#246–#247).<br>\n              • Akta wójtowsko-ławnicze lata 1679 r. (skany 251–275): wyderkafy Bractwa Różańcowego na domach żydowskich (#255–#256, #262, #267–#269), najście <strong>J. Wardęgi</strong> z siekierą (#264, #270), wyrok za pobicie dziecka (#271–#273) oraz alibi opolskie <strong>W. Karaskiego</strong> w sprawie pożaru (#274–#275)."
assert old_tail in html, "Brak koncowki J21 w index.html"
html = html.replace(old_tail, new_tail, 1)

old_scans = "<li><span>📄</span> <strong>250</strong> / 606 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>275</strong> / 606 skanów archiwalnych</li>"
assert old_scans in html, "Brak licznika skanow J21 w index.html"
html = html.replace(old_scans, new_scans, 1)

old_prof = "<li><span>👥</span> <strong>813</strong> unikalnych profili</li>"
new_prof = f"<li><span>👥</span> <strong>{profile_count}</strong> unikalnych profili</li>"
assert old_prof in html, "Brak licznika profili J21 w index.html"
html = html.replace(old_prof, new_prof, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html: 275/606 skanow, {profile_count} profili.")
