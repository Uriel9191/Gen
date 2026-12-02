import json

with open("gen_data_j24_part11.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–10: skany 1–250 z 339):</strong><br>"
new_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–11: skany 1–275 z 339):</strong><br>"
assert old_hdr in html, "Nie znaleziono nagłówka Partii 1–10 J24 w index.html"
html = html.replace(old_hdr, new_hdr, 1)

anchor = "oraz zeznania braci <strong>Pilaszkiewiczów</strong> o białogłowie <strong>Ziomkowej</strong> (#249–#250)."
addition = (
    anchor
    + "\n              • <em>Akta z lipca–sierpnia 1759 (fol. 121v–133r, #251–#275):</em> dział spadkowy sióstr <strong>Bartoszek</strong> i spór o spaloną chałupę (#253–#258), sprawa <strong>Agnieszki Posuniakówny</strong> o próbę otrucia żony burmistrza <strong>Krzeszowskiego</strong> (#258–#260), bójki na kosy <strong>Pałki</strong> z <strong>Nowakiem</strong> (#261–#265, #267), browar za 600 złp <strong>Szamela Haymowicza</strong> (#265–#266), pozew Sądu Zamku Zamojskiego dla kahałów Kraśnika i Turobina (#266–#267), zeznanie organisty <strong>Dominika Frankiewicza</strong> (#268), 6-niedzielna libertacja <strong>Sebastiana Piurkowskiego</strong> (#273) oraz sprawa poddanego ze <em>Stróży</em> (#275)."
)
assert anchor in html, "Nie znaleziono kotwicy Partii 10 J24 w index.html"
html = html.replace(anchor, addition, 1)

old_scans = "<li><span>📄</span> <strong>250</strong> / 339 skanów archiwalnych</li>"
new_scans = "<li><span>📄</span> <strong>275</strong> / 339 skanów archiwalnych</li>"
assert old_scans in html, "Nie znaleziono licznika 250 skanów w index.html"
html = html.replace(old_scans, new_scans, 1)

old_profiles = "<li><span>👥</span> <strong>611</strong> unikalnych profili</li>"
new_profiles = f"<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>"
assert old_profiles in html, "Nie znaleziono licznika 611 profili w index.html"
html = html.replace(old_profiles, new_profiles, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Zaktualizowano index.html dla J24: 275 skanów, {len(gen_data)} unikalnych profili.")
