# -*- coding: utf-8 -*-
import json

with open("gen_data_j21_part19.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

profile_count = len(gen_data)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–18: skany 1–450 z 606):</strong><br>"
new_header = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–19: skany 1–475 z 606):</strong><br>"
assert old_header in html, "Brak naglowka J21 w index.html"
html = html.replace(old_header, new_header, 1)

old_tail = "oraz wyrok śmierci za czary w Opolu na <strong>Zofię i Szymona Diaków</strong> z apelacją do <strong>S. D. Borkowskiego</strong> (#449–#450)."
new_tail = "oraz wyrok śmierci za czary w Opolu na <strong>Zofię i Szymona Diaków</strong> z apelacją do <strong>S. D. Borkowskiego</strong> (#449–#450).<br>\n              • Akta 1683–1684 r. (skany 451–475): przysięga kaucjonalna <strong>Szymona Diaka</strong> (#451–#454), sprawa małżeńska <strong>W. Nawoyskiego</strong> (#456–#457), taksacja roli Zdebiowskiej (#462–#463), cytacja <strong>Justusa Lipsiusa</strong> w sprawie represaliów przeciw <strong>M. Pilaszkowicowi</strong> w Chmielowie (#466–#472) oraz spór burmistrza ze <strong>St. Nawrockim</strong> (#474–#475)."
assert old_tail in html, "Brak koncowki J21 w index.html"
html = html.replace(old_tail, new_tail, 1)

old_scans = "<li><span>📄</span> <strong>450</strong> / 606 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>475</strong> / 606 skanów archiwalnych</li>"
assert old_scans in html, "Brak licznika skanow J21 w index.html"
html = html.replace(old_scans, new_scans, 1)

old_prof = "<li><span>👥</span> <strong>1271</strong> unikalnych profili</li>"
new_prof = f"<li><span>👥</span> <strong>{profile_count}</strong> unikalnych profili</li>"
assert old_prof in html, "Brak licznika profili J21 w index.html"
html = html.replace(old_prof, new_prof, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html: 475/606 skanow, {profile_count} profili.")