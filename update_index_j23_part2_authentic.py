import json

with open('gen_data_j23_part2.json', 'r', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

old_hdr = '<strong>Kluczowe akta i tematyka badawcza (Partia 1: skany 1–25 z 360):</strong><br>'
new_hdr = '<strong>Kluczowe akta i tematyka badawcza (Partie 1–2: skany 1–50 z 360):</strong><br>'
assert old_hdr in html, "Brak starego nagłówka J23 w index.html"
html = html.replace(old_hdr, new_hdr, 1)

anchor = 'i plenipotencja dla rajcy starszego <strong>Stanisława Nawrockiego</strong>.'
bullet_p2 = (
    'i plenipotencja dla rajcy starszego <strong>Stanisława Nawrockiego</strong>.<br>\n'
    '              • Procesy i realia społeczno-medyczne z lat 1670, 1682–1683 (skany 26–50): proces <strong>Katarzyny Parsiny</strong> i <strong>Jana Grudniewicza</strong> przeciwko prokonsulowi <strong>Marcinowi Sitarskiemu</strong> (#27, #40, #45–#48), ekspertyza dwóch cyrulików (<strong>Jan Chaliński</strong> i <strong>Żyd Moszek</strong>) w sprawie o chorobę francuską (#34–#43), śledztwo o nocny pożar u wójta (#37), folwark <strong>Ojców Bonifratrów</strong> (#36) oraz rozliczenie opieki <strong>Pawła Chmarowica</strong> z 1683 r. (#49–#50).'
)
assert anchor in html, "Brak kotwicy Partii 1 J23 w index.html"
html = html.replace(anchor, bullet_p2, 1)

old_scans = '<li><span>📄</span> <strong>25</strong> / 360 skanów archiwalnych</li>'
new_scans = '<li><span>📄</span> <strong>50</strong> / 360 skanów archiwalnych</li>'
assert old_scans in html, "Brak licznika skanów J23 w index.html"
html = html.replace(old_scans, new_scans, 1)

old_prof = '<li><span>👥</span> <strong>98</strong> unikalnych profili</li>'
new_prof = f'<li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>'
assert old_prof in html, "Brak licznika profili J23 w index.html"
html = html.replace(old_prof, new_prof, 1)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print(f"Zaktualizowano index.html: 50 / 360 skanów, {len(gen_data)} unikalnych profili.")
