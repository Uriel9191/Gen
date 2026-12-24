import json

with open("gen_data_j25_part1.json", "r", encoding="utf-8") as f:
    gen_data = json.load(f)

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

anchor = "      <!-- JEDNOSTKA 40 -->"
assert anchor in html, "Nie znaleziono kotwicy <!-- JEDNOSTKA 40 --> w index.html"
assert "Jednostka 25" not in html, "Karta Jednostki 25 już istnieje w index.html!"

j25_card = f"""      <!-- JEDNOSTKA 25 -->
      <div class="card featured" data-century="17" data-search="jednostka 25 j25 1689 1690 promptuarium ksiega wojtowska 35/40/0/1/25 nr 14 110406">
        <div class="card-header">
          <div class="card-top">
            <span class="unit-tag">Jednostka 25</span>
            <span class="year-tag">1689–1690</span>
          </div>
          <h2 class="card-title">Księga Wójtowska (Promptuarium Causarum)</h2>
          <span class="card-signature">Sygn. 35/40/0/1/25 (dawna sygn. 14 / mikr. 110406)</span>
        </div>
        <div class="card-body">
          <p class="card-desc">Księga wójtowsko-ławnicza miasta Kraśnika z lat 1689–1690 (179 skanów): uroczysta elekcja magistratu i cechmistrzów z 1689 r., dekrety spadkowe w Budzyniu, egzekucje czynszowe oraz sprawy obyczajowe i dłużne.</p>
          <details class="card-details">
            <summary>
              <span>🔍 Pokaż szczegółowy zakres spraw</span>
              <span class="details-chevron">▾</span>
            </summary>
            <div class="card-details-body">
              <strong>Kluczowe akta i tematyka badawcza (Partia 1: skany 1–25 z 179):</strong><br>
              • Metryki mikrofilmu nr <code>110406</code> z 3 XI 1959 r., metryczka akt (<em>Kraśnik 14</em>, 29×19 cm, wykaz stron pustych niefilmowanych: 51v, 52, 54v, 55v, 62), okładka i ozdobna karta tytułowa <em>Promptuarium</em> za wójta <strong>Walentego Floriana Janaszkiewicza</strong> (#1–#5).<br>
              • <em>Styczeń–marzec 1689 r. (fol. 1r–10r, #6–#25):</em> otwarcie roku sądowego 1689 (#6), dekret kompromisarski <strong>Paszkowskiej</strong> z <strong>Janem Lisem</strong> i <strong>Sado</strong> o rolę w Budzyniu po Świdnikach (z nawiązaniem do 1632 r., #7–#8 dublet), dług <strong>Stanisława Skurzkiewicza</strong> wobec <strong>Majera Lejbowicza</strong> (#9), pozwy czynszowe ks. <strong>Walentego Malaczewskiego</strong> (#10), <strong>uroczysta elekcja magistratu i 5 starszych cechowych z 7 II 1689 r.</strong> z udziałem komisarzy ordynata <strong>Marcina Zamoyskiego</strong> (#13–#14), obdukcja szewca <strong>Tomasza Dudkowicza</strong> (#15), bójka <strong>Jakubowej Kukliny</strong> z <strong>Wojciechem Janaszkiewiczem</strong> (#17–#20), wyrok przeciw <strong>Stanisławowi Babiarczykowi</strong> o awanturę w kościele (#20–#21) oraz spłata legatu 40 zł po <strong>Macieju Turzyńskim</strong> przez <strong>Szymona Olędzkiego</strong> z Olbięcina (#25).
            </div>
          </details>
          <ul class="meta-list">
            <li><span>📄</span> <strong>25</strong> / 179 skanów archiwalnych</li>
            <li><span>👥</span> <strong>{len(gen_data)}</strong> unikalnych profili</li>
            <li><span>⚖️</span> Księga Wójtowska (1689–1690)</li>
          </ul>
        </div>
        <div class="card-footer">
          <a href="krasnik_j25_kompendium_calosc.html" class="btn-launch featured">
            Otwórz Kompendium J25 ➔
          </a>
        </div>
      </div>

"""

html = html.replace(anchor, j25_card + anchor, 1)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Dodano kartę Jednostki 25 do index.html: 25 / 179 skanów, {len(gen_data)} unikalnych profili.")
