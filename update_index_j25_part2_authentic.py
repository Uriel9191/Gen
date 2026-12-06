import json

with open("gen_data_j25_part2.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partia 1: skany 1–25 z 179):</strong><br>"
new_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–2: skany 1–50 z 179):</strong><br>"
assert old_hdr in html, "Nie znaleziono nagłówka Partii 1 J25 w index.html"
html = html.replace(old_hdr, new_hdr, 1)

anchor = "oraz spłata legatu 40 zł po <strong>Macieju Turzyńskim</strong> przez <strong>Szymona Olędzkiego</strong> z Olbięcina (#25)."
addition = (
    anchor
    + "\n              • <em>Akta z marca–czerwca 1689 r. (fol. 10v–22r, #26–#50):</em> obdukcja młynarza <strong>Bartłomieja Witobka</strong> pobitego przez syna (#26), dział spadkowy rajcy <strong>Jakuba Smosnowskiego</strong> (#29), oblata kwitu kahału kraśnickiego od szlachcica <strong>Andrzeja Węglińskiego</strong> (#31), uniewinniający proces o zadanie czarów przeciw <strong>Katarzynie Borowikowej</strong> (#32–#35), spór kuśnierza <strong>Łukasza Moraza</strong> z cechmistrzem <strong>Tomaszem Paszkowiczem</strong> (#36–#38), wyderkafy <strong>Stanisława Skurzkiewicza</strong> i <strong>Jakuba Wardęgi</strong> (#38–#39), sprzedaż dwóch zagród przez byłego rajcę <strong>Stanisława Nawrockiego</strong> za łącznie 660 zł (#44–#45), inkwizycja o bójkę na jarmarku w Modliborzycach (#46–#48) oraz obligacja na 30 zł <strong>Stanisława Taraszka</strong> (#50)."
)
assert anchor in html, "Nie znaleziono kotwicy Partii 1 J25 w index.html"
html = html.replace(anchor, addition, 1)

old_scans = "<li><span>📄</span> <strong>25</strong> / 179 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>50</strong> / 179 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika 25 skanów w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>110</strong> unikalnych profili</li>"
new_profiles = f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika 110 profili w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html dla J25: 50 / 179 skanów, {len(gen_data)} unikalnych profili.")
