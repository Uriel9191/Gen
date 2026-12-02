import json

with open("gen_data_j24_part14.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–13: skany 1–325 z 339):</strong><br>"
new_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–14: skany 1–339 z 339 — 100%):</strong><br>"
assert old_hdr in html, "Nie znaleziono nagłówka Partii 1–13 J24 w index.html"
html = html.replace(old_hdr, new_hdr, 1)

anchor = "oraz zatrzymanie transportu handlowego <strong>Szmula Eliaszowicza</strong> do <strong>Wrocławia</strong> (#325)."
addition = (
    anchor
    + "\n              • <em>Zakończenie roku 1749, przemieszana składka 1734–1735 oraz wyklejka z 1820 r. (fol. 158v–163v, #326–#339):</em> dług 245 zł po ks. kustoszu <strong>Stanisławie Putehłopskim</strong> (#326), przysięga w bożnicy na rotale (#327), obdukcja i ugoda krawca <strong>Nissyna Jakubowicza</strong> i <strong>Itki</strong> z kapralem <strong>Dobrowolskim</strong> za 6 talarów bitych (#327, #329), kradzież sukna <strong>Szymona Frankiewicza</strong> (#328), bójka ławnika <strong>Antoniego Pilaszkiewicza</strong> z młynarzem <strong>Janem Szubartowskim</strong> z łopatą i zydlem (#329–#332), ugoda pobitego <strong>Wojciecha Stefanka</strong> z ks. <strong>Zaskim</strong> przy wójcie wilkołaskim <strong>Janie Chomiku</strong> (#332), starsza składka z lat <strong>1734–1735</strong> (obdukcje z dóbr wicegerenta lubelskiego <strong>Stanisława Domoradzkiego</strong> #333–#334, komplanacja <strong>Szymonowej Pinkwasowej</strong> o sól w piwie #335, inkwizycja byłego wójta <strong>Grzegorza Rycerza</strong> #336), wtórna wyklejka drukowanego formularza <strong>Sądu Pokoju Powiatu Kraśnickiego z 12 IV 1820 r.</strong> (#337–#338) oraz metryczka końcowa mikrofilmu (#339)."
)
assert anchor in html, "Nie znaleziono kotwicy Partii 13 J24 w index.html"
html = html.replace(anchor, addition, 1)

old_scans = "<li><span>📄</span> <strong>325</strong> / 339 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>339</strong> / 339 skanów archiwalnych (100%)</li>"
assert old_scans in html, "Nie znaleziono licznika 325 skanów w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>827</strong> unikalnych profili</li>"
new_profiles = f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika 827 profili w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html dla J24: 339 / 339 skanów (100%), {len(gen_data)} unikalnych profili.")
