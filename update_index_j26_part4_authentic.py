with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_heading = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–3: skany 1–75 z 835):</strong><br>"
new_heading = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–4: skany 1–100 z 835):</strong><br>"
assert old_heading in html, "Nie znaleziono nagłówka Partii 1–3 w index.html"
html = html.replace(old_heading, new_heading, 1)

anchor_end = "oraz inkwizycja landwójta Jana Pawła Dyby (#75)."
extra_bullets = (
    anchor_end
    + "\n              • <strong>Przednówek 1720, handel jarmarczny i rok 1721:</strong> czerwcowa taksa zbóż z pszenicą po <code>10 fl.</code> i taksa chałupy na Piaskach za <code>80 złp.</code> (#77–#78), szlak jarmarczny do Bychawy, Gościeradowa i Goraja (#80–#82, #88–#90), intromisja według prawa magdeburskiego (#82), wyrwanie karty z akt przez Wolfa Józefowicza (#92–#94), klątwa w bóżnicy (#95) oraz sprawy konwentu ks. Antoniego Zamoyskiego i Bractwa Różańcowego (#96–#98)."
)
assert anchor_end in html, "Nie znaleziono kotwicy końca listy w index.html"
html = html.replace(anchor_end, extra_bullets, 1)

old_scans = "<li><span>📄</span> <strong>75</strong> / 835 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>100</strong> / 835 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika skanów J26 w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>384</strong> unikalnych profili</li>"
new_profiles = "<li><span>👥</span> <strong>482</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika profili J26 w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Zaktualizowano index.html dla Jednostki 26 (Partie 1–4: 100 skanów, 482 profile).")
