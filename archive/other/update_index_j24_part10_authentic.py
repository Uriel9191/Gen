import json

with open("gen_data_j24_part10.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–9: skany 1–225 z 339):</strong><br>"
new_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–10: skany 1–250 z 339):</strong><br>"
assert old_hdr in html, "Nie znaleziono nagłówka Partii 1–9 J24 w index.html"
html = html.replace(old_hdr, new_hdr, 1)

anchor = "oraz sukcesja braci <strong>Kowalczyków</strong> (#224–#225)."
addition = (
    anchor
    + "\n              • <em>Akta z czerwca–grudnia 1759 (fol. 109r–121r, #226–#250):</em> spory <strong>Walentego Rachonia</strong> z <strong>Marcinem Morelem</strong> i instygatorem <strong>Zratkowskim</strong> (#228, #236–#239), sprzedaż browaru <strong>Chany Irzakówny</strong> za 90 zł (#229), spór wójta <strong>Krzywickiego</strong> z burmistrzem <strong>Krzeszowskim</strong> (#238), rewizja kotłów z Blinowa (#240) i kominów przeciwpożarowych (#244), sprawa czerwonego złotego dóbr <strong>Łubieńskiej Wybranowskiej</strong> (#245), skrypt batorski na 720 zł (#246), poddani opata koprzywnickiego z Zakrzówka (#246–#248) oraz zeznania braci <strong>Pilaszkiewiczów</strong> o białogłowie <strong>Ziomkowej</strong> (#249–#250)."
)
assert anchor in html, "Nie znaleziono kotwicy Partii 9 J24 w index.html"
html = html.replace(anchor, addition, 1)

old_scans = "<li><span>📄</span> <strong>225</strong> / 339 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>250</strong> / 339 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika 225 skanów w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>559</strong> unikalnych profili</li>"
new_profiles = f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika 559 profili w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html dla J24: 250 skanów, {len(gen_data)} unikalnych profili.")
