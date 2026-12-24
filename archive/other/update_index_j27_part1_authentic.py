import json
from pathlib import Path

gen_data = json.loads(Path("/home/ubuntu/workspace/Gen/gen_data_j27_part1.json").read_text(encoding="utf-8"))
index_path = Path("/home/ubuntu/workspace/Gen/index.html")
text = index_path.read_text(encoding="utf-8")

j27_card = f'''      <!-- JEDNOSTKA 27 -->
      <div class="card featured" data-century="18" data-search="jednostka 27 j27 1700 1701 ksiega ogolna wojtowsko lawnicza czystopis protokol dekretow 35/40/0/1/27 nr 11 110360">
        <div class="card-header">
          <div class="card-top">
            <span class="unit-tag">Jednostka 27</span>
            <span class="year-tag">1700–1701</span>
          </div>
          <h2 class="card-title">Księga Ogólna Wójtowsko-Ławnicza (Czystopis)</h2>
          <span class="card-signature">Sygn. 35/40/0/1/27 (dawna sygn. 11 / mikr. 110360)</span>
        </div>
        <div class="card-body">
          <p class="card-desc">Księga ogólna wójtowsko-ławnicza (czystopis) / Protokół Dekretów miasta Kraśnika z lat 1700–1701 (157 skanów): elekcje magistratu, rachunki miejskie, ordynacje ordynackie, rezygnacje gruntów i dekrety sądowe.</p>
          <details class="card-details">
            <summary>
              <span>🔍 Pokaż szczegółowy zakres spraw</span>
              <span class="details-chevron">▾</span>
            </summary>
            <div class="card-details-body">
              <strong>Kluczowe akta i tematyka badawcza (Partia 1: skany 1–25 z 157):</strong><br>
              • Metryki mikrofilmu nr <code>110360</code> z 11 IX 1959 r. (<em>Kraśnik 11</em>, 31×20 cm, strony puste niefilmowane: 6v, 77v) oraz okładka przednia (#1–#4).<br>
              • <strong>1700–II 1701 (#5–#25, fol. 1r–11v):</strong> sprzedaż gruntu na Zarzyce przez pisarza Wojciecha Zdebiowicza (#6) i ogrodu Wojcierzowskiego za <code>160 zł</code> przez S. Grymuzę (#8), elekcja magistratu z 19 I 1701 r. z woli podskarbinej Anny z Gnińskich Zamoyskiej i szczegółowy bilans rachunków miejskich W. Grzymałowskiego (<code>1600 zł</code>) oraz A. Połokowicza (<code>1757 zł 27 gr</code>) z 6-punktową ordynacją pokomisyjną (#10–#15), sesje sądu wójta Jana Majowskiego (#16–#20), sprawa Żyda lubelskiego Izraela o <code>24 zł</code> (#22) oraz egzekucja dekretu Trybunału Zamojskiego (#25).
            </div>
          </details>
          <ul class="meta-list">
            <li><span>📄</span> <strong>25</strong> / 157 skanów archiwalnych</li>
            <li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>
            <li><span>⚖️</span> Protokół Dekretów (1700–1701)</li>
          </ul>
        </div>
        <div class="card-footer">
          <a href="krasnik_j27_kompendium_calosc.html" class="btn-launch featured">
            Otwórz Kompendium J27 ➔
          </a>
        </div>
      </div>

'''

anchor = "      <!-- JEDNOSTKA 40 -->"
assert anchor in text, "Brak kotwicy JEDNOSTKA 40 w index.html"
assert "krasnik_j27_kompendium_calosc.html" not in text, "J27 już istnieje w index.html"
text = text.replace(anchor, j27_card + anchor, 1)

index_path.write_text(text, encoding="utf-8")
print(f"Dodano kartę J27 w index.html (25/157 skanów, {len(gen_data)} profili).")
