import json

with open("gen_data_j24_part8.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–7: skany 1–175 z 339):</strong><br>"
new_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–8: skany 1–200 z 339):</strong><br>"
assert old_hdr in html, "Nie znaleziono nagłówka Partii 1–7 J24 w index.html"
html = html.replace(old_hdr, new_hdr, 1)

anchor = "oraz proces o testament <strong>Łucji Sobeckiej</strong> z powołaniem dekretu Trybunału Koronnego (#173–#175)."
addition = (
    anchor
    + "\n              • <em>Akta z 1754 i 1758–1759 (fol. 85v–96v, #176–#200):</em> bójka ławników <strong>Zadeta</strong> i <strong>Morela</strong> (#176), pobicie szablą przez <strong>Pisarza Krasnostawskiego</strong> (#179–#180), spór o niwkę <em>Koszykowską</em> za 50 złp (#186–#190), kredyt 1500 złp <strong>Irzaka Wydorowicza</strong> z 1754 r. (#191–#192), list gończy Kasztelana <strong>Kryńskiego</strong> za zbiegłymi z Trzydnika (#195), libertacja podatkowa <strong>Grzegorza Wolaka</strong> (#197) oraz spory <strong>Pawła Gatkowskiego</strong> z Urzędowa (#193–#200)."
)
assert anchor in html, "Nie znaleziono kotwicy Partii 7 J24 w index.html"
html = html.replace(anchor, addition, 1)

old_scans = "<li><span>📄</span> <strong>175</strong> / 339 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>200</strong> / 339 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika 175 skanów w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>485</strong> unikalnych profili</li>"
new_profiles = f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika 485 profili w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html dla J24: 200 skanów, {len(gen_data)} unikalnych profili.")
