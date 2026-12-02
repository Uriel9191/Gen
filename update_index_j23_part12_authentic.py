import json

with open("gen_data_j23_part12.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–11: skany 1–275 z 360):</strong><br>"
new_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–12: skany 1–300 z 360):</strong><br>"
assert old_hdr in html, "Nie znaleziono nagłówka Partii 1–11 w index.html"
html = html.replace(old_hdr, new_hdr, 1)

anchor = "oraz awantura z dobyciem szabli u <strong>Żyda Moszka</strong> (#274–#275)."
addition = (
    anchor
    + "\n                • <em>Akta z końca 1674 r. i proces kryminalny z 1675 r. (fol. 138r–151r, #276–#300):</em> sprawa cechmistrza z Urzędowa <strong>Sebastiana Łomidacha</strong> (#279–#281), sprzedaż browaru <strong>Ewy Starzyńskiej</strong> Żydowi <strong>Lejbie</strong> za 220 złp (#283–#284), proces o podpalenie w Budzyniu (#285–#288) oraz wielki proces kryminalny szajki <strong>młynarzy ze wsi Stróży</strong> z torturami („na Questyach”) i siecią paserów w Kraśniku i Sułowie (#294–#300)."
)
assert anchor in html, "Nie znaleziono kotwicy Partii 11 w index.html"
html = html.replace(anchor, addition, 1)

old_scans = "<li><span>📄</span> <strong>275</strong> / 360 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>300</strong> / 360 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika 275 skanów w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>830</strong> unikalnych profili</li>"
new_profiles = f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika 830 profili w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html: 300 skanów, {len(gen_data)} unikalnych profili.")
