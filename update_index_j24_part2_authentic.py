import json

with open("gen_data_j24_part2.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partia 1: skany 1–25 z 339):</strong><br>"
new_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–2: skany 1–50 z 339):</strong><br>"
assert old_hdr in html, "Nie znaleziono nagłówka Partii 1 J24 w index.html"
html = html.replace(old_hdr, new_hdr, 1)

anchor = "oraz sprzedaż chałupki na Podlesiu za 66 złp (#25)."
addition = (
    anchor
    + "\n              • <em>Propinacja 1776, Konstytucja 1775 oraz akta sądowe 1757–1758 (fol. 10v–23v, #26–#50):</em> kwitacja <strong>Judki Feliksa</strong> na 50 złp (#26), inkwizycja propinacyjna przeciw <strong>Janowi Szubartowskiemu</strong> z 1776 r. (#29–#30), pełny tekst Konstytucji Sejmowej <em>Podymne Generalne</em> z 1775 r. (#31–#36), najście na dom <strong>Zelmana Moskowicza</strong> (#38–#39), obdukcja rajcy <strong>Grzegorza Pilaszkiewicza</strong> (#41), ugoda malarzy <strong>Józefa Dereszowskiego</strong> i <strong>Franciszka Sowińskiego</strong> (#45) oraz proces sitarza z Józefowa przeciw ławnikowi <strong>Franciszkowi Barankiewiczowi</strong> z apelacją do Trybunału Zamojskiego (#46–#50)."
)
assert anchor in html, "Nie znaleziono kotwicy Partii 1 J24 w index.html"
html = html.replace(anchor, addition, 1)

old_scans = "<li><span>📄</span> <strong>25</strong> / 339 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>50</strong> / 339 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika 25 skanów w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>84</strong> unikalnych profili</li>"
new_profiles = f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika 84 profili w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html dla J24: 50 skanów, {len(gen_data)} unikalnych profili.")
