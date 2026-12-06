with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_heading = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–2: skany 1–50 z 835):</strong><br>"
new_heading = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–3: skany 1–75 z 835):</strong><br>"
assert old_heading in html, "Nie znaleziono nagłówka Partii 1–2 w index.html"
html = html.replace(old_heading, new_heading, 1)

anchor_end = "oraz uniwersał na Trybunał Miast Państwa Zamojskiego (#50)."
extra_bullets = (
    anchor_end
    + "\n              • <strong>Uniwersał Ordynata, śledztwo w Stróży i taksy 1720 r.:</strong> uniwersał Tomasza Józefa Zamojskiego z 15 I 1720 (#56), oblata aresztu długów Szymona Bojskiego (#52), taksy zbóż i gorzelnictwa (#57, #59), śledztwo w Stróży o śmierć Mikołaja Błaszczyka (#59, #62–#64), proces o zbiorową bójkę Klinów–Koza (#68–#74) oraz inkwizycja landwójta Jana Pawła Dyby (#75)."
)
assert anchor_end in html, "Nie znaleziono kotwicy końca listy w index.html"
html = html.replace(anchor_end, extra_bullets, 1)

old_scans = "<li><span>📄</span> <strong>50</strong> / 835 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>75</strong> / 835 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika skanów J26 w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>274</strong> unikalnych profili</li>"
new_profiles = "<li><span>👥</span> <strong>384</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika profili J26 w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Zaktualizowano index.html dla Jednostki 26 (Partie 1–3: 75 skanów, 384 profile).")
