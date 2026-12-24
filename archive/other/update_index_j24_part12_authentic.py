import json

with open("gen_data_j24_part12.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–11: skany 1–275 z 339):</strong><br>"
new_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–12: skany 1–300 z 339):</strong><br>"
assert old_hdr in html, "Nie znaleziono nagłówka Partii 1–11 J24 w index.html"
html = html.replace(old_hdr, new_hdr, 1)

anchor = "oraz sprawa poddanego ze <em>Stróży</em> (#275)."
addition = (
    anchor
    + "\n              • <em>Akta z 1749 oraz wszyty spis z 1761–1766 (fol. 133v–145v, #276–#300):</em> zamknięcie sesji 1759 r. (#276–#278) i starszy protokół z <strong>1749 r.</strong> (#279–#292, #295–#300): zatarg <strong>Marcina Morela</strong> z żołnierzem <strong>Janem Politańskim</strong> (#284–#285), spór szlachcica <strong>Zaruskiego</strong> ze złotnikiem <strong>Herszkiem Abraamowiczem</strong> (#285–#286), nakaz okazania metryki w sporze kramarzy (#288–#289), rewizja skradzionego owsa burmistrza <strong>Szankiewicza</strong> (#291–#292), wszyty rejestr <strong>39 przyjęć do prawa miejskiego z lat 1761–1766</strong> (#293–#294), warzenie miodu w browarze <strong>Taśmienickiego</strong> (#296), przysięga w synagodze (#298) oraz śledztwo o podpalenie u <strong>Jana Ćwieka</strong> (#299–#300)."
)
assert anchor in html, "Nie znaleziono kotwicy Partii 11 J24 w index.html"
html = html.replace(anchor, addition, 1)

old_scans = "<li><span>📄</span> <strong>275</strong> / 339 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>300</strong> / 339 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika 275 skanów w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>651</strong> unikalnych profili</li>"
new_profiles = f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika 651 profili w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html dla J24: 300 skanów, {len(gen_data)} unikalnych profili.")
