# -*- coding: utf-8 -*-
import json

with open("gen_data_j21_part8.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

profile_count = len(gen_data)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–7: skany 1–175 z 606):</strong><br>"
new_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–8: skany 1–200 z 606):</strong><br>"
assert old_header in html, "Brak naglowka J21 w index.html"
html = html.replace(old_header, new_header, 1)

old_tail = "i roty przysiąg (#174–#175)."
new_tail = "i roty przysiąg (#174–#175).<br>\n              • Elekcja, prawo miejskie i procesy 1678–1679 (skany 176–200): przysięgi cechmistrzów i przyjęcia do <em>Ius Civile</em> (#176–#177), proces o fałszywy korzec na targu (#180), napad z obuchem na burmistrza <strong>J. Chrzelewskiego</strong> (#184), oblata dekretu <strong>S. Koniecpolskiego</strong> (#187), szabrownictwo w czasie trwogi tatarskiej (#191–#194) oraz spór o <code>45</code> snopów żyta (#196–#200)."
assert old_tail in html, "Brak koncowki J21 w index.html"
html = html.replace(old_tail, new_tail, 1)

old_scans = "<li><span>📄</span> <strong>175</strong> / 606 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>200</strong> / 606 skanów archiwalnych</li>"
assert old_scans in html, "Brak licznika skanow J21 w index.html"
html = html.replace(old_scans, new_scans, 1)

old_prof = "<li><span>👥</span> <strong>630</strong> unikalnych profili</li>"
new_prof = f"<li><span>👥</span> <strong>{profile_count}</strong> unikalnych profili</li>"
assert old_prof in html, "Brak licznika profili J21 w index.html"
html = html.replace(old_prof, new_prof, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html: 200/606 skanow, {profile_count} profili.")
