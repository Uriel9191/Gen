import json

with open("gen_data_j24_part9.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–8: skany 1–200 z 339):</strong><br>"
new_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–9: skany 1–225 z 339):</strong><br>"
assert old_hdr in html, "Nie znaleziono nagłówka Partii 1–8 J24 w index.html"
html = html.replace(old_hdr, new_hdr, 1)

anchor = "oraz spory <strong>Pawła Gatkowskiego</strong> z Urzędowa (#193–#200)."
addition = (
    anchor
    + "\n              • <em>Akta z maja–czerwca 1759 (fol. 97r–108v, #201–#225):</em> wielki proces rodzinny <strong>Wawrzyńca</strong> i burmistrza <strong>Grzegorza Pilaszkiewiczów</strong> o dziewosłęby u <strong>Mateusza Kramarza</strong>, posag i papiery (#202–#211, #216–#217), spór pasierba <strong>Andrzeja Marcowicza</strong> z ojczymem <strong>Bartłomiejem Łatą</strong> o pobicie i karabin (#211–#216), manifestacja cechmistrza <strong>Kazimierza Młynarskiego</strong> przeciw wójtowi <strong>Michałowi Ignacemu Krzywickiemu</strong> (#214), sprawa o zbiegłego parobka <strong>Wojciecha Pastusiaka</strong> (#218–#219), deprekacja wobec <strong>ks. Kaptarskiego</strong> (#219), podział plonu z <em>niwki Soteckiej</em> między <strong>Łukaszem Krzeszowskim</strong> a <strong>Marcinem Morelem</strong> (#222–#223) oraz sukcesja braci <strong>Kowalczyków</strong> (#224–#225)."
)
assert anchor in html, "Nie znaleziono kotwicy Partii 8 J24 w index.html"
html = html.replace(anchor, addition, 1)

old_scans = "<li><span>📄</span> <strong>200</strong> / 339 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>225</strong> / 339 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika 200 skanów w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>520</strong> unikalnych profili</li>"
new_profiles = f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika 520 profili w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html dla J24: 225 skanów, {len(gen_data)} unikalnych profili.")
