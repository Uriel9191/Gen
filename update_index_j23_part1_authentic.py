import json

with open('gen_data_j23_part1.json', 'r', encoding='utf-8') as f:
    gen_data = json.load(f)

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

anchor = '      <!-- JEDNOSTKA 40 -->'
assert anchor in html, "Brak kotwicy <!-- JEDNOSTKA 40 --> w index.html"

card_j23 = f"""      <!-- JEDNOSTKA 23 -->
      <div class="card featured" data-century="17" data-search="jednostka 23 j23 1669 1684 ksiega wojtowsko lawnicza acta fundorum 35/40/0/1/23 nr 9 110401">
        <div class="card-header">
          <div class="card-top">
            <span class="unit-tag">Jednostka 23</span>
            <span class="year-tag">1669–1684</span>
          </div>
          <h2 class="card-title">Księga Wójtowsko-Ławnicza i Acta Fundorum</h2>
          <span class="card-signature">Sygn. 35/40/0/1/23 (dawna sygn. 9 / mikr. 110401)</span>
        </div>
        <div class="card-body">
          <p class="card-desc">Księga różnych czynności cywilnych miasta Kraśnika z lat 1669–1684 (178 kart): protokoły sądu wójtowsko-ławniczego, kontrakty nieruchomości na Podlesiu i w mieście, obdukcje ran, protestacje oraz Acta fundorum (1675).</p>
          <details class="card-details">
            <summary>
              <span>🔍 Pokaż szczegółowy zakres spraw</span>
              <span class="details-chevron">▾</span>
            </summary>
            <div class="card-details-body">
              <strong>Kluczowe akta i tematyka badawcza (Partia 1: skany 1–25 z 360):</strong><br>
              • Metryki mikrofilmu nr <code>110401</code> z 3 XI 1959 r., formularz Wzór Nr 1, karta informacyjna (<em>Kraśnik 9</em>, 33×22,5 cm) oraz okładka tytułowa z wykazem roczników 1669–1684 (skany 1–4).<br>
              • Protokoły sądu wójtowsko-ławniczego z 1682 r. (skany 5–20): sprawy o pobicia i zniesławienia (<strong>B. Kowaczek</strong> vs <strong>Kominkowicowie</strong>, <strong>W. Wardęcki</strong> vs <strong>Jajczykowie</strong>, <strong>K. Troyczak</strong> vs <strong>J. Plewnik</strong>), skazanie <strong>K. Kwietnia</strong> za pobicie Żyda <strong>Ablaka</strong> (#6), kontrakty na Podlesiu i w mieście (<strong>S. Kasowski</strong>, <strong>S. Pietrusiewic</strong>, <strong>W. Szafrankowic</strong>, <strong>S. Peszek</strong>, <strong>W. Roszkowic</strong>, <strong>J. Bronowski</strong>, <strong>Z. Tkacz</strong>; 50–112 złp) pod przewodnictwem wójta <strong>Ubalda Janaszkowica</strong>.<br>
              • Spór apelacyjny z października 1684 r. (skany 21–25): proces między <strong>Wojciechem Dziwanowskim</strong> a ślusarzem lubelskim <strong>Błażejem Kobierzowskim</strong>, apelacja do Trybunału Zamojskiego i plenipotencja dla rajcy starszego <strong>Stanisława Nawrockiego</strong>.
            </div>
          </details>
          <ul class="meta-list">
            <li><span>📄</span> <strong>25</strong> / 360 skanów archiwalnych</li>
            <li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>
            <li><span>⚖️</span> Księga Wójtowsko-Ławnicza (1669–1684)</li>
          </ul>
        </div>
        <div class="card-footer">
          <a href="krasnik_j23_kompendium_calosc.html" class="btn-launch featured">
            Otwórz Kompendium J23 ➔
          </a>
        </div>
      </div>

"""

html = html.replace(anchor, card_j23 + anchor, 1)
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print(f"Dodano kartę Jednostki 23 do index.html: 25 / 360 skanów, {len(gen_data)} unikalnych profili.")
