import json

with open("gen_data_j23_part4.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–3: skany 1–75 z 360):</strong><br>"
new_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–4: skany 1–100 z 360):</strong><br>"
assert old_hdr in html, "Nie znaleziono nagłówka Partii 1–3 w index.html"
html = html.replace(old_hdr, new_hdr, 1)

anchor = "oraz wpisy ze stycznia 1674 r. (#75)."
addition = (
    anchor
    + "\n                • <em>Akta sądowe 1674 oraz 1681–1682 (fol. 37v–48v, #76–#100):</em> zamknięcie sekwencji 1674 r. (#76–#78), sprzedaż roli przez <strong>Piotra Tokarza</strong> za 70 złp (#79), spór o kożuch <strong>Tomasza Stasicy</strong> (#81–#82), sprawy krawca <strong>Wawrzyńca Łyżkowica</strong> (#83, #86–#88, #97, #100), 20-letnie rozliczenie opieki <strong>Rogalewskich</strong> (1660–1680, #91, #93–#94) oraz intromisja i kwitacja na 75 złp <strong>Marianny Komieronki</strong> przeciwko <strong>Pawłowi Chmarowicowi</strong> (#95–#96)."
)
assert anchor in html, "Nie znaleziono kotwicy Partii 3 w index.html"
html = html.replace(anchor, addition, 1)

old_scans = "<li><span>📄</span> <strong>75</strong> / 360 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>100</strong> / 360 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika 75 skanów w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>259</strong> unikalnych profili</li>"
new_profiles = f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika 259 profili w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html: 100 skanów, {len(gen_data)} unikalnych profili.")
