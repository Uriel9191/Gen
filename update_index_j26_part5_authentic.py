with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_heading = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–4: skany 1–100 z 835):</strong><br>"
new_heading = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–5: skany 1–125 z 835):</strong><br>"
assert old_heading in html, "Nie znaleziono nagłówka Partii 1–4 w index.html"
html = html.replace(old_heading, new_heading, 1)

anchor_end = "oraz sprawy konwentu ks. Antoniego Zamoyskiego i Bractwa Różańcowego (#96–#98)."
extra_bullets = (
    anchor_end
    + "\n              • <strong>Wszyty fascykuł 1698–1699 oraz akta 1721–1722:</strong> inwentarz pośmiertny i bilans <code>7702 zł</code> długów po wójcie Witalisie Taraszkiewiczu z rachunkami folwarcznymi 1695–1698 (#101–#115), sprzedaż placu przy Bramie Lubelskiej za <code>250 złp.</code> (#118), protestacja starszych cechu szewskiego (#122), pomiar ról na Zarzeczu (#123) oraz kontrakt medyczny cyrulika Lachmana Jakubowicza za <code>36 zł</code> (#125)."
)
assert anchor_end in html, "Nie znaleziono kotwicy końca listy w index.html"
html = html.replace(anchor_end, extra_bullets, 1)

old_scans = "<li><span>📄</span> <strong>100</strong> / 835 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>125</strong> / 835 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika skanów J26 w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>482</strong> unikalnych profili</li>"
new_profiles = "<li><span>👥</span> <strong>583</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika profili J26 w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Zaktualizowano index.html dla Jednostki 26 (Partie 1–5: 125 skanów, 583 profile).")
