with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_heading = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–5: skany 1–125 z 835):</strong><br>"
new_heading = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–6: skany 1–150 z 835):</strong><br>"
assert old_heading in html, "Nie znaleziono nagłówka Partii 1–5 w index.html"
html = html.replace(old_heading, new_heading, 1)

anchor_end = "oraz kontrakt medyczny cyrulika Lachmana Jakubowicza za <code>36 zł</code> (#125)."
extra_bullets = (
    anchor_end
    + "\n              • <strong>Rok 1722/1723 — wyroki kryminalne i topografia Podwala:</strong> spór w łaźni żydowskiej (#128), sprawa o goździki za <code>15 zł 15 gr</code> (#130), kradzież <code>500 zł</code> u Wulfa Mendlowicza (#134–#135), wyrok 50 plag i wyświecenia z miasta (#139), publiczna pokuta za kradzież koła (#143–#145) oraz intromisje ogródków na Podwalu przy Baszcie i winiarni Ickowej (#145, #150)."
)
assert anchor_end in html, "Nie znaleziono kotwicy końca listy w index.html"
html = html.replace(anchor_end, extra_bullets, 1)

old_scans = "<li><span>📄</span> <strong>125</strong> / 835 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>150</strong> / 835 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika skanów J26 w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>583</strong> unikalnych profili</li>"
new_profiles = "<li><span>👥</span> <strong>647</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika profili J26 w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Zaktualizowano index.html dla Jednostki 26 (Partie 1–6: 150 skanów, 647 profili).")
