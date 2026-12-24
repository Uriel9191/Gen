with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_heading = "<strong>Kluczowe akta i tematyka badawcza (Partia 1: skany 1–25 z 835):</strong><br>"
new_heading = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–2: skany 1–50 z 835):</strong><br>"
assert old_heading in html, "Nie znaleziono nagłówka Partii 1 w index.html"
html = html.replace(old_heading, new_heading, 1)

anchor_end = "oraz składka podatkowa <code>300 zł</code> na rezydencję <strong>Michała Żmigrodzkiego</strong> (#24)."
extra_bullets = (
    anchor_end
    + "\n              • <strong>Rynek, przysięgi synagogalne i spory jarmarczne (1719–1720):</strong> sprzedaż domu i sklepu na rogu rynku za <code>400 zł</code> oraz taksa 7 zbóż (#27), przysięgi żydowskie na rodał w bóżnicy (#31, #49), areszt Rabina (#36), spory z Urzędowem (#35–#38, #41) oraz uniwersał na Trybunał Miast Państwa Zamojskiego (#50)."
)
assert anchor_end in html, "Nie znaleziono kotwicy końca listy w index.html"
html = html.replace(anchor_end, extra_bullets, 1)

old_scans = "<li><span>📄</span> <strong>25</strong> / 835 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>50</strong> / 835 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika skanów J26 w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>133</strong> unikalnych profili</li>"
new_profiles = "<li><span>👥</span> <strong>274</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika profili J26 w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Zaktualizowano index.html dla Jednostki 26 (Partie 1–2: 50 skanów, 274 profile).")
