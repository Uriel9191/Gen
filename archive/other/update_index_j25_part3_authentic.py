import json

with open("gen_data_j25_part3.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–2: skany 1–50 z 179):</strong><br>"
new_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–3: skany 1–75 z 179):</strong><br>"
assert old_hdr in html, "Nie znaleziono nagłówka Partii 1–2 J25 w index.html"
html = html.replace(old_hdr, new_hdr, 1)

anchor = "oraz obligacja na 30 zł <strong>Stanisława Taraszka</strong> (#50)."
addition = (
    anchor
    + "\n              • <em>Akta z lipca–października 1689 r. (fol. 22v–33v, #51–#75):</em> kwitacja lubelska <strong>Stanisława Grzebieniowicza</strong> (#51), potrójna ugoda spadkowa przyrodnich braci <strong>Tomasza Wójcika</strong> oraz <strong>Jana i Jakuba Nowaczków</strong> (#55–#56), śledztwo w sprawie zgubionych pieniędzy <strong>Jana Sado</strong> w Budzyniu (#60), bójka <strong>Marcina Rymarczyka</strong> z Żydem <strong>Rubinkiem</strong> (#63–#64), sprawa rektora szkoły <strong>Wojciecha Bernatowicza</strong> o 13 zł za dzwonne i pozew włodarzza ze Stróży <strong>Jana Badzika</strong> (#65), proces Żyda <strong>Erszka Lejbowicza</strong> ze szlachcicem <strong>Taborem z Radomyśla</strong> o kradzież koni (#68), bójka szewca <strong>Sebastiana Dudkowicza</strong> z Żydem <strong>Lewkiem</strong> (#73), zranienie szablą szlachcica <strong>Wolskiego</strong> przez <strong>Aleksandra Trzcieńskiego</strong> (#74) oraz pobicie rajcy <strong>Grzegorza Guckiego</strong> przez <strong>Jana Błędowskiego</strong> (#75)."
)
assert anchor in html, "Nie znaleziono kotwicy Partii 2 J25 w index.html"
html = html.replace(anchor, addition, 1)

old_scans = "<li><span>📄</span> <strong>50</strong> / 179 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>75</strong> / 179 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika 50 skanów w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>231</strong> unikalnych profili</li>"
new_profiles = f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika 231 profili w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html dla J25: 75 / 179 skanów, {len(gen_data)} unikalnych profili.")
