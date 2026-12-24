import json

with open("gen_data_j24_part13.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–12: skany 1–300 z 339):</strong><br>"
new_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–13: skany 1–325 z 339):</strong><br>"
assert old_hdr in html, "Nie znaleziono nagłówka Partii 1–12 J24 w index.html"
html = html.replace(old_hdr, new_hdr, 1)

anchor = "oraz śledztwo o podpalenie u <strong>Jana Ćwieka</strong> (#299–#300)."
addition = (
    anchor
    + "\n              • <em>Akta z marca–czerwca 1749 (fol. 146r–158r, #301–#325):</em> dług sprzed 58 lat na <em>Rabińcu</em> (#303), kompromis starszych synagogi pod wadium 100 grzywien (#304–#305), <strong>Uniwersał Trybunału Zamojskiego z 7 V 1749 r.</strong> o oprawie ksiąg 8 miast Ordynacji (#310), wyrok w sprawie podpalenia przez niepoczytalną <strong>Katarzynę Ćwiekównę</strong> (#312–#315), podział majątku <strong>Jardzyków</strong> (#315–#316), ukaranie taksatorów za zawyżoną wycenę (#318–#319), sprawa młyna <strong>Szubartowskiego</strong> (#320), obrona czci arendarki <strong>Wechny</strong> i <strong>Chai</strong> przed 18 starszymi synagogi (#321–#323) oraz zatrzymanie transportu handlowego <strong>Szmula Eliaszowicza</strong> do <strong>Wrocławia</strong> (#325)."
)
assert anchor in html, "Nie znaleziono kotwicy Partii 12 J24 w index.html"
html = html.replace(anchor, addition, 1)

old_scans = "<li><span>📄</span> <strong>300</strong> / 339 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>325</strong> / 339 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika 300 skanów w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>744</strong> unikalnych profili</li>"
new_profiles = f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika 744 profili w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html dla J24: 325 skanów, {len(gen_data)} unikalnych profili.")
