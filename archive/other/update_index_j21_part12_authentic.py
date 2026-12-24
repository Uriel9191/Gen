# -*- coding: utf-8 -*-
import json

with open("gen_data_j21_part12.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

profile_count = len(gen_data)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–11: skany 1–275 z 606):</strong><br>"
new_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–12: skany 1–300 z 606):</strong><br>"
assert old_header in html, "Brak naglowka J21 w index.html"
html = html.replace(old_header, new_header, 1)

old_tail = "oraz alibi opolskie <strong>W. Karaskiego</strong> w sprawie pożaru (#274–#275)."
new_tail = "oraz alibi opolskie <strong>W. Karaskiego</strong> w sprawie pożaru (#274–#275).<br>\n              • Procesy jesieni 1679 r. (skany 276–300): uniewinnienie <strong>W. Karaskiego</strong> i przyznanie winiarki <strong>Urszuli</strong> (#276–#279), wyrok 12 niedziel wieży za napaść na <strong>A. Lachowskiego</strong> (#286–#292), sprzedaż placów w rynku (#294–#297) oraz bunt w cechu kuśnierskim (#298–#300)."
assert old_tail in html, "Brak koncowki J21 w index.html"
html = html.replace(old_tail, new_tail, 1)

old_scans = "<li><span>📄</span> <strong>275</strong> / 606 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>300</strong> / 606 skanów archiwalnych</li>"
assert old_scans in html, "Brak licznika skanow J21 w index.html"
html = html.replace(old_scans, new_scans, 1)

old_prof = "<li><span>👥</span> <strong>861</strong> unikalnych profili</li>"
new_prof = f"<li><span>👥</span> <strong>{profile_count}</strong> unikalnych profili</li>"
assert old_prof in html, "Brak licznika profili J21 w index.html"
html = html.replace(old_prof, new_prof, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html: 300/606 skanow, {profile_count} profili.")
