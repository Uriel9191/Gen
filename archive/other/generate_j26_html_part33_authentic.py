# -*- coding: utf-8 -*-
import json

with open('/home/ubuntu/workspace/Gen/main_data_j26_part33.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j26_part33.json', encoding='utf-8') as f:
    gen_data = json.load(f)

head_part = '<!DOCTYPE html>\n<html lang="pl">\n<head>\n  <meta charset="UTF-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n  <meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate">\n  <meta http-equiv="Pragma" content="no-cache">\n  <meta http-equiv="Expires" content="0">\n  <title>Jednostka 26 – Akta Miasta Kraśnika (1698–1737) | Cyfrowe Kompendium Źródłowe</title>\n  <link rel="preconnect" href="https://fonts.googleapis.com">\n  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800&family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">\n<style>\n    :root {\n      --bg-primary: #0f172a;\n      --bg-secondary: #1e293b;\n      --bg-tertiary: #334155;\n      --text-main: #f8fafc;\n      --text-muted: #94a3b8;\n      --gold-primary: #f59e0b;\n      --gold-glow: rgba(245, 158, 11, 0.25);\n      --purple-accent: #8b5cf6;\n      --accent-cyan: #06b6d4;\n      --border: #334155;\n      --card-bg: rgba(30, 41, 59, 0.85);\n      --success: #10b981;\n    }\n\n    * { box-sizing: border-box; margin: 0; padding: 0; }\n\n    body {\n      font-family: \'Inter\', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;\n      background-color: var(--bg-primary);\n      color: var(--text-main);\n      line-height: 1.6;\n      padding-bottom: 60px;\n    }\n\n    .top-nav {\n      display: flex;\n      justify-content: space-between;\n      align-items: center;\n      padding: 0.75rem 1.5rem;\n      background: var(--bg-secondary);\n      border-bottom: 1px solid var(--border);\n      flex-wrap: wrap;\n      gap: 0.5rem;\n    }\n\n    .portal-back-link {\n      display: inline-flex;\n      align-items: center;\n      gap: 0.5rem;\n      color: var(--gold-primary);\n      text-decoration: none;\n      font-weight: 600;\n      font-size: 0.9rem;\n      padding: 0.35rem 0.85rem;\n      border-radius: 6px;\n      background: rgba(245, 158, 11, 0.1);\n      border: 1px solid rgba(245, 158, 11, 0.25);\n      transition: all 0.2s;\n    }\n    .portal-back-link:hover {\n      background: rgba(245, 158, 11, 0.2);\n      transform: translateY(-1px);\n    }\n\n    header.hero {\n      background: linear-gradient(180deg, rgba(30, 41, 59, 0.95) 0%, rgba(15, 23, 42, 0.95) 100%);\n      border-bottom: 1px solid var(--border);\n      padding: 2.5rem 1.5rem 2rem;\n      text-align: center;\n      position: relative;\n    }\n\n    h1 {\n      font-family: \'Cinzel\', serif;\n      font-size: 2.2rem;\n      font-weight: 700;\n      letter-spacing: -0.02em;\n      margin-bottom: 0.5rem;\n      color: #fff;\n    }\n\n    .subtitle {\n      color: var(--text-muted);\n      font-size: 1rem;\n      max-width: 850px;\n      margin: 0 auto;\n    }\n\n    /* NAV TABS */\n    .tabs-nav {\n      display: flex;\n      justify-content: center;\n      gap: 0.5rem;\n      padding: 1rem;\n      background: var(--bg-secondary);\n      border-bottom: 1px solid var(--border);\n      position: sticky;\n      top: 0;\n      z-index: 40;\n      flex-wrap: wrap;\n    }\n\n    .tab-btn {\n      background: transparent;\n      border: 1px solid transparent;\n      color: var(--text-muted);\n      font-family: \'Inter\', sans-serif;\n      font-weight: 600;\n      font-size: 0.9rem;\n      padding: 0.6rem 1.2rem;\n      border-radius: 8px;\n      cursor: pointer;\n      display: flex;\n      align-items: center;\n      gap: 0.5rem;\n      transition: all 0.2s ease;\n    }\n\n    .tab-btn:hover {\n      color: #fff;\n      background: rgba(255, 255, 255, 0.05);\n    }\n\n    .tab-btn.active {\n      color: #fff;\n      background: var(--bg-tertiary);\n      border-color: var(--border);\n    }\n\n    .tab-btn.gold-tab.active {\n      border-color: rgba(245, 158, 11, 0.5);\n      background: rgba(245, 158, 11, 0.15);\n      color: var(--gold-primary);\n    }\n\n    .tab-badge {\n      background: rgba(255, 255, 255, 0.1);\n      padding: 0.15rem 0.45rem;\n      border-radius: 9999px;\n      font-size: 0.75rem;\n      font-family: \'JetBrains Mono\', monospace;\n    }\n\n    /* KONTENER GŁÓWNY I ZAKŁADKI */\n    .container {\n      max-width: 1500px;\n      margin: 0 auto;\n      padding: 1.5rem;\n    }\n\n    .tab-content { display: none; }\n    .tab-content.active { display: block; }\n\n    /* KARTY KPI */\n    .stats-grid {\n      display: grid;\n      grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));\n      gap: 1rem;\n      margin-bottom: 1.5rem;\n    }\n\n    .stat-card {\n      background: var(--card-bg);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      padding: 1.25rem;\n      position: relative;\n      overflow: hidden;\n    }\n    .stat-card.gold { border-top: 3px solid var(--gold-primary); }\n    .stat-card.purple { border-top: 3px solid var(--purple-accent); }\n    .stat-card.cyan { border-top: 3px solid var(--accent-cyan); }\n    .stat-card.success { border-top: 3px solid var(--success); }\n\n    .stat-title {\n      font-size: 0.85rem;\n      color: var(--text-muted);\n      margin-bottom: 0.35rem;\n      font-weight: 500;\n    }\n    .stat-value {\n      font-size: 1.8rem;\n      font-family: \'JetBrains Mono\', monospace;\n      font-weight: 700;\n      color: #fff;\n      margin-bottom: 0.25rem;\n    }\n    .stat-desc {\n      font-size: 0.8rem;\n      color: var(--text-muted);\n    }\n\n    .info-box {\n      background: rgba(245, 158, 11, 0.08);\n      border: 1px solid rgba(245, 158, 11, 0.25);\n      border-radius: 10px;\n      padding: 1rem 1.25rem;\n      margin-bottom: 1.5rem;\n      font-size: 0.9rem;\n      line-height: 1.5;\n    }\n\n    /* KONTROLKI, WYSZUKIWARKA, PRZYCISKI */\n    .controls-panel {\n      background: var(--bg-secondary);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      padding: 1rem 1.25rem;\n      margin-bottom: 1.5rem;\n      display: flex;\n      flex-wrap: wrap;\n      gap: 1rem;\n      align-items: flex-end;\n    }\n\n    .control-group {\n      display: flex;\n      flex-direction: column;\n      gap: 0.35rem;\n      flex: 1;\n      min-width: 200px;\n    }\n    .control-group.wide {\n      flex: 2;\n      min-width: 300px;\n    }\n\n    label {\n      font-size: 0.8rem;\n      font-weight: 600;\n      color: var(--text-muted);\n    }\n\n    input[type="text"], input[type="number"], select {\n      background: var(--bg-primary);\n      border: 1px solid var(--border);\n      color: #fff;\n      padding: 0.6rem 0.85rem;\n      border-radius: 6px;\n      font-family: inherit;\n      font-size: 0.9rem;\n      outline: none;\n      transition: border 0.2s;\n    }\n    input[type="text"]:focus, input[type="number"]:focus, select:focus {\n      border-color: var(--gold-primary);\n    }\n\n    /* UNIFIED PAGINATION BAR STYLES */\n    .pagination-bar {\n      display: flex;\n      justify-content: space-between;\n      align-items: center;\n      padding: 0.85rem 1rem;\n      background: var(--bg-secondary);\n      border: 1px solid var(--border);\n      border-radius: 8px;\n      margin-bottom: 1rem;\n      flex-wrap: wrap;\n      gap: 0.75rem;\n    }\n    .pagination-info { font-size: 0.85rem; color: var(--text-muted); font-weight: 500; }\n    .pagination-controls { display: flex; align-items: center; gap: 0.4rem; }\n    .page-indicator { font-family: \'JetBrains Mono\', monospace; font-size: 0.85rem; font-weight: 600; padding: 0 0.5rem; color: #fff; }\n    .page-jump { display: flex; align-items: center; gap: 0.35rem; font-size: 0.85rem; color: var(--text-muted); margin-left: 0.5rem; }\n    .page-jump input { width: 65px; padding: 0.35rem 0.5rem; background: var(--bg-primary); border: 1px solid var(--border); color: #fff; border-radius: 4px; text-align: center; font-family: \'JetBrains Mono\', monospace; font-size: 0.85rem; }\n    .page-btn { background: var(--bg-tertiary); border: 1px solid var(--border); color: #fff; padding: 0.35rem 0.75rem; border-radius: 4px; cursor: pointer; font-size: 0.85rem; font-weight: 600; transition: all 0.15s ease; }\n    .page-btn:hover:not(:disabled) { background: #475569; border-color: var(--gold-primary); color: var(--gold-primary); }\n    .page-btn:disabled { opacity: 0.4; cursor: not-allowed; }\n\n    /* TABELA I KONTENER TABLE-WRAPPER */\n    .table-wrapper {\n      background: var(--bg-secondary);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      overflow-x: auto;\n      margin-bottom: 1rem;\n      box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);\n    }\n\n    table {\n      width: 100%;\n      border-collapse: collapse;\n      text-align: left;\n      font-size: 0.9rem;\n    }\n\n    thead th {\n      background: rgba(15, 23, 42, 0.75);\n      color: var(--text-muted);\n      font-weight: 600;\n      padding: 0.85rem 1rem;\n      border-bottom: 1px solid var(--border);\n      cursor: pointer;\n      user-select: none;\n      white-space: nowrap;\n    }\n    thead th:hover { color: #fff; }\n\n    tbody tr {\n      border-bottom: 1px solid rgba(51, 65, 85, 0.5);\n      transition: background 0.15s;\n      cursor: pointer;\n    }\n    tbody tr:hover {\n      background: rgba(255, 255, 255, 0.03);\n    }\n\n    tbody td {\n      padding: 0.85rem 1rem;\n      vertical-align: middle;\n    }\n\n    .badge-scan {\n      font-family: \'JetBrains Mono\', monospace;\n      font-weight: 600;\n      color: var(--gold-primary);\n      background: rgba(245, 158, 11, 0.1);\n      padding: 0.2rem 0.5rem;\n      border-radius: 4px;\n      border: 1px solid rgba(245, 158, 11, 0.2);\n      display: inline-block;\n    }\n\n    .badge-district {\n      display: inline-block;\n      font-size: 0.75rem;\n      background: rgba(139, 92, 246, 0.15);\n      color: #c4b5fd;\n      border: 1px solid rgba(139, 92, 246, 0.3);\n      padding: 0.1rem 0.4rem;\n      border-radius: 4px;\n      margin: 0.1rem;\n    }\n\n    .badge-variant {\n      font-size: 0.75rem;\n      color: #94a3b8;\n      margin-top: 2px;\n      display: inline-block;\n      padding: 1px 5px;\n      background: rgba(255, 255, 255, 0.05);\n      border-radius: 3px;\n      border: 1px solid #334155;\n    }\n\n    /* MODAL */\n    .modal {\n      display: none;\n      position: fixed;\n      z-index: 100;\n      left: 0;\n      top: 0;\n      width: 100%;\n      height: 100%;\n      background: rgba(0, 0, 0, 0.75);\n      backdrop-filter: blur(4px);\n    }\n\n    .modal-content {\n      background: var(--bg-secondary);\n      border: 1px solid var(--border);\n      border-radius: 12px;\n      max-width: 900px;\n      width: 90%;\n      max-height: 85vh;\n      margin: 5vh auto;\n      display: flex;\n      flex-direction: column;\n      box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);\n      overflow: hidden;\n    }\n\n    .modal-header {\n      display: flex;\n      justify-content: space-between;\n      align-items: center;\n      padding: 1.25rem 1.5rem;\n      border-bottom: 1px solid var(--border);\n      background: rgba(15, 23, 42, 0.5);\n    }\n\n    .modal-header h3 {\n      font-family: \'Cinzel\', serif;\n      font-size: 1.25rem;\n      color: #fff;\n    }\n\n    .modal-close {\n      background: transparent;\n      border: none;\n      color: var(--text-muted);\n      font-size: 1.5rem;\n      cursor: pointer;\n      line-height: 1;\n    }\n    .modal-close:hover { color: #fff; }\n\n    .modal-tabs-bar {\n      display: flex;\n      background: rgba(15, 23, 42, 0.75);\n      border-bottom: 1px solid var(--border);\n      padding: 0 1rem;\n    }\n\n    .modal-tab-btn {\n      background: transparent;\n      border: none;\n      color: var(--text-muted);\n      padding: 0.75rem 1rem;\n      font-weight: 600;\n      font-size: 0.85rem;\n      cursor: pointer;\n      border-bottom: 2px solid transparent;\n      transition: all 0.2s;\n    }\n    .modal-tab-btn:hover { color: #fff; }\n    .modal-tab-btn.active {\n      color: var(--gold-primary);\n      border-bottom-color: var(--gold-primary);\n    }\n\n    .modal-body {\n      padding: 1.5rem;\n      overflow-y: auto;\n      flex: 1;\n    }\n\n    .transcription-box {\n      background: var(--bg-primary);\n      border: 1px solid var(--border);\n      border-radius: 8px;\n      padding: 1.25rem;\n      font-family: \'JetBrains Mono\', monospace;\n      font-size: 0.88rem;\n      line-height: 1.7;\n      white-space: pre-wrap;\n      color: #e2e8f0;\n    }\n\n    .swa-box {\n      background: rgba(245, 158, 11, 0.08);\n      border: 1px solid rgba(245, 158, 11, 0.25);\n      border-radius: 8px;\n      padding: 1.25rem;\n      margin-bottom: 1rem;\n    }\n\n    .swa-btn {\n      display: inline-flex;\n      align-items: center;\n      gap: 0.5rem;\n      background: var(--gold-primary);\n      color: #000;\n      font-weight: 700;\n      padding: 0.65rem 1.25rem;\n      border-radius: 6px;\n      text-decoration: none;\n      margin-top: 0.75rem;\n      transition: all 0.2s;\n    }\n    .swa-btn:hover {\n      background: #d97706;\n      transform: translateY(-1px);\n    }\n\n    .occs-table {\n      width: 100%;\n      border-collapse: collapse;\n      margin-top: 1rem;\n    }\n    .occs-table th, .occs-table td {\n      padding: 0.6rem 0.75rem;\n      border-bottom: 1px solid var(--border);\n      font-size: 0.85rem;\n    }\n    .occs-table th {\n      background: rgba(15, 23, 42, 0.5);\n      color: var(--text-muted);\n      text-align: left;\n    }\n\n    /* MONOGRAFIA I KARTY */\n    .monograph-content, .analytics-content {\n      max-width: 1000px;\n      margin: 0 auto;\n    }\n\n    .monograph-chapter, .analytic-card {\n      background: var(--card-bg);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      padding: 2rem;\n      margin-bottom: 2rem;\n    }\n\n    .analytic-card {\n      border-left: 4px solid var(--gold-primary);\n    }\n\n    .chapter-title, .card-title {\n      font-family: \'Cinzel\', serif;\n      font-size: 1.35rem;\n      color: var(--gold-primary);\n      margin-bottom: 1rem;\n      border-bottom: 1px solid rgba(245, 158, 11, 0.25);\n      padding-bottom: 0.5rem;\n    }\n\n    .chapter-subtitle {\n      font-family: \'Cinzel\', serif;\n      font-size: 1.1rem;\n      color: #e2e8f0;\n      margin: 1.5rem 0 0.75rem;\n    }\n\n    .monograph-content p, .analytics-content p {\n      color: #cbd5e1;\n      line-height: 1.8;\n      margin-bottom: 1rem;\n    }\n\n    @media (max-width: 768px) {\n      h1 { font-size: 1.6rem; }\n      .container { padding: 0.75rem; }\n      .tabs-nav { padding: 0.5rem; }\n      .tab-btn { font-size: 0.8rem; padding: 0.4rem 0.75rem; }\n      .controls-panel { flex-direction: column; }\n      .control-group { width: 100%; }\n      .pagination-bar { flex-direction: column; align-items: stretch; }\n    }\n  \n    /* UNIFIED MODAL SECTION & BUTTON STYLES */\n    .modal-section {\n      margin-bottom: 1.25rem;\n    }\n    .modal-section-title {\n      font-size: 0.75rem;\n      font-weight: 700;\n      text-transform: uppercase;\n      letter-spacing: 0.05em;\n      color: var(--gold-primary);\n      margin-bottom: 0.4rem;\n    }\n    .btn-copy-trans {\n      background: rgba(212, 175, 55, 0.1);\n      border: 1px solid rgba(212, 175, 55, 0.3);\n      color: var(--gold-primary);\n      padding: 0.35rem 0.75rem;\n      border-radius: 4px;\n      font-size: 0.8rem;\n      font-weight: 600;\n      cursor: pointer;\n      transition: all 0.2s;\n    }\n    .btn-copy-trans:hover {\n      background: var(--gold-primary);\n      color: #0f172a;\n    }\n\n\n    .btn {\n      background: var(--bg-tertiary);\n      color: #fff;\n      border: 1px solid var(--border);\n      padding: 0.6rem 1rem;\n      border-radius: 6px;\n      cursor: pointer;\n      font-weight: 600;\n      font-size: 0.85rem;\n      display: inline-flex;\n      align-items: center;\n      gap: 0.5rem;\n      transition: all 0.2s;\n    }\n    .btn:hover { background: #475569; }\n    .btn-gold {\n      background: rgba(245, 158, 11, 0.15);\n      border-color: rgba(245, 158, 11, 0.4);\n      color: var(--gold-primary);\n    }\n    .btn-gold:hover { background: rgba(245, 158, 11, 0.25); }\n    .filter-group {\n      display: flex;\n      flex-wrap: wrap;\n      gap: 0.75rem;\n      align-items: center;\n      width: 100%;\n    }\n\n  </style>\n'

monograph_html = '''        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział I: Kodykologia Księgi Nr 13, metryki mikrofilmu 110405 i protokoły z 1701 r. (skany 1–8)</h2>
          <div class="chapter-content">
            <p>Jednostka archiwalna <strong>35/40/0/1/26</strong> (dawna sygnatura <strong>Nr 13</strong>, mikrofilm AP Lublin nr <code>110405</code> z <code>1 XI 1959 r.</code>, przygotowana do mikrofilmowania <code>13 IV 1959 r.</code>, wymiary <code>22,5 × 20 cm</code>, <code>835</code> skanów w paczce cyfrowej wobec <code>815</code> zadeklarowanych na metryczce) nosi na przedniej okładce tytuł <em>Książka różnych czynności gruntnych miasta Kraśnika</em> z wykazem lat <code>1701–1737 (1791)</code>, liczbą <code>410</code> kart oraz rosyjską adnotacją inwentarzową <code>По описи № 465</code> (#1–#5; skan #2 jest dubletem metryki początkowej). Karta informacyjna (#4) odnotowuje strony puste niefilmowane (<code>2v, 31v, 118v, 385v, 408v, 409v, 411</code>). Otwierające księgę protokoły z <strong>3–10 I 1701 r.</strong> dokumentują protestację <strong>Jakuba Golca</strong> z Zakrzowa w sprawie kradzionego konia wartości <code>60 zł</code> (#6), obdukcje ran <strong>Macieja Pietrowczyka</strong> pobitego w karczmie <strong>Barucha</strong> i Żyda <strong>Jakuba</strong> obrabowanego na drodze z jarmarku (#7) oraz skargę starozakonnego <strong>Arona Mojżeszowicza</strong> przeciw <strong>Antoniemu Grymuzie</strong> i <strong>Janowi Barankiewiczowi</strong> (#8).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział II: Przeskok do roku 1719, karta z 1703 r. na Piaskach i taksa zbożowa (skany 9–15)</h2>
          <div class="chapter-content">
            <p>Po pustym odwrociu <code>fol. 2v</code> księga przechodzi zgodnie z wykazem okładki do roku <strong>1719</strong> (<code>fol. 3r–6r</code>), przy czym między kartami z 1719 r. wszyto oryginalną kartę z <strong>30 IV 1703 r.</strong> (#13) zawierającą sprzedaż roli na Przedmieściu Piaski przez <strong>Wojciecha</strong> i <strong>Mateusza Kosteckich</strong> na rzecz <strong>Bartłomieja Kosteckiego</strong> i <strong>Agnieszki Tokarzówny</strong> za <code>237 zł</code> (za burmistrza <strong>Stanisława Soleckiego</strong> i wójta <strong>Tomasza Janiewicza</strong>). W aktach z marca <strong>1719 r.</strong> odnotowano proces burmistrza <strong>Kazimierza Soleckiego</strong> z <strong>Janem Bielą</strong> o zasianie pola (plon wartości <code>85 zł</code>, #11), ugodę <strong>Kazimierza Barankiewicza</strong> z <strong>Janem Bielą</strong> na <code>36 zł</code> (#12), intromisję w długu ks. <strong>Michała Żmijewskiego</strong> (#15) oraz niezwykle cenną urzędową <strong>taksę zboża</strong> z 19 III <strong>1719 r.</strong> na korcu lubelskim (żyto <code>5 zł 15 gr</code>, pszenica <code>9 zł 15 gr</code>, jęczmień <code>4 zł 20 gr</code>, tatarka <code>4 zł</code>, owies <code>2 zł 9 gr</code>, groch <code>11 zł</code>, #15).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział III: Proces o pasamany Icka Jarosławskiego i mandat ordynata Zamoyskiego (skany 16–20)</h2>
          <div class="chapter-content">
            <p>Sesje z 20 III – 28 IV <strong>1719 r.</strong> (<code>fol. 6v–8v</code>) przynoszą wyrok karny przeciw <strong>Stanisławowi Bębikowi</strong> za kradzieże zboża, w którym sąd łaskawie zamienił szubienicę i pręgierz na rózgi lub wygnanie ze względu na młody wiek i dzieci skazanego (#16). Centralnym procesem jest sprawa kupca żydowskiego <strong>Icka Jarosławskiego</strong> przeciw <strong>Stanisławowi Biegajowi</strong> o kradzież <code>14</code> sztuk pasamanów aksamitnych i jedwabnych oraz koronek wartości <code>142 zł</code> na jarmarku św. Franciszka (#17, #19), powiązana z oblatowanym mandatem ordynata <strong>Tomasza Józefa Zamoyskiego</strong> z 24 III <strong>1719 r.</strong> (#18). Ponadto kantor kościoła kraśnickiego <strong>Jakub Zieliński</strong> sprzedał ogród po śp. <strong>Adamie</strong> i <strong>Zofii Zalewskich</strong> za <code>12 zł</code> (#17), a wdowa <strong>Katarzyna Lisowa</strong> z synem <strong>Jakubem</strong> sprzedali pół roli na Górach <strong>Rozalii</strong> za <code>100 zł</code> (#19–#20).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział IV: Trybunał Zamoyski, składka 300 zł i spór o dom za 1700 zł (skany 21–25)</h2>
          <div class="chapter-content">
            <p>Końcowe karty Partii 1 (<code>fol. 9r–11r</code>, 3–16 V <strong>1719 r.</strong>) dokumentują skazanie <strong>Jana Sardzika</strong> na grzywny i tydzień więzienia za pobicie syna <strong>Michała Kępy</strong> przy orce (#20–#21), obdukcję Żyda <strong>Gyda Moszkowicza</strong> (#21), obwieszczenie sesji <strong>Trybunału Zamoyskiego</strong> i komisji przy łaźni żydowskiej z 9 V <strong>1719 r.</strong> (#22) oraz głośny spór żydowskich kupców <strong>Eliasza Moszkowicza</strong> i <strong>Ofsi Moszkowicza</strong> o kupno domu w Kraśniku za <code>1700 zł</code> (#23–#24). Na karcie <code>fol. 10v</code> (#24) wpisano uchwaloną 12 V <strong>1719 r.</strong> składkę podatkową <code>300 zł</code> na rezydencję J.P. <strong>Michała Żmigrodzkiego</strong> (Miasto i Góry/Podlesie <code>95 zł</code>, Piaski <code>108 zł 17 gr</code>, Zarzyce <code>95 zł 9 gr</code>), a partię zamyka proces spadkowy <strong>Wojciecha Wąsowika</strong> z <strong>Adamem Głowackim</strong> o sukcesję po <strong>Wawrzyńcu Wiatrze</strong> (#25).</p>
          </div>
        </article>
        <article class="chapter-card">
          <h4>V. Przysięgi na rodał, synagoga kraśnicka i gospodarka miejska (1719–1720)</h4>
          <p>Skany #30–#31, #36, #38 i #49–#50 odsłaniają funkcjonowanie sądownictwa żydowskiego w Kraśniku. W sporach z mieszczanami i szlachtą (m.in. Józefem Mulikiem z Urzędowa) starsi synagogi kraśnickiej wydawali dekrety zatwierdzane przez dzierżawcę klucza kraśnickiego Andrzeja Boryszowskiego, a przysięgi składano w bóżnicy na rodał według roty saskiej (Berek Moszkowicz, Jakob Ickowicz, Icko Moszkowicz, Jakub Józefowicz z ojcem Józefem). Równolegle 18 VII 1719 r. z woli Ordynata ekonom Ordynacji Zamojskiej aresztował Rabina Synagogi Kraśnickiej w domu Błażowskiego.</p>
          <p>Życie gospodarcze miasta dokumentuje taksa zbożowa z czerwca 1719 r. (#27), w której zapisano ceny siedmiu zbóż (od owsa po 2 fl. 20 gr do pszenicy ozimej po 9 fl. 15 gr za korzec), proces szynkownika Leybusia przeciw liniarzowi Mikołajowi Klinowskiemu o zły słód i 2 półachtelki piwa (#47–#48) oraz skazanie piwowara Andrzeja Boguty za warzenie piwa w święto św. Macieja (#44).</p>
        </article>
        <article class="chapter-card">
          <h4>VI. Nieruchomości, kontrakty i sąsiedztwo przedmieść (1719)</h4>
          <p>Wśród wpisów majątkowych Partii 2 wyróżnia się sprzedaż domu z komorą i sklepu na rogu rynku przez Mariannę Saprę Lewkowiczową i Józefowiczównę Żydowi Berdowi za 400 zł (#27) oraz sprzedaż domu z chałupą i ogrodem przy drodze na Podlesie (między ogrodami Grzegorza i Tomasza Kempy) przez Andrzeja Bogutę i Jadwigę Dzikównę Reginie Soleckiej za 55 złp. (#45).</p>
          <p>Na skanie #32 zachowały się również cenne asekuracje podatkowe i dzierżawne z własnoręcznymi znakami krzyża niepiśmiennych mieszczan: Wawrzyniec Stasica powrócił na Przedmieście Piaski, zobowiązując się do ponoszenia ciężarów skarbowych i miejskich od wiosny 1720 r., a Marcin Wardęga oddał rolę na 3 lata Antoniemu Sajdzikowi.</p>
        </article>
        <article class="chapter-card">
          <h4>VII. Konflikty urzędowe, spory jarmarczne i porządek publiczny (1719)</h4>
          <p>Lato i jesień 1719 r. przyniosły napięcia między przedstawicielami władz Kraśnika i sąsiedniego Urzędowa: burmistrz urzędowski Andrzej Prusieński procesował się z Szymonem Iwanickim o pograbienie sukman na jarmarku kraśnickim (#36–#38), a w samym Kraśniku toczyły się spory między Kazimierzem Barankiewiczem, burmistrzem Kazimierzem Soleckim, Szymonem Frankiewiczem, Michałem Żmigrodem i pisarzem Mikołajem Okoniem (#30, #33, #39, #42, #47).</p>
          <p>Częste obdukcje ran i protestacje o najścia gospód (m.in. sprawa Jana Chudzika u Żyda Rubinka na #29, bójki dragonów u Żyda Józefa Janika na #39, protestacja Jana Grymuzy o 19 zł na #43) pokazują praktykę karania grzywnami na kościół św. Ducha, więzieniem oraz vadiami na naprawę murów miejskich.</p>
        </article>
        <article class="chapter-card">
          <h4>VIII. Otwarcie roku 1720 i Trybunał Miast Państwa Zamojskiego (#49–#50)</h4>
          <p>Na przełomie 1719 i 1720 r. burmistrz Szymon Frankiewicz z pisarzem Janem Kordasiewiczem przeprowadzili rewizję winnic (#48). Pierwsze karty z 1720 r. przynoszą uniwersał zwołujący Trybunał Miast Państwa Zamojskiego na 26 I 1720 r. w Zamościu (#50), spory długowe Żyda Lachmana i Rejzy z Barankiewiczami (#49–#50), zapis konia gniadego na jarmark do Biłgoraja (#49–#50) oraz zeznania z Rzeczycy Ziemiańskiej.</p>
        </article>
        <article class="chapter-card">
          <h4>IX. Uniwersał Ordynata Zamojskiego i komisje długowe początku 1720 r. (#52, #56)</h4>
          <p>Początek 1720 r. dokumentuje bezpośrednie zarządzanie dobrami klucza kraśnickiego i bożowskiego przez Ordynację Zamojską. Na skanie #56 wpisano oryginalny uniwersał Ordynata Tomasza Józefa Zamojskiego z 15 I 1720 r. (z adnotacją o pieczęci <em>Locus Sigilli</em> i opłacie lutowego 1 fl. 21 gr), wzywający gromady obu kluczy do wywózki drzewa na staw pod folwarkiem wyżnickim. Równolegle na skanie #52 zachowała się oblata aresztu pieniędzy J.P. Szymona Bojskiego z komisji 1719 r., wyszczególniająca wierzytelności sześciu mieszczan i Żydów (od 6 fl. dla krawca Szymona Frankiewicza po 115 fl. dla Tomasza Tokarza i 64 fl. dla Pinkusa Dawidowicza).</p>
        </article>
        <article class="chapter-card">
          <h4>X. Taksy rynkowe 1720 r., szkody majątkowe i budownictwo mieszczańskie (#57, #59, #70)</h4>
          <p>Partia 3 dostarcza wyjątkowo precyzyjnych danych cenowych z wiosny i lata 1720 r. Taksa produkcji piwno-gorzałczanej na #57 wylicza koszty surowców i robocizny do łącznej sumy 24 fl., natomiast czerwcowa i marcowa taksa zboża na Niedzielę Środopostną 10 III 1720 r. (#59) odnotowuje ceny sześciu zbóż miary lubelskiej (pszenica ozima 8 złp., jara 6–7 złp., żyto 4 złp. 15–20 gr, jęczmień 5 złp.–5 złp. 10 gr, tatarka 5 złp., owies 3 złp.).</p>
          <p>Wyceny szkód i nieruchomości uzupełnia taksa klaczy Antoniego Sajdzika zabitej drzewem w lesie (50 złp., #57–#58) oraz szczegółowa taksa chałupy i ogrodu nieboszczyka Sobestyjana Palucha na 12 fl. wraz z przybudówką Mikołaja Okonia (sienka z komorą, piec chlebowy, okna i drzwi) na 14 fl. — łącznie 26 fl. (#70).</p>
        </article>
        <article class="chapter-card">
          <h4>XI. Śledztwo w Stróży o zabójstwo Mikołaja Błaszczyka (III–IV 1720, #59, #62–#64)</h4>
          <p>Centralnym procesem kryminalnym Partii 3 jest śledztwo w sprawie śmiertelnego pobicia Mikołaja Błaszczyka. Po pośmiertnych oględzinach ciała 14 III 1720 r. przez deputację mieszczan i wójtów z Kraśnika, Wyżnicy, Gór i Podlesia oraz Rudy (#59), z woli miecznika nowogrodzkiego i ekonoma Samuela Kiersznowskiego przeprowadzono 19 IV 1720 r. we dworze w Stróży inkwizycję (#62–#64). Zeznania trzech świadków (Marcina Soboty, Sobestyjana Górnika i Piotra Misiaka) odtwarzają przebieg awantury przy gorzałce w karczmie stróskiej i wskazują Kazimierza Woźnicę jako bezpośredniego sprawcę pobicia.</p>
        </article>
        <article class="chapter-card">
          <h4>XII. Zbiorowa bójka Stróża–Klinów i obecność landwójta zamojskiego (#67–#75)</h4>
          <p>Czerwiec 1720 r. przyniósł wielowątkowy spór między mieszkańcami Klinowa i Stróży a rodziną Wawrzyńca Kozy. Zbiorowa obdukcja z 5 VI 1720 r. (#68) oraz zeznania świadków z bójki u karczmarki Marianki (#69–#70, #72) zakończyły się surowym wyrokiem sądu w Stróży (#73–#74): nałożeniem na Kozów 100 grzywien za rany, 50 grzywien na zamek oraz indywidualnych nawiązek dla Matyjasza Sołtysika, Jana Gąsiora, Wojciecha Kozła i Wojciecha Gumiennego. Ostatni skan partii (#75) dokumentuje inkwizycję landwójta zamojskiego Jana Pawła Dyby w sprawie dyfamacji jego urzędu.</p>
        </article>
        <article class="chapter-card">
          <h4>XIII. Przednówek 1720 r., nieruchomości na Piaskach i testament ustny (#77–#78, #82, #84, #90)</h4>
          <p>Skany z lata i jesieni 1720 r. dokumentują wyraźny wzrost cen zbóż przed zbiorami — w niedzielę przed św. Janem (23 VI 1720, #77) pszenica ozima miary lubelskiej osiągnęła cenę 10 fl., żyto 6 fl., a jęczmień, tatarka i owies po 5 fl. za korzec. Równolegle prowadzono liczne wyceny i transakcje nieruchomości: chałupę po Stanisławie i Annie Żyrawskich na Piaskach otaksowano na 80 złp. (#77–#78), Benedykta Szydłowskiego wprowadzono w chałupę po Janie Opatowskim według prawa magdeburskiego (#82), Józef Latorik sprzedał chałupę z ogrodem Janowi i Barbarze Nowakowiczom za 40 fl., a wdowa Marianna Petrykowska zbyła pustą chałupę za 12 złp. (#90). Szczególną wartość ma zeznanie sąsiada Jana Łukaszczyka o ustnej ostatniej woli Sobestyjana Palucha (zapis 18 fl. dla córki Maryny, #84).</p>
        </article>
        <article class="chapter-card">
          <h4>XIV. Handel jarmarczny w Bychawie, Gościeradowie i Goraju oraz incydenty w bramie (1720–1721)</h4>
          <p>Akta z drugiej połowy 1720 i jesieni 1721 r. ukazują szeroką sieć kontaktów handlowych Kraśnika z okolicznymi ośrodkami. Żydzi Jakub Gorajski i Lejzer Manela protestowali o rabunek skór baranich i królikowych na jarmarku w Bychawie (#80–#81), Chaim Hopkowicz dochodził zaginionego worka w drodze z Bychawy do Woli (#88–#90), Andrzej Satka spierał się z krawcem Janem Kordasiewiczem o zajście na jarmarku w Gościeradowie (#81–#82), a Wojciech Zardzik i Paweł Piątek zeznawali o kupcach gorajskich w Lublinie (#99–#100). Natomiast inkwizycja burmistrza Michała Żmigroda przeciw Jaśkowi Lewkowiczowi (#85–#86) odsłania kontrolę wjazdu kupców żydowskich w bramie miejskiej.</p>
        </article>
        <article class="chapter-card">
          <h4>XV. Kancelaria, spory synagogalne i dublet karty 45r w roku 1721 (#92–#95)</h4>
          <p>Na skanie #92 rozpoczynają się wpisy z roku 1721 (z powtórzonym dubletem mikrofilmowym tej samej karty na #93). Wśród nich wyróżnia się oskarżenie Żyda Wolfa Józefowicza o wyrwanie karty z aktu radzieckiego kraśnickiego i ucieczkę z pismem (#92, #94) oraz protestacja Moszka Jakubowicza przeciw starszym synagogi kraśnickiej Lejzorowi Dawidowiczowi i Pinkusowi Szymonowiczowi o bezprawne rzucenie klątwy i wywołanie w bóżnicy mimo ochrony dzierżawcy (#95).</p>
        </article>
        <article class="chapter-card">
          <h4>XVI. Dyscyplina obyczajowa, Bractwo Różańcowe i konwent kraśnicki (X–XI 1721, #96–#100)</h4>
          <p>Jesień 1721 r. przyniosła procesy o naruszenie norm religijnych i rodzinnych. Zakrystian Jakub Giziński z ramienia proboszcza konwentu kraśnickiego ks. Antoniego Zamoyskiego oskarżył bednarza Macieja Zagórskiego o znieważenie księdza i kazania bożego jakoby heretyka (w obecności świadków, m.in. rajcy Macieja Rzążewskiego i dziada szpitalnego Szymona Kaźmierskiego, #96–#98). Z kolei Tomasza Kujdę za pobicie rodzonej matki skazano na karę pokutną 2 funtów wosku do Bractwa Najświętszej Panny Różańcowej i 4 niedziele więzienia (#97).</p>
        </article>
        <article class="chapter-card">
          <h4>XVII. Wszyty fascykuł spadkowy wójta Witalisa Taraszkiewicza (1698–1699, #101–#115)</h4>
          <p>Niezwykłym odkryciem kodykologicznym Partii 5 jest zachowany między kartami z 1721 r. starszy fascykuł sądowy z lat 1698–1699 (fol. 49r–55v, z dubletem mikrofilmowym #103), dokumentujący wykonanie dekretu Trybunału Miast Państwa Zamojskiego w sprawie masy spadkowej po zmarłym wójcie kraśnickim Witalisie Taraszkiewiczu. Między córkami zmarłego — Katarzyną Nowacką (żoną podwojciego urzędowskiego Wojciecha Nowackiego) a Teresą Grzymałowską (żoną ławnika i deputata Wojciecha Grzymałowskiego) — przeprowadzono przed sądem miejskim szczegółowy spis sreber, szat, broni, bydła i zapasów zbóż.</p>
          <p>Inwentarz zawiera unikatowe dane o kulturze materialnej elity mieszczańskiej końca XVII w.: czapka sobola (18 zł), kontusz falendyszowy podbity popielicami (66 zł 20 gr), kobierce gdańskie i wrocławskie (70 zł), wyroby cynowe (200 zł) oraz darowizny naczyń gdańskich i żywego inwentarza dla Ojców Reformatów w Lublinie (#104–#106).</p>
        </article>
        <article class="chapter-card">
          <h4>XVIII. Bilans 7702 zł długów, medycyna i rachunki folwarczne (1695–1699, #107–#115)</h4>
          <p>Druga część fascykułu Taraszkiewicza (#107–#114) przedstawia pełne rozliczenie kosztów pogrzebu wójta (1439 zł), legatów pobożnych dla Kościoła Kraśnickiego (240 zł na aparaty i 200 zł dla Bractwa), Szpitala Kraśnickiego (360 zł) oraz wierzytelności wobec Kasztelanowej Lwowskiej (2400 zł za arendę), szlachty, mieszczan i Żydów (doktor z Opatowa 40 zł, żydowski doktor kraśnicki 134 zł, cyrulik żydowski 20 zł) — do łącznej sumy 7702 zł. Uzupełniają ją czteroletnie rachunki folwarczne (Percepta i Expensa za lata 1695–1698) z wyszczególnieniem zbiorów zbóż i płac czeladzi folwarcznej.</p>
        </article>
        <article class="chapter-card">
          <h4>XIX. Powrót do akt 1721–1722: rynek nieruchomości, taksa i kontrola sklepów (#116–#120)</h4>
          <p>Od skanu #116 (fol. 56r) księga powraca do głównego ciągu protokołów z lat 1721–1722. Obok spraw dyscyplinarnych (odpieczętowanie sklepu Chaima, protestacja kanonika regularnego ks. Tomasza Wiardowskiego przeciw Adamowi Sokołowiczowi, #116) odnotowano tu sprzedaż roli Kudrelowskiej Józefowi Zardzikowi za 55 złp. (#117), konsens dzierżawcy Andrzeja Boryszowskiego na sprzedaż placu Żmigrodzkiego przy Bramie Lubelskiej Samuelowi Kopłowiczowi i Chaimowi za 250 złp. (#118) oraz intromisję placu przy domu Jarosławskiego za 100 zł wraz z marcową taksą zboża z 1721 r. (żyto 2 fl. 20 gr, pszenica 6–7 fl., #119).</p>
        </article>
        <article class="chapter-card">
          <h4>XX. Cech szewski, pomiary na Zarzeczu i kontrakt cyrulika Lachmana (XI–XII 1722, #121–#125)</h4>
          <p>Końcowe karty Partii 5 dokumentują życie społeczne i zawodowe końca 1722 r.: protestację starszych cechu szewskiego Jana Grymuzy i Łukasza Wieczorkowicza przeciw Kazimierzowi Soleckiemu (#122), pomiar ról Ryczywołkowskiej i Jazorykowskiej na Zarzeczu (po 6 ćwierci) przez burmistrza Szymona Frankiewicza i ławnika Jakuba Zyska (#123), oskarżenia o czary w sporze Stanisława Zielonka z Wojciechem Zardzikiem (#121, #123), spory Babek Szpitalnych o krowę (#123–#124) oraz niezwykle ciekawy wyrok w sprawie Żyda cyrulika Lachmana Jakubowicza o 36 zł honorarium za wyleczenie nogi Wawrzyńca Pękalki (#125).</p>
        </article>
        <article class="chapter-card">
          <h4>XXI. Łaźnia żydowska, handel korzeniami i kradzież 500 zł (XII 1722, #128–#135)</h4>
          <p>Grudzień 1722 r. przyniósł niezwykle plastyczny obraz codzienności i obrotu towarowo-pieniężnego w Kraśniku. W procesie Moszkowej Rubinkowej przeciw Dorocie Groszkowej o awanturę w łaźni żydowskiej (#128) poświadczono funkcjonowanie tej instytucji w mieście, natomiast spór Moszka Moszkowicza z Janową Zardzykową o zaginiony w kramnicy funt goździków wartości 15 zł 15 gr (#130) ukazuje ceny luksusowych przypraw korzennych. W tym samym miesiącu Wulf Mendlowicz oskarżył szwagra Moszka Szymonowicza o kradzież 500 zł w dobrej monecie z komory podczas jarmarku (#134–#135).</p>
        </article>
        <article class="chapter-card">
          <h4>XXII. Spory na Zarzeczu: wójt Marcin Kempa vs Stanisław Biegaj (XII 1722, #127, #131–#132)</h4>
          <p>Jednym z najobszerniej udokumentowanych konfliktów końca 1722 r. jest zatarg między wójtem na Zarzeczu Marcinem Kempą a Stanisławem Biegajem o podburzanie przedmieszczan podczas targu i przy podwodach zamojskich. Po przesłuchaniu sześciu świadków z obu stron (w tym Żyda Berka Moszkowicza, #131) sąd ukarał zarówno Biegaja (7 grzywien na zakrystię, kaplicę Różańcową i sąd oraz 3 dni więzienia), jak i Kempę (5 grzywien i 2 dni więzienia za niepohamowanie słów żony, #132).</p>
        </article>
        <article class="chapter-card">
          <h4>XXIII. Wyroki obyczajowe i karne początku 1723 r.: chłosta i wyświecenie (#136–#145)</h4>
          <p>Początek roku 1723 (#136) odznacza się surowością wyroków karnych. Za recydywę cudzołóstwa sąd radziecki skazał Ewę Woźniakównę na 50 plag na wszystkich czterech rogach miasta i wyświecenie (wypędzenie) z Kraśnika, podczas gdy Adama Tokarczyka ukarano grzywnami i 3 dniami więzienia (#139). W głośnej sprawie kradzieży koła z wozu przez Wojciecha Zardzika i jego parobka Stanisława Łuczka (#143–#145) skazano winnego na publiczne odniesienie koła w dzień targowy w asyście czterech mężów z urzędu, wosk do kościoła św. Ducha i 4 niedziele więzienia.</p>
        </article>
        <article class="chapter-card">
          <h4>XXIV. Topografia Podwala przy Bramie Lubelskiej i przesłuchania wiosny 1723 r. (#145–#150)</h4>
          <p>Wiosna 1723 r. przynosi dwie ważne intromisje ogrodów podmiejskich: ogródka Gołębiowskiego za Bramą Lubelską na Podwalu przy Baszcie za 9 zł (#145) oraz ogródka Lubinkowskiego między ogrodem szpitalnym a winiarnią Ickową za 20 zł (#150). Równolegle na karcie #149 zachował się rzadki protokół z przesłuchania więźnia Grzegorza Kempy i konfrontacji ze świadkiem Kazimierzem Gorczyczką, zakończonej przyznaniem się do kradzieży ze stajni.</p>
        </article>
        <article class="chapter-card">
          <h4>XXV. Winiarnia Marianki Szymonowiczowej, bóżnica i podział ogrodu Bogutów (III–IV 1723, #151–#155)</h4>
          <p>Wiosną 1723 r. sąd wójtowski rozstrzygał liczne spory kredytowe żydowskiej winiarki Marianki Szymonowiczowej (z Agnieszką Szymańską o odrobek długu 33 fl. w winiarni oraz z Janem Grymuzą, Jakubem Trojanowskim i Jakubem Zyskiem z nakazem przysięgi w bóżnicy na rodał, #152–#153). W kwietniu tegoż roku stryjeczni bracia Andrzej i Jan Bogutowie dokonali urzędowego podziału ogrodu Bogucińskiego po zmarłych krewnych (#154), a spór o zadanie bękarctwa wymagał aż kwerendy metrykalnej (#162–#163).</p>
        </article>
        <article class="chapter-card">
          <h4>XXVI. Cech szewski w Bramie Krakowskiej i inwestycje miejskie rezydencji (IV–V 1723, #156–#163)</h4>
          <p>Głośny proces Szymona Dudkowskiego przeciw cechmistrzowi szewskiemu Mikołajowi Okuniowi o zniewagę i poniewieranie tablicy po Żydach w karczmie zakończył się skazaniem cechmistrzów na 3 dni więzienia w Bramie Krakowskiej i 6 grzywien (#156–#157). Bezcenny protokół przekazania rezydencji z 25 V 1723 r. przez Jakuba Gizińskiego Wawrzyńcowi Plaszczykowi (#163) dokumentuje stan miejskich prac obronnych: wzniesienie parkanu od drogi Rzeczyckiej aż po Basztę Bażynową, rozpoczęcie naprawy drogi za Bramą Krakowską oraz renowację bębna miejskiego za rezydencji Szymona Jankiewicza.</p>
        </article>
        <article class="chapter-card">
          <h4>XXVII. Sprawy kryminalne lata 1723 r.: kanonik Chrapowski i szlachcic Wesołowski (VI–VII 1723, #164–#172)</h4>
          <p>Lato 1723 r. przyniosło dramatyczne obdukcje i inkwizycje. W obdukcji z 15 VI 1723 r. (#166) opisano porąbanie siekierą żydowskiego garncarza Rubinka Moskowicza przez kanonika regularnego kraśnickiego ks. Piotra Chrapowskiego w obecności deputata starostwa Adama Sokołowicza. W lipcu natomiast szczegółowe zeznania czterech świadków (#170–#172) ujawniły burdę szlachcica Wesołowskiego pod mydlarnią wójtowską, gdzie pobił syna wójtowego żelazną szyną z zapasa, a następnie w karczmie Boruchowej Herszkowiczowej ranił gospodynię pałaszem i targał za brodę jej syna Josia.</p>
        </article>
        <article class="chapter-card">
          <h4>XXVIII. Targi Śródopostne 1722–1723 i spory majątkowe lipca 1723 r. (#173–#175)</h4>
          <p>Na karcie 85r (#174) zachowało się unikalne zestawienie cen rynkowych zbóż („Targi Śródopostne in Anno 1722” oraz „Item in Anno 1723”), pozwalające porównać drożyznę pszenicy ozimej (wzrost z 4 fl. 12 gr do 4 fl. 18 gr), żyta (z 2 fl. 20 gr do 3 fl.), grochu (z 3 fl. 14 gr do 4 fl.) i owsa (z 1 fl. 10 gr do 1 fl. 20 gr). Ostatnie karty partii zamykają spory obyczajowo-gospodarcze: wycena zagryzionych przez świnię indyków Moszka Rubinka (#173), groźby podpalenia w sporze o arendę (#174) oraz kwitacja z roli Troyczakowskiej wartości 114 fl. (#175).</p>
        </article>
        <article class="chapter-card">
          <h4>XXIX. Inwestycje miejskie jesieni 1723 r., taksa żupana i spór o alkoholizm (#177–#183)</h4>
          <p>Protokół przekazania rezydencji z 6 IX 1723 r. przez Wawrzyńca Plaszczykiewicza Adamowi Wilczyńskiemu (#177) ukazuje bieżące prace komunalne: zwiezienie 40 sztuk drzewa do młyna, podmurowanie bramy miejskiej na rogach oraz wyprawienie dwóch podwód do Zamościa. Z tego samego okresu pochodzi szczegółowa taksa zastawionego u Leybusia Boruchowicza żupana barszczowego (16 fl. wobec długu 15 fl., #181) oraz precedensowy wyrok sądu obojga kraśnickiego przeciw Mateuszowi i Teresie Zagórskim (#183), zakazujący im pijaństwa pod karą czterech niedziel plag.</p>
        </article>
        <article class="chapter-card">
          <h4>XXX. Sądy nad obyczajowością i czcią, kontrakty budowlane i spadki (X–XI 1723, #186–#192)</h4>
          <p>Jesień 1723 r. przynosi niezwykle wyraziste wyroki chroniące porządek społeczny i cześć osobistą. W sprawie żydowskiego mieszkańca Berka Moskowicza przeciw Andrzejowej Śmigrowej sąd radziecki skazał pozwaną na publiczne przeprosiny na klęczkach przy ludziach (#191). W sferze gospodarczej uwagę zwraca kontrakt ciesielski Matyjasza Kidacza i Marcina Grodzińskiego na budowę winiarni Maryanki Moskowiczowej za 32 fl. (#187) oraz dekret spadkowy między wdową Krzysiową Tryczakową a jej zięciem Szymonem Młynarczykiem o podział ruchomości po zmarłej córce (#192).</p>
        </article>
        <article class="chapter-card">
          <h4>XXXI. Czynsz wieczysty konwentu, zbrojne napaści i awantura z dragonami JKM (XII 1723, #193–#197)</h4>
          <p>Grudzień 1723 r. dokumentuje kluczowe transakcje i konflikty na styku miasta, klasztoru i wojska. W obecności starszych kahału Boruch Herszkowicz i Halka Kopłowa zapisali na swym domostwie roczny czynsz wieczysty 3 fl. 15 gr od kapitału 50 fl. na rzecz konwentu kanoników regularnych (#195). Na przełomie roku doszło natomiast do głośnej bójki w szynku Leybusia Aizykowicza (#196–#198): po grze w karty „po tynfie” kapral dragonii JKM Piotr Kaczerowicz pobił szpadą kowala Gabryela Hendla i jego żonę, oskarżając ich o kradzież woreczka z pięcioma czerwonymi złotymi.</p>
        </article>
        <article class="chapter-card">
          <h4>XXXII. Przełom roku 1724: komplanacja kowala Gabriela Hänsela i pisarstwo Andrzeja Lasowskiego (#198–#200)</h4>
          <p>Nowy rok 1724 otwiera uroczysta komplanacja z 3 I 1724 r. (#198–#199), w której kapral Kaczerowicz wypłacił cyrulikowi 8 fl. i Hendlowi z żoną 18 fl. za cierpliwość (z własnoręcznym niemieckim podpisem kowala: „Gabriel Hänsel”). Ostatni skan partii (#200, 17 I 1724) rejestruje intromisję ogródka Podlaszkiewiczowskiego nabytego przez winiarkę Maryankę za 13 fl. oraz pierwszy występ Andrzeja Lasowskiego w funkcji pisarza miejskiego.</p>
        </article>
        <article class="chapter-card">
          <h4>XXXIII. Składka listopadowa 1724 r. (1003 fl. 10 gr) i struktura dzielnic Kraśnika (#202–#207)</h4>
          <p>Od karty 99r (#202) księga przechodzi z protokołów sądowych w ciąg systematycznych rejestrów skarbowych. „Składka uchwalona na fl. 1003 gr 10 dnia 10 listopada 1724 r.” za prezydencji Szymona Jankiewicza (#202–#206) przedstawia pełny, czterokolumnowy bilans podatkowy (Należące, Odebrane, Potręty, Reszty) z podziałem na pięć jednostek terytorialnych: Miasto, Podwale, Przedmieście Piasek, Przedmieście Zarzecze oraz Góry i Podlesie, uzupełniony rachunkiem poborców dzielnicowych (#207).</p>
        </article>
        <article class="chapter-card">
          <h4>XXXIV. Regestr Pogłównego Marcowego 1725 r. i struktura gospodarstw (#208–#210)</h4>
          <p>Dwukolumnowy „Regestr Pogłównego Marcowego w Roku 1725” (#208–#210) dostarcza bezcennych danych demograficznych o wielkości i składzie kraśnickich gospodarstw domowych. Obok nazwisk gospodarzy odnotowano w nim komorników, komornice, czeladników, zięciów, szwagrów oraz ludność żydowską zamieszkującą przy poszczególnych posesjach (m.in. Lachman Kucharka, Leybuś Chayka, Wigdor Antoni, Pinkus Wojciech, Eliasz Cyrulik i Berek Mularz, #208).</p>
        </article>
        <article class="chapter-card">
          <h4>XXXV. Składka marcowa 1725 r. (501 fl. 8 gr) i Pogłówne Wrześniowe 1725 r. (#211–#219)</h4>
          <p>W marcu 1725 r. za prezydencji Jakuba Gizińskiego rozpisano kolejną składkę na 501 fl. 8 gr (#211–#215) z licznymi ulgami („potręty”) za podwody i odbudowę domostw. Z kolei „Pogłówne Wrześniowe w Roku 1725” (#216–#219) wyodrębnia w Mieście osobne grupy zawodowo-topograficzne: „Winiarze”, „Podzamcze” oraz „Kucharki Żydowskie” (u Icka, Borucha Złukasza, Eliasza Cyrulika i Leybusia Chayki, #217).</p>
        </article>
        <article class="chapter-card">
          <h4>XXXVI. Składka listopadowa 1725 r. (602 fl.), ślady pożarów i otwarcie roku 1726 (#220–#225)</h4>
          <p>Składka na 602 fl. z 1 listopada 1725 r. za prezydencji Adama Wilczyńskiego (#220–#224) zawiera cenne noty metrykalne i klęskowe: odnotowano zgony Marcina Cieśli (#220), Stanisława Koczona i Tomasza Chojka (#221) oraz pożary dotykające Jana Zardzyka (#221), Kazimierza Bartoszka (#222), Jana Ćwieka („pogorzał de novo buduje się”, #224) i Matyjasza zięcia Truskawina (#224). Partię zamyka otwarcie nowej składki na 1000 fl. z 29 stycznia 1726 r. (#225).</p>
        </article>
        <article class="chapter-card">
          <h4>XXXVII. Składka styczniowa 1726 r. (cd.) i nowe migracje do Kraśnika (#226–#229)</h4>
          <p>Dokończenie składki z 29 stycznia 1726 r. (#226–#229) rejestruje podatników z Podwala, Piasku, Zarzecza oraz Gór i Podlesia. Obok licznych ulg dla pogorzelców i budujących się gospodarzy (Wojciech Zdyb, Józef Maziarczyk, Jan Raganek, Jan Bogutka) źródło notuje cenne informacje migracyjne i genealogiczne: pojawienie się na Budzyniu Kazimierza Janeczka (#226), przydomek Piotra Sorokowicza alias Kawki (#226) oraz adnotację o Grzegorzu Pycerzu na Zarzeczu, który „dopiero nastał do Kraśnika” (#228).</p>
        </article>
        <article class="chapter-card">
          <h4>XXXVIII. Pogłówne Marcowe i składka czerwcowa 1726 r. (#230–#237)</h4>
          <p>Dwukolumnowy „Regestr Pogłównego Marcowego 1726 Ano” (#230–#232) obejmuje wszystkie przedmieścia oraz wykaz ośmiu domów żydowskich zatrudniających chrześcijańskie kucharki (u Kochli, Rejzi, Berka Mularza, Feygi, Leybusia Chayki, Pinkwasa Wojciecha, Leybusia Ayzykowicza i Borucha Złukasza, #230). Z kolei składka z 29 czerwca 1726 r. za rezydencji Wawrzyńca Plaszczykiewicza (#233–#237) dokumentuje mniejsze stawki bieżące oraz kolejne straty pożarowe u Marcina Kępy i Jana Ćwieka.</p>
        </article>
        <article class="chapter-card">
          <h4>XXXIX. Kodykologia kart uszkodzonych i składka listopadowa 1726 r. (#238–#246)</h4>
          <p>W partiach kart 117–120 (#238–#245) zachowały się fizyczne uszkodzenia rękopisu (oderwane narożniki w Pogłównym Wrześniowym 1726 r. oraz w składce listopadowej za prezydencji Szymona Jankiewicza), a także dublet mikrofilmowy karty 119r (#241–#242). Mimo ubytków czytelne pozostają bezcenne glosy skarbowe: przy Kazimierzu Soleckim (#241) i Wojciechu Kozie (#245) odnotowano reklamacje „przeładowany”, wskazujące na odwołania od zbyt wysokiego wymiaru podatku.</p>
        </article>
        <article class="chapter-card">
          <h4>XL. Przejście do roku 1728: składka z 30 kwietnia 1728 r. za Jakuba Szwarga (#247–#250)</h4>
          <p>Od karty 121v (#247) księga przechodzi do roku 1728, otwierając składkę uchwaloną 30 kwietnia 1728 r. za rezydencji Jakuba Szwarga (#247–#250). W wykazie Miasta, Winiarzy, Piasku i Zarzecza utrwalono zgon Łukasza Starobracika (#248), pożar u Wojciecha Potężnego (#248) oraz intensywną falę odbudowy domów na przedmieściach (adnotacje „buduje się” m.in. przy Wawrzyńcu Lisowskim, Matyjaszu Nagórnym, Mikołaju Okuniu, Matyjaszu Tkaczu, Pawle Wiatraku i Wojciechu Bubaju).</p>
        </article>
        <article class="chapter-card">
          <h4>XLI. Pogłówne Marcowe i Wrześniowe 1728 r.: pełna struktura domów i kucharek żydowskich (#251–#257)</h4>
          <p>Po zakończeniu składki kwietniowej 1728 r. na Górach i Podlesiu (#251) księga zawiera oba roczne rejestry pogłównego z 1728 r.: marcowe (#252–#254) oraz wrześniowe (#254–#257). W dziale „Żydowskie Kucharki” odnotowano służbę chrześcijańską w dwunastu domach żydowskich Kraśnika (u Łomchowej, Icka Jarosława, Izraela Antoniowej, Borucha, Eliasza Cyrulika, Leybusia Chayki, Pinkwasa, Murzyncy Marcina, Feygi, Berka Mularza, Kochli i Marka, #252, #255).</p>
        </article>
        <article class="chapter-card">
          <h4>XLII. Układ kodykologiczny księgi: retrospektywna składka z 6 grudnia 1723 r. (#258–#262)</h4>
          <p>Od karty 127r (#258) pisarz lub introligator umieścił w obrębie fascykułu starszą składkę uchwaloną na 1003 fl. „za Rezydencyi Sław. Szymona Jankiewicza d. 6 Miesiąca Grudnia w Roku 1723” (#258–#262). Zestawienie to pozwala uchwycić wcześniejsze pożary (Andrzej Śmigura w Mieście, #258; Wojciech Potężny na Podwalu, #259) oraz zgony (Tomasz Chojek i Łukasz Starobracik, #259, #261).</p>
        </article>
        <article class="chapter-card">
          <h4>XLIII. Składka majowa i oba rejestry pogłównego z roku 1724 (#263–#273)</h4>
          <p>Kolejne karty dokumentują rok 1724: najpierw składkę na 602 fl. z 6 maja 1724 r. za rezydencji Jakuba Gizińskiego (#263–#267), a następnie kompletne „Pogłówne Marcowe w Roku 1724” (#268–#270) i „Pogłówne Wrześniowe w Roku 1724” (#271–#273). W rejestrach z 1724 r. pojawiają się unikalne zapisy topograficzno-społeczne, m.in. „W łaźni Zamieronka” (#271) oraz wykaz służby w domach Abramowej, Lackiej, Pinkwasowej i Murzynowej.</p>
        </article>
        <article class="chapter-card">
          <h4>XLIV. Powrót protokołów sądowych: napaść u Maryanki i rozbój w dzień Popielcowy 1724 r. (#274–#275)</h4>
          <p>Od karty 135r (#274) wolumin powraca do protokołów sądowych wójtowskich z wiosny 1724 r. W inkwizycji z instancji niewiernej Maryanki (#274) Paweł Mazurek zeznał o pobiciu gospodyni płazem szabelki przez Matyjasza Lata, natomiast 3 marca 1724 r. (#275) rezydent Szymon Jankiewicz wniósł uroczystą protestację przeciw młodzieży miejskiej i przedmieszczanom za rozbój w dzień Popielcowy pod domem Leybusia i pobicie Antoniego Słupskiego (uratowanego dzięki interwencji Żydówki).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-45">
          <h3>Rozdział XLV. Dyscyplina obyczajowa i dekret biskupi przeciw służbie u Żydów (marzec 1724, skany #276–#281)</h3>
          <p>Wpisy z pierwszej połowy marca 1724 r. dokumentują bezprecedensową akcję sądu wójtowskiego pod rezydencją Jakuba Gizińskiego przeciwko pięciu służącym dziewkom oskarżonym o kontakty z żołnierzami i służbę w domach żydowskich (#278–#279). Zeznania Gabryelowej Hendlowej, Marcina Ucznia Gabryelowego i Berka ukazały nocne zajścia w gospodzie Jankowej, a wyroki z 10 III 1724 r. wymierzyły surowe kary chłosty pod pręgierzem (80 plag dla Katarzyny Luczonki, 100 rózg dla Zośki Dziadówny, 30 plag dla starszej kucharzówny) oraz wdrożyły dekret komisarski Biskupa Krakowskiego nakazujący opuszczenie służby u Żydów do najbliższej niedzieli.</p>
          <p>Równolegle księga utrwaliła liczne procesy o długi winiarki Maryanki Szymonowiczowej z przysięgą na rodał w bóżnicy (#276), manifestację kaprala lejbregimentu Józefa Wiśniowskiego przeciw kramarzowi Judzie Berkowiczowi (#277) oraz nietypowy spór klasztoru kanoników regularnych ze strzelcem opata pokrzywnickiego Stanisławem Wojcickim o odbicie przywiezionego z Rzeczycy niedźwiedzia (#281).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-46">
          <h3>Rozdział XLVI. Taksacje budowlane, wyderkafy różańcowe i rozboje jarmarczne (marzec–kwiecień 1724, skany #282–#286)</h3>
          <p>Koniec marca i kwiecień 1724 r. przyniosły ważne akta majątkowe i spadkowe. Przysięgli ławnicy Wojciech Pakan i Jakub Zysk dokonali szczegółowej taksacji dwóch stodół po zmarłym Wojciechu Peroniu, zabezpieczając 10 zł dla córki Właska (#283), zaś Jan i Ewa Grymuzowie zrezygnowali plac po Wojciechu Łasku na wyderkaf (3 zł 25 gr od sumy 50 zł) na rzecz Bractwa Różańcowego, pokwitowany własnoręcznym podpisem ks. Sebastyjana Korzennego (#284).</p>
          <p>W życiu codziennym miasta dominowały procesy kupca Lachmana Słomowicza z braćmi Barankowiczami (#282–#283) oraz gwałtowne protestacje: Marka Szymonowicza z Modliborzyc przeciw Janowi Burkowi z Leśnicy o rabunek sukna i 18 zł podczas jarmarku (#285), Wojciecha Młotkowskiego o bezprawne zajęcie 10 sztuk bydła (#286) i kowala Gabryela Hendla o skopanie żony przez żołnierza na rynku (#286).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-47">
          <h3>Rozdział XLVII. Inkwizycje rynkowe, intromisje i spory klasztorne o legat Marcina Sępy (kwiecień–maj 1724, skany #287–#294)</h3>
          <p>Inkwizycje z 21 IV 1724 r. wyjaśniły zarówno pochodzenie białej klaczy kupionej w Beresteczku za 11 talarów bitych przez Pawła Jedencarza (#287), jak i dramatyczną bójkę kowalki Gabryelowej Hendlowej z żołnierzami przed gospodą Zoruchowej, relacjonowaną przez Antoniego i Antoniową Słupskich (#288; fotografia tej samej karty została powtórzona jako dublet na skanie #289).</p>
          <p>W maju 1724 r. sąd przeprowadził pomiary i intromisję placu hadaśkiego przy Bramie Lubelskiej (4 × 10 × 9 łokci, #290), sprzedaż części roli Młynarczykowskiej przez Annę Młynarczykową Wojciechowi Kawce i Katarzynie Grymkównie za 60 zł (#292–#293), a kaznodzieja klasztorny ks. Piotr Chrapowicki dochodził licznych długów po zmarłym Marcinie Sępie legowanych na Msze św. od Jana Sępa, Zwardziewki, Marcina Cwoki i Jakubowej Kominiarskiej (#292–#294). W inkwizycjach obyczajowych pojawiły się również spory rzemieślników o ważność ślubów w Bełżycach i Janowcu (#291).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-48">
          <h3>Rozdział XLVIII. Obraza sądu, bójki sąsiedzkie i transakcje ogrodowe (maj 1724, skany #295–#300)</h3>
          <p>Ostatnia partia księgi z drugiej połowy maja 1724 r. dokumentuje sprzedaż ogrodu Torowskiego za Bramą Krakowską Benedyktowi Strzałkowskiemu za 36 zł (#295) oraz ogrodu Mrozowskiego za Bramą Lubelską przy winiarni Icka Dawidowicza za 32 zł (#299). Równocześnie urząd surowo ukarał furmana Pawła Jedencarza za obrazę panów radnych („żeby mnie lepiej świniarze osądzili”) grzywną 6 grzywien, 4 funtami wosku kościelnego i publicznymi przeprosinami (#296).</p>
          <p>Seria obdukcji i inkwizycji ujawniła liczne konflikty sąsiedzkie i kradzieże: nocną kradzież 15 tynfów u Walentego Dubia ze Stróży w gospodzie Herszka Laybusiowicza (#295–#296), zniewagi między Szymonem Kankowiczem a Andrzejem Śmigurą z użyciem wyzwisk o „Moskalach” (#296–#297), krwawą bójkę kobiet przy pędzeniu bydła między Barbarą Decykową a Pyzikową z interwencją Stanisława Pyzika (#296–#298), a także procesy Maryanki z Adamem Tokarczykiem, Stanisławem Balasą i Józefem Pąkiem wraz z cennymi notowaniami cen zbóż z maja 1724 r. (#299–#300).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-49">
          <h3>Rozdział XLIX. Spór wójta Kaspra Frankiewicza o klacz, transakcje rynkowe i łaźnia żydowska (maj–czerwiec 1724, skany #301–#306)</h3>
          <p>Przełom maja i czerwca 1724 r. przyniósł głośny proces wójta kraśnickiego Kaspra Frankiewicza przeciw Józefowi Jardzykowi o sprzedaną klacz (24 zł), w którym świadkowie Łukasz Wójcik, Antoni Kowalik i Józef Godowski opisali burzliwy targ na podwórzu wójta i bicie konia pięściami (#301–#303). Sąd skazał Jardzyka na 8 grzywien do kościoła, 6 grzywien sądowi, tydzień więzienia i przeprosiny, dopuszczając apelację do Trybunału (#303), a mimo to wójt złożył protestację o niewydanie konia (#304).</p>
          <p>W czerwcu 1724 r. sąd rozstrzygnął również sprawę drożności przejścia do łaźni żydowskiej i bóżnicy w protestacji Berka przeciw Zoruchowej oraz odnotował intromisję domu w rynku sprzedanego przez Zelmana Laybowicza i Chanę Szmulownę małżonkom Laybusiowi Boruchowiczowi i Esterze Dawidowiczowej za 700 zł (#304). Równolegle winiarka Maryanka Szymonowiczowa dochodziła długów za zboże i gorzałkę od Józefa Godowskiego i winiarza Szymanowskiego (#305–#306), a wójt zarzecki Marcin Kępa zeznawał w sprawach gospodarki miejskiej i gróźb Pawła Wiatra na cmentarzu (#306).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-50">
          <h3>Rozdział L. Bójki w szynku Leybusia, krowy z pastwiska i dyscyplina służby żniwnej (czerwiec–lipiec 1724, skany #307–#313)</h3>
          <p>Wpisy z końca czerwca i początku lipca 1724 r. ukazują gęstą sieć konfliktów sąsiedzkich i rodzinnych: wyprowadzenie Łukasza Kamińskiego od Wawrzyńca Bzdzika wraz z karą więzienia dla Marcinowej Kępiny i Stanisławowej Pyzikowej za najście z kamieniami (#307), kradzież krowy Piotra Kubinka i Moszka Kubinka z udziałem pastucha (#307–#308) oraz zaciętą bójkę w szynku syna Leybusia Boruchowicza między Antonim Jajczykiem a Stanisławem Reliankiem, opisaną przez Marcina Tasowicza i Jakuba Świątka (#310).</p>
          <p>Burmistrz Szymon Stankiewicz wywalczył nakaz powrotu parobka Kazimierza Kępki do pracy na czas żniw pod vadium 4 grzywien dla ojca za podmawianie syna (#309). Sąd uregulował też wieloletnie pretensje o ogródek kowalikowski po zmarłym Tereniu Kapłowiczu na rzecz jego wnuczki Tomichowej Wdowy (#311–#312) oraz nakazał zgodę zwaśnionym braciom Stanisławowi i Bartoszowi Decykom (#313).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-51">
          <h3>Rozdział LI. Działy majątkowe Nowaczyków, baszta „Baba” i akt pojednania z czterema autografami (lipiec 1724, skany #314–#319)</h3>
          <p>Połowa lipca 1724 r. obfitowała w precyzyjne akty majątkowe i administracyjne. Urząd nadał Janowi Potokowskiemu pusty plac Sacrozowski przy baszcie miejskiej zwanej „Baba” (#315), Matyjasz Lis zadeklarował na schadzce pospólstwa odmowę wożenia drzewa i cegły (#316), a ławnicy Jakub Zysk i Wojciech Tokarz przeprowadzili szczegółową taksację chałupy i stodoły Nowaczyków (wyceniając dniówkę ciesielską na 10 groszy), na podstawie której bracia Mikołaj i Tomasz Nowaczykowie mieli spłacić Wojciechowi Wolarczykowi z żoną 46 zł 10 gr (#316–#317).</p>
          <p>Kulminacją prawną okresu był akt uroczystej deprekacji z 17 VII 1724 r., w którym Jadwiga Śmigurowa przeprosiła burmistrza Szymona Stankiewicza z małżonką za publiczną zniewagę magistratu pod vadium 10 grzywien na naprawę murów i 4 niedziel więzienia — opatrzony własnoręcznymi podpisami ks. Piotra Chrapowickiego oraz burmistrzów Wawrzyńca Pilaszkiewicza, Jakuba Gizińskiego i Adama Wilczyńskiego (#318). Na fol. 157r rozstrzygnięto ponadto dział po zmarłym Kazimierzu Relianku (#319).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-52">
          <h3>Rozdział LII. Rzemieślnicy u Pinkwasa, wyrok na Maryannę Bednarkę i garderoba zbiegłego żupnika (sierpień 1724, skany #320–#325)</h3>
          <p>Sierpień 1724 r. otworzyły inkwizycje dworskie z instancji podstarościego Jana Iwanickiego o zaginiony świder plebański oraz spór o zdartą sukmanę Kazimierza Bakałarczyka (#320–#321, #323). Na gospodzie u Pinkwasa doszło do bójki kowala Gabryela Hendla i ślusarza Jana Bochnera z przybyłym z Ostroga Mikołajem Monczakiem, zakończonej zasądzeniem 6 zł odszkodowania (#321–#322, #324).</p>
          <p>Ważnym dokumentem obyczajowym był surowy wyrok na Maryannę Zagoyską Bednarkę za pobicie Kielmana Ayzykowicza i szynkowanie u Żydów (więzienie, plagi oraz vadium 6 grzywien na kościół i sąd, #321, #323–#324), a także taksacja odzieży zbiegłego żupnika niebuskiego (żupanów, spodni grabrynowych i białego kożucha) przyniesionej przez Maryankę Szymonowiczową (#324). Partię zamykają: autograf burmistrza Adama Potokowicza przekazującego pusty plac pisarzowi Andrzejowi Sadowskiemu (#322), oczyszczenie Anny Bartkówny przez „mądrą białogłowę” z pomówienia o ciążę oraz obdukcja ran Leybusia Ayzykowicza od pana Głęboczowskiego (#325).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-53">
          <h3>Rozdział LIII. Kwitacja z podpisem hebrajskim, Trybunał Zamoyski i złotnicy regimentowi (sierpień–październik 1724, skany #326–#330)</h3>
          <p>Koniec sierpnia 1724 r. otworzył wyjątkowy dokument w skali całej księgi: kwitacja Józefa Jakubowicza alias Kapłowicza z zadośćuczynienia od synagogi kraśnickiej za białego konia (pod zakładem 20 talarów bitych na bóżnicę i zamek oraz świadectwem z synagogi opolskiej), opatrzona oryginalnym podpisem w alfabecie hebrajskim (#326). Równocześnie sługa miejski Jan Kaczorek zeznał o doręczeniu pozwu do Trybunału Miast Państwa Zamoyskiego wójtowi Kasprowi Frankiewiczowi z powództwa Józefa Jardzyka, który odmówił stawiennictwa w Zamościu („bom ia chłop”, #326–#328).</p>
          <p>Na początku października 1724 r. inkwizycje ujawniły intensywną współpracę żydowskich złotników kraśnickich (Abnosia i Abrama Jozefowicza) z oficerami regimentu — chorążym Gorlińskim i porucznikiem, dla którego wyrabiano z 26 łutów srebra nagłówek i podogonie rzędu końskiego (#330). W aktach znalazły się też wizje szkód polnych Tomasza Zdyba, Adama Wilczyńskiego i Bartosza Rymarczyka (#326–#327) oraz bójka leśna z udziałem włodarza Józefa Wrony (#329).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-54">
          <h3>Rozdział LIV. Opłaty rzeźnicze, napady na szynk Michała Żmindy i obdukcje (wrzesień 1724, skany #331–#337)</h3>
          <p>Przełom sierpnia i września 1724 r. dokumentuje spory o daniny rzeźnicze i opłaty od bicia wieprzów (po 6 gr od sztuki), dochodzone przez arendarza Berka oraz Berdysa Łabusiowicza od Jana Chordejowskiego i rzeźników (#331–#332). W życiu publicznym miasta toczył się ostry konflikt wójta przedmiejskiego Marcina Kępy ze Stanisławem Biegajem o wyzwiska na rynku i wycenę 3 kur na 50 zł przy szafarzu Andrzeju Ignatowiczu (#334–#336).</p>
          <p>Dramatyczny przebieg miało najście grupy mieszczan (Józefa i Wojciecha Jardzyków, Stanisława Relianka, Łukasza Wójcika i Kazimierza Tchorza) na dom szynkarza Michała Żmindy, podczas którego wybito okno w ołowiu (zostało 9 szyb), rozlano 5 kwart gorzałki i poturbowano rodzinę Słupskich, a Antoni Słupski w obronie zranił Józefa Jardzyka i Łukasza Wójcika (#336–#337).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-55">
          <h3>Rozdział LV. Cech kowalski, taksacja żupanów i jarmark św. Franciszka (wrzesień–październik 1724, skany #338–#344)</h3>
          <p>Dnia 26 IX 1724 r. urząd miejski zatwierdził wybór Jana Kwaśnicy na starszego cechmistrza rzemiosła kowalskiego w miejsce ustępującego Jana Suromińskiego (#338). Tego samego dnia wpisano szczegółową taksację garderoby Matyjasza Zagoyskiego (ciemnozielony żupan za 14 zł, żupan z królikami za 6 zł, czapka ze srebrną spinką, #338).</p>
          <p>Październik 1724 r. przyniósł serię głośnych spraw obyczajowych i jarmarcznych: wyrok na młodzianów Matyjasza Mazurka, Jakuba Rymka i Walentego Rogalskiego za pobicie śpiącego kantora Józefa Woźnicy (#341), bójkę wdowy Józefowej Macałowej z Janową Chordejowską o drągi i słoninę na jarmarku św. Franciszka zakończoną apelacją do burmistrzów (#340, #344), a także długotrwały proces Wojciecha Jardzyka przeciw Janowi Rodzonkowi o wyzwiska rzucane podczas młocki (#340–#343).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-56">
          <h3>Rozdział LVI. „Odszczekiwanie pod ławą”, spór piwny u Żmindy i grzywny na Bramę Krakowską (październik 1724, skany #345–#350)</h3>
          <p>Ostatnia dekada października 1724 r. utrwaliła niezwykle barwne praktyki sądowe Kraśnika. W sprawie szlachetnego Jana Janickiego przeciw Bartoszowi Chrościkowi i jego żonie o zniewagę złodziejską sąd przypomniał karę „odszczekiwania pod ławą” (darowaną tym razem pod warunkiem grzywien i więzienia, lecz z wyraźnym rygorem na wypadek recydywy, #347). Sąd rozstrzygnął również konflikt między Lachmanem Słomowiczem a Michałem Żmindą o roczny kontrakt szynkowania (30 zł) i rozlany w piwnicy półbeczek piwa (#347–#349).</p>
          <p>Zwieńczeniem partii jest surowy wyrok z 26 X 1724 r. w sprawie Wawrzyńca Kępy przeciw Marcinowi Kępie o złamanie dawnego dekretu z 1720 r. opatrzonego vadium 30 grzywien: ponieważ powód sam okazał się skłonny do zwady, sąd nałożył na niego 15 grzywien oraz 4 grzywny na naprawę Bramy Krakowskiej (a na pozwanego 5 grzywien i 2 grzywny na naprawę murów miejskich), skazując obu na osadzenie za zamkiem (#350).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-57">
          <h3>Rozdział LVII. Spór o tatarkę z pól popkowskich, kaczki młynarza i krowę Balasy (listopad 1724, skany #351–#357)</h3>
          <p>Listopad 1724 r. przyniósł finał wielomiesięcznego procesu Stanisława Relianka z wójtem zarzeckim Marcinem Kępą, Janem Rodzonkiem i Józefem Jardzykiem o rzekomą kradzież 12 kop tatarki z pól popkowskich i pary wołów (#351–#353). Sąd wójtowski wymierzył precyzyjne kary wszystkim czterem stronom, skazując Kępę na tydzień więzienia, a Relianka za zabranie 4 snopów na 2 grzywny do zakrystii i kaplicy NMP (#353). W tym samym czasie sąd rozstrzygnął sprawę młynarza Stanisława Brzezina przeciw Kudrelikowej o pomówienie o kradzież kaczek (#352, #354–#355) oraz otaksował zajętą krowę Stanisława Balasy na 18 zł za dług wobec Kielmana (#356).</p>
          <p>W połowie listopada 1724 r. odnotowano także kontumację Jana Kępy na wniosek kaznodziei ks. Piotra Chrapowickiego (#356), zeznanie wdowy Ewy Bartoszowej Młynarczykowej o napadzie żołnierzy na karczmarza z Budzynia (#356–#357) oraz wyrok w sprawie Stanisława Biegaja przeciw Wojciechowi Kozie, nakazujący skazanemu ufundowanie 2 Mszy św. za znieważenie pamięci zmarłego ojca powoda (#357).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-58">
          <h3>Rozdział LVIII. „Szkoła żydowska”, wyrok na Katarzynę Gwizdałową i spór o ołtarze? (grudzień 1724, skany #358–#366)</h3>
          <p>Przełom listopada i grudnia 1724 r. zdominował głośny proces burmistrza i cechmistrza krawieckiego Szymona Stankiewicza przeciw ławnikowi Janowi Chordejowskiemu i jego żonie (#358, #360–#361, #364–#366). W zeznaniach świadków (Szymona Łomnickiego, Józefowej Macałowej i Michała Żmindy) przywołano ostrą obelgę Janowej Chordejowskiej rzucaną w rynku od kościoła Św. Ducha: „za co burmistrzem został, coś szkołę żydowską postawił w mieście” (#358, #361), zakończoną wyrokiem 3 funtów wosku (w tym dla cechu krawieckiego) i 3 dni więzienia (#366).</p>
          <p>Dnia 14 XII 1724 r. zapadł jeden z najsurowszych wyroków obyczajowych księgi: Katarzyna Gwizdałowa została skazana na chłostę na czterech rogach miasta (po 30 plag) za cudzołóstwo w winiarni Leybusia Chayki, a Matyjasz Wolarczyk za rajfurstwo żony Maryanny na 4 funty wosku i leżenie krzyżem przez trzy dni świąt Bożego Narodzenia (#366–#367). W grudniu dokonano także precyzyjnego pomiaru ogródka kowalikowskiego nad rzeką (#361) oraz przesłuchano 7 świadków nocnych schadzek Pawła Mazurka z kidaczową (#362–#363).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-59">
          <h3>Rozdział LIX. Rok 1725: lichwa żydowska, pożar u Mrozowskiego i elekcja Gizińskiego (styczeń–kwiecień 1725, skany #367–#370)</h3>
          <p>Nowy rok sądowy 1725 otworzył dekret z 9 I 1725 r. w sprawie Kasperyny Białowiczowej przeciw Matyjaszowi Zagoyskiemu, w którym sąd uregulował narosłą od 1722 r. lichwę („po półgroszka od złotego”), rozkładając sumę 68 zł 10 gr na cztery raty (#367). W styczniu instygator miejski Jan Chordejowski wniósł sprawę obyczajową przeciw Pawłowi Mazurkowi i Maryannie Kidaczowej (#368), a 10 II 1725 r. w obecności stolnika tarnowskiego i burgrabiego klucza kraśnickiego Andrzeja Boryszowskiego przeprowadzono dochodzenie w sprawie podpalenia domu Antoniego Mrozowskiego na gościńcu (#369).</p>
          <p>Wiosna 1725 r. przyniosła przekazanie rezydencji burmistrzowskiej Jakubowi Gizińskiemu przez Szymona Stankiewicza (15 III 1725, #370), taksację konia i homontów furmana dla Herszka Laybusiowicza (#370) oraz dwie transakcje gruntowe: sprzedaż roli Pyzikowskiej z chałupą Grzegorzowi Rycierzowi za 60 zł i sprzedaż łąki Janowi Bulejowi za 18 zł (#370).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-60">
          <h3>Rozdział LX. Konflikt w cechu szewskim, półłanek płownikowski i spór o ołtarze Bożego Ciała (maj–czerwiec 1725, skany #371–#375)</h3>
          <p>Maj 1725 r. upłynął pod znakiem ostrego konfliktu w cechu szewskim między cechmistrzem i ławnikiem Mikołajem Okoniem a szewcem Janem Potokowiczem o kałamarz cechowy, samowolne wydatki ze skrzynki cechowej na wesele oraz zarzut kradzieży krowy Pinkwasa, zakończonego karą 8 grzywien i tygodnia więzienia dla Potokowicza (#371–#374). Równolegle urząd przekazał pustą ćwierć Trojczakowską Stanisławowi Biegajowi (#371–#372) oraz spisał kwitację z krzyżykiem niepiśmiennego Józefa Jardzyka i sprzedaż półłanka płownikowskiego Wojciechowi Wolakowi za 50 zł (#374).</p>
          <p>Po przekazaniu rezydencji burmistrzowskiej Wawrzyńcowi Pilaszkowiczowi i zaprzysiężeniu strażnika zamkowego Matyjasza Pełki (30 V 1725 r., #375), księga utrwaliła na instancję konwentu kanoników regularnych szczegółową inkwizycję z 4 VI 1725 r. dotyczącą sporów rzemieślniczych przy piciu gorzałki o to, przed czyim domem w rynku — kowala Gabryela czy pod kamienicą Żmindy — mają stawać ołtarze na procesję Bożego Ciała (#375).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-61">
          <h3>Rozdział LXI. Kuna pod pręgierzem za ołtarze Bożego Ciała, oskarżenie o czary i spory sąsiedzkie (czerwiec 1725, skany #376–#381)</h3>
          <p>Dalszy ciąg sprawy o ołtarze na Boże Ciało przyniósł surowy dekret przeciw cechmistrzowi Janowi Kwasiewiczowi, skazanemu na stanie w kunie pod pręgierzem za zniewagę podczas sporu przy ratuszu (#376). W tym samym okresie Tomasz Zdyb sprzedał część pola Koprowskiego Mikołajowi Biegajczykowi (#376), a przed sądem rozpatrywano obelgi o czary („wiedźmo czarownico”) między Wojciechową Koziną a Jancorkową (#377, #379).</p>
          <p>Czerwcowe sesje objęły także bójkę z winiarzem w domu Szymona Jankowicza (#378), spór Józefa Koszyka z Wojciechem Kładkowskim o sukmanę (#378–#379), procesy żydówek Maryanki i Lochli przeciw winiarzowi Matyjaszowi Krugowi (#379–#380), pozew Mikołaja Okonia przeciw Janowi Potokowiczowi o pomówienie szwagra w sprawie krowy Pinkwasa (#380) oraz skargę podleśniczego Jana Janickiego przeciw Bartłomiejowej Antonikowej o dzbanek (#381).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-62">
          <h3>Rozdział LXII. Komplanacja Sępika z Łysakiem, taksacja ogródka, autograf przeora i bójka u Zorucha (lipiec–sierpień 1725, skany #382–#387)</h3>
          <p>W drugiej połowie czerwca i w lipcu 1725 r. zawarto komplanację w sprawie pobicia Stanisława Sępika ze Słodkowa przez Kazimierza Łysaka (#381–#383), wydano dekret dla żydówki Maryanki przeciw Mikołajowi Okoniowi i cechowi szewskiemu o dzieciągi/skóry (#382) oraz przeprowadzono taksację ogródka kowalikowskiego po Wawrzyńcu Kowaliku i Korczykach (#383). Zapisano również dział spadkowy Jędrzejowej Bogaciny z Janem Kaganem (#384) i inkwizycję przeciw Matyjaszowi Krugowi (#384–#385).</p>
          <p>Szczególną wartość źródłową ma własnoręczny podpis (autograf) przeora konwentu kanoników regularnych ks. Sebastyjana Korzennego kwitującego Annę Hapalichę (#385). Kolejne karty dokumentują bójkę Maryjanki Ciołek z Marcinem Kozą w szynku Zorucha (#386–#387), spór Jakuba Bagaża z pasierbicą Szymonową Madeyczykową oraz powtórną intromisję Anny Macałowej na ogród Gabrysiowski (#387).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-63">
          <h3>Rozdział LXIII. Apelacja do ekonoma, szkody od bydła żydowskiego i obdukcja chirurgiczna (sierpień–wrzesień 1725, skany #388–#394)</h3>
          <p>Sierpień 1725 r. przyniósł obdukcję chłopca w sprawie Matyjasza Maruszczyka przeciw Stanisławowi Bzdzikowi oraz kontrakt o chałupę i ogród między Matyjaszem Koszykowiczem a Janem Barankowiczem, zakończony apelacją do ekonoma (#388–#389). Urząd miejski przeprowadził także wizję szkód wyrządzonych przez krowy żydowskie u Bartosza Rymarczyka, Benedykta Strzałkowskiego i Wojciecha Tokarza (#389) oraz inkwizycję Andrzeja Peronka przeciw Wojciechowi Kawce (#390–#391).</p>
          <p>We wrześniu 1725 r. odnotowano obdukcję Maryny Kamykowskiej (#391), spór Tomasza Cetli z Józefem Zdybem oraz urzędową obdukcję chirurgiczną (<em>flajtruk</em>) pobitego Żyda Laybusia Szmulowicza i jego zięcia Marka (#392). Następnie wpisano obdukcję Antoniego Nowackiego przeciw Kazimierzowi Bzdzikowi (#393), komplanację podleśniczego Jana Janickiego z Michałem Grządką (#393–#394), protestację szlachetnego Józefa Jeżowskiego przeciw Tomaszowi Tyrawskiemu oraz przysięgę Agnieszki Kotlarzowej (#394).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-64">
          <h3>Rozdział LXIV. Postrzelenie wołu, rabunek na arendarzu, zerwane zaręczyny i wosk do ołtarza św. Antoniego (wrzesień–październik 1725, skany #395–#400)</h3>
          <p>Jesienne roki 1725 r. otworzyły wyrok w sprawie Adama i Kazimierza Tokarczyków oraz skarga Matyjasza Cwoki przeciw Starowskiemu o postrzelenie wołu (#395). Wpisano także taksację konia Benedykta Strzałkowskiego u Eliasza Pinkwasiewicza, szkodę w soli ruskiej Mikołaja Przypada od koni Rotmistrza oraz sprawę rabunku na arendarzu Moszku Szmulowiczu przeciw Pawłowi Wiatrowi (#396–#397).</p>
          <p>Końcowe skany partii dokumentują barwny proces Matyjasza Koszykowicza przeciw Antoniowej Wdowie i Maryannie Koszykowiczowej o zerwane zaręczyny i zwrot poniesionych kosztów (#397–#398), spór Kazimierza Stachowicza z Andrzejem Jankowiczem w sprawie cechowej o wosk do ołtarza św. Antoniego (#399–#400), rozliczenie Jędrzeja Moskalika z żydem Eliaszkiem Koplikiem (#399) oraz sprawę Wolakowej Wdowy przeciw Marcinowi Zdybowi (#400).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-65">
          <h3>Rozdział LXV. Bójki przy młynie i na polu Błażejowskiego, kradzież pszenicy i obdukcja czeladnika (listopad 1725, skany #401–#407)</h3>
          <p>Jesień 1725 r. przyniosła wyrok nakazujący Dawnemu zwrot sukni Kazimierzowi Młynarczykowi (#401) oraz protestację i reprotestację Jana Łodzonka z Wojciechem Jardzykiem o pobicie małżonki przy młynie (#401–#402). Odnotowano także inkwizycję z 2 XI 1725 r. (z dubletem mikrofilmowym fol. 198v na #402–#403) w sporze Stanisława Relianka z Pawłem Wiatrkiem oraz zeznanie Ewy Woźniakówny o sporze przy pasieniu bydła na polu Pana Błażejowskiego (#404–#405).</p>
          <p>Po przekazaniu rezydencji burmistrzowskiej przez Wawrzyńca Pilaszkowicza Szymonowi Stankiewiczowi (#405), sąd wysłuchał obdukcji czeladnika kowalskiego Marcina Bąkowskiego u Tomasza Kowalskiego przeciw Stanisławowi Sadowskiemu i świadectwa Kazimierza Słosińskiego Cetli o bójce u Lachmana Słomowicza (#405–#407). Równocześnie deputowani Wojciech Tokarz i Łukasz Wójcik przeprowadzili 12 XI 1725 r. wizję kradzieży pszenicy ze stodoły Matyjasza Rudkowskiego, po której ślad prowadził do płotu Kazimierza Kazimierskiego (#406–#407).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-66">
          <h3>Rozdział LXVI. Przysięga w sprawie pszenicy, protestacja o podpalenie, prawo miejskie Bzdzika i taksacja kontusza (listopad–grudzień 1725, skany #408–#413)</h3>
          <p>Koniec 1725 r. przyniósł wyrok przeciw Kazimierzowi Kazimierskiemu (15 grzywien i tydzień więzienia po wykonaniu przysięgi, #408, #411) oraz dekret w sprawie Pana Malborskiego przeciw Słojanowi i jego córce o publiczne zniewagi na rynku (#408). Wpisano też protestację Adama Głowackiego przeciw Andrzejowi Kurkowi o podłożenie ognia w nocy (#409), rozliczenia Eliasza Moszkowicza z Matyjaszem Frustkiem (#410) oraz sprawę cechową Łukasza Toporka przeciw Andrzejowi Zynkowiczowi o zniknięcie narzędzia i zniewagi podczas kolacyi (#411–#412).</p>
          <p>Cennym wpisem ustrojowym jest przyjęcie prawa miejskiego (magdeburskiego) przez przedmieszczanina Stanisława Bzdzika z 18 VII 1725 r. (#413). Ponadto przed św. Tomaszem 1725 r. mistrzowie cechowi Szymon Stankiewicz i Jan Chordejowski wraz z żydowskim krawcem Herszkiem Wulfem otaksowali kontusz sukna francuskiego na 20 zł, a sąd przyjął obdukcję okaleczonej ręki Matyjasza Krzyżaka (#413).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-67">
          <h3>Rozdział LXVII. Początek roku 1726: zajścia w Zakrzowie, testament Rudkowskiego i manifestacja braci Sobieszczańskich (styczeń–luty 1726, skany #414–#419)</h3>
          <p>Pierwsze akta z 1726 r. otworzyła inkwizycja przed Trzema Królami z udziałem żołnierza z kompanii rotmistrza oraz sprawa Janowej Kępiny i obdukcja ciężko pobitego Wojciecha Galanta przeciw Kazimierzowi Łysakowi (#414). Kolejne karty dokumentują protestację włodarza stróskiego Wojciecha Blinowiaka, kradzież czapki Jędrycha Czapki, obdukcje Stanisława Gąski oraz Andrzeja Szygowskiego i Błażeja Widomskiego ze wsi Zakrzów (#415–#416).</p>
          <p>25 I 1726 r. Matyjasz Rudkowski złożył przed sądem szczegółowy zapis testamentowy na rzecz chorej żony, z wyliczeniem inwentarza i posagu po pierwszej żonie Annie Pilaszkiewiczowej (#416–#417). Po święcie Nawrócenia św. Pawła szlachetni Michał Rozniata, Jan i Stanisław Sobieszczańscy wnieśli solenną manifestację (z własnoręcznym podpisem i aresztem szabli) przeciw żydom Libmanowi i Jamowi o napaść na podcieniu (#417–#418), a 5–6 II 1726 r. osądzono Tomasza Tyrawskiego w sprawie szlachetnego Józefa Jeżowskiego (#418–#419).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-68">
          <h3>Rozdział LXVIII. Rejestr długów Marcina Kozy, zakaz służby u Żydów i sprzedaż ogródka Więckowskiego (luty 1726, skany #420–#425)</h3>
          <p>Na fol. 207r Marcin Koza oblatował drobiazgowy rejestr spłaty 101 zł 7 gr długów zaciągniętych za żoną wdową po Stanisławie Grymuzie u 11 wierzycieli (m.in. Lochli, Abrama Starego, Zorayskiego, Laybusia Ryzykowicza, Maryanki i Wojciecha Zdyba, #420). Wpisano też poręczenie z krzyżykami niepiśmiennych Szymona Truskawki i Adama Składki oraz najem Wojciecha Rejka na strażnika miejskiego za 32 zł rocznie (#420–#421).</p>
          <p>Lutowe sesje utrwaliły także głośną protestację organmistrza Mikołaja Bzdzika przeciw Michałowi Żmindzie (#421–#422), wykonanie rozkazu biskupa krakowskiego o zakazie służby kobiet chrześcijańskich u Żydów (#422), skazanie Żmindy w sprawie wójta Kaspra Frankiewicza na więzienie w Bramie Krakowskiej (#422–#423), ugodę braci Wolaków z Matyjaszem Koszykowiczem (#423), sprzedaż ogródka Więckowskiego Janowi i Barbarze Chordejowskim za 44 zł (#424) oraz rozliczenia podatkowe i zbożowe Matyjasza Wileńskiego z Janem Grotką (#425).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-69">
          <h3>Rozdział LXIX. Spory o długi po Piotrowczyku, ochrzczoną Żydówkę i ćwierć Sobocińską (marzec 1726, skany #426–#432)</h3>
          <p>Wiosenne posiedzenia sądowe z marca 1726 r. przyniosły wyrok między Matyjaszem Wileńskim a Janem Grotką (#426), inkwizycję żyda Berka Ramorsnego z udziałem szlachetnego Antoniego Wilgockiego (#426) oraz proces Lachmana Słomowicza przeciw sukcesorom Michała Piotrowczyka o 7 zł (#427). Dziadek szpitalny Szymon Olchowski dochodził należności za nabożeństwo i pogrzeb od wdowy Maryny Piotrowczykowej (#428).</p>
          <p>Szczególnie interesująca jest sprawa Laybusia Ryzykowicza z Matyjaszem Koszykowiczem o oskarżenie o kradzież 24 zł i wzmianka o ochrzczonej żydówce Leybusiowej (#427, #429–#430). Po przekazaniu rezydencji burmistrzowskiej Adamowi Wilczyńskiemu (30 III 1726, #428) rozpatrzono proces Szymona Olchowskiego przeciw Wojciechowi Grządce o pustą ćwierć Sobocińską z zapisu z 1699 r. (#430–#431), dług 50 zł Jana Barankowicza w cechu kuśnierskim (#431–#432) oraz ugodę spadkową braci Stanisława i Andrzeja Zdybów (#432).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-70">
          <h3>Rozdział LXX. Okres wielkanocny 1726: zajścia jarmarczne, ogródki za Bramą Lubelską i spór o procesję (kwiecień–maj 1726, skany #433–#438)</h3>
          <p>Przed i po Wielkanocy 1726 r. sąd rozstrzygnął spór braci Pawła i Kazimierza Tokarczyków (#433), przyjął protestację Matyjasza Janikowskiego przeciw Grzegorzowi Rycierzowi o pobicie na jarmarku (#433–#434), skargi Kazimierza Grządki i Szymona Stankiewicza na Wawrzyńca Jardzyka (#434) oraz protestację Marcinowej Kępiny przeciw Mikołajowej Okoniowej (#435).</p>
          <p>W maju 1726 r. przeprowadzono intromisję Stanisława Kidacza na ogród Kanaskowski oraz Józefa Latosiewicza na ogród za Bramą Lubelską (#435–#436). Po świętym Stanisławie 1726 r. rozpoczęto inkwizycję Jana Malborskiego dotyczącą zajścia w nocy Wielkiego Czwartku (#436–#438, z dubletem mikrofilmowym fol. 215v na #437–#438) oraz zasądzono ratalną spłatę 50 zł w sprawie Jana Chudzika przeciw Matyjaszowi Kidaczowi (#437–#438).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-71">
          <h3>Rozdział LXXI. Spór o ogródek Więckowski, obdukcje z Wyżnicy i nadanie placu Samsonowi Dawidowiczowi (maj 1726, skany #439–#444)</h3>
          <p>Majowe roki 1726 r. przyniosły wyrok cechmistrzów szewskich Mikołaja Okonia i Marcina Kołyskiego przeciw Grzegorzowi Pilaszkiewiczowi (#439) oraz serię obdukcji i sporów majątkowych: Adama Płownika przeciw Andrzejowi Pionkowi (#440, #444), ciężkiego pobicia Wojciecha i Jędrzeja Chomulów z Wyżnicy (#441) i sporu o jałowicę Jędrzeja Młynarczyka z Adamem Głowackim (#441–#442).</p>
          <p>Główną osią procesową była sprawa pisarza Jana Chordejowskiego przeciw Marcinowi Kozie o ogródek Więckowski (sukcesor Ignacy Więckowski, ojczym Stanisław Grymuza), w której najpierw zawarto komplanację, a następnie wydano obszerny wyrok z apelacją do Trybunału Najwyższego (#440, #442–#443). Przed Zielonymi Świątkami urząd z polecenia komisarzy ordynata wymierzył również pusty plac żydowi Samsonowi Dawidowiczowi za 21 zł (#443).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-72">
          <h3>Rozdział LXXII. Kontrakt mieszkaniowy Nowackiego, inwentarz skradzionego srebra i czary przed żniwami (czerwiec–lipiec 1726, skany #445–#450)</h3>
          <p>Czerwiec 1726 r. zdominowały spory Antoniego Nowackiego z Marcinem Kozą o czynsz i podatki z kontraktu najmu (#445–#448), pobicia i zwady w gospodzie Jana Dawidowicza z udziałem Stanisława Relianka i Matyjasza Korczaka (#446) oraz wyrok między Stanisławem Biegajem a Jakubem Trojczakiem o szynę żelaza (#447).</p>
          <p>Wyjątkowym dokumentem jest szczegółowy inwentarz rzeczy odebranych złodziejowi przed św. Trójcą 1726 r.: 294 zł gotówki, kontusz, żupan atłasowy, sztuki płótna, 2 chorągwie kościelne (IHS i S.M.N.P.) oraz srebrne łyżki (#448). Końcowe skany partii dokumentują oskarżenie o czary i zabranie mleka między Pawłem Tokarczykiem a Mikołajem Nowaczkiem (#449), sprzedaż chałupki przez Antoniego Wilgockiego Stachowiczom za 46 zł (#449) oraz sprzedaż gruntu Maryasza Kidacza Błażejowi Jasińskiemu i Katarzynie Jardzykowej za 100 zł (#450).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-73">
          <h3>Rozdział LXXIII. Regestryk wyrobu gorzałki i piwa, zwolnienie z podatku na budowę oraz spór Pilaszkiewicza z Rudkowskim (lipiec 1726, skany #451–#457)</h3>
          <p>Po dublecie mikrofilmowym karty 221v (#451) na fol. 222r wpisano unikalny <em>Regestryk piwa, gorzałki, słodu</em> dokumentujący pełne koszty produkcji gorzałki (4 korce żyta 26 zł, arenda 9 zł 22 gr, drwa, winiarz, drożdże, anyż) oraz piwa (36 zł 19 gr), a także rejestr depozytu Pana Trybalskiego (3 czerwone złote, 92 tynfy, szabla i suknia karmazynowa, #452).</p>
          <p>10 VII 1726 r. urząd zwolnił Marcina Zdyba z podatku na jeden rok na budowę domu na ojcowiźnie (#453). W tym samym okresie deputowani przeprowadzili wizję szkody w zbożu Augustyna Piotrowczyka (#453), rozstrzygnięto sprawę Matyjasza Pawłowskiego przeciw Reliankowi, Jardzykowi i Grządce (#454) oraz skazano Marcina Ryssaka w sporze z Bartoszem Zdybem (#456), a Kazimierz Pilaszkiewicz wniósł z żoną głośną manifestację przeciw ojczymowi Matyjaszowi Rudkowskiemu (#455, #457).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-74">
          <h3>Rozdział LXXIV. Wyrok eksmisyjny przeciw Rudkowskiemu, inwentarz dobytku i sprawa wesela u Pilaszkiewicza (lipiec–sierpień 1726, skany #458–#463)</h3>
          <p>Po wysłuchaniu zeznań pasierbicy i obrony Matyjasza Rudkowskiego (#458–#459) sąd wydał przed św. Jakubem 1726 r. obszerny wyrok: choć nie udowodniono cudzołóstwa, nakazano Rudkowskiemu ustąpić w ciągu roku z domu i gruntu na rzecz pasierba Kazimierza Pilaszkiewicza oraz oddać 6 funtów wosku do kaplicy NMP Różańcowej (#460–#461). Już po św. Annie 1726 r. wpisano szczegółowy spis przekazania wołów, krów, pługa, bron i chlewa (#462–#463).</p>
          <p>Równolegle na fol. 226r–227v odnotowano wyrok Adama Potokowicza przeciw Matyjaszowi Kidaczowi (#460), protestacje Jana Więckowskiego i Jana Barankowicza przeciw Janowi Chordejowskiemu (#461), inkwizycję Jana Wiącka o ogródek odkupiony od Soleckich (#461–#462) oraz wyrok przeciw Grzegorzowi Pilaszkiewiczowi za pobicie córki Matyjasza Kidacza na weselu (#463).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-75">
          <h3>Rozdział LXXV. Bójki w Stróży i Wilkołazie, wyrok w sprawie rotmistrza i spory cechowe (sierpień 1726, skany #464–#468)</h3>
          <p>Sierpniowe akta 1726 r. ukazują kontakty sądowe okolicznych wsi: obdukcję pracowitego Michała Tkaczyka z Wilkołaza po pobiciu w Stróży przez Tomasza Pająkowskiego oraz obdukcję Wojciecha Pydki ze Stróży przeciw Wilkołazanom (#464–#465). Przed św. Bartłomiejem sąd skazał kobiety miejskie (Radaczową i Szymkową Wdowę) na grzywny do zakrystii i więzienie za zniewagi wobec rotmistrza polnego skarbu i rzucanie kamieniami w strażników miejskich (#465–#466).</p>
          <p>Przed św. Augustynem 1726 r. Kazimierz Tokarczyk wygrał proces przeciw Mikołajowi Nowaczkowi o wyciągnięcie poduszki spod ciężko chorej żony, która następnie zmarła (#466–#467). Podcechmistrz Jędrzej Jankowicz zaprotestował przeciw cechmistrzowi Mikołajowi Okoniowi za zaniedbywanie sądów cechowych (#467), a we wrześniu Antoni Nowacki, Wojciech Tokarz i Marcin Kępa wnieśli kolejne obdukcje i protestacje (#467–#468).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-76">
          <h3>Rozdział LXXVI. Kuna z workiem za kradzież żyta, taksacja Balasy i spory z Chordejowskim (wrzesień–październik 1726, skany #469–#475)</h3>
          <p>We wrześniu 1726 r. sąd skazał Stanisława Balasę w sprawie żyda Ichima Dawidowicza o kradzież żyta z winiarni na zwrot należności oraz na siedzenie w niedzielę w kunie od różańca aż po sumie z workiem zawieszonym nad głową (#469). Krótko później przeprowadzono szczegółową taksację majątku Balasy (kontusz błękitny, żupan, kocioł, chałupka) na poczet długu 93 zł 15 gr (#473).</p>
          <p>Ponadto odnotowano wyrok Zofii Kępkowej przeciw Stanisławowi Reliankowi (#470), protestację Michała Żmindy przeciw Laybusiowi Dawidowiczowi (#470–#471), protestację żydów przeciw Abramowi i Mandlowi o rozbicie domu (#472), wyrok dla Elżbiety Macałowej przeciw Michałowi Żmindzie o ogródek Ruciński sprzed 32 lat (#474) oraz serię sporów i protestacji wokół Jana Chordejowskiego, Kazimierza Barankowicza i Antoniego Nowackiego (#474–#475).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-77">
          <h3>Rozdział LXXVII. Spory Chordejowskiego z Nowackim, winiarnia Rubinka i napaść Kołodyńskich (październik–listopad 1726, skany #476–#482)</h3>
          <p>Październikowe roki 1726 r. przyniosły wyrok między Antonim Nowackim a Janem Chordejowskim o zabrane mięso, szafel, siekierę i 25 wieprzków (#476–#477), dekret w sprawie Pana Rotmistrza przeciw Józefowi Jardzykowi (#477) oraz spory o tatarkę między Michałem Grządką, Pawłem Tokarczykiem, Marcinem Kępą i Wojciechem Wardęgą przeciw Stanisławowi Pyzikowi (#477–#481).</p>
          <p>W aktach pojawiły się także ważne dokumenty gospodarcze: pozew z sądów komisarskich Zamku Zamojskiego dla Xendra Eliaszowicza przeciw Szmulowi Wigdorowiczowi doręczony przez woźnego Wojciecha Rejka oraz intromisja winiarni sprzedanej przez Moszka Rubinka Szymonowi Eliaszowiczowi i Rochli Pinkwasowej za wiedzą Berka Chayki (#479–#480). Po Szymonie i Judzie 1726 r. obdukcje złożyli Andrzej Pełka, Adam Głowacki i sługa książęcy z Ćmielowa Józef Lwarski przeciw braciom Kołodyńskim o napaść z szablami w domu żydówki Rochli (#481–#482).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-78">
          <h3>Rozdział LXXVIII. Prawo miejskie pod koniec 1726 r. oraz początek roku 1727: spór o kwit na 50 czerwonych złotych (listopad 1726 – styczeń 1727, skany #483–#487)</h3>
          <p>Listopad 1726 r. przyniósł przyjęcia prawa miejskiego przez Błażeja Pędowskiego, Mikołaja Grymka, Pawła Biegaja i Matyjasza Mazurka (#483), rozliczenia ratalne braci Wolaków z Matyjaszem Koszykowiczem (#484) oraz wadia między Kazimierzem Tokarczykiem a Mikołajem Nowaczkiem (#485).</p>
          <p>Nowy rok sądowy 1727 otworzył dekret podleśniczego Jana Janickiego przeciw Annie Hapaliowej o 30 snopów zboża (#485–#486). Szczególne znaczenie ma protestacja z 1727 r. Wigdora Markowicza (starszego lubelskiego i obywatela kraśnickiego) przeciw Józefowi Rabinowi Opolskiemu o podarcie i spalenie w ogniu kwitu na 50 czerwonych złotych z asygnacji wojewody lubelskiego (#486) oraz wyrok ratalny Lachmana Słomowicza przeciw Matyjaszowi Mazurkowi na podstawie zeznań warty (#487).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-79">
          <h3>Rozdział LXXIX. Furman do Wrocławia, taksa odzieży i zbóż oraz chłosta pod pręgierzem (luty–kwiecień 1727, skany #488–#494)</h3>
          <p>Luty 1727 r. udokumentował proces żyda Berka Chayki przeciw furmanowi Frankowi Prędocie o niewykonany przewóz towaru do Wrocławia po 9 zł od cetnara (#488–#490, z dubletem mikrofilmowym fol. 240r na #488–#489). W marcu 1727 r. prezydent Szymon Stankiewicz i Herszko Wargat otaksowali zastawioną u Szapsy Lewkowicza odzież Matyjasza Zagoyskiego na 22 zł 1 gr (#490), a Berek Ratuszny złożył skargę o sprzedaż naczyń wielkosocnych dla prowentu ratusznego (#490–#491).</p>
          <p>Wiosenne sesje przyniosły ponadto wyrok chłosty postronkami pod pręgierzem na rynku na Kazimierzu Kępie za kradzież jęczmienia i słomy u Benedykta Strzałkowskiego (#492), obszerny spór o chałupę Jana Jarzyńskiego i Antoniego Latosiewicza z Matyjaszem Zagoyskim (#493–#494) oraz cenną oficjalną <em>Taksę śródpostnego targu na różne zboża</em> (pszenica ozima 15 zł, żyto 10 zł, jęczmień i tatarka 6 zł 15 gr, owies 3 zł 15 gr, #494).</p>
        </article>
        <article class="synthesis-chapter" id="rozdzial-80">
          <h3>Rozdział LXXX. Zamiana nieruchomości za Bramą Krakowską, obraza wójta Frankiewicza i fura do Kazimierza (kwiecień–czerwiec 1727, skany #495–#500)</h3>
          <p>Po Wielkanocy 1727 r. wpisano intromisję chałupki za Bramą Krakowską ku kościółkowi Loretańskiemu sprzedanej przez Kazimierza Stachowicza i Jana Grymuzę za 40 zł (#494–#495) oraz inkwizycję wójta kraśnickiego Kaspra Frankiewicza przeciw Janowi Łodzonkowi o publiczną obrazę urzędu wójtowskiego (#495).</p>
          <p>Majowe i czerwcowe akta 1727 r. objęły dylację żydówki Rochli przeciw Tomaszowi Tyrawskiemu o wywiezienie żyda winiarza (#496), wyrok o dwie niwki Boruniowskiej zastawione u Lachmana Słomowicza (#498), zakup pustego placu po Franciszku Sirawskim przez Chaima Herszkowicza za 36 zł (#499), przekazanie rezydencji burmistrzowskiej Adamowi Wilczyńskiemu (16 V 1727, #499), proces Szai Markowicza Koplika z Tomaszem Tyrawskim o najętą furę do Kazimierza (#499–#500) oraz inkwizycję Lewka Szymonowicza i Eliasza Cyrulika o zgubę na gościńcu sandomierskim (#500).</p>
        </article>
        <article id="rozdzial-81" class="chapter-card">
          <h3>Rozdział LXXXI. Przyjęcia prawa miejskiego za prezydencji Szymona Stankiewicza oraz konflikty sąsiedzkie i rzemieślnicze (1727 r., #501–#506)</h3>
          <p>Otwarcie Partii 21 (<code>fol. 246r–248v</code>) ukazuje gęste życie codzienne i rzemieślnicze Kraśnika w 1727 roku. Obok szczegółowej taksacji zaginionej odzieży Lewka Szymonowicza (65 zł 22 gr, w tym pas od Pana Wierzbickiego za 16 zł) oraz inkwizycji o plac ze sklepami po Grzegorzu Foxie (#501), w księdze zapisano dramatyczną protestację szlachetnego Kazimierza Solickiego przeciw rzeźnikowi Mendlowi Abramowiczowi o pistolety w komorze i pobicie na rynku (#502). Sąd przeprowadził także wizję szkód od świń u Stanisława Biegaja, Szymona Stankiewicza, Marcinowej Kępiny, Jardzyków i Augustyna Piotrowczyka (#503).</p>
          <p>Szczególną wartość źródłową mają cztery wpisy przyjęcia prawa miejskiego za prezydencji Szymona Stankiewicza w 1727 r. (#504): Józef Latosiewicz z Michałem Żmindą (22 I), Wojciech Kochoń z Józefem Baradziejem (9 II), Antoni Latosiewicz z Kazimierzem Bzdzikiem (5 III) oraz Maciej Celej ze Stanisławem Myślińskim (5 III). Sekwencję zamyka komplanacja Matyjasza Zagoyskiego i Maryasza Strugi z Jardzykami, Augustynem Piaseckim i Marcinową Cwiekową oraz obdukcja Marcinowej Wardężyny przeciw Pawłowi Wiatrkowi (#505–#506).</p>
        </article>
        <article id="rozdzial-82" class="chapter-card">
          <h3>Rozdział LXXXII. Fundacje kościelne, intromisja ogrodu za Bramą Lubelską i spór o ćwierć Pilachowską (1727 r., #507–#515)</h3>
          <p>Kolejna sekwencja kart (<code>fol. 249r–253r</code>) dokumentuje zarówno pobożne zapisy, jak i przewlekłe spory gruntowe. Jakub Dubay i Bartosz Radkowski zawarli komplanację potwierdzoną krzyżykami, z której 10 zł przeznaczono na obrazy do fary kraśnickiej (#507). Franciszek Gorzałkowski złożył własnoręczny autograf pod inkwizycją dla Eliasza Koplika, a Jan Grymuza przeprowadził intromisję ogrodu za Bramą Lubelską na rzecz Szymona Eliaszowicza i Rochli Pinkwasowej za 50 zł (#508–#509).</p>
          <p>W centrum obrad znalazł się spór o ćwierć Pilachowską i ogród Nowakowski po zmarłym Szymonie Tokarczyku, toczony między Mikołajem Biegajem i Tomaszem Trojczakiem a Matyjaszem Tokarczykiem i Matyjaszem Skangą (#511–#515), przy czym mikrofilm zawiera na #511–#512 dublet karty <code>fol. 251r</code>. Ćwierć Pilachowską otaksowano ostatecznie na 40 zł płatnych w dwóch ratach po 20 zł (#515). Równolegle toczyły się sprawy młynarza Stanisława Brzesia z Wojciechem Kozą oraz Adama Składki i Kazimierza Słomkowskiego z Piotrem Wolakiem.</p>
        </article>
        <article id="rozdzial-83" class="chapter-card">
          <h3>Rozdział LXXXIII. Kwitacje majątkowe, spór z synem wójta Kaspra Frankiewicza i przekazanie urzędu burmistrzowskiego (1727 r., #516–#519)</h3>
          <p>Na kartach <code>fol. 253v–255r</code> odnotowano realizację wyroku w sprawie ćwierci Pilachowskiej — Maryasz Tokarczyk opatrzył krzyżykiem i podpisem kwitację 20 zł dla Mikołaja Biegaja (#516). Obdukcje Potyrnych przeciw Jardzykom oraz Jakuba Kucharza przeciw Janowi Kowalikowi poprzedziły wyrok w sprawie młynarza Stanisława Brzesia z Wojciechem Kozą (#517–#518).</p>
          <p>Doniosłym aktem dyscyplinarnym była inkwizycja i dekret na rzecz Wawrzyńca Lisowskiego przeciw Antoniemu Mrozowskiemu i Wojciechowi, synowi wójta Kaspra Frankiewicza, skazanym na 3 zł grzywny i 4 dni więzienia (#518). Całość tej części zwieńczyło uroczyste przekazanie rezydencji burmistrzowskiej przez ustępującego Adama Wilczyńskiego nowemu prezydentowi Wawrzyńcowi Pilaszkowiczowi (#519).</p>
        </article>
        <article id="rozdzial-84" class="chapter-card">
          <h3>Rozdział LXXXIV. Podwody wojskowe do Stróży, obdukcja przeciw dzierżawcy gorayskiemu i sprawa żyda winiarza (1727 r., #520–#525)</h3>
          <p>Ostatnie karty Partii 21 (<code>fol. 255v–257v</code>) rzucają światło na relacje miasta z otoczeniem szlacheckim i wojskowym jesienią 1727 r. Jędrzej Miły wniósł obdukcję przeciw dzierżawcy gorayskiemu Panu Godowskiemu (22 X 1727, #520), a świadkowie Stanisław Relianek, Stanisław Biegaj, Łukasz Wójcik i Wojciech Koza poświadczyli wyzwiska Marcinowej Kępiny wobec Marcina Wardęgi (#521).</p>
          <p>Serię gwałtownych zajść przy podwodzie kucharzy do Stróży dokumentują relacja Marcina Cwieki, Łukasza Gorzycy i pisarza Wawrzyńca Pilaszkiewicza oraz inkwizycja prezydenta Pilaszkowicza z zeznaniem Bartosza Zdyba o napaści wojskowych (#522–#524). Partię zamykają wyroki Maryanki Szymonowej przeciw Wojciechowi Grządce o sukmanę z Wielkiego Czwartku oraz Ozyjasza Moszkowicza przeciw Tomaszowi Tyrawskiemu o wywiezienie żyda winiarza i straty w zbożu wycenione na 166 zł (#525).</p>
        </article>
        <article id="rozdzial-85" class="chapter-card">
          <h3>Rozdział LXXXV. Waga browarna na ratuszu, majątek i konflikty w cechu szewskim pod koniec 1727 r. (#526–#532)</h3>
          <p>Otwarcie Partii 22 (<code>fol. 258r–261r</code>) zamyka rok 1727 bogatym zestawem źródeł materialnych i cechowych. Na #526 zapisano dokładną wagę naczyń browarnych i kotłów piwnych na Ratuszu (bania stara 32½ funta, nowa 98 funtów, kocioł stary 139 funtów, odgorzony bez obręczy 96 funtów, nowy 64½ funta) oraz manifestację Ozyjasza Moszkowicza przeciw Tomaszowi Tyrawskiemu o 166 zł z dekretu i intromisję chałupy przy Babie dla Szymona Dudkowicza i Zofii Laszkowskiej za 95 zł.</p>
          <p>Na #527–#530 dominują sprawy majątkowe (intromisja niwki Kraskiej dla Benedykta i Maryanny Świątkowskich za 90 zł, ogrodu Berauskiego dla Andrzeja i Łucji Pełków za 40 zł) oraz ostry konflikt wewnątrz cechu szewskiego. Mikołaj Okuń (ławnik i starszy cechmistrz) wraz z podcechmistrzem Janem Potokowiczem pobili braci cechowych Wawrzyńca Lisowskiego, Jana Bogurę, Piotra Potokowicza, Stanisława Kidacza i Michała Posoniaka, co zakończyło się komplanacją (#529–#530: 6 zł na świecę i oliwę, tydzień więzienia dla cechmistrzów, wadium 20 grzywien). Sekwencję zamykają zeznania Pawła Rymarczyka i Marcina Zdyba o napadzie pocztowego Grześka z szablą na Wawrzyńca Rymarczyka (#531–#532).</p>
        </article>
        <article id="rozdzial-86" class="chapter-card">
          <h3>Rozdział LXXXVI. Rok 1728: spór Szymona Frankiewicza ze Stanisławem Reliankiem i przekazanie prezydencji Adamowi Wilczyńskiemu (#533–#538)</h3>
          <p>Od <code>fol. 261v</code> (#533, po Trzech Królach 1728 r.) księga wchodzi w rok 1728, otwarty gwałtownym starciem w gospodzie u Żyda Jakuba Łyski między prezydentem Szymonem Frankiewiczem a Stanisławem Reliankiem. Obie strony wniosły protestacje, repliki i obdukcje ran (#533, #535–#536), a Jakub Łysko pomówił dodatkowo ojca Relianka o podbieranie worków i palenie ze świecami w młynie oraz stodole — od czego sąd oczyścił Relianka przysięgą, skazując Łyskę na 12 grzywien, 4 zł dla Bractwa Różańcowego i tydzień więzienia (#538–#539).</p>
          <p>Kluczową cezurą ustrojową początku roku jest zapiska na dole <code>fol. 263r</code> (#536): <em>«Dnia 24 Stycznia 1728 Odebrał Prezydencyą Sław. Adam Wilczyński od Sław. Szymona Frankiewicza»</em>. Obok spraw dyscyplinarnych (dekret podstarościego Jana Iwaśnickiego przeciw Jakubowi Trojczakowi o las grabowy, #534) na kartach #537–#538 odnotowano szereg ugod i dylacji majątkowych (Jan Rodzonek, Maryanka, Juda Lejmanowicz, Kazimierz Tokarczyk).</p>
        </article>
        <article id="rozdzial-87" class="chapter-card">
          <h3>Rozdział LXXXVII. Bójka na stypie u Maryanki, sprawa przeciw starszym cechu szewskiego i cennik śródpostny (#539–#546)</h3>
          <p>Karty <code>fol. 264v–268r</code> (częściowo ukruszone przy dolnym grzbiecie na #539–#541) przynoszą obszerną dokumentację zeznań świadków (Jan Jaconiak z Suchyni, Jan Gołos, Andrzej Rzepka, Wawrzyniec Bartnik, Jan Chrusielik) w sprawie bójki wybuchłej na stypie po pogrzebie u Maryanki między Mikołajem Grymkiem, Piotrem Potokowiczem, Kazimierzem Stachowiczem, Kazimierzem Rokitą i Wojciechem Michockim (#541–#544). Sprawa doprowadziła do dekretu z udziałem cechmistrza Michała Żmindy (#544), nakazującego Grymkowi przysięgę oczyszczającą wobec urzędu i Administratora.</p>
          <p>Na #545–#546 zapisano taksę sukna niebieskiego na żyda Mendla (9 zł 10 gr), obdukcję wdowy Gabryelowej przeciw Janowi Kotlarzowi, skazanie Augustyna Piotrowczyka za zniewagę burmistrza Adama Wilczyńskiego (6 grzywien i 3 dni więzienia, #546), donację ogrodu Cwiklińskiego na Podlesiu przez Mikołajową Okoniową córce Maryannie i zięciowi Józefowi Pilaszkiewiczowi oraz urzędową taksę zboża «Śródpostny Targ Zboża Różnego» (1728 r.).</p>
        </article>
        <article id="rozdzial-88" class="chapter-card">
          <h3>Rozdział LXXXVIII. Intromisje gruntowe po Wielkanocy 1728 r. i nocna pogoń za koniem Mariana Rzeczyckiego (#547–#550)</h3>
          <p>Ostatnie skany Partii 22 (<code>fol. 268v–270r</code>) obejmują wiosenne posiedzenia sądu wójtowsko-ławniczego po Wielkanocy 1728 r. Na #547 odnotowano wyrok na Jana Jardzyka za bójkę u Rochli z Augustynem Piotrowczykiem oraz inkwizycję Leyby Zerekowicza czapnika z zeznaniem Marcina Kępy o napaści przy okiennicy. Na #548 Matyjasz Koszykowicz i Maryanna Wołokówna sprzedali grunty Andrzejowi Sadowskiemu i Helenie z Tyrawskich (14 zł) oraz Janowi Potokowiczowi i Jadwidze Gizynczance (32 zł) w obecności burmistrzów Adama Wilczyńskiego i Matyjasza Kozyńskiego oraz pisarza Jana Chrzanowskiego.</p>
          <p>Partię zamyka niezwykle barwna sprawa szlachetnego Mariana Rzeczyckiego przeciw Stanisławowi Reliankowi i Stanisławowi Pyzkowi (#549–#550) o konia z kulbaką zaginionego podczas jarmarku w Kraśniku. Relacja odtwarza nocne kołatanie nieznajomego chłopa w białej sukni i czerwonej czapce, pogoń przez rzekę, Budzyń i Rzeczyce, odnalezienie konia u Adama Korza, nocleg w gospodzie Żyżków i wyrok nakazujący Reliankowi z żoną oraz Pyzkowi przysięgę co do braku kulbaki.</p>
        </article>
        <article id="rozdzial-89" class="chapter-card">
          <h3>Rozdział LXXXIX. Rozliczenia zbożowe, testament ustny Stanisława Wiatrka i komplanacje lata 1728 r. (#551–#556)</h3>
          <p>Początek Partii 23 (<code>fol. 270v–273r</code>) obejmuje sprawy majątkowe i rodzinne z wiosny i lata 1728 r. Po dokończeniu dekretu Mariana Rzeczyckiego sąd rozstrzygnął spory Matyjasza Kruczka z Matyjaszem Latosiewiczem (5 zł 23 gr) i Leybą Herszkowiczem (ugoda o 2 korce i 2 ćwierci żyta, #551–#552). Na #552 odnotowano przysięgę żyda Moszka Jakubowicza (z dwoma innymi Żydami i dwoma mieszczanami) na 30 tynfów zaginionych w Urzędowie, potwierdzoną jego własnoręcznym podpisem.</p>
          <p>Cennym źródłem obyczajowym jest zeznanie Szymona Wiatrka (#554) o przedśmiertnym testamencie jego brata Stanisława (zapis wozu młodszemu bratu Pawłowi oraz rozliczenie z teściem Wojciechem Jardzykiem na 25 zł i 1,5 korca grochu z tatarką) oraz intromisja kwatery kupionej przez Wojciecha Kozę od Maryanny Jardzykówny za 26 zł. Całość dopełnia komplanacja z 15 VI 1728 w domu prezydenta Adama Potokowicza między Bartoszem Medalem a Pawłem Rymarczykiem o 60 zł długu po Marcinie Rymarczyku (#555) i oskarżenia o czarownicę w gospodzie u Jakuba (#556).</p>
        </article>
        <article id="rozdzial-90" class="chapter-card">
          <h3>Rozdział XC. Wizja na Błoniu, sprawa Faita Joskowicza oraz elekcja prezydenta i szafarzy pogłównego (1728 r., #557–#561)</h3>
          <p>Na kartach <code>fol. 273v–275v</code> sąd przeprowadził wizję gruntową na Błoniu alias wygonie w sprawie Wojciecha Kawki w obecności wójta Kaspra Frankiewicza, burmistrzów Adama Potokowicza i Adama Wilczyńskiego, ławników Jana Grymuzy i Andrzeja Zdyba oraz pisarza Jana Chrzanowskiego (#557). Wpis #558 ukazuje napięcia w cechu szewskim (protestacja prezydenta Adama Potokowicza w obronie syna Jana cechmistrza przeciw Kazimierzowi Stachowiczowi i Szymonowi Dudkowi) oraz skazanie Antoniego Chudego za pomówienie kupca Kazimierza Sokorskiego (wadium 14 grzywien i degradacja z kupiectwa).</p>
          <p>Wyjątkowy charakter ma manifestacja krawca Faita Joskowicza przeciw własnemu synowi Złotnikowi (#560) o pobicie ojca i przywiezienie listu libertacyjnego od starszych lubelskich do synagogi kraśnickiej. Z kolei 23 sierpnia 1728 r. (#561) odnotowano zmianę na urzędzie prezydenckim: <em>«odebrał Sławetny Pan Adam Wilczyński Prezydencyą od Sławetnego P. Adama Potokowicza»</em> oraz wybrano szafarzy pogłównego jesiennego (radnego Jana Potokowicza i ławnika Marcina Stachowicza).</p>
        </article>
        <article id="rozdzial-91" class="chapter-card">
          <h3>Rozdział XCI. Spory cechowe kotlarza Wróblewskiego, transakcje za Bramą Lubelską i dublet mikrofilmowy fol. 279r (#562–#570)</h3>
          <p>Jesień 1728 r. (<code>fol. 276r–279v</code>) przynosi głośny proces o ukradzioną świnię Kazimierza Kaźmierskiego z żoną Judytą i Kazimierzową Pielaszkiewiczową przeciw Janowi Jardzykowi (#562–#565), połączony z wizją szkody w tatarce oszacowaną na 40 snopów (#565), a także protestację kotlarza Franciszka Wróblewskiego przeciw cechmistrzowi kowalskiemu Janowi Potokowiczowi o zniewagę i zarzut, że jest niewyzwolonym chłopcem (#564).</p>
          <p>Na <code>fol. 278r–279r</code> (#566–#568) wpisano dwie ważne transakcje nieruchomości za Bramą Lubelską przy kościółku św. Ducha: sprzedaż domu z ogrodem przez wdowca Jana Rodzica Piotrowi Potokowiczowi i Jadwidze Wołokównie za 200 zł oraz donację domu przez ławnika Jana Grymuzę i Ewę zięciowi Kazimierzowi Stachowiczowi i córce Ewie Grymuzównie. Kodykologicznie skan #569 stanowi dublet mikrofilmowy karty <code>fol. 279r</code> ze skanu #568.</p>
        </article>
        <article id="rozdzial-92" class="chapter-card">
          <h3>Rozdział XCII. Schyłek 1728 r. i przeskok chronologiczny księgi do grudnia 1731 r. (#571–#575)</h3>
          <p>Końcowa partia skanów z 1728 r. (<code>fol. 280r–280v</code>, #571–#572) dokumentuje bójkę u Łukasza Wójcika z Tomaszem Gołębiem, taksę spódnicy granatowej przez cechmistrza krawieckiego Szymona Hankiewicza oraz komplanację z własnoręcznymi krzyżykami Jędrzeja i Zofii Pcionów z przedmieścia lubelskiego zawartą z doktorem zamojskim Ozyjaszem Moszkowiczem (#572).</p>
          <p>Na karcie <code>fol. 281r</code> (#573) następuje wyraźny przeskok chronologiczny księgi o trzy lata — z grudnia 1728 r. bezpośrednio do grudnia 1731 r. (<em>1731. Feria 4ta post Festum S. Andreae Apostoli 1731</em>). Pierwsze wpisy z 1731 r. dotyczą spalonej chałupy i intromisji Maryanny Potorskiej (wdowy po Sebestyjanie Turczyńskim) przeciw Franciszkowi Potokowiczowi o 40 zł (#573), procesu sukcesyjnego Augustyna Piotrowczyka z Kazimierzem Łysakiem (#574–#575) oraz sporu cechmistrza kowalskiego Michała Grymuzy z Mikołajem Okuniem (#575).</p>
        </article>
        <article id="rozdzial-93" class="chapter-card">
          <h3>Rozdział XCIII. Spory o ławki w synagodze, pokuta kościelna Tomasza Tyrawskiego i zalana piwnica (koniec 1731 r., #576–#582)</h3>
          <p>Otwarcie Partii 24 (<code>fol. 282v–285v</code>) ukazuje gęstą mozaikę spraw obyczajowych, wyznaniowych i dyscyplinarnych z grudnia 1731 r. Na #576–#577 Rochla Ayzykowiczowa spierała się z Sarą Wigdorowiczową oraz jej zięciem arendarzem Herszynem Bryniowiczem o dwie ławki w synagodze męskiej i białogłowskiej (wcześniej sprzedane za 180 zł Lewkowi Białemu). Wpis #578 przynosi rzadki wyrok o charakterze pokutno-kościelnym: Tomasz Tyrawski za bicie żony i znieważenie obrazu Bożego został skazany na oddanie pół kamienia łoju przed Wielki Ołtarz, leżenie w kapie przez pięć niedziel, 6 zł grzywny i 3 dni więzienia; na tej samej karcie Wojciech Piotrowczyk, Szymon Młynarczyk i Bartosz Rzadkowski poręczyli krzyżykami za Wawrzyńca Kozę o 20 tynfów.</p>
          <p>Na #579–#580 Piotr Potokowicz zaskarżył Adama Posoniackiego o rzucenie szklanką w rycerskiej izbie u Maryanki, na #581 Błażej Kamieński ze Strusiewicz dochodził krowy przy udziale świadectwa od Księdza Prałata Kanonika Zamoyskiego, a na #582 wdowa Niewierna Łochowa wniosła wizję o zalanie nowo wymurowanej piwnicy przez zaniedbaną chałupę Balcerowej Kaźmierskiej.</p>
        </article>
        <article id="rozdzial-94" class="chapter-card">
          <h3>Rozdział XCIV. Początek 1732 r.: zatarg rabina z syndykiem, zerwane zaręczyny Słomkowskiego i Towarzystwo Skarbowe (#583–#588)</h3>
          <p>Od <code>fol. 286r</code> (#583) księga przechodzi w rok 1732 (przy czym dolna część #583 zawiera jeszcze wpisy z końca 1731 r., w tym egzekucję na Wawrzyńcu Kozie 126 zł 20 gr za kotły skradzione przez syna w Janowie, spłaconą 16 zł gotówką i 6 sztukami bydła za 110 zł na #584). Na #585 starszy rabin Wigdor Leybusiowicz wniósł protestację przeciw starszemu syndykowi synagogi kraśnickiej Majerowi o napaść na rynku i utratę 8 talarów bitych.</p>
          <p>Szczegółowy wgląd w obyczajowość przedślubną daje sprawa Kazimierza Słomkowskiego przeciw Janowi Zdybowi i jego zięciowi Wojciechowi Wilczyńskiemu o zerwanie słowa małżeńskiego z Anną Zdybówną, zakończona ugodą na 24 zł i podpisem z krzyżykiem Słomkowskiego (#584–#586). Na #587–#588 sąd skazał Wawrzyńca i Krzysztofa Nowaczków za bójkę z Towarzystwem Skarbu Solnego J.K.M., a Mosiek Chomiowicz i Chaja Nachymowiczówna sprzedali dom Mośkowi Eliaszowiczowi i Sianie Nachymowiczównie za 450 zł.</p>
        </article>
        <article id="rozdzial-95" class="chapter-card">
          <h3>Rozdział XCV. Dublet fol. 289r, surowy wyrok za zniewagę sądu i apelacje żydowskie (#589–#594)</h3>
          <p>Karty <code>fol. 289r–291r</code> (przy czym #590 stanowi dublet mikrofilmowy karty <code>fol. 289r</code> ze skanu #589) przynoszą jeden z najsurowszych wyroków dyscyplinarnych w woluminie. W sporze Jana Małborskiego przeciw wdowie Janowej Chudzikowej sąd uznał, że Chudzikowa i jej siostra Zofia bezprawnie pozywały do Lublina i publicznie znieważyły urząd miejski słowami <em>«Chłopi skurwysyny będą Sędziami»</em> — za co skazano Chudzikową na 3 dni więzienia i 100 plag rózgami (#591).</p>
          <p>Równocześnie odnotowano konflikt Leszka Abramowicza z Mendlem Abramowiczem o pobicie na rynku i wyrwanie pejsa (#593), zlecenie pisarzowi Andrzejowi Sadowskiemu z rozkazu Pana Administratora o wstrzymanie pisma starszych synagogi dla Zelmana Żyda lubelskiego aż do rozprawy komisarskiej (#593–#594), oraz proces Leybusia Ayzykowicza przeciw Matyjaszowi Strudze o żyto i owies (#592, #594).</p>
        </article>
        <article id="rozdzial-96" class="chapter-card">
          <h3>Rozdział XCVI. Bójka pisarza Sadowskiego z Gołantem, winiarnia Ozyjasza i spór o dziedziczenie ławek (#595–#600)</h3>
          <p>Zamykające Partię 24 karty <code>fol. 291v–294r</code> ukazują napięcia personalne wewnątrz kancelarii i w środowisku kupieckim w lutym 1732 r. Wojciech Gołant wniósł obdukcję rany głowy zadanej laską przez pisarza przysięgłego Andrzeja Sadowskiego (#595), podczas gdy świadek Stanisław Dębek zeznał, że to Gołant wyzwał Sadowskiego od złodziei w domu Wojciecha Jasiewicza i rzucił nim o podłogę (#598); sąd nakazał Sadowskiemu opatrzyć i przeprosić Gołanta, zostawiając sprawę o zniewagę na drodze prawa (#599).</p>
          <p>Ponadto Maryasz Struga zeznał w inkwizycji Tomasza Tyrawskiego o zakupie winiarni od Ozyjasza i Rochli wraz z 55 korcami żyta i 6 korcami słodu (#597), Juda Berkowicz protestował przeciw rodzicom i szwagrowi o dwie ławki w synagodze i ochronę przed długami ojcowskimi (#599), a Balcerowa Kaźmierska i Kazimierzowa Solicka uzyskały wyrok skazujący pijaną Kazimierzową Pilaszkiewiczową za rzucanie garncem i ćwiercią (#600).</p>
        </article>
        <article id="rozdzial-97" class="chapter-card">
          <h3>Rozdział XCVII. Kwitacja Tyrawskiego, zrzeczenie Mendla Abramowicza i śródpostna taksa zbóż 1732 r. (#601–#607)</h3>
          <p>Otwarcie Partii 25 (<code>fol. 294v–297r</code>) rozpoczyna kwitacja z własnoręcznym podpisem Tomasza Tyrawskiego dla Ozyjasza Moszkowicza na 62 zł 15 gr oraz akt zrzeczenia się Mendla Abramowicza na rzecz braci Dawida i Jankla oraz szwagra Zelika, opatrzony podpisem hebrajskim (#601, #603; przy czym skan #602 jest dubletem mikrofilmowym karty <code>fol. 294v</code>).</p>
          <p>Na #603–#605 toczyły się spory Antoniego i Anny Nowackich z młynarzem Stanisławem Wilczyńskim (rany zadane nożem w palec) oraz Mikołaja Nowaczka z Wawrzyńcem Drąsiem o zgnojenie żyta. Na <code>fol. 296v</code> (#606) wpisano urzędową taksę <em>«Targ Śrzodopostny każdego Zboża miarą Lubelską»</em> z Niedzieli Laetare 1732 r. (pszenica 9 zł, żyto 6 zł, groch 8 zł, jęczmień 4 zł, tatarka 4 zł 10 gr, owies 2 zł 10 gr) oraz dylacje Stanisława Wolańczyka i Tomasza Trojczaka (#606–#607).</p>
        </article>
        <article id="rozdzial-98" class="chapter-card">
          <h3>Rozdział XCVIII. Dublet fol. 297v, interwencja ekonoma Samuela Wierzbowskiego i intromisja cechu kuśnierskiego (#608–#615)</h3>
          <p>Kolejna sekwencja (<code>fol. 297v–300v</code>, z dubletem mikrofilmowym <code>fol. 297v</code> na #608–#609) ukazuje intensywną działalność sądu wiosną 1732 r. Na #610 Kazimierz Barankowicz i Agnieszka Czorówna sprzedali niwkę szafrankowską Grzegorzowi Rzepce i Małgorzacie Zdybiównie za 20 zł, a na #611–#612 wdowa Niewierna Maryanka dochodziła szeregu wierzytelności (od Michała Grymuzy, sukcesorów Kazimierza Solickiego, Mikołaja Skangi i Andrzeja Zdybiowicza).</p>
          <p>Wpis #612–#613 dokumentuje protestację Esterki Boruchowej przeciw pasierbowi Leybusiowi Boruchowiczowi o złamanie dekretu ekonoma generalnego Ordynacji Zamojskiej Samuela Wierzbowskiego ze Szczebrzeszyna. Z kolei na #613 Michał i Jadwiga Posoniakowie otrzymali ogródek pod łaźnią żydowską, a na #614–#615 cech kuśnierski (z wójtem Wawrzyńcem Pilaszkiewiczem na czele) uzyskał intromisję na niwkę Pajczowską z tytułu 50 zł legowanych przez Wojciecha Łozę.</p>
        </article>
        <article id="rozdzial-99" class="chapter-card">
          <h3>Rozdział XCIX. Spory jarmarczne rzemieślników, rozliczenia Szymona Marszałka i święto św. Jana Nepomucena (#616–#620)</h3>
          <p>Na kartach <code>fol. 301r–303r</code> Benedykt Świątkowski rozliczał długi i przemyta z burmistrzem Szymonem Marszałkiem (m.in. 44 zł i 49 zł dla Pana Janickiego, #616). Wpis #618 przynosi wyjątkowy dekret jarmarczny z udziałem przyjezdnych rzemieślników — Jędrzeja Leśniowskiego z Radomyśla [lub Radomia] z synem Mateuszem oraz Józefa Okrasińskiego z Urzędowa — nakazujący zgodę przy półgarcu gorzałki i ofierze na Mszę Świętą pod wadium 15 grzywien na wszystkich jarmarkach i odpustach.</p>
          <p>Tę samą kartę zdobi nagłówek sesji z dnia św. Jana Nepomucena 1732 r. (#618). Sekwencję zamykają wyroki w sprawach Szymona Tokarskiego przeciw Kazimierzowi Pilaszkiewiczowi (#619), Stanisława Relianka przeciw Wojciechowi Jardzykowi o 30 snopów żyta oraz intromisja ogródka Pańskiego przy murze miejskim dla Hercka Eliaszowicza i Basi Lewkowiczówny za 15 zł (#620).</p>
        </article>
        <article id="rozdzial-100" class="chapter-card">
          <h3>Rozdział C. Nadanie winiarni bez wpisu w księgach wieczystych, kradzież wołu wojewodzińskiego i intromisja z rozkazu Samuela Wierzbowskiego (#621–#625)</h3>
          <p>Kończące Partię 25 karty (<code>fol. 303v–305v</code>, maj 1732 r.) zawierają bezcenne świadectwa funkcjonowania kancelarii i gospodarki miejskiej. Na #621 urząd nadał wieczyście Ickowi Mendlowiczowi i Hodyce Jarosławskiej winiarnię za furtką przy łaźni żydowskiej po Icku Jarosławskim, ponieważ mimo kwerendy w kilku księgach wieczystych nie odnaleziono wcześniejszego zapisu. Na #622 Pinkwas i Maryanka oskarżyli młynarza Stanisława Wilka i Marcina Chudzika o słód i gorzałkę.</p>
          <p>Wyjątkowe znaczenie ma inkwizycja z instancji pisarza urzędowskiego Marcina Golińskiego (#623) w sprawie zabłąkanego wołu ze stada Wojewody Kijowskiego, sprzedanego przez Jana Rodzonka i Wojciecha Jardzyka Żydowi Abramkowi. Partię wieńczy intromisja domu Eliasza Moszkowicza i Chany Ickówny za 240 zł (#625), do którego na mocy rozkazu dziedzica i ekonoma generalnego Samuela Wierzbowskiego przydano kawałek placu przy domu Chaima Ickowicza.</p>
        </article>
        <article id="rozdzial-101" class="chapter-card">
          <h3>Rozdział CI. Pożar miasta przed 1732 r., proces kryminalny z Suchyni i uszkodzenia kart (#626–#633)</h3>
          <p>Otwarcie Partii 26 (<code>fol. 306r–309v</code>) dokumentuje rozprawy z końca maja i czerwca 1732 r. Obok spraw majątkowych i sąsiedzkich (Marcin Cwieka z Janem Barankowiczem o 12 zł, #626; Paweł Wiatrek z Marcinową Wardężyną, #626–#627) w rezygnacji Jędrzeja Jankowicza i Magdaleny Śmigurówny na rzecz Moszka Gorayskiego i Rochli Zelikówny za 200 zł odnotowano ważną wzmiankę o wcześniejszym pożarze miasta (<em>«podczas Miasta Spalenia się zgorzała»</em>, #627).</p>
          <p>Wyjątkowy charakter ma proces kryminalno-obyczajowy z Suchyni (#629, <code>fol. 307v</code>) z dobrowolnym wyznaniem Jana Muszki i jego stryjecznej siostry Maryny Smoczkówny, a także bójka z dobyciem szabli i poderznięciem palca pocztowemu J.M.P. Rotmistrza przez Maryasza Taraszka (#629–#631). Kodykologicznie karty <code>fol. 307v–309v</code> (#629–#633) posiadają znaczne ubytki papieru przy krawędziach.</p>
        </article>
        <article id="rozdzial-102" class="chapter-card">
          <h3>Rozdział CII. Przeskok chronologiczny 1732 → 1733 oraz spory sąsiedzkie jesieni 1733 r. (#634–#641)</h3>
          <p>Na karcie <code>fol. 310r</code> (#634) po zakończeniu dylacji z 1732 r. (Stanisław Mendalka z Walentym Tokarczykiem) następuje wyraźny przeskok chronologiczny księgi bezpośrednio do listopada 1733 r. (<em>Feria 2da ante Festum Sancti Martini Episcopi 1733</em>). Od tego miejsca (#634–#641) dominują dwa rozbudowane procesy sąsiedzkie.</p>
          <p>Pierwszy toczył się między Augustynem Piotrowczykiem a Stanisławem Reliankiem i Stanisławem Pyzikiem o dwukrotne zawleczenie zdechłej świni na podwórze Piotrowczyka, pobicie w sadzie księżym i oskarżenie o kradzież snopków (#634–#641). Drugi dotyczył bójki na weselu po wybijaniu drzwi przez Janową Małborską u Maryasza Latosiewicza, zakończonej skazaniem Marcina Latosiewicza za uderzenie kijem Jana Małborskiego oraz obowiązkiem przeproszenia Antoniego Pilaszkiewicza (#637–#641).</p>
        </article>
        <article id="rozdzial-103" class="chapter-card">
          <h3>Rozdział CIII. Wojna o sukcesję polską w gospodzie u Rochli, spory o chusty i ławkę u wody (grudzień 1733 r., #642–#647)</h3>
          <p>Grudniowe sesje 1733 r. (<code>fol. 314r–316v</code>) przynoszą niezwykłe echo wielkiej polityki europejskiej w Kraśniku. Wpis #646 dokumentuje protestację burmistrza Szymona Frankiewicza przeciw Janowi Fissierowi kotlarzowi (potwierdzoną przez świadka Pawła Wilkosia z Biłgoraja), który w gospodzie u Rochli krytykował zaciąg załogi przez Wilczyńskiego i Pilaszkiewicza oraz mówił o marszu króla Fryderyka na koronację do Krakowa w trzydzieści tysięcy i przekupstwie panów polskich między Fryderykiem a Leszczyńskim.</p>
          <p>Ponadto na #642–#647 odnotowano proces Łukasza Wójcika z braćmi Mikołajem i Pawłem Biegajczykami o wieprza i bójkę, sprawę Mikołaja Przepada i Adama Posoniackiego przeciw Grzegorzowi Rzepce o kradzież chust z apelacją do Sądu Radzieckiego (#644–#645), skargę Ozyjowej przeciw Jędrzejowej Jankowiczowej (#645) oraz dekret Bartosza Zdyba o zrzucenie córki z ławki u studni (#647).</p>
        </article>
        <article id="rozdzial-104" class="chapter-card">
          <h3>Rozdział CIV. Początek 1734 r. i dziesięcioletni audyt rachunków cechu szewskiego (#648–#650)</h3>
          <p>Na karcie <code>fol. 317r</code> (#648) księga przechodzi z Bożego Narodzenia 1733 r. w styczeń 1734 r. (<em>Feria 4ta post Dominicam 1mam Epiphaniae 1734to</em>). Pierwszy wyrok nowego roku dotyczył wybicia okien w mróz w domu Żyda Józefa Chaimowicza i Rochy Jakubowiczowej przez sześciu czeladników i mieszczan (skazanych na 6 zł na naprawę okien, 3 zł sądowi i po 1 zł 15 gr od osoby, #648–#649).</p>
          <p>Kluczowym aktem ustrojowo-cechowym zamykającym Partię 26 jest manifestacja i dekret byłego cechmistrza szewskiego Michała Grymuzy przeciw dawnemu i obecnemu cechmistrzowi Mikołajowi Okuniowi (#649–#650). Podczas gdy Grymuza przedstawił deputowanym miejskim rejestry percept (94 zł 10 gr) i expens (94 zł 9 gr), Okuń nie okazał rachunków za 9,5–10 lat, za co sąd ukarał go kosztami i grzywnami dla Grymuzy oraz podcechmistrza Stanisława Kidackiego (#650).</p>
        </article>
        <article id="rozdzial-105" class="chapter-card">
          <h3>Rozdział CV. Spory w cechu szewskim, proces burmistrza Zdybiowicza i młyny w 1734 r. (#651–#657)</h3>
          <p>Otwarcie Partii 27 (<code>fol. 318v–321v</code>) zamyka rozrachunki cechu szewskiego z 1734 r. (#651) oraz dokumentuje ostre konflikty wewnątrzcechowe i miejskie. W marcu 1734 r. doszło do bójki u cechmistrza Mikołaja Okunia o 20 zł superaty cechu szewskiego z udziałem Kazimierza i Sebastyana Stachowiczów oraz Michała Grymuzy (#655–#657), zakończonej apelacją Okunia do Trybunału Zamojskiego (#657).</p>
          <p>Równocześnie w procesie przed sądem wójtowsko-ławniczym i złożonym (#652–#654) Sebastyan Bartoszek został skazany za publiczne znieważenie burmistrza Andrzeja Zdybiowicza na gospodzie na łącznie 10 grzywien (po 2 dla kaplicy Matki Bożej Różańcowej, dworu, aktora, strony i sądu), tydzień więzienia i przeprosiny. W 1734 r. odnotowano też zeznania o wywozie zboża ze młyna i fasowaniu skropionej pszenicy Rubinkowego Syna z udziałem organisty Ignacego Stefanowskiego (#651–#652).</p>
        </article>
        <article id="rozdzial-106" class="chapter-card">
          <h3>Rozdział CVI. Przeskok chronologiczny 1734 → 1736, inwentarz chałupy i taksy zboża (#657–#665)</h3>
          <p>Na karcie <code>fol. 321v</code> (#657) księga przeskakuje bezpośrednio z sesji 1734 r. do Nowego Roku 1736 r. (<em>Feria Sexta ante Dominicam Novi Anni Proxima 1736</em>). Zima i wiosna 1736 r. przynoszą bogaty zestaw spraw majątkowych i gospodarczych: wyroki o długi i skóry (Jakub Gorajski vs. Szymon Dudek na 18 zł, Izrael Sruga vs. Piotr Poskowicz, Tomasz Giziński i Agnieszka Stachowiczowa vs. Antoni Szulciński), a także intromisje niwki Kopcowskiej na Podlesiu za 100 zł (#659) i połowy niwki Fokowskiej za 85 zł (#662).</p>
          <p>Wyjątkową wartość dla historii kultury materialnej ma szczegółowy inwentarz chałupy zmarłych Pawła Chrzanowskiego i Reiny Koziolanki oddanej Wojciechowi Wilczyńskiemu (#660: drzwi na biegunie drewnianym z wrzeciądzem, kuchenka, komora, piec kaflowy i chlebowy, szybki w oknach). Na #661 i #665 wpisano oficjalne notowania cen zboża miary lubelskiej na targu śródpostnym i świątecznym 1736 r. (pszenica ozima od 12 do 15 zł, żyto 10 zł).</p>
        </article>
        <article id="rozdzial-107" class="chapter-card">
          <h3>Rozdział CVII. Procesy o kradzieże, sygnatura hebrajska syndyka i spory rzemieślnicze wiosny 1736 r. (#662–#669)</h3>
          <p>Wiosenne i wczesnoletnie sesje 1736 r. (<code>fol. 324r–327v</code>) ujawniają szerokie tło społeczne przestępczości i obrotu zastawami: chłopiec Wojciech Chrzanowski alias Planeta z Wilkołaza zeznał pod karą rózg o kradzieżach ojca w Wiśniarni, Urzędowie i Bychawie (#662–#663), a zrabowane żupany srebrnohaftkowe i tales taksowano i oddano pod dozór Majera Sendyka synagogi kraśnickiej, który pokwitował odbiór własnoręcznym podpisem hebrajskim (#663–#664).</p>
          <p>Odnotowano również protestację sługi proboszcza Franciszka Kwaterowskiego przeciw Maciejowi Latoszowiczowi o pomówienie podstarościego Samuela Sowińskiego o sprzedaż księżego zboża Żydom (#664–#665), taksę spódnicy karmazynowej u Lejbusia Boruchowicza przez krawca Wulfa Jaskowicza (#666), wyrok o zabicie skradzionego przez wojska moskiewskie wołu w domu Wojciecha Grząbki (#666–#667) oraz sprawę kotlarza Jana Fissiera przeciw Benedyktowi Strzałkowskiemu o 4 sery (#668–#669).</p>
        </article>
        <article id="rozdzial-108" class="chapter-card">
          <h3>Rozdział CVIII. Elekcja w cechu szewskim, wyderkaf Bractwa Różańcowego i obrót posesjami żydowskimi latem 1736 r. (#669–#675)</h3>
          <p>Latem 1736 r. (<code>fol. 327v–330v</code>) nastąpiła zmiana władz w cechu szewskim: na żądanie ustępujących cechmistrzów Mikołaja Okunia i Stanisława Kidackiego obrano starszym cechmistrzem Adama Posoniackiego (#669–#670), co nie przerwało jednak ostrego sporu Kidackiego z Okuniem (#670–#671). W obrocie nieruchomościami żydowskimi odnotowano sprzedaż placu Czostkowiczowskiego blisko Bramy Lubelskiej przez Maryankę Szymonową wdowę za 240 zł Mośkowi Eliaszowiczowi i Hodyśce Wulwównie (#671) oraz sprzedaż domku ku Baszcie Babiej przez Mośka Jakubowicza i Słomę Markowi Izakowiczowi za 200 zł (#674).</p>
          <p>Ważnym dokumentem brackim jest protestacja Jakuba Kozaka z Urzędowa o 90 zł wyderkafu Bractwa Różańca Świętego zapisanego na domu Herszka Moszkowicza (#673), uzupełniona taksą szat zmarłej Marcinowej Stachowiczowej u Szapsy Lewkowicza (#672–#673). Ostatnie karty (#672, #674–#675) dokumentują wizje szkód rolnych (wieprzak, pszenica, proso) oraz gwałtowną bójkę między Kazimierzową Tokarczykową a Jakubową Młynarką Grzebienną.</p>
        </article>
        <article id="rozdzial-109" class="chapter-card">
          <h3>Rozdział CIX. Przemieszana składka 1733/1736 i jesienne procesy wójtowsko-radzieckie (#676–#681)</h3>
          <p>Otwarcie Partii 28 (<code>fol. 331r–333v</code>) ujawnia zaburzenie porządku chronologicznego składek księgi: po dokończeniu dekretu z września 1736 r. (#678–#679, spór Wawrzyńca Jarząbka z Janem Cwieką i Wojciechem Żbikowskim o proso oraz wizja szkody w owsie na Sławisku), karty <code>fol. 331r–331v</code> (#676–#677) pochodzą z października–listopada 1733 r., a od <code>fol. 333r</code> (#680) aż do końca partii (#700) następują zwarte akta z maja–czerwca 1733 roku.</p>
          <p>W aktach z jesieni i wiosny 1733 r. (#676–#681) odnotowano poręczenia za uwięzionego Marcina Kozę (przy udziale administratora klucza kraśnickiego Jana Borzęckiego i wójta Wawrzyńca Pilaszkiewicza), protestację Piotra Wolaka przeciw Bartoszowi Zdybowi o kradzież żyta ze stodoły, intromisję chlewka i ogródka Katarzyny Boroniówny pod Górą Lipską za 20 zł (#680–#681) oraz taksę żupana soledynowego i cyny u wdowy Łukaszewiczowej (#681).</p>
        </article>
        <article id="rozdzial-110" class="chapter-card">
          <h3>Rozdział CX. Bójka młynarza podmiejskiego z winiarzem w Bramie Kraśnickiej oraz spory sąsiedzkie (#682–#688)</h3>
          <p>Majowe sesje 1733 r. (<code>fol. 334r–337r</code>) przynoszą rozbudowany proces między młynarzem podmiejskim Stanisławem Wilczkiem a winiarzem Marcinem Latoszowiczem oraz Piotrową Poskowiczową o krwawą bójkę w Bramie Kraśnickiej i pod winiarnią (#682–#685). Obdukcje i zeznania sześciu świadków (m.in. Grzegorza Rycerza, Wojciecha Żakowskiego i Maryasza Frugi) doprowadziły do skazania Latoszowicza na 3 grzywny aktorowi, 3 grzywny sądowi i 3 dni więzienia, choć pijany skazany odmówił przeprosin przy świadkach (#685).</p>
          <p>Równolegle na #686–#688 wpisano dekret o najem stajka między Wojciechem Wilczyńskim a Janem Jazdzykiem, kłótnię o 2 grosze między Mikołajową Okuniową a Jędrzejową Jankowiczową, intromisję ogródka przy starym pastwisku dla Maryasza Frugi oraz obdukcję ciężko pobitego Pawła Postruchego (22 sińce po biciu kijem przez Bartosza Rzadkowskiego).</p>
        </article>
        <article id="rozdzial-111" class="chapter-card">
          <h3>Rozdział CXI. Jurysdykcja dworska nad stawami, spadek po Błażeju Kopycie i ślad wojsk moskiewskich (#689–#695)</h3>
          <p>Na kartach <code>fol. 337v–340v</code> (#689–#695) wyrok dworski surowo ukarał winiarza Szymona Rzeczyckiego (60 plag na rynku) oraz młynarza i pasierbów za nielegalny połów ryb w stawie dworskim pod miastem, grożąc recydywistom ciężkim więzieniem w Zamościu (#690–#691). W sprawach spadkowych zabezpieczono 10 zł z testamentu zmarłego Błażeja Kopyty dla małoletniego Jacka na stajku roli w niwce Kłopotowskiej (#689, #693).</p>
          <p>W dylacji Marcina Ruchalskiego (#692) Maryasz Kidacz zeznał o 20 zł ukrytych w szafie <em>«podczas Moskwy»</em>. Natomiast w sprawie obyczajowej sąd skazał młodziana Antoniego Petrykowskiego za trzyletnie życie z dziewką «na wiarę» bez ślubu na 5 grzywien i areszt, z którego poręczyli go m.in. cechmistrz Michał Grymuza i Franciszek Wietrzycki (#694–#695).</p>
        </article>
        <article id="rozdzial-112" class="chapter-card">
          <h3>Rozdział CXII. Proces syna syndyka Majera Sendyka, sprawa modliborska Jana Jazdzyka i łąki konwenckie (#695–#700)</h3>
          <p>Zamknięcie Partii 28 (<code>fol. 340v–343r</code>, czerwiec 1733 r.) zawiera dwa szczególnie głośne wyroki. Pierwszy (#695–#697) dotyczył pobicia katolika Piotra Wolaka w jego własnym sadzie przez syna syndyka żydowskiego Majera Sendyka: w obecności i za podpisem administratora klucza kraśnickiego Jana Borzęckiego sąd nałożył wysokie kary (6 grzywien do kaplicy Różańcowej, 10 stronie, po 5 zamkowi i sądowi oraz 3 dni więzienia).</p>
          <p>Drugi proces (#688–#689, #694–#695, #698–#699) toczył się między podskarbim brackim Stanisławem Kiliankiem a Janem Jazdzykiem o zniesławienie podczas jarmarku w Modliborzycach. Na mocy zaświadczenia klasztornego z Modliborzyc i pisemnego świadectwa szlachcica Jana Franciszka Lubego (towarzysza chorągwi wojewody lubelskiego) Jazdzyk został skazany na odwołanie słów pod ławą i 24 grzywny kary, podczas gdy ostatnie wpisy (#697–#700) rejestrują spór o łąkę księży kanoników regularnych za groblą grzebienną oraz zwrot znalezionych czerwonych złotych.</p>
        </article>
        <article id="rozdzial-113" class="chapter-card">
          <h3>Rozdział CXIII. Letnie spory 1733 r. i uniwersał Ordynata Zamoyskiego o hamerni w Sopocie (#701–#707)</h3>
          <p>Pierwsza część Partii 29 (<code>fol. 343v–346v</code>) domyka wstawioną składkę z lata 1733 r. Wpisano tu zeznania i wyrok w sprawie skaleczenia źrebca przez Józefa Zdyba (18 zł odszkodowania dla Franciszka Jazdzyka, #701), wizję kopaniny i zagrodzonej ścieżki po wodę do rzeki między Kazimierzem Tokarczykiem a Wojciechem Tokarzem (#702–#704), taksę zabitej świni Młynarki Grzebiennej przez Żydówkę Zaruchową pod Bramą Lubelską (10 zł, #704) oraz obdukcje Błażeja Ziarna ze Stróży i chłopca Bartosza Rzadkowskiego (#705–#706).</p>
          <p>Wyjątkową rangę ustrojowo-gospodarczą ma wpisana na <code>fol. 346v</code> (#707) kopia uniwersału Michała Zdzisława Zamoyskiego, Ordynata Zamoyskiego i wojewody smoleńskiego (danego w Zamku Zamojskim 24 czerwca 1733 r. za podpisem Karola Szariusza Gomolińskiego), który zakazywał mieszczanom i arendarzom dóbr ordynackich wożenia miedzi i kotłów do obcych hamerni pod rygorem konfiskaty na rzecz arendarza hamerni ordynackiej w Sopocie.</p>
        </article>
        <article id="rozdzial-114" class="chapter-card">
          <h3>Rozdział CXIV. Testamenty rodzinne, podziały majątkowe i wyderkaf przeora w 1734 r. (#708–#715)</h3>
          <p>Od karty <code>fol. 347r</code> (#708) wolumin przechodzi bezpośrednio z lipca 1733 r. do kwietnia 1734 r. (<em>post Festa Solennia Resurrectionis Christi 1734</em>). Dominują obszerne akty spadkowe i komplanacje: ugoda synów Tomasza Zdyba (Bartosz, Marcin, Józef, Jakub) o półłanek, olejarnię i stodołę za 80 zł (#708–#709), rozbudowana ugoda o niwkę Kępińską i ogród Macalowski z udziałem Adamowej Głowackiej i Jana Jazdzyka (#709–#710), kwitacja Katarzyny Kępionki na Zarzeczu (#711) oraz bardzo szczegółowy testament Bartosza Mendali i Katarzyny Ratajówny z Blinowa (#711–#713, 200 zł posagu, 50 zł dla wnuczki Katarzyny Ubaldzionki, podział ćwierci i zastrzeżenie podatków 1734 r.).</p>
          <p>Ponadto na #714–#715 odnotowano wyrok o grunt na Stawisku nadany konsensem ekonoma generalnego Samuela Wierzbowskiego oraz ugodę burmistrza Szymona Marszałka z przeorem konwentu kraśnickiego ks. Józefem Pałkowskim w sprawie wyderkafu od pierścionka zapisanego przez Kacpra Frankiewicza dla Matki Bożej Różańcowej.</p>
        </article>
        <article id="rozdzial-115" class="chapter-card">
          <h3>Rozdział CXV. Konflikty cechowe tkaczy i szewców oraz obrót nieruchomościami latem 1734 r. (#715–#721)</h3>
          <p>Majowo-lipcowe sesje 1734 r. (<code>fol. 350v–353v</code>) przynoszą gwałtowne spory wewnątrzcechowe i sąsiedzkie: najście i obelgi Maryasza Frugi wobec rodziny Jana Chodziejowskiego w jarmark św. Serwacego (#715–#716), awanturę podczas robienia świec między braćmi Latoszowiczami a cechmistrzem tkackim Janem Morelem (skazanym na 11 grzywien i tydzień więzienia na skarbnicy oraz upomnienie o wybór nowego cechmistrza, #717–#719), a także bójkę cechmistrza szewskiego Michała Grymuzy i Antoniego Szulcińskiego z Wojciechem Poskowiczem (#719–#720).</p>
          <p>W aktach majątkowych odnotowano dekret o zamianę ogrodu (40 zł) za zrujnowaną chałupę (50 zł) między Benedyktem Strzałkowskim a pisarzem Andrzejem Sadowskim (#718), dwie powiązane intromisje zamiany ćwierci pola Tyrawskiej na chałupę Pankowską za 80 zł między Andrzejem Sadowskim z Heleną Tyrawczanką a młynarzem Stanisławem Wilczyńskim (#720–#721) oraz sprawę Lachmana Słomowicza i Resi Senderówny przeciw Jędrzejowi Jankowiczowi o rzeczy zaginione z komory (#721–#722).</p>
        </article>
        <article id="rozdzial-116" class="chapter-card">
          <h3>Rozdział CXVI. Dublet mikrofilmowy fol. 354v, spory sąsiedzkie i wyrok kontumacyjny na młynarza (#722–#725)</h3>
          <p>Ostatnia część Partii 29 (<code>fol. 354r–355r</code>) dokumentuje wzajemne obdukcje z bójki Jana Fissiera kotlarza z Kazimierzową Pilaszkiewiczową (#722), rezygnację Kazimierza Stachowicza z chałupy po bracie Marcinie na rzecz Antoniego Szulcińskiego (#722–#723), brutalne pobicie wdowy Adamowej Głowackiej przez Kazimierza Tokarczyka o gruszki na polu (#723) oraz wizję słabego dziecięcia Antoniego Latoszowicza uderzonego kłębkami konopnymi w kołyskę przez młynarza Stanisława Wilka, skazanego następnie kontumacyjnie (#723, #725).</p>
          <p>Kodykologicznie i archiwalnie istotnym faktem jest identyfikacja skanu #724 jako klatki podwójnej — dokładnego dubletu mikrofilmowego karty <code>fol. 354v</code> sfotografowanej wcześniej jako skan #723.</p>
        </article>
        <article id="rozdzial-117" class="chapter-card">
          <h3>Rozdział CXVII. Otwarcie roku 1735, podwody z prowiantem do Opola i taksy cen zbóż (#726–#732)</h3>
          <p>Po zamknięciu ostatnich spraw z 1734 r. na <code>fol. 355v</code> (#726 — spór Żyda Abrama z Sebastyanową Sowiną i najście na ratusz Józefa Latoszowicza), karta <code>fol. 356r</code> (#727) otwiera uroczyście dział roku 1735 (<em>NOWY ROK TISIĄCZNY SIEDMSETHNY TRZYDZIESZTY PIĄTY</em>), który został wszyty do księgi w tym miejscu. Pierwsza sprawa 1735 r. dotyczyła pobicia szafarza miejskiego Mikołaja Grzymka szukającego z trzema burmistrzami koni na podwody z prowiantem do Opola u wdowy Toruchowej (#727).</p>
          <p>W aktach z wiosny i lata 1735 r. wpisano sprzedaż placu z dwiema murowanymi piwnicami przy byłym domu Żmiendzińskiego za 470 zł Kisielowi Lewkowiczowi (#728), pomiary placów przy Bramie Lubelskiej (#730–#731), trzy notowania cen zbóż na targach kraśnickich w 1735 r. (śródpostnym, świątecznym i z 10 lipca, #727, #729) oraz liczne wizje szkód rolnych w kapuście, życie i prosie (#731–#733).</p>
        </article>
        <article id="rozdzial-118" class="chapter-card">
          <h3>Rozdział CXVIII. Proces o śmierć żony Andrzeja Boguty oraz spory o dożywocie i bójki z 1735 r. (#733–#740)</h3>
          <p>Jesień 1735 r. (<code>fol. 359r–362v</code>) przynosi dramatyczny proces kryminalny z instancji Andrzeja Boguty przeciw komornikowi Józefowi Furmanowi i jego żonie (#733–#736). Według zeznań Adamowej Skatczyny i Augustynowej Zdybiowej pijany Furman podczas kłótni rzucił gospodynią o ziemię, po czym zmarła ona w siódmym dniu; sąd uznał winę komorników za wywołanie burdy (choć zmarła nosiła po pobiciu jeszcze zboże do młyna) i zasądził 10 zł na pogrzeb, 5 grzywien kary oraz 3 dni więzienia, po czym Boguta skwitował skazanych (#735–#736).</p>
          <p>Na tych samych kartach odnotowano także skazanie Stanisława Kidackiego za napaść z gorzałką na Mateusza Koszykowicza (#736–#737), upoważnienie śmiertelnie chorej Elżbiety Chmarowiczowej do zastawienia gruntu siestrzenicowego wobec oporu pani Wilgockiej (#738–#739) oraz ugodę między Janem Jaganką a braćmi Łapkami (#740–#741).</p>
        </article>
        <article id="rozdzial-119" class="chapter-card">
          <h3>Rozdział CXIX. Bójka po ciemku w winiarni, spór kowali o podkowy dla żołnierzy i rozliczenie Manesa (#739–#746)</h3>
          <p>Październikowe sesje 1735 r. (<code>fol. 362r–365v</code>) dokumentują głośną bójkę w winiarni Lejbusia Czyżykowicza po zgaszeniu ognia na kominie z udziałem Andrzeja Skatki ze wsi Pasieki, młynarza Stanisława Wilczyńskiego, braci Grzymków i cieśli (#739–#743). W sądzie rozstrzygnięto też spór kowali Franciszka Kosiołty i Wojciecha Żakowskiego o podział bitego talara za kucie koni żołnierskich i pracę pod wartą (#744) oraz wzajemną obdukcję obu kowali pobitych młotkami.</p>
          <p>Wyjątkowo precyzyjne rozliczenie rachunkowe zawiera dekret między Jakubową Zyskową a Żydówką Eliaszową Jaśkową i jej zięciem Manesem (#745–#746): wyliczono w nim 53 naczynia trunku po 8 szelągów (<code>4 zł 21 gr 1 szel.</code>) wraz z przysięgą Manesa w bożnicy na rodale o pozostałe <code>11 zł 8 gr 2 szel.</code></p>
        </article>
        <article id="rozdzial-120" class="chapter-card">
          <h3>Rozdział CXX. Sygnatura hebrajska Abrozy Pinkwasowicza i powrót księgi do jesieni 1736 r. (#747–#750)</h3>
          <p>Koniec roku 1735 (<code>fol. 366r–367r</code>) przynosi zeznania świadków o przedśmiertnych wyznaniach Sebastyana Bartoszka (#747), kwitację Żyda Abrozy Pinkwasowicza z własnoręcznym podpisem hebrajskim dla miasta i pospólstwa na rozliczeniu 15 bitych talarów (#748), protestację szynkarki Szymonowej Podlasianki o pobicie w jarmark św. Katarzyny przez chłopów z Olbięcina (#748) oraz inkwizycję Rochli Ozyjowej (#749).</p>
          <p>Na karcie <code>fol. 367r</code> (#749) księga powraca z końca 1735 r. w jesień 1736 r. (<em>in Crastino post Festum Sancti Mathaei 1736 Anno</em>). Wpisano tu obdukcję Wojciecha Chorąbały ze wsi Rzeczycy Ziemiańskiej, poddanego stolnika wyszogrodzkiego Jana Michała Wronowskiego, pobitego w Wyżnicy (#749), ugodę o wyleczenie nogi Antoniego Jajczyka przez cyrulika za 11 zł od Jakuba Młynarza Grzebiennego (#749–#750) oraz wizję szkody w marchwi u Pawła Kudrela (#750).</p>

        <article id="rozdzial-121" class="chapter-card">
          <h3>Rozdział CXXI. Wklejka z 1732 r., powrót do jesieni 1736 r. oraz wielka transakcja przy ul. Lubelskiej (#751–#757)</h3>
                <p>Partię otwiera wszyta karta z <strong>1732 r.</strong> (<em>Feria Quinta ante Dominicam Laetare Proxima</em>, #751–#752): kwitacja Jana Fijałkowicza dla burmistrza Szymona Szankiewicza z odbioru 20 zł za niwkę Piasecką, inkwizycja Augustyna Piotrowczyka, intromisja połowy niwki Szlacheckiej Stanisławowi Myśliwcowi (50 zł) oraz podział majątku Adamowej Wilczyńskiej między synów Wojciecha i Antoniego oraz córki.</p>
                <p>Od #753 (fol. 369r) księga wraca do <strong>października 1736 r.</strong>: dekret Krzysztofowej Barankowiczowej przeciw Janowej Garczyńskiej (2 zł 24 gr), skarga Jana Jajczyka o 11 zł dla cyrulika oraz śledztwo po śladach butów z podkówkami i trzewików o kradzież żelaz płużnych Stanisława Swiechowskiego i 3 ćwierci żyta Łukasza Wójcika w domu Pawła Kudrela (#754–#755). W kolejnych wpisach zapisano dekret Berka Markowicza przeciw Benedyktowi Strzałkowskiemu (2 talary bite = 16 zł), intromisję chałupy Katarzyny Boroniówny pod Sadem Szpitalnym Maciejowi Frudze za 75 zł (#756) oraz sprzedaż domostwa przy ul. Lubelskiej Zelmana Herckowicza Majerowi Eliaszowiczowi za 500 zł i 381 zł 15 gr przejętych długów (łącznie 881 zł 15 gr, #757).</p>
        </article>

        <article id="rozdzial-122" class="chapter-card">
          <h3>Rozdział CXXII. Pożar miasta, sprawa kradzionej krowy i podwody żołnierskie (XI–XII 1736, #758–#762)</h3>
                <p>Zapisy listopadowe i grudniowe 1736 r. przynoszą zeznania świadków i dekrety w sprawie Ozyi Moszkowicza przeciw Janowi Cwiece o stolik zabrany <em>pod czas palenia się Miasta</em> oraz o parę kół okutych (#758, #760–#761; z apelacją Cwieki do ekonoma generalnego Samuela Wierzbowskiego, miecznika żytomierskiego). Równolegle sąd rozstrzygnął proces Zelmana Jelenkowicza przeciw Kazimierzowi Pilaszkiewiczowi i Tomaszowi Ptasikowiczowi o kradzioną krowę: wyrok na 46 zł 12 gr, chłostę i 1/4 kamienia łoju do kaplicy Różańcowej zabezpieczono posesją połowy niwki Pilaszkiewiczowskiej (#758–#760).</p>
                <p>W tej części widnieją także proces Adamowej Wilczyńskiej przeciw Kazimierzowi Słomkowskiemu o wóz i osie zabrane podczas podwód żołnierskich (#760), rejestracja apelacji żydowskiej do pana ekonoma (#761) oraz spory kredytowe Naftalego Lejzorowicza z Antonim Gajczykiem i Antonim Szulcińskim (#762).</p>
        </article>

        <article id="rozdzial-123" class="chapter-card">
          <h3>Rozdział CXXIII. Śmierć parobka Michała w mrozach i taksy zastawów końca 1736 r. (XII 1736, #763–#766)</h3>
                <p>W grupie grudniowych zapisów z 1736 r. rozpatrzono sprawę Jana Garczyńskiego z Krzysztofową Nowaczkową o kobyłę (#763–#764), dokonano taks zastawów (m.in. niebieskiego kontusza Michała Grymuzy za 13 zł u Zelmana Herckowicza oraz rzeczy u Majera Moszkowicza, #764) oraz dekretu między Zofią Szczepanową a Józefem Kozłowskim (#764–#765).</p>
                <p>Szczególnie dramatyczny charakter ma obdukcja zamarzniętego parobka <strong>Michała</strong> (służącego u Pawła Biegaja), przywiezionego i przywiązanego na saniach przed stodołą Krzysztofa Czelcia (#765–#766): urząd zapisał zeznania naocznych świadków (Tomasza Czeleja i Stanisława Pyzika) o obleczeniu ciała w koszulę i braku śladów przemocy poza odmrożeniem. Blok zamyka intromisja połowy niwki Łowczyckiej Szymonowi Bani z Budzynia za 90 zł (#766).</p>
        </article>

        <article id="rozdzial-124" class="chapter-card">
          <h3>Rozdział CXXIV. Otwarcie roku 1737, śmierć wójta, szajka kradzieży i proces o czary (#767–#775)</h3>
                <p>Na #767 (fol. 376r) widnieje uroczysty nagłówek <em>NOVUS ANNUS 1737mus</em>. Pierwsze akta nowego roku obejmują protestację cechmistrzów szewskich Adama Posoniackiego i Stanisława Kidackiego przeciw Piotrowi Poskowiczowi (#767–#768), nadanie opuszczonego ogródka za furtą miejską przy wzmiankowanym braku wójta (<em>in defectu naten Czas Wuyta Mieyskiego ktory umarł był</em>, #768) oraz proces szlachcica Andrzeja Błażejowskiego przeciw zbiegłemu parobkowi i wdowom o skradziony kanaczek (#768–#769).</p>
                <p>Dalsze karty dokumentują głośną sprawę kradzieży świń, grochu i warzyw — Maryasza Kępy oraz Dominika Młynarskiego i jego żony Maryanny przeciw Józefowi Godowskiemu, Adamowi Posoniakowi i Janowej Barankowiczowej, zakończoną dekretami na 22 zł i intromisją niwki Cwiklińskiej za Starym Zamczyskiem za 35 zł (#770–#773). Partię wieńczą wyrok o wyderkaf 100 zł z niwy Ptasińskiej między Grzegorzem i Antonim Pilaszkiewiczami (#773–#774), protestacja Berka Moszkowicza (#774–#775) oraz proces o zadanie czarostwa (<em>czarownica</em>) między wdową Adamową Poskowiczową a kotlarzem Janem Fissierem (#775).</p>
        </article>

        <article id="rozdzial-125" class="chapter-card">
          <h3>Rozdział CXXV. Koniec procesu o czary, szkody w koniach i spółka handlowa z Opola (II–III 1737, #776–#784)</h3>
          <p>Początek partii zamyka zrąb akt z lutego i marca 1737 r. Na #776 zapadł wyrok w sprawie o zadanie czarostwa przeciw kotlarzowi Janowi Fissierowi: świadek <strong>Jan Skrzypek</strong> z Rzeczycy Księżej został skazany na 4 funty wosku do zakrystii i kaplicy Różańcowej oraz zakład 10 grzywien. W kolejnych dekretach (#777–#781) sąd rozpatrzył pograbienie poduszek u Berka Moszkowicza przez Kazimierza Barankowicza, okaleczenie klaczy pod Pniewem (Andrzej Rymarczyk i Sebastyan Kozaczek vs Andrzej Rymarz Piotrowczyk), rozliczenia spadkowo-pogrzebowe (Tokarczykowie, Zdybowie) oraz taksę majątku po Wojciechu Lesiu (para koni za 32 zł, wóz i sukmana siwa dla Szapsy Lewkowicza i Berka).</p>
          <p>Osobną grupę tworzą akta gospodarcze z marca 1737 r. (#781–#784): ugoda arendarzy ze Szłomą Słomowiczem na czele z młynarzem grzebiennym Jakubem przy obecności administratora <strong>Macieja Kamińskiego</strong> na 8 korcy i 2 ćwierci wymiaru chlebowego rocznie, rozliczenie handlu opolskiego (453 zł kapitału, prowizje żydowskie, łączny rachunek 857 zł 3 gr) między Benedyktem Strzałkowskim a Stanisławem Myśliwcem oraz sprzedaż 8 zagonów niwki Buczyńskiej przez burmistrza Szymona Marszałka i Małgorzatę Frankiewiczównę Szymonowi Szankiewiczowi za 24 zł.</p>
        </article>

        <article id="rozdzial-126" class="chapter-card">
          <h3>Rozdział CXXVI. Wszyta składka z lat 1728–1729: nadania gruntów, sukcesja Kwiatków i bójka u Lejbusia (#785–#791)</h3>
          <p>Od #785 (fol. 385r) księga zawiera wszytą składkę starszych akt z lat <strong>1728–1729</strong>. Otwiera ją nadanie z 1728 r. opuszczonego ogródka <em>Osietkowski</em> za furtką ku stokom i łaźni żydowskiej Dominikowi Młynarskiemu i Maryannie przez urząd złożony (Kasper Frankiewicz, wójt Wawrzyniec Pilaszkiewicz, Adam Wilczyński, Maciej Rurzyński, Andrzej Sadowski). Karty z listopada 1729 r. (#786–#787) dokumentują proces spadkowy Szymona i Pawła Kwiatków przeciw Wojciechowi Kozie o majątek po Stanisławie Kwiatku i bezpotomnie zmarłej Zofii Jardzikównie.</p>
          <p>W tej samej składce zachowały się obdukcje i inkwizycje z listopada 1729 r. (#788–#791): głośna bójka w szynku Lejbusia Boruchowicza, gdzie bracia Mikołaj i Wojciech Kawkowie oraz Mikołaj Gzymek pobili kijem Łukasza Wójcika, zeznanie Stanisława Kilianka o znieważeniu żony Antoniego Wilgockiego przez Jana Fijałkowskiego na cmentarzu przy robieniu świec brackich oraz proces między braćmi stryjecznymi Andrzejem i Janem Bogutami.</p>
        </article>

        <article id="rozdzial-127" class="chapter-card">
          <h3>Rozdział CXXVII. Długi trzydziestopięcioletnie, komplanacja Kwiatka z Kozą i otwarcie roku 1730 (XII 1729 – I 1730, #792–#795)</h3>
          <p>Grudniowe zapisy 1729 r. (#792–#794) przynoszą komplanację Łukasza Wójcika z Wojciechem Kawką, proces Kazimierza Kacimierskiego przeciw Szymonowi Truśkawce o 45 zł długu za zboże sprzed 35 lat według karty Kazimierza Żagańskiego oraz ugodę z 13 grudnia 1729 r. między Pawłem Kwiatkiem a Wojciechem Kozą (zwrot klaczy, 20 zł na Trzech Króli 1730 r., sprzętów rolniczych oraz zapis 10 zł dla syna Jędrzeja Jardzika).</p>
          <p>Na #795 (fol. 390v) po taksie trzech krów z folwarku wyżnickiego przez rzeźnika urzędowskiego Józefa Bniackiego (16 XII 1729 r.) otwiera się uroczysty nagłówek <strong>Novus Annus 1730</strong>: sprawa Lachmana Komowicza i Lejby Rędzanego z Janem Barankowiczem o 50 zł i 27 zł długu z przysięgą w bożnicy na rodał, wyrok kontumacyjny na Balcera Kacimierskiego za pobicie Michała Kępki i syna oraz początek obdukcji ran Jakuba Tokarczyka.</p>
        </article>

        <article id="rozdzial-128" class="chapter-card">
          <h3>Rozdział CXXVIII. Pożar kamienicy Wilkotarskiego i spalenie zwojów Tory, bójka na weselu oraz złoty sznurek gdański (I 1730, #796–#800)</h3>
          <p>Styczniowe akta z 1730 r. (#796–#798) rzucają unikalne światło na życie codzienne i religijne gminy żydowskiej w Kraśniku. W zeznaniach świadków pożaru domu Wilkotarskiego i Herszka Lejbusiowicza (Szymon Dudek, Andrzej Sadowicz, Franciszek Przybyłowski, strażnik miejski Wojciech Rojek i żołnierz z Otrocza Grzegorz Kasprowicz) oraz w oświadczeniach Herszka Lejbusiowicza i Zajdla Kopłowicza opisano zniszczenie w ogniu przechowywanych w domu zwojów <em>Dziesięciorga Bożego Przykazania</em> (Tory) oraz rzeczy z dwóch zamkniętych skrzyń.</p>
          <p>Końcowe skany partii (#798–#800) rejestrują awanturę na weselu u Pełki Dawidowicza, gdzie siostra Młynarka Gniewna i jej mąż młynarz grzebienny pobili podatkowego pisarza kompanii rotmistrza Abduty — Jakuba Tokarczyka (w sprawie manifestował Pan Janicki), dekret przeciw Stanisławowi Mędalowi za bezpodstawną rewizję domu Józefa Ołochowskiego oraz zeznania o przeszukaniu parobka Ignacego, u którego w kieszeni znaleziono złoty sznurek gdański.</p>
        </article>

        <article id="rozdzial-129" class="chapter-card">
          <h3>Rozdział CXXIX. Rzemiosło złotnicze w Szczecinie i Kraśniku, długi brackie oraz sesja gubernatorska (I–III 1730, #801–#810)</h3>
          <p>Początek partii zamykającej księgę dokumentuje dalszy ciąg wszytej składki z roku <strong>1730</strong>. Po wizji spalonego domu Herszka Lejbusiowicza na wniosek Lejbusia Zęblowicza (#801) urząd przeprowadził śledztwo na instancję porucznika Lejb Regimentu JKM <strong>Dawida Herwinga</strong> w sprawie rzędzika i sreber, przesłuchując złotnika Abusa Josowicza i syndyka Majera Moszkowicza (#801–#802), a następnie wystawiając urzędowe <em>Testimonium sub sigillo civitatis</em> poświadczające wyjazd drugiego złotnika Abusia Abramowicza do pracy w <strong>Szczecinie</strong> u Pana Goreckiego (#804).</p>
          <p>Równolegle księdz promotor bractwa Różańca Świętego Wawrzyniec Lednicki procesował się ze Stanisławem Kiliankiem i Adamem Tokarczykiem o 10 zł funduszy brackich (#802–#803), a uroczysta sesja sądowa z 27 I 1730 r. pod przewodnictwem gubernatora starostwa urzędowskiego <strong>Jana Sadowskiego</strong> rozpatrzyła oskarżenie poddanego Jana Marka z Dzierzkowic o kradzież z kramnicy Szapsy Lewkowicza na 176 zł (#805–#806). Akta marcowe (#807–#810) obejmują ponadto ugody dłużne Lachmana Szlomowicza i Resi Lendrówny (przysięga na rodał w bożnicy) oraz niezwykle cenną dyspozycję majątkową wójta <strong>Wawrzyńca Pilaszkiewicza</strong> na rzecz synów i zięcia Szymona Marszałka (#809).</p>
        </article>

        <article id="rozdzial-130" class="chapter-card">
          <h3>Rozdział CXXX. Transakcje przy furtce miejskiej, pomiary ulic i spory graniczne (IV–VIII 1730, #811–#819)</h3>
          <p>Wiosenne i letnie wpisy z 1730 r. (#811–#819) ukazują obrót nieruchomościami żydowskimi i chrześcijańskimi oraz spory sąsiedzkie: intromisję domu przy furtce (260 zł, #811) oraz domu w tyle Berka Oczyki (400 zł, #813) pod zieloną rózgą przez woźnego Wojciecha Pełkę, zawalenie piwnicy na placu Icka Jarosławskiego (#811), a także protestację Moszka Lejzorowicza przeciw Epci Pinkwasowej podczas urzędowego wymierzania ulic z rozkazu ordynata (#812).</p>
          <p>Wśród spraw miejskich i wiejskich wyróżniają się spór Wojciecha Tokarza z Mikołajem Nowaczkiem o dawne zapisy i 4 ławki zakończony ugodą przed ekonomem generalnym Samuelem Wierzbowskim (#814–#815), rewers z 26 VI 1730 r. mieszczan urzędowskich o odzyskaniu skradzionego wołu (#816), rozmierzenie ogródka za młynem grzebiennym po 43 łokcie z rozkazu administratora stróżyckiego Kazimierza Jeziorkowskiego (#817–#818) oraz liczne obdukcje ran (Katarzyna Nowacka, Janowa Barankowiczowa, Walanna Lubrzycka, Mikołaj Gzymek, Jędrzej Boguta).</p>
        </article>

        <article id="rozdzial-131" class="chapter-card">
          <h3>Rozdział CXXXI. Konflikt księdza Lednickiego w Rzeczycy Księżej, bunt przeciw prezydentowi i jesienne tumulta (IX–XI 1730, #820–#830)</h3>
          <p>Na #820–#821 wpisano obszerną łacińską protestację księdza <strong>Wawrzyńca Lednickiego</strong> (w asyście kanonika regularnego Marcina Pawłowskiego) przeciw Andrzejowi Bogucie o wywołanie gorszących hałasów w kaplicy w Rzeczycy Księżej oraz przed administratorem Janem Szydłowskim. W końcu września 1730 r. (#822) synowie zmarłego wójta Kaspra Frankiewicza — Wojciech i Stanisław — napadli na rezydencję prezydenta Adama Wilczyńskiego, który następnie zdał urząd prezydencji Maciejowi Rurzyńskiemu na ćwierć roku.</p>
          <p>Październik i listopad 1730 r. (#822–#830) przyniosły serię ciężkich obdukcji i procesów kryminalnych: poranienie braci Kozów (Józefowi Kozie odcięto mały palec, #822–#823), pobicie towarzysza i pocztowego Skarbu Solnego JKM (#823), napaści Jana Chordejowskiego na domy Kidackiego i Koszykowicza oraz winiarnię Grzegorza Kępy, a także jego zniewagi przeciw cechowi szewskiemu (#824–#825). Blok zamykają dekret w sprawie zbitej świni Maryasza Pasierba Wilczyńskiego (#826–#827), spory Antoniego Nowackiego z magistrem Maryaszem Nagórskim (#827, #829) oraz nadpalona karta z zeznaniem Bartłomieja Biegańskiego o napadzie w Rozwadowie (#830).</p>
        </article>

        <article id="rozdzial-132" class="chapter-card">
          <h3>Rozdział CXXXII. Wszyta metryka krakowska z 1791 r., korespondencja luźna i zamknięcie tomu 13 (1730–1791; 1959, #831–#835)</h3>
          <p>Zakończenie Jednostki 26 ma wyjątkowy charakter kodykologiczny. Na końcu woluminu (#831, #834, fol. 409r i 411v) wszyto oryginalny, uwierzytelniony pieczęcią i podpisem seniora wikariuszów Jakuba Latkiewicza <strong>ekstrakt metryki chrztu z kościoła Mariackiego w Krakowie</strong> z dnia 26 I 1791 r. (wystawiony przez archiprezbitera Leonarda Kiełczewskiego), poświadczający chrzest z 24 I 1791 r. Ewy Gertrudy Marianny Teresy Józefy, córki podczaszego inowłodzkiego Michała Chobrzyńskiego i Józefy z Czempińskich.</p>
          <p>Ponadto zachowała się drobna wszyta karteczka z korespondencją gospodarczą i adresem do towarzysza znaku pancernego Wojciecha Wolfa w Kobiernicach (#832–#833, fol. 410r–410v). Całość woluminu wieńczy karta końcowa mikrofilmu nr 110405 Wojewódzkiego Archiwum Państwowego w Lublinie z 3 listopada 1959 r. (#835), zamykając pełne opracowanie wszystkich <strong>835 skanów</strong> i <strong>2501 profili genealogicznych</strong> Jednostki 26.</p>
        </article>
        </article>'''

analytics_html = '''        <article class="analytic-card">
          <h2 class="card-title">📖 1. Metryki mikrofilmu 110405, rosyjski opis i akta z 1701 r. (#1–#8)</h2>
          <div class="card-content">
            <p>Księga <strong>35/40/0/1/26</strong> (<code>Nr 13</code>, <code>22,5 × 20 cm</code>) otwiera się metrykami z <strong>1959 r.</strong> (dublet na #1–#2), okładką z XIX-wieczną adnotacją <em>По описи № 465</em> (#5) oraz protokołami ze stycznia <strong>1701 r.</strong> (#6–#8).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🌾 2. Taksa zbożowa z 19 marca 1719 r. i wszyta karta z 1703 r. (#13, #15)</h2>
          <div class="card-content">
            <p>Między protokoły z <strong>1719 r.</strong> wszyto sprzedaż roli na Piaskach z <strong>1703 r.</strong> za <code>237 zł</code> (#13), a pod datą 19 III <strong>1719 r.</strong> zapisano pełną taksę cen zbóż na korcu lubelskim (#15).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🧵 3. Kradzież pasamanów za 142 zł i mandat ordynata Zamoyskiego (#17–#19)</h2>
          <div class="card-content">
            <p>Kupiec <strong>Icek Jarosławski</strong> dochodził przed sądem miejskim skradzionych na jarmarku pasamanów wartości <code>142 zł</code> (#17, #19), a w aktach oblatowano mandat ordynata <strong>Tomasza Józefa Zamoyskiego</strong> (#18).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🏘️ 4. Spór o dom za 1700 zł i składka podatkowa 300 zł (#23–#24)</h2>
          <div class="card-content">
            <p>Żydzi <strong>Eliasz</strong> i <strong>Ofsia Moszkowiczowie</strong> procesowali się o dom wartości <code>1700 zł</code> (#23–#24), a 12 V <strong>1719 r.</strong> miasto uchwaliło składkę <code>300 zł</code> na rezydencję <strong>Michała Żmigrodzkiego</strong> z podziałem na dzielnice (#24).</p>
          </div>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 5 • Skany #27, #45</span>
          <h4>Rynek nieruchomości i taksa zbóż (1719)</h4>
          <p>Dwie kluczowe transakcje nieruchomości (400 zł za dom z komorą i sklep na rogu rynku oraz 55 złp. za dom przy drodze na Podlesie) zestawiono z czerwcową taksą siedmiu gatunków zbóż na targu kraśnickim.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 6 • Skany #30–#31, #36, #49</span>
          <h4>Bóżnica kraśnicka i przysięgi na rodał</h4>
          <p>Analiza procedury przysiąg synagogalnych według roty saskiej za zgodą dzierżawcy Andrzeja Boryszowskiego oraz zapisu o areszcie Rabina Synagogi Kraśnickiej z 18 VII 1719 r.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 7 • Skany #32, #36–#48</span>
          <h4>Przedmieścia, cechy i kontakty z Urzędowem</h4>
          <p>Powrót Wawrzyńca Stasicy na Piaski, ugody rzemieślnicze (krawiec Szymon Jankiewicz i bednarz Mateusz Zagórski), proces o słód i piwo (Leybuś vs Mikołaj Klinowski) oraz spory jarmarczne z Urzędowem.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 8 • Skany #48–#50</span>
          <h4>Przełom 1719/1720 i Trybunał Zamojski</h4>
          <p>Rewizja winnic z grudnia 1719 r., uniwersał na Trybunał Miast Państwa Zamojskiego (26 I 1720) oraz sprawy kredytowe Lachmana i Rejzy przeciw podwójciemu Janowi Barankiewiczowi.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 9 • Skany #52, #56</span>
          <h4>Uniwersał Ordynata i areszt komisyjny (I 1720)</h4>
          <p>Wpis uniwersału Tomasza Józefa Zamojskiego z 15 I 1720 r. o wywózce drzewa pod folwark wyżnicki oraz oblata aresztu długów Szymona Bojskiego na rzecz 6 wierzycieli.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 10 • Skany #57, #59, #70</span>
          <h4>Ceny zbóż, produkcja piwna i taksa chałupy (1720)</h4>
          <p>Marcowa taksa 6 zbóż miary lubelskiej, kalkulacja kosztów warzenia i gorzelnictwa (24 fl.) oraz szczegółowa wycena chałupy Palucha z przybudówką Mikołaja Okonia (26 fl.).</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 11 • Skany #59, #62–#64</span>
          <h4>Śledztwo kryminalne w Stróży (śmierć M. Błaszczyka)</h4>
          <p>Pełna dokumentacja oględzin pośmiertnych i zeznań trzech świadków we dworze w Stróży z woli ekonoma Samuela Kiersznowskiego w sprawie śmiertelnego pobicia przez Kazimierza Woźnicę.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 12 • Skany #67–#75</span>
          <h4>Bójka Klinów–Koza (150 grzywien kar) i landwójt Dyba</h4>
          <p>Zbiorowa obdukcja i wyrok stróski przeciw Wawrzyńcowi Kozie z synami, spory spadkowe Sadowskiego i Żyrawskiego oraz inkwizycja landwójta zamojskiego Jana Pawła Dyby.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 13 • Skany #77–#78, #82, #84, #90</span>
          <h4>Przednówek 1720 r., prawo magdeburskie i testament ustny</h4>
          <p>Skok ceny pszenicy do 10 fl. w czerwcu 1720 r., taksa chałupy Żyrawskich (80 złp.), intromisja Szydłowskiego według prawa magdeburskiego oraz zapis ustny Palucha (18 fl. dla córki Maryny).</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 14 • Skany #80–#81, #85–#86, #88–#90, #99–#100</span>
          <h4>Szlak jarmarczny: Bychawa, Gościeradów, Goraj i Lublin</h4>
          <p>Procesy o rabunki na jarmarkach i drogach handlowych regionu oraz zeznania o kontroli kupców żydowskich w bramie miejskiej Kraśnika za burmistrza Michała Żmigroda.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 15 • Skany #92–#95</span>
          <h4>Rok 1721: wyrwana karta z akt i klątwa w bóżnicy</h4>
          <p>Zidentyfikowano dublet mikrofilmowy karty 45r (#93), oskarżenie Wolfa Józefowicza o wyrwanie karty z aktu radzieckiego oraz protestację Moszka Jakubowicza o klątwę synagogalną.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 16 • Skany #96–#98</span>
          <h4>Konwent kraśnicki, ks. Antoni Zamoyski i Bractwo Różańcowe</h4>
          <p>Proces bednarza Macieja Zagórskiego o znieważenie kazania przed proboszczem ks. Antonim Zamoyskim oraz wyrok 2 funtów wosku dla Bractwa Różańcowego na Tomasza Kujdę.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 17 • Skany #101–#106</span>
          <h4>Wszyty fascykuł z 1698 r.: spadek wójta W. Taraszkiewicza</h4>
          <p>Odkrycie starszego protokołu z 1698 r. (z dubletem #103): podział sreber, kontusza podbitego popielicami, kobierców gdańskich i darowizn dla Reformatów w Lublinie.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 18 • Skany #107–#115</span>
          <h4>Bilans 7702 zł pasywów i rachunki folwarku (1695–1699)</h4>
          <p>Pełna księgowość pośmiertna (1439 zł pogrzebu, 2400 zł długu Kasztelanowej Lwowskiej, opłaty dla doktorów z Opatowa i Kraśnika) oraz 4-letnie bilanse krescencji.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 19 • Skany #116–#120</span>
          <h4>Brama Lubelska (250 złp.) i spadek cen zboża w 1721 r.</h4>
          <p>Konsens dzierżawcy Boryszowskiego na plac Żmigrodzki, sprzedaż roli Kudrelowskiej (55 złp.) oraz marcowa taksa 1721 r. pokazująca spadek ceny żyta do 2 fl. 20 gr.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 20 • Skany #121–#125</span>
          <h4>Cech szewski, pomiary na Zarzeczu i cyrulik Lachman</h4>
          <p>Protestacja starszych cechu szewskiego, wymierzenie 6 ćwierci na Zarzeczu, proces o zarzut czarów oraz wyrok o warunkowe honorarium lekarskie (36 zł) dla cyrulika.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 21 • Skany #128, #130, #134–#135</span>
          <h4>Łaźnia żydowska, goździki i kradzież 500 zł (XII 1722)</h4>
          <p>Poświadczenie łaźni żydowskiej w Kraśniku, wycena funta goździków na 15 zł 15 gr oraz proces o kradzież 500 zł w dobrej monecie z komory Wulfa Mendlowicza.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 22 • Skany #127, #131–#132</span>
          <h4>Konflikt na Zarzeczu: wójt Marcin Kempa vs S. Biegaj</h4>
          <p>Sześciu świadków zatargu przy podwodach zamojskich na targu oraz wyrok rozdzielający kary pieniężne na zakrystię, kaplicę Różańcową i sąd.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 23 • Skany #139, #143–#145</span>
          <h4>Wyświecenie z miasta i publiczna pokuta na targu (I–III 1723)</h4>
          <p>Wyrok 50 plag na 4 rogach miasta i banicji dla Ewy Woźniakówny za recydywę cudzołóstwa oraz nakaz publicznego odniesienia skradzionego koła przez Wojciecha Zardzika.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 24 • Skany #145, #149–#150</span>
          <h4>Podwale przy Baszcie (9 zł) i konfrontacja więźnia G. Kempy</h4>
          <p>Intromisje ogródków Gołębiowskiego przy Baszcie i Lubinkowskiego przy winiarni Ickowej oraz protokół konfrontacji więźnia Grzegorza Kempy przed deputacją sądu.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 25 • Skany #151–#155</span>
          <h4>Winiarnia Marianki Szymonowiczowej i podział ogrodu Bogutów</h4>
          <p>Nakaz odrobienia długu w winiarni żydowskiej, przysięga w bóżnicy na rodał, taksa półłanku na Krzyżule (140 fl.) i dział ogrodu Bogucińskiego.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 26 • Skany #157, #162–#163</span>
          <h4>Więzienie w Bramie Krakowskiej i Baszta Bażynowa</h4>
          <p>Skazanie cechmistrzów szewskich na więzienie w Bramie Krakowskiej oraz protokół budowy parkanu do Baszty Bażynowej i naprawy bębna miejskiego.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 27 • Skany #166, #170–#172</span>
          <h4>Kanonik Chrapowski w garncarni i zajazd Wesołowskiego</h4>
          <p>Obdukcja ran Rubinka Moskowicza zadanych siekierą przez kanonika regularnego oraz inkwizycja o napaść szlachcica Wesołowskiego pod mydlarnią i w karczmie.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 28 • Skany #173–#175</span>
          <h4>Targi Śródopostne 1722–1723 i taksa roli Troyczakowskiej</h4>
          <p>Porównawcza tabela cen 6 gatunków zbóż na targach śródopostnych w Kraśniku (1722–1723) oraz kwitacja z roli Troyczakowskiej (114 fl.).</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 29 • Skany #177, #181, #183</span>
          <h4>Młyn, bramy miejskie, taksa żupana i zakaz pijaństwa</h4>
          <p>40 sztuk drzewa do młyna i podmurowanie bramy w rezydencji Plaszczykiewicza, taksa żupana barszczowego (16 fl.) oraz wyrok antyalkoholowy dla Zagórskich.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 30 • Skany #187, #191–#192</span>
          <h4>Przeprosiny na klęczkach i kontrakt budowy winiarni</h4>
          <p>Wyrok sądu radzieckiego na korzyść Berka Moskowicza przeciw Śmigrowej, umowa na budowę winiarni za 32 fl. oraz podział wyprawy po zmarłej żonie.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 31 • Skany #195–#197</span>
          <h4>Czynsz konwentu kanoników i gra w karty z dragonami JKM</h4>
          <p>Zapis czynszu wieczystego 3 fl. 15 gr od 50 fl. przez Borucha Herszkowicza oraz inkwizycja o grę w karty i pobicie kowala Hendla przez kaprala dragonów.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 32 • Skany #198–#200</span>
          <h4>Autograf „Gabriel Hänsel” i nowy pisarz Andrzej Lasowski</h4>
          <p>Komplanacja kowala Hendla z kapralem Kaczerowiczem (26 fl. zadośćuczynienia), kupno ogrodu przez winiarkę Maryankę (13 fl.) i debiut pisarza Lasowskiego.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 33 • Skany #202–#207</span>
          <h4>Składka 1003 fl. 10 gr (10 XI 1724) i rozliczenia poborców</h4>
          <p>Czterokolumnowy rejestr podatników Miasta, Podwala, Piasku, Zarzecza oraz Gór i Podlesia wraz ze zbiorczym bilansem poborców dzielnicowych.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 34 • Skany #208–#210</span>
          <h4>Pogłówne Marcowe 1725 r. — demografia i czeladź</h4>
          <p>Szczegółowy wykaz głów w gospodarstwach miejskich i przedmiejskich (komornicy, czeladnicy, zięciowie) oraz posesjonaci żydowscy w Mieście.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 35 • Skany #211–#219</span>
          <h4>Składka 501 fl. 8 gr i „Kucharki Żydowskie” (1725)</h4>
          <p>Ulgi podatkowe za podwody i budowę domów w marcu 1725 r. oraz wyodrębnione działy Winiarzy, Podzamcza i Kucharek Żydowskich we wrześniu 1725 r.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 36 • Skany #220–#225</span>
          <h4>Pożary, zgony 1725 r. i składka 1000 fl. z 29 I 1726 r.</h4>
          <p>Adnotacje metrykalne („umarł”) i pogorzeliskowe („pogorzał de novo buduje się”) w składce na 602 fl. oraz otwarcie wielkiej składki ze stycznia 1726 r.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 37 • Skany #226–#229</span>
          <h4>Migracje 1726 r.: Grzegorz Pycerz i Budzyń</h4>
          <p>Adnotacja „dopiero nastał do Kraśnika” przy Grzegorzu Pycerzu na Zarzeczu, wzmianka o Kazimierzu Janeczku na Budzyniu i przydomek Sorokowicz alias Kawka.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 38 • Skany #230–#237</span>
          <h4>Pogłówne Marcowe i składka czerwcowa 1726 r.</h4>
          <p>Wykaz ośmiu domów żydowskich z kucharkami chrześcijańskimi (Kochla, Rejza, Feyga, Berek Mularz, Leybuś Chayka) oraz kwartalne rozliczenie z 29 VI 1726 r.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 39 • Skany #238–#246</span>
          <h4>Karty uszkodzone, dublet #241/#242 i skargi „przeładowany”</h4>
          <p>Analiza kodykologiczna oderwanych narożników fol. 117–120, identyfikacja dubletu fol. 119r oraz glosy „przeładowany” przy Soleckim i Kozie.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 40 • Skany #247–#250</span>
          <h4>Składka 30 IV 1728 r. i odbudowa Kraśnika</h4>
          <p>Przejście chronologiczne księgi do 1728 r. za rezydencji Jakuba Szwarga: zgony, pożary oraz fala odbudowy („buduje się”) w Mieście i na przedmieściach.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 41 • Skany #251–#257</span>
          <h4>Pogłówne Marcowe i Wrześniowe 1728 r.</h4>
          <p>Pełna struktura podatników wszystkich dzielnic w 1728 r. oraz wykaz 12 domów żydowskich w dziale „Żydowskie Kucharki”.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 42 • Skany #258–#262</span>
          <h4>Retrospektywna składka z 6 XII 1723 r. (1003 fl.)</h4>
          <p>Starsza składka z grudnia 1723 r. wpięta po rejestrach z 1728 r. — adnotacje o pożarach Andrzeja Śmigury i Wojciecha Potężnego oraz zgonach.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 43 • Skany #263–#273</span>
          <h4>Składka 602 fl. (6 V 1724) i oba pogłówne 1724 r.</h4>
          <p>Kompletne rejestry skarbowe roku 1724 za rezydencji Jakuba Gizińskiego wraz z zapisem „W łaźni Zamieronka” i służbą w domach żydowskich.</p>
        </article>
        <article class="analytic-card">
          <span class="badge-tag">Karta 44 • Skany #274–#275</span>
          <h4>Napaść na Maryankę i rozbój Popielcowy u Leybusia</h4>
          <p>Powrót protokołów sądowych (II–III 1724): pobicie winiarki Maryanki płazem szabelki oraz obdukcja Antoniego Słupskiego po zamieszkach pod domem Leybusia.</p>
        </article>
        <article class="analytic-card">
          <h4>Karta 45. Egzekucja dekretu Biskupa Krakowskiego (skany #278–#279)</h4>
          <p>Unikatowe akta z 10 III 1724 r. pokazujące mechanizm kontroli obyczajowej miasta: przesłuchanie pięciu dziewek, kary od 30 do 100 plag pod pręgierzem oraz zakaz służby chrześcijanek u ludności żydowskiej pod groźbą wyświecenia.</p>
          <div class="meta">Skany: #278–#279 • Marzec 1724</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 46. Taksacja stodół i wyderkaf różańcowy (skany #283–#284)</h4>
          <p>Ławnicy Wojciech Pakan i Jakub Zysk wyceniają dwie stodoły po Wojciechu Peroniu (10 zł dla córki Właska), a Jan i Ewa Grymuzowie przekazują wyderkaf na rzecz Bractwa Różańcowego za pokwitowaniem ks. Sebastyjana Korzennego.</p>
          <div class="meta">Skany: #283–#284 • Marzec 1724</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 47. Legat mszalny Marcina Sępy i rola Młynarczykowska (skany #292–#294)</h4>
          <p>Ks. Piotr Chrapowicki egzekwuje 66 zł 20 gr długów spadkowych na Msze św. od rodziny i sąsiadów zmarłego Marcina Sępy (z obniżeniem długu ubogiej Zwardziewce), równolegle do sprzedaży roli Młynarczykowskiej za 60 zł.</p>
          <div class="meta">Skany: #292–#294 • Maj 1724</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 48. Obraza urzędu i bójka Decykowej z Pyzikową (skany #296–#300)</h4>
          <p>Paweł Jedencarz skazany na wosk do zakrystii i 6 grzywien za obrazę radnych; drobiazgowe zeznania o bójce kobiet przy bydle, kradzież w karczmie Herszka Laybusiowicza i sprzedaż ogrodów przy Bramie Krakowskiej i Lubelskiej.</p>
          <div class="meta">Skany: #296–#300 • Maj 1724</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 49. Proces wójta o klacz i dom w rynku za 700 zł (skany #301–#304)</h4>
          <p>Spór Kaspra Frankiewicza z Józefem Jardzykiem ujawnia mechanizm targów końskich i apelacji do Trybunału; obok nich zapisano sprzedaż domu w rynku żydowskim za 700 zł i protestację o dostęp do łaźni.</p>
          <div class="meta">Skany: #301–#304 • Maj–Czerwiec 1724</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 50. Ogródek kowalikowski i dyscyplina żniwna (skany #309–#312)</h4>
          <p>Nakaz powrotu parobka Kazimierza Kępki na żniwa do burmistrza Stankiewicza oraz prześledzona na przestrzeni dwóch pokoleń historia dzierżawy ogródka kowalikowskiego za czynsz w trzewikach.</p>
          <div class="meta">Skany: #309–#312 • Lipiec 1724</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 51. Taksacja Nowaczyków i 4 autografy na akcie pojednania (skany #315–#318)</h4>
          <p>Nadanie placu przy baszcie „Baba”, cennik robocizny ciesielskiej (10 gr/dzień) oraz akt deprekacji Jadwigi Śmigurowej podpisany osobiście przez ks. Chrapowickiego i trzech burmistrzów.</p>
          <div class="meta">Skany: #315–#318 • Lipiec 1724</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 52. Awantura u Pinkwasa i garderoba żupnika (skany #321–#325)</h4>
          <p>Bójka kraśnickich rzemieślników z przybyszami z Ostroga, surowy wyrok za szynkowanie u Żydów, wycena żupanów zbiegłego żupnika oraz obdukcja „mądrej białogłowy” uwalniająca Annę Bartkównę.</p>
          <div class="meta">Skany: #321–#325 • Sierpień 1724</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 53. Autograf hebrajski i złotnicy regimentowi (skany #326–#330)</h4>
          <p>Kwitacja Józefa Jakubowicza alias Kapłowicza z własnoręcznym podpisem w alfabecie hebrajskim oraz zeznania złotników żydowskich o wyrobie srebrnego rzędu końskiego (26 łutów) dla oficerów regimentu.</p>
          <div class="meta">Skany: #326–#330 • Sierpień–Październik 1724</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 54. Najście na szynk Michała Żmindy (skany #336–#337)</h4>
          <p>Inwentarz zniszczeń w domu Żmindy (wybite okno w ołowiu, rozlane 5 kwart gorzałki) i obdukcje wzajemnych ran między grupą Jardzyków i Relianka a rodziną Słupskich.</p>
          <div class="meta">Skany: #336–#337 • Wrzesień 1724</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 55. Cechmistrz kowalski i jarmark św. Franciszka (skany #338–#344)</h4>
          <p>Elekcja Jana Kwaśnicy na starszego cechmistrza kowalskiego, taksacja żupanów Zagoyskiego, pobicie śpiącego kantora Józefa Woźnicy oraz spór o słoninę na jarmarku z apelacją do burmistrzów.</p>
          <div class="meta">Skany: #338–#344 • Wrzesień–Październik 1724</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 56. Odszczekiwanie pod ławą i Brama Krakowska (skany #347–#350)</h4>
          <p>Rzadkie przywołanie kary „odszczekiwania pod ławą” w wyroku dla państwa Janickich, wizja rozlanego piwa u Żmindy oraz grzywny celowe na naprawę Bramy Krakowskiej i murów miejskich.</p>
          <div class="meta">Skany: #347–#350 • Październik 1724</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 57. Pokuta za zniewagę zmarłego i wyrok na Kępę (skany #351–#357)</h4>
          <p>Rozliczenie sporu o tatarkę z pól popkowskich, napaść żołnierzy na karczmarza z Budzynia oraz wyrok nakazujący Wojciechowi Kozie opłacenie 2 Mszy św. za znieważenie zmarłego ojca Stanisława Biegaja.</p>
          <div class="meta">Skany: #351–#357 • Listopad 1724</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 58. „Szkoła żydowska” i chłosta na czterech rogach (skany #358–#366)</h4>
          <p>Obelgi wobec burmistrza Stankiewicza o postawieniu szkoły żydowskiej oraz surowy wyrok obyczajowy na Katarzynę Gwizdałową (120 plag na 4 rogach miasta) i pokuta krzyżem Matyjasza Wolarczyka.</p>
          <div class="meta">Skany: #358–#366 • Grudzień 1724</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 59. Dochodzenie o podpalenie przy burgrabim Boryszowskim (skany #367–#370)</h4>
          <p>Pierwszy akt z 1725 r. regulujący lichwę (po półgroszka od złotego), funkcja instygatora Jana Chordejowskiego oraz dochodzenie o podpalenie domu Antoniego Mrozowskiego na gościńcu.</p>
          <div class="meta">Skany: #367–#370 • Styczeń–Kwiecień 1725</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 60. Cech szewski i ołtarze na Boże Ciało (skany #371–#375)</h4>
          <p>Proces o kałamarz i skrzynkę cechu szewskiego, krzyżyk niepiśmiennego Jardzyka, przysięga strażnika Matyjasza Pełki oraz zeznania o sporze cechowym o lokalizację ołtarzy Bożego Ciała w rynku.</p>
          <div class="meta">Skany: #371–#375 • Maj–Czerwiec 1725</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 61. Kuna pod pręgierzem i proces o czary (skany #376–#381)</h4>
          <p>Skazanie cechmistrza Jana Kwasiewicza na stanie w kunie pod pręgierzem, wyzwiska o czary między Koziną a Jancorkową, bójka u Szymona Jankowicza oraz sprawa o dzbanek podleśniczego Janickiego.</p>
          <div class="meta">Skany: #376–#381 • Czerwiec 1725</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 62. Komplanacja Sępika, taksacja i autograf przeora (skany #382–#387)</h4>
          <p>Ugoda Stanisława Sępika z Kazimierzem Łysakiem, taksacja ogródka kowalikowskiego, własnoręczny podpis przeora ks. Sebastyjana Korzennego oraz bójka Maryjanki Ciołek z Marcinem Kozą u Zorucha.</p>
          <div class="meta">Skany: #382–#387 • Lipiec–Sierpień 1725</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 63. Apelacja do ekonoma i obdukcja chirurgiczna (skany #388–#394)</h4>
          <p>Kontrakt Koszykowicza z Barankowiczem z apelacją do ekonoma, szkody od krów żydowskich, obdukcja chirurgiczna (flajtruk) Laybusia Szmulowicza oraz komplanacja Janickiego z Grządką.</p>
          <div class="meta">Skany: #388–#394 • Sierpień–Wrzesień 1725</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 64. Postrzelenie wołu, zerwane zaręczyny i wosk św. Antoniego (skany #395–#400)</h4>
          <p>Sprawa o postrzelenie wołu przez Starowskiego, rabunek na arendarzu Moszku Szmulowiczu, proces o zerwane zaręczyny Koszykowicza oraz spór cechowy o wosk do ołtarza św. Antoniego.</p>
          <div class="meta">Skany: #395–#400 • Wrzesień–Październik 1725</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 65. Bójka przy młynie i kradzież pszenicy Rudkowskiego (skany #401–#407)</h4>
          <p>Protestacje Łodzonka i Jardzyka, dublet fol. 198v (#402–#403), spór o pasienie bydła na polu Pana Błażejowskiego oraz wizja skradzionej pszenicy prowadząca do płotu Kazimierskiego.</p>
          <div class="meta">Skany: #401–#407 • Listopad 1725</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 66. Prawo miejskie Bzdzika i taksacja kontusza (skany #408–#413)</h4>
          <p>Wyrok w sprawie Malborskiego przeciw Słojanowi, skarga o podpalenie Adama Głowackiego, przyjęcie prawa magdeburskiego przez Stanisława Bzdzika oraz oszacowanie kontusza na 20 zł.</p>
          <div class="meta">Skany: #408–#413 • Listopad–Grudzień 1725</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 67. Rok 1726: testament Rudkowskiego i manifestacja Sobieszczańskich (skany #414–#419)</h4>
          <p>Zajścia w karczmie w Zakrzowie, inwentarz majątkowy i zapis testamentowy Matyjasza Rudkowskiego, autograf Michała Rozniaty Sobieszczańskiego oraz wyrok na Tomasza Tyrawskiego.</p>
          <div class="meta">Skany: #414–#419 • Styczeń–Luty 1726</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 68. Rejestr 101 zł 7 gr Marcina Kozy i zakaz służby u Żydów (skany #420–#425)</h4>
          <p>Zbilansowany rejestr 11 wierzycieli Marcina Kozy (101 zł 7 gr), pensja strażnika Wojciecha Rejka (32 zł), rozkaz biskupa krakowskiego o służbie u Żydów oraz sprzedaż ogródka Więckowskiego.</p>
          <div class="meta">Skany: #420–#425 • Luty 1726</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 69. Dziadek szpitalny Olchowski i cech kuśnierski (skany #426–#432)</h4>
          <p>Sprawa o 70 zł za nabożeństwo i pogrzeb po Michale Piotrowczyku, wzmianka o ochrzczonej żydówce Leybusiowej, dług 50 zł Jana Barankowicza w cechu kuśnierskim oraz ugoda braci Zdybów.</p>
          <div class="meta">Skany: #426–#432 • Marzec 1726</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 70. Wielki Czwartek, ogródki i dublet fol. 215v (skany #433–#438)</h4>
          <p>Zajścia jarmarczne, intromisja na ogród Kanaskowski i za Bramą Lubelską, inkwizycja Jana Malborskiego o noc Wielkiego Czwartku oraz dublet mikrofilmowy karty 215v (#437–#438).</p>
          <div class="meta">Skany: #433–#438 • Kwiecień–Maj 1726</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 71. Ogródek Więckowski i plac dla Samsona Dawidowicza (skany #439–#444)</h4>
          <p>Proces Jana Chordejowskiego z Marcinem Kozą o ogródek Więckowski (apelacja do Trybunału), obdukcja Chomulów z Wyżnicy oraz nadanie placu Samsonowi Dawidowiczowi przez komisarzy ordynata.</p>
          <div class="meta">Skany: #439–#444 • Maj 1726</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 72. Inwentarz 294 zł i chorągwi kościelnych oraz proces o czary (skany #445–#450)</h4>
          <p>Kontrakt najmu Nowackiego z Kozą, szczegółowy spis rzeczy odebranych złodziejowi (294 zł, kontusz, chorągwie IHS), oskarżenie o czary i mleko (#449) oraz sprzedaż gruntu za 100 zł (#450).</p>
          <div class="meta">Skany: #445–#450 • Czerwiec–Lipiec 1726</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 73. Regestryk piwa i gorzałki oraz zwolnienie podatkowe (skany #451–#457)</h4>
          <p>Dublet fol. 221v (#451), szczegółowy rachunek kosztów wyrobu gorzałki (46 zł 17 gr) i piwa (36 zł 19 gr), depozyt Trybalskiego oraz zwolnienie z podatku na rok dla Marcina Zdyba.</p>
          <div class="meta">Skany: #451–#457 • Lipiec 1726</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 74. Eksmisja Rudkowskiego i spis dobytku dla Pilaszkiewicza (skany #458–#463)</h4>
          <p>Dekret nakazujący Matyjaszowi Rudkowskiemu ustąpienie z domu i 6 funtów wosku do kaplicy NMP Różańcowej, inwentarz przekazanego dobytku (#462) oraz wyrok za pobicie na weselu (#463).</p>
          <div class="meta">Skany: #458–#463 • Lipiec–Sierpień 1726</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 75. Bójki w Stróży i Wilkołazie oraz opór przeciw strażnikom (skany #464–#468)</h4>
          <p>Obdukcje chłopów z Wilkołaza i Stróży (#464–#465), wyrok na Radaczową i Szymkową Wdowę za rzucanie kamieniami w strażników w sprawie rotmistrza oraz protestacja w cechu (#467).</p>
          <div class="meta">Skany: #464–#468 • Sierpień–Wrzesień 1726</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 76. Kuna z workiem nad głową i taksacja Balasy (skany #469–#475)</h4>
          <p>Kara kuny z workiem dla Stanisława Balasy w sprawie Ichima Dawidowicza (#469), taksacja ruchomości Balasy na 93 zł 15 gr (#473), sprawa o ogródek Ruciński oraz spory z Chordejowskim (#474–#475).</p>
          <div class="meta">Skany: #469–#475 • Wrzesień–Październik 1726</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 77. Winiarnia Rubinka i napaść Kołodyńskich (skany #476–#482)</h4>
          <p>Wyrok Antoniego Nowackiego z Janem Chordejowskim, pozew z Zamku Zamojskiego, intromisja winiarni Moszka Rubinka (#479) oraz obdukcje po napaści braci Kołodyńskich (#481–#482).</p>
          <div class="meta">Skany: #476–#482 • Październik–Listopad 1726</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 78. Prawo miejskie i spór o 50 czerwonych złotych (skany #483–#487)</h4>
          <p>Wpisy prawa miejskiego z końca 1726 r. (#483), pierwsze akta 1727 r. (#485) oraz protestacja starszego lubelskiego Wigdora Markowicza przeciw Józefowi Rabinowi Opolskiemu o spalony kwit na 50 czerwonych złotych (#486).</p>
          <div class="meta">Skany: #483–#487 • Listopad 1726 – Styczeń 1727</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 79. Furman do Wrocławia, taksa zbóż i chłosta pod pręgierzem (skany #488–#494)</h4>
          <p>Dublet fol. 240r (#488–#489), spór Berka Chayki z furmanem Prędotą o kurs do Wrocławia, taksacja odzieży (22 zł 1 gr), chłosta Kazimierza Kępy pod pręgierzem (#492) i taksa śródpostna zbóż z 1727 r. (#494).</p>
          <div class="meta">Skany: #488–#494 • Luty–Kwiecień 1727</div>
        </article>
        <article class="analytic-card">
          <h4>Karta 80. Obraza wójta Frankiewicza i fura do Kazimierza (skany #495–#500)</h4>
          <p>Chałupka za Bramą Krakowską ku kościółkowi Loretańskiemu (#495), sprawa wójta Kaspra Frankiewicza z Janem Łodzonkiem, plac Chaima Herszkowicza za 36 zł oraz proces Szai Koplika o furę do Kazimierza (#499–#500).</p>
          <div class="meta">Skany: #495–#500 • Kwiecień–Czerwiec 1727</div>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 81. Przyjęcia prawa miejskiego za prezydencji Szymona Stankiewicza (1727 r., #504)</h3>
            <span class="badge">Genealogia i obywatelstwo</span>
          </div>
          <p>Cztery kolejne wpisy na <code>fol. 247v</code> dokumentują napływ nowych obywateli w pierwszym kwartale 1727 r.: Józef Latosiewicz i Michał Żminda (22 I), Wojciech Kochoń i Józef Baradziej (9 II), Antoni Latosiewicz i Kazimierz Bzdzik (5 III) oraz Maciej Celej i Stanisław Myśliński (5 III).</p>
          <p><strong>Znaczenie badawcze:</strong> Zestawienie terminów (styczeń–marzec 1727) i par wpisowych potwierdza procedurę jednoczesnego przyjmowania mieszczan podczas sesji radzieckich pod przewodnictwem prezydenta Szymona Stankiewicza.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 82. Spór o ćwierć Pilachowską i dublet mikrofilmowy fol. 251r (#511–#516)</h3>
            <span class="badge">Kodykologia i grunty</span>
          </div>
          <p>Spadek po Szymonie Tokarczyku (ćwierć Pilachowska i ogród Nowakowski) wywołał wieloetapowy proces Mikołaja Biegaja i Tomasza Trojczaka z Matyjaszem Tokarczykiem i Matyjaszem Skangą, zakończony taksacją na 40 zł (2 raty po 20 zł) i kwitacją Maryasza Tokarczyka (#516).</p>
          <p><strong>Uwaga kodykologiczna:</strong> Na skanach <code>#511</code> i <code>#512</code> mikrofilm 110405 zawiera dwukrotne sfotografowanie tej samej strony <code>fol. 251r</code>, co odnotowano przy zachowaniu pełnej numeracji skanów.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 83. Autografy, znaki krzyżyka i zmiana na urzędzie burmistrza (#502, #507–#508, #516, #519)</h3>
            <span class="badge">Dyplomatyka i ustrój</span>
          </div>
          <p>Partia 21 obfituje w znaki autentyczności pisma: własnoręczne podpisy złożyli <code>Matyjasz Koszykowicz</code> (#502) i <code>Franciszek Gorzałkowski</code> (#508), zaś znaki krzyżyka przy komplanacji i kwitacji postawili Jakub Dubay (#507) oraz <code>Maryasz Tokarczyk</code> (#516).</p>
          <p><strong>Przekazanie władzy:</strong> Na <code>fol. 255r</code> (#519) ustępujący Adam Wilczyński przekazał rezydencję burmistrzowską Wawrzyńcowi Pilaszkowiczowi, który dotychczas pełnił także funkcję pisarza miejskiego.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 84. Ciężar podwodowy i spory z udziałem wojska oraz dzierżawców (#520–#525)</h3>
            <span class="badge">Wojskowość i handel</span>
          </div>
          <p>Jesienne zapiski z 1727 r. pokazują napięcia związane z obowiązkiem podwodowym do Stróży (pobicie przy podwodzie kucharzy i napaść wojskowych według relacji Marcina Cwieki, Łukasza Gorzycy, Wawrzyńca Pilaszkiewicza i Bartosza Zdyba, #522–#524) oraz konflikt z dzierżawcą gorayskim Panem Godowskim (#520).</p>
          <p><strong>Sprawy gospodarcze:</strong> Wpis #525 zamyka wyrok na rzecz Ozyjasza Moszkowicza przeciw Tomaszowi Tyrawskiemu o wywiezienie żyda winiarza i straty zbożowe na sumę 166 zł.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 85. Waga kotłów i naczyń browarnych na Ratuszu oraz taksa zboża śródpostnego (1727–1728, #526, #546)</h3>
            <span class="badge">Gospodarka i metrologia</span>
          </div>
          <p>Na <code>fol. 258r</code> (#526) urząd przeprowadził dokładną kontrolę wagi miedzi browarnej (banie 32½ i 98 funtów, kotły 139, 96 i 64½ funta, obręcz 24½ funta), a na <code>fol. 268r</code> (#546) ogłosił cennik <em>Śródpostnego Targu Zboża Różnego</em> w 1728 r.: pszenica ozima 9 zł, groch 9 zł, pszenica jara 8 zł, żyto ozime 6 zł, jęczmień 4 zł 20 gr, tatarka 4 zł, owies 3 zł.</p>
          <p><strong>Znaczenie badawcze:</strong> Zestawienie cen zbóż i wagi aparatury piwowarskiej dostarcza bezpośrednich wskaźników koniunktury rynkowej i rzemieślniczej Kraśnika w latach 1727–1728.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 86. Elekcja i przekazanie prezydencji Adamowi Wilczyńskiemu (24 I 1728, #536)</h3>
            <span class="badge">Ustrój miejski</span>
          </div>
          <p>Na dole karty <code>fol. 263r</code> (#536) odnotowano dokładną datę zmiany najwyższego urzędu wykonawczego miasta: 24 stycznia 1728 r. Adam Wilczyński odebrał prezydencję od ustępującego Szymona Frankiewicza.</p>
          <p><strong>Kontekst polityczny:</strong> Przekazanie urzędu nastąpiło bezpośrednio po głośnym zatargu Frankiewicza ze Stanisławem Reliankiem w gospodzie u Jakuba Łyski (#533–#536).</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 87. Dyscyplina w cechu szewskim i udział braci cechowych w procesach (#528–#530, #541–#544)</h3>
            <span class="badge">Cechy i sądownictwo</span>
          </div>
          <p>Partia 22 dokumentuje dwa duże kryzysy w cechu szewskim: pobicie braci przez starszego cechmistrza Mikołaja Okunia i podcechmistrza Jana Potokowicza zakończone karą 6 zł na świecę i oliwę oraz tygodniem więzienia (#528–#530), a także bójkę po stypie u Maryanki z udziałem cechmistrza Michała Żmindy oraz braci Kazimierza Stachowicza i Kazimierza Barankowicza (#541–#544).</p>
          <p><strong>Wartość źródłowa:</strong> Zeznania pięciu świadków na #541–#543 szczegółowo odtwarzają obyczajowość towarzyską i hierarchię cechową rzemieślników.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 88. Mikronarracja obyczajowa i pogoń za koniem na jarmarku (#549–#550)</h3>
            <span class="badge">Życie codzienne</span>
          </div>
          <p>Akta z <code>fol. 269v–270r</code> (#549–#550) w sprawie szlachetnego Mariana Rzeczyckiego przeciw Stanisławowi Reliankowi i Stanisławowi Pyzkowi zawierają wyjątkowo plastyczny opis nocnego pościgu konnego z Kraśnika przez rzekę, Budzyń i Rzeczyce po odzyskanie konia u Adama Korza i powrót do gospody Żyżków.</p>
          <p><strong>Stan zachowania kart:</strong> Należy odnotować ukruszenie dolnego grzbietu kart <code>fol. 264v–265v</code> (#539–#541), które częściowo uszkodziło końcowe wiersze wpisów.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 89. Elekcja prezydenta Adama Wilczyńskiego i szafarzy pogłównego (23 VIII 1728, #561)</h3>
            <span class="badge">Ustrój i skarbowość</span>
          </div>
          <p>W wigilię św. Bartłomieja (23 sierpnia 1728 r., <code>fol. 275v</code>) Adam Wilczyński przejął prezydencję z rąk Adama Potokowicza. Jednocześnie wyznaczono szafarzy do poboru pogłównego jesiennego na wrzesień: radnego Jana Potokowicza oraz ławnika Marcina Stachowicza.</p>
          <p><strong>Znaczenie badawcze:</strong> Zestawienie elekcji ze stycznia (#536) i sierpnia 1728 r. (#561) ukazuje rytm roszad między Adamem Wilczyńskim, Szymonem Frankiewiczem i Adamem Potokowiczem na szczycie władz miejskich.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 90. Konflikt o autonomię synagogi i list libertacyjny z Lublina (#560)</h3>
            <span class="badge">Kahał i sądownictwo</span>
          </div>
          <p>Krawiec Fait Joskowicz oskarżył przed sądem miejskim własnego syna Złotnika o ciężkie pobicie i zajechanie drogi do Janowca, wskazując, że syn odwołał się ponad starszymi kraśnickimi aż do starszych lubelskich i przywiózł list libertacyjny do synagogi kraśnickiej.</p>
          <p><strong>Wartość źródłowa:</strong> Akt ukazuje dwuinstancyjne napięcia między sądownictwem kahalnym (lokalnym i ziemskim lubelskim) a miejskim urzędem wójtowsko-ławniczym.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 91. Dublet mikrofilmowy fol. 279r oraz krzyżyki przedmieszczan lubelskich (#568–#569, #572)</h3>
            <span class="badge">Kodykologia i dyplomatyka</span>
          </div>
          <p>Na skanach <code>#568</code> i <code>#569</code> mikrofilm 110405 zawiera dwukrotne sfotografowanie tej samej strony <code>fol. 279r</code> (z dokończeniem donacji Grymuzów dla Stachowiczów, inkwizycją młynarza Brzesia oraz komplanacją Piotrowczyka z Pyzkiem).</p>
          <p><strong>Znaki autentyczności:</strong> Na <code>fol. 280v</code> (#572) przedmieszczanie lubelscy Jędrzej i Zofia Pcionowie opatrzyli komplanację z doktorem zamojskim Ozyjaszem Moszkowiczem własnoręcznymi znakami krzyżyka, a na <code>fol. 271r</code> (#552) podpisał się własnoręcznie Moszek Jakubowicz.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 92. Przeskok chronologiczny księgi 1728 → 1731 na karcie fol. 281r (#573–#575)</h3>
            <span class="badge">Chronologia księgi</span>
          </div>
          <p>Mimo ciągłej foliacji rękopisu (<code>fol. 280v → 281r</code>), między grudniem 1728 r. (#572) a grudniem 1731 r. (#573) występuje trzyletnia luka chronologiczna — na górze karty <code>281</code> dopisano wyraźny nagłówek roczny <code>1731.</code></p>
          <p><strong>Nowy skład urzędu w 1731 r.:</strong> W pierwszym zapisie intromisji z grudnia 1731 r. (#573) występują burmistrz Błażej Świątkowski, ławnicy Wojciech Tokarz i Jan Morel oraz pisarz Andrzej Sadowski.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 93. Pokuta kościelna Tomasza Tyrawskiego i obrona autorytetu sądu (#578, #591)</h3>
            <span class="badge">Dyscyplina i prawo</span>
          </div>
          <p>Partia 24 zawiera dwa wyjątkowo wyraziste dekrety dyscyplinarne: w grudniu 1731 r. (#578) Tomasz Tyrawski za znęcanie się nad żoną otrzymał pokutę kościelną (pół kamienia łoju przed Wielki Ołtarz, 5 niedziel leżenia w kapie, 6 zł i 3 dni więzienia), a w styczniu 1732 r. (#591) Janowa Chudzikowa za publiczną zniewagę urzędu została skazana na 3 dni więzienia i 100 plag rózgami.</p>
          <p><strong>Znaczenie badawcze:</strong> Zestawienie obu wyroków pokazuje zarówno symbiozę sądownictwa miejskiego z dyscypliną parafialną, jak i bezwzględną ochronę autorytetu ławy kraśnickiej przed apelacjami i zniewagami.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 94. Rynek ławek synagogalnych i spory wewnątrzgminne (#576–#577, #583, #585, #593, #599)</h3>
            <span class="badge">Gmina żydowska</span>
          </div>
          <p>Aż sześć aktów Partii 24 dotyczy życia gminy żydowskiej: obrotu dwoma ławkami w szkole męskiej i białogłowskiej (180 zł w sporze Rochli z Sarą Wigdorowiczową, #576–#577; zastrzeżenie Judy Berkowicza, #599), zatargu starszego rabina Wigdora Leybusiowicza z syndykiem Majerem o 8 talarów (#585) oraz interwencji urzędu w sprawie pisma dla Zelmana z Lublina (#593).</p>
          <p><strong>Wartość źródłowa:</strong> Dokumenty potwierdzają traktowanie miejsc w obu salach synagogi jako pełnoprawnego, dziedzicznego i zastawnego kapitału majątkowego.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 95. Kontraktacja przedślubna i znaki krzyżyka (#578, #584–#586)</h3>
            <span class="badge">Obyczajowość i dyplomatyka</span>
          </div>
          <p>Proces Kazimierza Słomkowskiego przeciw Janowi Zdybowi i jego zięciowi Wojciechowi Wilczyńskiemu o zerwanie zaręczyn z Anną Zdybówną (#584–#586) dokumentuje wycenę kosztów przedmałżeńskich na 46 zł i ugodę na 24 zł (z czego 10 zł na poczęstunek u Leybusia Boruchowicza).</p>
          <p><strong>Znaki autentyczności:</strong> Zarówno Słomkowski na ugodzie (#586), jak i Wojciech Piotrowczyk, Szymon Młynarczyk oraz Bartosz Rzadkowski na poręczeniu za Wawrzyńca Kozę (#578) złożyli własnoręczne znaki krzyżyka.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 96. Dublet mikrofilmowy fol. 289r oraz spór pisarza Andrzeja Sadowskiego (#589–#590, #595, #598–#599)</h3>
            <span class="badge">Kodykologia i kancelaria</span>
          </div>
          <p>Na skanach <code>#589</code> i <code>#590</code> mikrofilm 110405 zawiera dwukrotne sfotografowanie tej samej strony <code>fol. 289r</code> (obdukcja Pawła Czaplińskiego, dekret Bartosza Trojczaka z Pawłem Biegajem i sprawa Jana Małborskiego).</p>
          <p><strong>Kryzys w kancelarii:</strong> Na #595 i #598–#599 pisarz przysięgły Andrzej Sadowski sam stanął przed sądem jako pozwany przez Wojciecha Gołanta o uderzenie laską w głowę po wcześniejszej wzajemnej bójce u Wojciecha Jasiewicza.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 97. Dublety mikrofilmowe fol. 294v i fol. 297v oraz podpis hebrajski (#601–#603, #608–#609)</h3>
            <span class="badge">Kodykologia i dyplomatyka</span>
          </div>
          <p>W Partii 25 zidentyfikowano dwa dublety mikrofilmowe: skan <code>#602</code> powtarza <code>fol. 294v</code> (#601), a skan <code>#609</code> powtarza <code>fol. 297v</code> (#608). Na <code>fol. 294v</code> znajduje się autograf Tomasza Tyrawskiego, a na <code>fol. 295r</code> (#603) własnoręczny podpis Mendla Abramowicza w alfabecie hebrajskim.</p>
          <p><strong>Znaczenie badawcze:</strong> Dwujęzyczne potwierdzenia w jednej księdze miejskiej stanowią bezpośredni dowód równoprawnego honorowania podpisów hebrajskich przez urząd kraśnicki.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 98. Targ śródpostny 1732 r. miarą lubelską i stabilność cen zbóż (#606)</h3>
            <span class="badge">Gospodarka i metrologia</span>
          </div>
          <p>W Niedzielę Laetare 1732 r. (<code>fol. 296v</code>, #606) urząd zapisał cennik <em>Targu Śrzodopostnego każdego Zboża miarą Lubelską</em>: pszenica ozima i jara po 9 zł, żyto ozime i jare po 6 zł, groch po 8 zł, jęczmień po 4 zł, tatarka po 4 zł 10 gr, owies po 2 zł 10 gr.</p>
          <p><strong>Porównanie z 1728 r.:</strong> Ceny głównych zbóż (pszenica 9 zł, żyto 6 zł) utrzymały się na poziomie z 1728 r. (#546), przy lekkim spadku cen grochu (z 9 do 8 zł), jęczmienia (z 4 zł 20 gr do 4 zł) i owsa (z 3 zł do 2 zł 10 gr).</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 99. Rzemieślnicy zamiejscowi na jarmarkach i kult św. Jana Nepomucena (#618)</h3>
            <span class="badge">Handel i religijność</span>
          </div>
          <p>Dekret z <code>fol. 302r</code> (#618) rozstrzygnął spór jarmarczny między przyjezdnymi kramarzami — Jędrzejem i Mateuszem Leśniowskimi z Radomyśla [lub Radomia] oraz Józefem Okrasińskim z Urzędowa — gwarantując swobodę handlu na wszystkich jarmarkach i odpustach pod wadium 15 grzywien.</p>
          <p><strong>Nowy kult:</strong> W tym samym akcie z 1732 r. widnieje nagłówek sesji sądowej w święto św. Jana Nepomucena (kanonizowanego zaledwie trzy lata wcześniej, w 1729 r.).</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 100. Kwerenda w księgach wieczystych oraz nadzór Samuela Wierzbowskiego (#612, #621, #625)</h3>
            <span class="badge">Kancelaria i Ordynacja</span>
          </div>
          <p>Na <code>fol. 303v</code> (#621) urząd dokonał kwerendy w kilku księgach miejskich wieczystych w poszukiwaniu tytułu własności winiarni po Icku Jarosławskim, po czym nadał ją Ickowi Mendlowiczowi i Hodyce Jarosławskiej z czynszem widerkaufowym dla Michała Posoniaka.</p>
          <p><strong>Rola ekonoma generalnego:</strong> Akty #612 i #625 potwierdzają bezpośredni nadzór Samuela Wierzbowskiego, ekonoma generalnego całej Ordynacji Zamojskiej, zarówno nad dekretami kahalnymi, jak i nad przydziałem placów miejskich.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 101. Echo wojny o sukcesję polską 1733 r. w gospodzie u Rochli (#646–#647)</h3>
            <span class="badge">Historia polityczna</span>
          </div>
          <p>Na <code>fol. 316r</code> (#646, grudzień 1733 r.) burmistrz Szymon Frankiewicz i świadek Paweł Wilkoś z Biłgoraja zeznali, że podchmielony kotlarz Jan Fissier krytykował w szynku zaciąg załogi miejskiej przez Wilczyńskiego i Pilaszkiewicza oraz mówił głośno o marszu elektora saskiego Fryderyka (Augusta III) w 30 tysięcy na koronację do Krakowa i braniu pieniędzy przez panów polskich w rywalizacji z Leszczyńskim.</p>
          <p><strong>Znaczenie badawcze:</strong> Bezpośredni zapis opinii politycznej rzemieślnika w trakcie podwójnej elekcji 1733 r. stanowi unikatowe źródło do recepcji wojny sukcesyjnej w małym mieście Ordynacji Zamojskiej.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 102. Dziesięcioletni audyt finansowy cechu szewskiego (1734 r., #649–#650)</h3>
            <span class="badge">Cechy i rachunkowość</span>
          </div>
          <p>W styczniu 1734 r. (<code>fol. 317v–318r</code>) rozstrzygnięto spór o rachunkowość cechu szewskiego między byłym cechmistrzem Michałem Grymuzą a Mikołajem Okuniem. Grymuza rozliczył przed burmistrzami Szymonem Marszałkiem i Andrzejem Zdybiowiczem perceptę (94 zł 10 gr) i expensę (94 zł 9 gr) z superatą 28 zł 3 gr, podczas gdy Okuń nie przedstawił rejestrów za 9,5–10 lat.</p>
          <p><strong>Wartość źródłowa:</strong> Akt ilustruje kontrolę finansową rady miejskiej nad budżetami cechów rzemieślniczych.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 103. Przeskok chronologiczny 1732 → 1733 oraz stan zachowania kart (#629–#634)</h3>
            <span class="badge">Kodykologia i chronologia</span>
          </div>
          <p>Karty <code>fol. 307v–309v</code> (#629–#633) wykazują znaczne ubytki papieru przy krawędziach (szczególnie <code>fol. 309v</code> na #633). Na <code>fol. 310r</code> (#634) następuje kolejny wyraźny przeskok chronologiczny w księdze — z lata 1732 r. bezpośrednio do listopada 1733 r.</p>
          <p><strong>Uwaga archiwalna:</strong> Mimo ciągłości numeracji kart (<code>309 → 310</code>), między czerwcem 1732 r. a listopadem 1733 r. brakuje zapisów sesji sądowych z ponad roku.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 104. Proces kryminalno-obyczajowy z Suchyni i wzmianka o pożarze miasta (#627, #629)</h3>
            <span class="badge">Prawo i klęski</span>
          </div>
          <p>Na <code>fol. 307v</code> (#629) wpisano rzadką w aktach miejskich dobrowolną konfessatę kryminalną z polecenia dworskiego w sprawie kazirodztwa Jana Muszki i Maryny Smoczkówny ze wsi Suchyni. Z kolei na <code>fol. 306v</code> (#627) w rezygnacji Jędrzeja Jankowicza utrwalono pamięć o pożarze miasta, w którym spłonęła chałupa.</p>
          <p><strong>Znaczenie badawcze:</strong> Wzmianki te poszerzają obraz kompetencji sądu wójtowsko-ławniczego oraz materialnych skutków pożarów w Kraśniku w pierwszej połowie XVIII wieku.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 105. Przeskok chronologiczny 1734 → 1736 i notowania cen zboża (#657, #661, #665, #667)</h3>
            <span class="badge">Gospodarka i chronologia</span>
          </div>
          <p>Na <code>fol. 321v</code> (#657) księga przechodzi z 1734 r. bezpośrednio do stycznia 1736 r., pomijając rok 1735. W 1736 r. wpisano trzy pełne taksy cen zboża miary lubelskiej na targach kraśnickich: śródpostnym (#661), świątecznym (#665) i świętojańskim (#667), pokazujące sezonowy wzrost ceny pszenicy ozimej z 12 zł na 15 zł i 18 zł za korzec.</p>
          <p><strong>Znaczenie badawcze:</strong> Ciąg notowań rynkowych pozwala dokładnie śledzić wahania cen zbóż w Kraśniku w pierwszej połowie 1736 roku.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 106. Architektura i wyposażenie chałupy mieszczańskiej w inwentarzu z 1736 r. (#660)</h3>
            <span class="badge">Kultura materialna</span>
          </div>
          <p>Inwentarz chałupy zmarłych Pawła Chrzanowskiego i Reiny Koziolanki na <code>fol. 323r</code> (#660) opisuje detalicznie konstrukcję budynku: drzwi wejściowe na biegunie drewnianym z klamką, kuchenkę w sieni, komorę z wrzeciądzem żelaznym i dwoma skoblami, dwoje drzwi na ogródek, dwa piece w izbie (kaflowy i chlebowy z kominem) oraz okna z określonymi szybami.</p>
          <p><strong>Wartość źródłowa:</strong> Zapis daje rzadki, techniczny wgląd w standard budownictwa mieszkaniowego przedmieść i miasta w XVIII w.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 107. Podpis hebrajski syndyka synagogi oraz taksy zastawów żydowskich (#664, #666, #672–#673)</h3>
            <span class="badge">Gmina żydowska i prawo</span>
          </div>
          <p>Na <code>fol. 325r</code> (#664) odbiór rzeczy zrabowanych i taksowanych (żupany z 26 parami srebrnych haftek, tales) poświadczył własnoręcznym podpisem hebrajskim Majer Sendyk synagogi kraśnickiej. W 1736 r. odnotowano też taksę zastawionej spódnicy karmazynowej u Lejbusia Boruchowicza przez krawca Wulfa Jaskowicza (#666) oraz szat zmarłej Marcinowej Stachowiczowej u Szapsy Lewkowicza (#672–#673).</p>
          <p><strong>Znaczenie badawcze:</strong> Dokumenty te pokazują formalny udział starszych i syndyków kahalnych w procedurach dowodowych i kredytowych sądu miejskiego.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 108. Obraza burmistrza, bójki w cechu szewskim i ślad obecności wojsk moskiewskich (#653–#657, #666–#670)</h3>
            <span class="badge">Ustrój i społeczeństwo</span>
          </div>
          <p>Wyrok przeciw Sebastyanowi Bartoszkowi za znieważenie burmistrza Andrzeja Zdybiowicza (#654) nałożył po 2 grzywny m.in. na kaplicę Matki Bożej Różańcowej i dwór, podkreślając, że konfuzja burmistrza jest konfuzją całego sądu. W sprawie Łukasza Wójcika z Wojciechem Grząbką (#666–#667) utrwalono wzmiankę o wojskach moskiewskich (<em>«ktorego Moskwa w pozwanego domu zabili»</em>), a w lipcu 1736 r. wybrano Adama Posoniackiego nowym starszym cechmistrzem szewskim (#669–#670).</p>
          <p><strong>Wartość źródłowa:</strong> Zestaw aktów łączy lokalną politykę cechową z realiami przemarszów wojskowych doby wojny o sukcesję polską.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 109. Przemieszana składka 1733/1736 w strukturze woluminu (#676–#700)</h3>
            <span class="badge">Kodykologia</span>
          </div>
          <p>Karty <code>fol. 331r–343r</code> wykazują nietypowe przemieszanie chronologiczne: skany #676–#677 (<code>fol. 331</code>) zawierają akta z października–listopada 1733 r., #678–#679 (<code>fol. 332</code>) wracają do września 1736 r., natomiast od #680 (<code>fol. 333r</code>) do #700 (<code>fol. 343r</code>) wpisano ciągły blok aktów z maja–czerwca 1733 roku.</p>
          <p><strong>Znaczenie badawcze:</strong> Obserwacja dowodzi, że podczas oprawy księgi luźne lub starsze składki z 1733 r. zostały zszyte za aktami z 1736 roku.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 110. Pobicie Piotra Wolaka przez syna Majera Sendyka i podpis administratora (#695–#697)</h3>
            <span class="badge">Prawo i administracja</span>
          </div>
          <p>W czerwcu 1733 r. sąd złożony w obecności administratora klucza kraśnickiego Jana Borzęckiego rozstrzygnął sprawę pobicia katolika Piotra Wolaka przez syna syndyka żydowskiego Majera Sendyka. Wyrok nałożył łączną grzywnę 26 grzywien (6 dla kaplicy Matki Bożej Różańcowej, 10 stronie, 5 zamkowi stróskiemu i 5 sądowi) oraz 3 dni więzienia, co Borzęcki potwierdził własnoręcznym podpisem.</p>
          <p><strong>Wartość źródłowa:</strong> Zapis ilustruje bezpośredni nadzór administracji ordynackiej nad wyrokami w sprawach między mieszczanami chrześcijańskimi a ludnością żydowską.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 111. Sprawa modliborska, odwołanie słów pod ławą i atestacja szlachecka (#694, #698–#699)</h3>
            <span class="badge">Sądownictwo i obyczaje</span>
          </div>
          <p>W procesie Stanisława Kilianka przeciw Janowi Jazdzykowi o publiczne zarzucanie kradzieży z ołtarza na jarmarku w Modliborzycach aktor przedstawił zarówno pisemne świadectwo spod pieczęci klasztoru modliborskiego, jak i własnoręczną atestację szlachcica Jana Franciszka Lubego, towarzysza chorągwi wojewody lubelskiego. Sąd skazał Jazdzyka na symboliczną karę «odszczekania» słów pod ławą (<em>«po podławiu po trzy razy mówić»</em>).</p>
          <p><strong>Znaczenie badawcze:</strong> Akt dokumentuje powiązania jarmarczne Kraśnika z Modliborzycami oraz przetrwanie tradycyjnej kary hańbiącej odwołania oszczerstwa pod ławą.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 112. Ochrona stawów dworskich, śluby «na wiarę» i ślad wojsk moskiewskich (#690–#695)</h3>
            <span class="badge">Dwór i obyczajowość</span>
          </div>
          <p>Dekret dworski z 1733 r. (#690–#691) zakazał winiarzom i młynarzom połowu ryb w stawie dworskim pod karą 60 plag na rynku i groźbą odesłania do więzienia w Zamościu. Z kolei skazanie Antoniego Petrykowskiego za trzyletnie życie z kobietą bez ślubu kościelnego (#694–#695) ukazuje kontrolę obyczajową sądu miejskiego, a wzmianka o 20 zł schowanych w szafie <em>«podczas Moskwy»</em> (#692) potwierdza lokalny ślad przemarszu wojsk w 1733 roku.</p>
          <p><strong>Wartość źródłowa:</strong> Wpisy ukazują szeroki zakres kompetencji karnych sądu miejsko-dworskiego od ekologii gospodarczej po prawo małżeńskie.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 113. Uniwersał Ordynata Michała Zdzisława Zamoyskiego o monopolu hamerni w Sopocie (#707)</h3>
            <span class="badge">Gospodarka i prawo ordynackie</span>
          </div>
          <p>Na <code>fol. 346v</code> (#707) wpisano kopię uniwersału Ordynata Zamoyskiego z 24 czerwca 1733 r., zakazującego mieszkańcom miast ordynackich i arendarzom wiejskim wożenia miedzi i kotłów do obcych hamerni pod groźbą ich konfiskaty na rzecz arendarza hamerni ordynackiej w Sopocie.</p>
          <p><strong>Znaczenie badawcze:</strong> Dokument ilustruje praktyczne egzekwowanie monopolu przemysłowego Ordynacji Zamojskiej w handlu i naprawie miedzi na terenie Kraśnika.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 114. Testament Bartosza Mendali i Katarzyny Ratajówny z Blinowa oraz opieka na starość (#711–#713)</h3>
            <span class="badge">Rodzina i spadkobranie</span>
          </div>
          <p>Trzystronicowy zapis testamentowy Bartosza Mendali i Katarzyny Ratajówny z Blinowa (<code>fol. 348v–349v</code>) szczegółowo reguluje podział dwóch ćwierci roli między syna Stanisława i córkę z zięciem, zabezpiecza 50 zł dla wnuczki Katarzyny Ubaldzionki (z 200 zł wniesionego posagu), określa wymiar zagonów i orania na utrzymanie sędziwych rodziców oraz kwestię spłaty podatków za 1734 rok.</p>
          <p><strong>Wartość źródłowa:</strong> Jest to wzorcowy przykład mieszczańsko-kmiecej umowy dożywocia i zabezpieczenia sierot w realiach Kraśnika.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 115. Wyrok w cechu tkackim na Jana Morela i zamiana nieruchomości za 80 zł (#717–#721)</h3>
            <span class="badge">Cechy i obrót ziemią</span>
          </div>
          <p>Dekret z czerwca 1734 r. (#719) skazał cechmistrza tkackiego Jana Morela za pobicie i znieważenie braci Latoszowiczów podczas robienia świec na łącznie 11 grzywien kary, tydzień więzienia na skarbnicy oraz zalecenie wyboru nowego cechmistrza. Równolegle na #720–#721 sfinalizowano równoczesną zamianę ćwierci pola Tyrawskiej na chałupę Pankowską (po 80 zł) między pisarzem Andrzejem Sadowskim a młynarzem Stanisławem Wilczyńskim.</p>
          <p><strong>Znaczenie badawcze:</strong> Akty pokazują mechanizm odpowiedzialności dyscyplinarnej starszych cechowych oraz złożone transakcje zamienne na rynku nieruchomości.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 116. Identyfikacja dubletu mikrofilmowego fol. 354v (#723 / #724) oraz konsens ekonoma (#714, #723–#724)</h3>
            <span class="badge">Kodykologia</span>
          </div>
          <p>W Partii 29 zidentyfikowano kolejną klatkę podwójną mikrofilmu: skany #723 oraz #724 przedstawiają tę samą kartę <code>fol. 354v</code> (intromisja Szulcińskiego, pobicie Adamowej Głowackiej, wizja dziecka Latoszowicza). Na uwagę zasługuje także wyrok z #714 potwierdzający nadrzędność konsensu ekonoma generalnego Samuela Wierzbowskiego nad działaniami sądu miejskiego.</p>
          <p><strong>Uwaga archiwalna:</strong> Zachowanie obu numerów skanów w bazie przy czytelnym oznaczeniu dubletu zapewnia 100% zgodność z numeracją portalu Szukaj w Archiwach.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 117. Dział roku 1735, podwody do Opola i ceny zboża na targach (#727, #729)</h3>
            <span class="badge">Chronologia i gospodarka</span>
          </div>
          <p>Na <code>fol. 356r</code> (#727) umieszczono uroczysty nagłówek roku 1735, otwierający blok aktów z tego roku wszyty za kartami 1734 i 1736 r. W pierwszym wpisie szafarz Mikołaj Grzymek z trzema burmistrzami szukał koni na podwody z prowiantem do Opola, a na #727 i #729 zapisano trzy pełne notowania cen zbóż (pszenica ozima 7 zł 15 gr – 8 zł, żyto 4 zł – 4 zł 20 gr).</p>
          <p><strong>Znaczenie badawcze:</strong> Zestawienie cen z 1735 r. z cenami z 1736 r. (Partia 27) ujawnia gwałtowny ponad dwukrotny wzrost cen zbóż w Kraśniku między latem 1735 a latem 1736 roku.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 118. Proces o śmierć gospodyni Andrzeja Boguty w 1735 r. (#733–#736)</h3>
            <span class="badge">Prawo karne i obyczaje</span>
          </div>
          <p>Sprawa Andrzeja Boguty przeciw komornikowi Józefowi Furmanowi (<code>fol. 359r–360v</code>) stanowi rzadki przykład oceny związku przyczynowego w dawnym sądownictwie miejskim: mimo że gospodyni zmarła w siódmym dniu po rzuceniu jej o ziemię, sąd uwzględnił, iż po pobiciu dźwigała jeszcze we młynie pszenicę i żyto, skazując Furmanów na 10 zł kosztów pogrzebu, 5 grzywien i 3 dni więzienia.</p>
          <p><strong>Wartość źródłowa:</strong> Bogate zeznania sąsiadek dają żywy obraz konfliktów między właścicielami domów a komornikami w Kraśniku.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 119. Rachunki szelągowe Jakubowej Zyskowej z Manesem i przysięga na rodale (#745–#746)</h3>
            <span class="badge">Kredyt i relacje żydowskie</span>
          </div>
          <p>W dekrecie między Jakubową Zyskową a Eliaszową Jaśkową i jej zięciem Manesem (#745–#746) dokładnie przeliczono 53 naczynia trunków po 8 szelągów (<code>4 zł 21 gr 1 szel.</code>) przy 1 groszu = 3 szelągach. W kwestii spornych <code>11 zł 8 gr 2 szel.</code> sąd nakazał Manesowi przysięgę z żoną <em>«w Bożnicy na Rodale»</em>.</p>
          <p><strong>Znaczenie badawcze:</strong> Akt potwierdza zarówno precyzję obrachunków drobnomieszczańskich z karczmarzami żydowskimi, jak i stosowanie żydowskiej przysięgi na Torę (rodał) przez sąd kraśnicki.</p>
        </article>
        <article class="analytic-card">
          <div class="analytic-header">
            <h3>Karta 120. Podpis hebrajski Abrozy Pinkwasowicza oraz kowalstwo pod wartą żołnierską (#744, #748–#749)</h3>
            <span class="badge">Wojsko i gmina żydowska</span>
          </div>
          <p>Na <code>fol. 366v</code> (#748) Żyd Abroza Pinkwasowicz potwierdził własnoręcznym podpisem hebrajskim pełne rozliczenie z miastem i pospólstwem za siano, owies i krowę za 15 bitych talarów. Na #744 sąd rozstrzygnął spór kowali Franciszka Kosiołty i Wojciecha Żakowskiego o kucie koni dla żołnierzy pod wartą, a na #749 odnotowano powrót księgi do akt z jesieni 1736 roku.</p>
          <p><strong>Wartość źródłowa:</strong> Dokumenty te łączą ślady ciężarów wojskowych doby bezkrólewia z praktyką rozliczeń kredytowych miasta z obywatelami żydowskimi.</p>

        <div class="card">
            <div class="card-header"><span>Karta 121 • Skany #751–#757 (1732; X 1736)</span><span class="tag">Wklejka / Nieruchomości</span></div>
            <p><strong>Zakres:</strong> fol. 368r–371r. Wszyta karta z 1732 r. (kwitacja J. Fijałkowicza dla Sz. Szankiewicza na 20 zł, inkwizycja A. Piotrowczyka, intromisja S. Myśliwca za 50 zł, podział Adamowej Wilczyńskiej) oraz powrót do X 1736: śledztwo po śladach w domu P. Kudrela, intromisja chałupy M. Frudze za 75 zł i sprzedaż domu przy ul. Lubelskiej Majerowi Eliaszowiczowi za 881 zł 15 gr.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 122 • Skany #758–#762 (XI–XII 1736)</span><span class="tag">Pożar / Kryminał</span></div>
            <p><strong>Zakres:</strong> fol. 371v–373v. Sprawa Ozyi Moszkowicza przeciw Janowi Cwiece o stolik zabrany podczas pożaru miasta i koła (apelacja do S. Wierzbowskiego); wyrok Z. Jelenkowicza przeciw K. Pilaszkiewiczowi i T. Ptasikowiczowi o krowę (46 zł 12 gr, 1/4 kamienia łoju do kaplicy Różańcowej); spór o podwody żołnierskie (Adamowa Wilczyńska vs K. Słomkowski).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 123 • Skany #763–#766 (XII 1736)</span><span class="tag">Obdukcja / Taksy</span></div>
            <p><strong>Zakres:</strong> fol. 374r–375v. Procesy o kobyłę (J. Garczyński vs K. Nowaczkowa), taksy zastawów (m.in. niebieski kontusz M. Grymuzy za 13 zł), oględziny zamarzniętego parobka Michała (od Pawła Biegaja) przywiązanego na saniach przed stodołą K. Czelcia oraz intromisja połowy niwki Łowczyckiej Szymonowi Bani z Budzynia za 90 zł.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 124 • Skany #767–#775 (I–II 1737)</span><span class="tag">Rok 1737 / Proces o czary</span></div>
            <p><strong>Zakres:</strong> fol. 376r–380r. Nagłówek <em>NOVUS ANNUS 1737mus</em> (#767); protestacja cechu szewskiego; wzmianka o śmierci wójta (#768); sprawa szlachcica A. Błażejowskiego o kanaczek; szajka kradzieży świń i intromisja niwki Cwiklińskiej (35 zł, #770–#773); dekret o wyderkaf z niwy Ptasińskiej (100 zł, #773–#774) oraz proces o zadanie czarostwa między Adamową Poskowiczową a kotlarzem Janem Fissierem (#775).</p>
        </div>

        <div class="card">
            <div class="card-header"><span>Karta 125 • Skany #776–#784 (II–III 1737)</span><span class="tag">Czary / Handel opolski</span></div>
            <p><strong>Zakres:</strong> fol. 380v–384v. Wyrok w procesie o czary (Jan Skrzypek skazany na 4 funty wosku); proces o złamanie nogi klaczy pod Pniewem; taksa majątku po Wojciechu Lesiu (32 zł za konie); ugoda arendarzy z młynarzem Jakubem przy administratorze M. Kamińskim (8 korcy 2 ćw.); rozliczenie spółki opolskiej B. Strzałkowskiego i S. Myśliwca (857 zł 3 gr); sprzedaż zagonów niwki Buczyńskiej za 24 zł.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 126 • Skany #785–#791 (1728–XI 1729)</span><span class="tag">Wklejka 1728–1729</span></div>
            <p><strong>Zakres:</strong> fol. 385r–388v. Nadanie ogródka Osietkowski Dominikowi Młynarskiemu (1728 r.); inkwizycja i dekret o sukcesję po Stanisławie Kwiatku i Zofii Jardzikównie; bójka Łukasza Wójcika z braćmi Kawkami i M. Gzymkiem u Lejbusia Boruchowicza; znieważenie żony A. Wilgockiego na cmentarzu oraz wyrok między braćmi Bogutami.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 127 • Skany #792–#795 (XII 1729 – I 1730)</span><span class="tag">Komplanacje / Rok 1730</span></div>
            <p><strong>Zakres:</strong> fol. 389r–390v. Sprawa K. Kacimierskiego z Sz. Truśkawką o 45 zł długu sprzed 35 lat; komplanacja P. Kwiatka z W. Kozą (klacz, 20 zł, sprzęty); taksa krów z folwarku wyżnickiego przez rzeźnika J. Bniackiego; nagłówek <em>Novus Annus 1730</em> i dekret Lachmana Komowicza z Janem Barankowiczem (przysięga na rodał).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 128 • Skany #796–#800 (I 1730)</span><span class="tag">Pożar / Sznurek gdański</span></div>
            <p><strong>Zakres:</strong> fol. 391r–393r. Inkwizycja o pożar domu Wilkotarskiego i Herszka Lejbusiowicza oraz spalenie zwojów <em>Dziesięciorga Bożego Przykazania</em> (Zajdel Kopłowicz); pobicie pisarza kompanii Jakuba Tokarczyka na weselu u Pełki Dawidowicza; niesłuszna rewizja u J. Ołochowskiego; rewizja parobka Ignacego ze złotym sznurkiem gdańskim.</p>
        </div>

        <div class="card">
            <div class="card-header"><span>Karta 129 • Skany #801–#810 (I–III 1730)</span><span class="tag">Szczecin / Testament wójta</span></div>
            <p><strong>Zakres:</strong> fol. 393v–398r. Wizja spalonego domu Herszka Lejbusiowicza; inkwizycja porucznika Dawida Herwinga i testimonium o wyjeździe złotnika Abusia Abramowicza do Szczecina (#801–#804); proces bracki ks. Lednickiego; sesja gubernatora Jana Sadowskiego w sprawie kradzieży kramnicy na 176 zł (#805–#806); dyspozycja majątkowa wójta Wawrzyńca Pilaszkiewicza (#809) oraz przysięga na rodał i ugoda z Janem Czelejem (#810).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 130 • Skany #811–#819 (IV–VIII 1730)</span><span class="tag">Intromisje / Pomiary</span></div>
            <p><strong>Zakres:</strong> fol. 398v–402v. Intromisje domów żydowskich (260 zł i 400 zł) oraz zawalenie piwnicy Icka Jarosławskiego (#811, #813); pomiary ulic z rozkazu ordynata i pobicie M. Lejzorowicza (#812); spór W. Tokarza z M. Nowaczkiem przed ekonomem S. Wierzbowskim (#814–#815); rewers urzędowski o odzyskaniu wołu (#816); rozmierzenie ogródka za młynem (#817–#818) oraz obdukcje ran.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 131 • Skany #820–#830 (IX–XI 1730)</span><span class="tag">Rzeczyca / Skarb Solny</span></div>
            <p><strong>Zakres:</strong> fol. 403r–408r. Łacińska protestacja ks. W. Lednickiego przeciw A. Bogucie o skandal w kaplicy w Rzeczycy Księżej (#820–#821); napaść synów Kaspra Frankiewicza na prezydenta A. Wilczyńskiego i przekazanie urzędu M. Rurzyńskiemu (#822); obdukcje braci Kozów i ludzi Skarbu Solnego JKM (#822–#823); procesy z J. Chordejowskim i obrona czci cechu szewskiego (#824–#825); sprawa w Rozwadowie (#830).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 132 • Skany #831–#835 (1730–1791; 1959)</span><span class="tag">Metryka 1791 / Finał J26</span></div>
            <p><strong>Zakres:</strong> fol. 409r–411v i metryka końcowa. Wszyty ekstrakt metryki chrztu Ewy Chobrzyńskiej z kościoła Mariackiego w Krakowie z 26 I 1791 r. (#831, #834); luźna karteczka adresowa i list do towarzysza pancernego Wojciecha Wolfa w Kobiernicach (#832–#833); karta końcowa mikrofilmu nr 110405 z 3 XI 1959 r. (#835) zamykająca 100% Jednostki 26.</p>
        </div>
        </article>'''
main_data_json = json.dumps(main_data, ensure_ascii=False)
gen_data_json = json.dumps(gen_data, ensure_ascii=False)

total_mentions = sum(p.get('liczba_wystapien', len(p.get('wystapienia', []))) for p in gen_data)

html_template = ("""__HEAD_PART__
</head>
<body>

  <!-- TOP NAV -->
  <div class="top-nav">
    <a href="index.html" class="portal-back-link">← Powrót do Portalu Głównego Kompendiów</a>
    <div style="font-family:'JetBrains Mono', monospace; font-size:0.85rem; color:#94a3b8;">
      AP Lublin • Zespół 35/40/0 • Sygn. 35/40/0/1/26 (dawna sygn. 13 / mikr. 110405) [1698–1737]
    </div>
  </div>

  <!-- HERO HEADER -->
  <header class="hero">
    <h1>Akta Miasta Kraśnika – Księga Różnych Czynności Cywilnych (J26)</h1>
    <div class="subtitle">Księga wójtowsko-ławnicza, radziecka i sądu łączonego. Rejestry podatkowe (1698–1737) • Pełna jednostka (skany 1–835 z 835 — 100%) • Sygn. 35/40/0/1/26</div>
  </header>

  <!-- PŁASKI PASEK GŁÓWNYCH ZAKŁADEK (DOKŁADNIE 4 ZAKŁADKI) -->
  <nav class="tabs-nav">
    <button class="tab-btn active" onclick="switchTab('main-tab', this)">
      <span>📊 Tabela Indeksowa Skanów</span>
      <span class="tab-badge" id="mainTabBadge">__MAIN_COUNT__</span>
    </button>
    <button class="tab-btn gold-tab" onclick="switchTab('genealogy-tab', this)">
      <span>👥 Słownik Genealogiczny Mieszkańców</span>
      <span class="tab-badge" id="genTabBadge">__GEN_COUNT__</span>
    </button>
    <button class="tab-btn cyan-tab" onclick="switchTab('monograph-tab', this)">
      <span>📜 Monografia Historyczna i Kancelaria</span>
      <span class="tab-badge">Rozdziały I–CXXXII</span>
    </button>
    <button class="tab-btn purple-tab" onclick="switchTab('analytics-tab', this)">
      <span>💡 Karty Analityczne i Odkrycia</span>
      <span class="tab-badge">Karty 1–132</span>
    </button>
  </nav>

  <main class="container">

    <!-- SEKCJA 1: TABELA GŁÓWNA SKANÓW -->
    <section id="main-tab" class="tab-content active">
      <div class="stats-grid">
        <div class="stat-card primary">
          <div class="stat-title">Postęp Indeksacji Jednostki 26</div>
          <div class="stat-value" id="kpiMainCount">__MAIN_COUNT__</div>
          <div class="stat-desc">Pełna jednostka: skany 1–835 z 835 (metryki, okładka, fol. 1r–411v, 100%) • AP Lublin</div>
        </div>
        <div class="stat-card gold">
          <div class="stat-title">Zindeksowani Mieszkańcy</div>
          <div class="stat-value" id="kpiGenCount">__GEN_COUNT__</div>
          <div class="stat-desc">Wariant 2 • 0 duplikatów tożsamości</div>
        </div>
        <div class="stat-card success">
          <div class="stat-title">Transkrypcje In Extenso</div>
          <div class="stat-value">100% PASS</div>
          <div class="stat-desc">Pełny odczyt całych kart, dublety mikrofilmowe, warianty [?]</div>
        </div>
        <div class="stat-card purple">
          <div class="stat-title">Ramy Chronologiczne Jednostki</div>
          <div class="stat-value">1698–1737 r.</div>
          <div class="stat-desc">132 karty analityczne • 132 rozdziały syntezy</div>
        </div>
      </div>

      <div class="controls-panel">
        <div class="control-group wide">
          <label for="mainSearchInput">Szukaj w rejestrze czynności sądowych:</label>
          <input type="text" id="mainSearchInput" placeholder="Szukaj osoby, paginy, kategorii, opisu sprawy, kwoty lub fragmentu transkrypcji..." oninput="filterMainData()">
        </div>
        <div class="control-group">
          <label for="mainCategoryFilter">Kategoria:</label>
          <select id="mainCategoryFilter" onchange="filterMainData()">
            <option value="">Wszystkie kategorie akt</option>
          </select>
        </div>
        <div class="control-group">
          <label for="mainCenturyFilter">Okres / Rok:</label>
          <select id="mainCenturyFilter" onchange="filterMainData()">
            <option value="">Wszystkie lata / okresy</option>
            <option value="1701">Rok 1701</option>
            <option value="1703">Rok 1703</option>
            <option value="1719">Rok 1719</option>
            <option value="1959">Metryki 1959</option>
            
          </select>
        </div>
        <div class="control-group" style="flex:0 0 auto; display:flex; flex-direction:row; gap:0.5rem; align-items:flex-end;">
          <button class="btn" onclick="resetMainFilters()">Resetuj filtry</button>
          <button class="btn btn-gold" onclick="exportMainCSV()" style="white-space:nowrap;">📥 Eksportuj Indeks CSV</button>
        </div>
      </div>

      <!-- PAGINACJA GÓRNA DLA REJESTRU -->
      <div class="pagination-bar">
        <div class="pagination-info" id="mainPaginationInfo">Pokazywanie pozycji...</div>
        <div class="pagination-controls">
          <button class="page-btn" id="mainPrevBtn" onclick="prevMainPage()">‹ Poprzednia</button>
          <span class="page-indicator" id="mainPageIndicator">1 / 1</span>
          <button class="page-btn" id="mainNextBtn" onclick="nextMainPage()">Następna ›</button>
          <div class="page-jump">
            <span>Skocz do:</span>
            <input type="number" id="mainJumpInput" min="1" value="1" onchange="jumpMainPage(this.value)">
            <button class="page-btn" onclick="jumpMainPage()">Idź</button>
          </div>
        </div>
      </div>

      <!-- TABELA GŁÓWNA (DOKŁADNIE 7 KOLUMN KANONU J40) -->
      <div class="table-wrapper">
        <table id="mainTable">
          <thead>
            <tr>
              <th onclick="sortMainTable('nr_skanu')" style="width: 7%;">Skan ↕</th>
              <th onclick="sortMainTable('strona_pagina')" style="width: 13%;">Pagina ↕</th>
              <th onclick="sortMainTable('data_rok')" style="width: 10%;">Rok ↕</th>
              <th style="width: 24%;">Osoby i Podmioty</th>
              <th onclick="sortMainTable('kategoria')" style="width: 14%;">Kategoria ↕</th>
              <th style="width: 22%;">Opis Sprawy / Treść Aktu</th>
              <th style="width: 10%;">Kwoty / Podatki</th>
            </tr>
          </thead>
          <tbody id="mainTableBody">
            <!-- Renderowane dynamicznie przez JS -->
          </tbody>
        </table>
      </div>

      <!-- PAGINACJA DOLNA DLA REJESTRU -->
      <div class="pagination-bar" style="margin-top: 1rem;">
        <div class="pagination-info" id="mainPaginationInfoBot">Pokazywanie pozycji...</div>
        <div class="pagination-controls">
          <button class="page-btn" id="mainPrevBtnBot" onclick="prevMainPage()">‹ Poprzednia</button>
          <span class="page-indicator" id="mainPageIndicatorBot">1 / 1</span>
          <button class="page-btn" id="mainNextBtnBot" onclick="nextMainPage()">Następna ›</button>
          <div class="page-jump">
            <span>Skocz do:</span>
            <input type="number" id="mainJumpInputBot" min="1" value="1" onchange="jumpMainPage(this.value)">
            <button class="page-btn" onclick="jumpMainPage()">Idź</button>
          </div>
        </div>
      </div>
    </section>

    <!-- SEKCJA 2: SŁOWNIK GENEALOGICZNY -->
    <section id="genealogy-tab" class="tab-content">
      <div class="stats-grid">
        <div class="stat-card gold">
          <div class="stat-title">Mieszkańcy Kraśnika (unikalne profile)</div>
          <div class="stat-value" id="genStatCount">__GEN_COUNT__</div>
          <div class="stat-desc">Wariant 2 • 0 duplikatów tożsamości</div>
        </div>
        <div class="stat-card purple">
          <div class="stat-title">Łączna Liczba Wzmianek</div>
          <div class="stat-value" id="genMentionsCount">__TOTAL_MENTIONS__</div>
          <div class="stat-desc">Zeznania, dekrety, transakcje, asysty</div>
        </div>
        <div class="stat-card cyan">
          <div class="stat-title">De-duplikacja Tożsamości</div>
          <div class="stat-value">100%</div>
          <div class="stat-desc">1 osoba fizyczna = 1 rekord</div>
        </div>
        <div class="stat-card success">
          <div class="stat-title">Format Danych</div>
          <div class="stat-value">CSV + HTML</div>
          <div class="stat-desc">Eksport UTF-8-SIG • 9 kolumn relacyjnych</div>
        </div>
      </div>

      <div class="controls-panel">
        <div class="control-group wide">
          <label for="genSearchInput">Szukaj mieszkańca (nazwisko, imię, wariant, przedmieście, rola):</label>
          <input type="text" id="genSearchInput" placeholder="Szukaj po nazwisku, imieniu, roli, wariancie, numerze skanu..." oninput="filterGenData()">
        </div>
        <div class="control-group">
          <label for="genRoleFilter">Funkcja / Rola:</label>
          <select id="genRoleFilter" onchange="filterGenData()">
            <option value="">Wszystkie role i urzędy</option>
          </select>
        </div>
        <div class="control-group">
          <label for="genDistrictFilter">Miejsce:</label>
          <select id="genDistrictFilter" onchange="filterGenData()">
            <option value="">Wszystkie dzielnice / przedmieścia</option>
          </select>
        </div>
        <div class="control-group" style="flex:0 0 auto; display:flex; flex-direction:row; gap:0.5rem; align-items:flex-end;">
          <button class="btn" onclick="resetGenFilters()">Resetuj filtry</button>
          <button class="btn btn-gold" onclick="exportGenCSV()" style="white-space:nowrap;">📥 Eksportuj Słownik CSV</button>
        </div>
      </div>

      <!-- PAGINACJA GÓRNA DLA GENEALOGII -->
      <div class="pagination-bar">
        <div class="pagination-info" id="genPaginationInfo">Pokazywanie profili...</div>
        <div class="pagination-controls">
          <button class="page-btn" id="genPrevBtn" onclick="prevGenPage()">‹ Poprzednia</button>
          <span class="page-indicator" id="genPageIndicator">1 / 1</span>
          <button class="page-btn" id="genNextBtn" onclick="nextGenPage()">Następna ›</button>
          <div class="page-jump">
            <span>Skocz do:</span>
            <input type="number" id="genJumpInput" min="1" value="1" onchange="jumpGenPage(this.value)">
            <button class="page-btn" onclick="jumpGenPage()">Idź</button>
          </div>
        </div>
      </div>

      <!-- TABELA GENEALOGICZNA (DOKŁADNIE 7 KOLUMN) -->
      <div class="table-wrapper">
        <table id="genTable">
          <thead>
            <tr>
              <th onclick="sortGenTable('lp')" style="width: 5%;">Lp. ↕</th>
              <th onclick="sortGenTable('nazwisko')" style="width: 18%;">Nazwisko ↕</th>
              <th onclick="sortGenTable('imie')" style="width: 15%;">Imię ↕</th>
              <th onclick="sortGenTable('miejsce')" style="width: 18%;">Miejsce zamieszkania ↕</th>
              <th onclick="sortGenTable('funkcja')" style="width: 16%;">Funkcja społeczna ↕</th>
              <th style="width: 16%;">Roboczo: Nr skanów ↕</th>
              <th onclick="sortGenTable('zakres_lat')" style="width: 12%;">Zakres lat ↕</th>
            </tr>
          </thead>
          <tbody id="genTableBody">
            <!-- Renderowane dynamicznie przez JS -->
          </tbody>
        </table>
      </div>

      <!-- PAGINACJA DOLNA DLA GENEALOGII -->
      <div class="pagination-bar" style="margin-top: 1rem;">
        <div class="pagination-info" id="genPaginationInfoBot">Pokazywanie profili...</div>
        <div class="pagination-controls">
          <button class="page-btn" id="genPrevBtnBot" onclick="prevGenPage()">‹ Poprzednia</button>
          <span class="page-indicator" id="genPageIndicatorBot">1 / 1</span>
          <button class="page-btn" id="genNextBtnBot" onclick="nextGenPage()">Następna ›</button>
          <div class="page-jump">
            <span>Skocz do:</span>
            <input type="number" id="genJumpInputBot" min="1" value="1" onchange="jumpGenPage(this.value)">
            <button class="page-btn" onclick="jumpGenPage()">Idź</button>
          </div>
        </div>
      </div>
    </section>

    <!-- SEKCJA 3: PEŁNA SYNTEZA MONOGRAFICZNA -->
    <section id="monograph-tab" class="tab-content">
      <div class="monograph-content">
__MONOGRAPH_HTML__
      </div>
    </section>

    <!-- SEKCJA 4: KLUCZOWE ODKRYCIA I PRZEŁOMY -->
    <section id="analytics-tab" class="tab-content">
      <div class="analytics-content">
__ANALYTICS_HTML__
      </div>
    </section>

  </main>

  <!-- MODAL SZCZEGÓŁÓW (3 ZAKŁADKI KANONU J40 DLA SKANU / MODAL DLA GENEALOGII) -->
  <div id="detailModal" class="modal">
    <div class="modal-content">
      <div class="modal-header">
        <h3 id="modalTitle">SZCZEGÓŁY</h3>
        <button class="modal-close" onclick="closeModal()">×</button>
      </div>

      <!-- Pasek 3 zakładek modalu skanu (ukrywany w modalu osoby) -->
      <div id="modalTabsBar" class="modal-tabs-bar" style="display: none;">
        <button class="modal-tab-btn active" id="tabBtnMeta" onclick="switchModalTab('meta')">📋 Opis i metadane</button>
        <button class="modal-tab-btn" id="tabBtnTrans" onclick="switchModalTab('trans')">📜 Transkrypcja</button>
        <button class="modal-tab-btn" id="tabBtnLink" onclick="switchModalTab('link')">🔗 Link do oryginału</button>
      </div>

      <div class="modal-body" id="modalBody">
        <!-- Zawartość wstrzykiwana przez JS -->
      </div>
    </div>
  </div>

  <script>
    // DANE ŹRÓDŁOWE J19
    const mainData = __MAIN_DATA_JSON__;
    const genData = __GEN_DATA_JSON__;

    let filteredMain = [...mainData];
    let filteredGen = [...genData];

    let mainCurrentPage = 1;
    const mainPageSize = 25;
    let mainSortCol = 'nr_skanu';
    let mainSortAsc = true;

    let genCurrentPage = 1;
    const genPageSize = 25;
    let genSortCol = 'lp';
    let genSortAsc = true;

    let currentModalScan = null;

    function escapeHtml(text) {
      if (text === null || text === undefined) return '';
      return String(text)
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;')
        .replace(/'/g, '&#039;');
    }

    function switchTab(tabId, btn) {
      document.querySelectorAll('.tab-content').forEach(el => el.classList.remove('active'));
      document.querySelectorAll('.tab-btn').forEach(el => el.classList.remove('active'));
      const target = document.getElementById(tabId);
      if (target) target.classList.add('active');
      if (btn) btn.classList.add('active');
      if (tabId === 'main-tab') renderMainTable();
      if (tabId === 'genealogy-tab') renderGenTable();
      if (typeof window.scrollTo === 'function') window.scrollTo({ top: 0, behavior: 'smooth' });
    }

    // FILTROWANIE I RENDEROWANIE TABELI GŁÓWNEJ
    function filterMainData() {
      const q = (document.getElementById('mainSearchInput').value || '').toLowerCase().trim();
      const cat = document.getElementById('mainCategoryFilter').value;
      const cent = document.getElementById('mainCenturyFilter').value;

      filteredMain = mainData.filter(d => {
        if (cat && d.kategoria !== cat) return false;
        if (cent && (!d.data_rok || !d.data_rok.includes(cent))) return false;
        if (!q) return true;
        const opis = d.opis_pozycji || d.opis_sprawy || '';
        const kwoty = d.kwoty_miary || d.kwoty_podatki || '';
        return (
          String(d.nr_skanu).includes(q) ||
          (d.strona_pagina && d.strona_pagina.toLowerCase().includes(q)) ||
          (d.data_rok && d.data_rok.toLowerCase().includes(q)) ||
          (d.osoby_podmioty && d.osoby_podmioty.toLowerCase().includes(q)) ||
          (d.kategoria && d.kategoria.toLowerCase().includes(q)) ||
          opis.toLowerCase().includes(q) ||
          kwoty.toLowerCase().includes(q) ||
          (d.transkrypcja && d.transkrypcja.toLowerCase().includes(q))
        );
      });

      mainCurrentPage = 1;
      renderMainTable();
    }

    function resetMainFilters() {
      document.getElementById('mainSearchInput').value = '';
      document.getElementById('mainCategoryFilter').value = '';
      document.getElementById('mainCenturyFilter').value = '';
      filteredMain = [...mainData];
      mainCurrentPage = 1;
      renderMainTable();
    }

    function sortMainTable(col) {
      if (mainSortCol === col) {
        mainSortAsc = !mainSortAsc;
      } else {
        mainSortCol = col;
        mainSortAsc = true;
      }
      filteredMain.sort((a, b) => {
        let vA = a[col], vB = b[col];
        if (col === 'nr_skanu') {
          vA = parseInt(vA) || 0;
          vB = parseInt(vB) || 0;
        } else {
          vA = String(vA || '').toLowerCase();
          vB = String(vB || '').toLowerCase();
        }
        if (vA < vB) return mainSortAsc ? -1 : 1;
        if (vA > vB) return mainSortAsc ? 1 : -1;
        return 0;
      });
      renderMainTable();
    }

    function renderMainTable() {
      const tbody = document.getElementById('mainTableBody');
      if (!tbody) return;
      const total = filteredMain.length;
      const totalPages = Math.ceil(total / mainPageSize) || 1;
      if (mainCurrentPage > totalPages) mainCurrentPage = totalPages;

      const start = (mainCurrentPage - 1) * mainPageSize;
      const end = Math.min(start + mainPageSize, total);
      const pageData = filteredMain.slice(start, end);

      const infoText = total > 0
        ? `Wyświetlanie ${start + 1}–${end} z ${total} wpisów (Strona ${mainCurrentPage} z ${totalPages})`
        : 'Brak wyników wyszukiwania';
      const pageText = `${mainCurrentPage} / ${totalPages}`;

      ['mainPaginationInfo', 'mainPaginationInfoBot'].forEach(id => {
        const el = document.getElementById(id);
        if (el) el.innerText = infoText;
      });
      ['mainPageIndicator', 'mainPageIndicatorBot'].forEach(id => {
        const el = document.getElementById(id);
        if (el) el.innerText = pageText;
      });
      ['mainJumpInput', 'mainJumpInputBot'].forEach(id => {
        const el = document.getElementById(id);
        if (el) { el.max = totalPages; el.value = mainCurrentPage; }
      });
      ['mainPrevBtn', 'mainPrevBtnBot'].forEach(id => {
        const el = document.getElementById(id);
        if (el) el.disabled = (mainCurrentPage <= 1);
      });
      ['mainNextBtn', 'mainNextBtnBot'].forEach(id => {
        const el = document.getElementById(id);
        if (el) el.disabled = (mainCurrentPage >= totalPages);
      });

      if (pageData.length === 0) {
        tbody.innerHTML = '<tr><td colspan="7" style="text-align:center; padding:2rem; color:var(--text-muted);">Brak wyników spełniających kryteria.</td></tr>';
        return;
      }

      let html = '';
      pageData.forEach(r => {
        const opis = r.opis_pozycji || r.opis_sprawy || '';
        const kwoty = r.kwoty_miary || r.kwoty_podatki || '—';
        html += `
          <tr onclick="openMainModal(${r.nr_skanu})">
            <td><span class="badge-scan">#${r.nr_skanu}</span></td>
            <td>${escapeHtml(r.strona_pagina)}</td>
            <td><span class="badge-years">${escapeHtml(r.data_rok)}</span></td>
            <td>${escapeHtml(r.osoby_podmioty || '—')}</td>
            <td><span class="badge-role">${escapeHtml(r.kategoria)}</span></td>
            <td>${escapeHtml(opis)}</td>
            <td style="font-family:'JetBrains Mono', monospace; font-size:0.85rem; color:var(--gold-primary);">${escapeHtml(kwoty)}</td>
          </tr>
        `;
      });
      tbody.innerHTML = html;
    }

    function prevMainPage() { if (mainCurrentPage > 1) { mainCurrentPage--; renderMainTable(); } }
    function nextMainPage() { const totalPages = Math.ceil(filteredMain.length / mainPageSize) || 1; if (mainCurrentPage < totalPages) { mainCurrentPage++; renderMainTable(); } }
    function jumpMainPage(val) {
      let p = parseInt(val, 10);
      if (isNaN(p)) {
        const el = document.getElementById('mainJumpInput') || document.getElementById('mainJumpInputBot');
        if (el) p = parseInt(el.value, 10);
      }
      const totalPages = Math.ceil(filteredMain.length / mainPageSize) || 1;
      if (p >= 1 && p <= totalPages) {
        mainCurrentPage = p;
        renderMainTable();
      }
    }

    // FILTROWANIE I RENDEROWANIE TABELI GENEALOGICZNEJ
    function filterGenData() {
      const q = (document.getElementById('genSearchInput').value || '').toLowerCase().trim();
      const role = document.getElementById('genRoleFilter').value;
      const dist = document.getElementById('genDistrictFilter').value;

      filteredGen = genData.filter(d => {
        if (role && (!d.funkcja || !d.funkcja.includes(role))) return false;
        if (dist && (!d.miejsce || !d.miejsce.includes(dist))) return false;
        if (!q) return true;
        return (
          (d.nazwisko && d.nazwisko.toLowerCase().includes(q)) ||
          (d.imie && d.imie.toLowerCase().includes(q)) ||
          (d.wariant_nazwiska && d.wariant_nazwiska.toLowerCase().includes(q)) ||
          (d.miejsce && d.miejsce.toLowerCase().includes(q)) ||
          (d.funkcja && d.funkcja.toLowerCase().includes(q)) ||
          (d.skany_roboczo && d.skany_roboczo.toLowerCase().includes(q))
        );
      });

      genCurrentPage = 1;
      renderGenTable();
    }

    function resetGenFilters() {
      document.getElementById('genSearchInput').value = '';
      document.getElementById('genRoleFilter').value = '';
      document.getElementById('genDistrictFilter').value = '';
      filteredGen = [...genData];
      genCurrentPage = 1;
      renderGenTable();
    }

    function sortGenTable(col) {
      if (genSortCol === col) {
        genSortAsc = !genSortAsc;
      } else {
        genSortCol = col;
        genSortAsc = true;
      }
      filteredGen.sort((a, b) => {
        let vA = a[col], vB = b[col];
        if (col === 'lp') {
          vA = parseInt(vA) || 0;
          vB = parseInt(vB) || 0;
        } else {
          vA = String(vA || '').toLowerCase();
          vB = String(vB || '').toLowerCase();
        }
        if (vA < vB) return genSortAsc ? -1 : 1;
        if (vA > vB) return genSortAsc ? 1 : -1;
        return 0;
      });
      renderGenTable();
    }

    function renderGenTable() {
      const tbody = document.getElementById('genTableBody');
      if (!tbody) return;
      const total = filteredGen.length;
      const totalPages = Math.ceil(total / genPageSize) || 1;
      if (genCurrentPage > totalPages) genCurrentPage = totalPages;

      const start = (genCurrentPage - 1) * genPageSize;
      const end = Math.min(start + genPageSize, total);
      const pageData = filteredGen.slice(start, end);

      const infoText = total > 0
        ? `Wyświetlanie ${start + 1}–${end} z ${total} profili (Strona ${genCurrentPage} z ${totalPages})`
        : 'Brak wyników w słowniku';
      const pageText = `${genCurrentPage} / ${totalPages}`;

      ['genPaginationInfo', 'genPaginationInfoBot'].forEach(id => {
        const el = document.getElementById(id);
        if (el) el.innerText = infoText;
      });
      ['genPageIndicator', 'genPageIndicatorBot'].forEach(id => {
        const el = document.getElementById(id);
        if (el) el.innerText = pageText;
      });
      ['genJumpInput', 'genJumpInputBot'].forEach(id => {
        const el = document.getElementById(id);
        if (el) { el.max = totalPages; el.value = genCurrentPage; }
      });
      ['genPrevBtn', 'genPrevBtnBot'].forEach(id => {
        const el = document.getElementById(id);
        if (el) el.disabled = (genCurrentPage <= 1);
      });
      ['genNextBtn', 'genNextBtnBot'].forEach(id => {
        const el = document.getElementById(id);
        if (el) el.disabled = (genCurrentPage >= totalPages);
      });

      if (pageData.length === 0) {
        tbody.innerHTML = '<tr><td colspan="7" style="text-align:center; padding:2rem; color:var(--text-muted);">Brak wyników spełniających kryteria.</td></tr>';
        return;
      }

      let html = '';
      pageData.forEach(p => {
        let surnameDisplay = `<strong>${escapeHtml(p.nazwisko)}</strong>`;
        if (p.wariant_nazwiska) {
          surnameDisplay += `<br/><span class="badge-variant">wariant: ${escapeHtml(p.wariant_nazwiska)}</span>`;
        }

        html += `
          <tr onclick="openGenModal(${p.lp})">
            <td style="font-family:'JetBrains Mono', monospace; color:var(--text-muted);">${p.lp}</td>
            <td>${surnameDisplay}</td>
            <td>${escapeHtml(p.imie || '—')}</td>
            <td><span class="badge-district">${escapeHtml(p.miejsce || 'Kraśnik')}</span></td>
            <td>${escapeHtml(p.funkcja || 'Mieszkaniec')}</td>
            <td><span class="badge-scan">${escapeHtml(p.skany_roboczo)}</span></td>
            <td style="font-family:'JetBrains Mono', monospace;">${escapeHtml(p.zakres_lat || '')}</td>
          </tr>
        `;
      });
      tbody.innerHTML = html;
    }

    function prevGenPage() { if (genCurrentPage > 1) { genCurrentPage--; renderGenTable(); } }
    function nextGenPage() { const totalPages = Math.ceil(filteredGen.length / genPageSize) || 1; if (genCurrentPage < totalPages) { genCurrentPage++; renderGenTable(); } }
    function jumpGenPage(val) {
      let p = parseInt(val, 10);
      if (isNaN(p)) {
        const el = document.getElementById('genJumpInput') || document.getElementById('genJumpInputBot');
        if (el) p = parseInt(el.value, 10);
      }
      const totalPages = Math.ceil(filteredGen.length / genPageSize) || 1;
      if (p >= 1 && p <= totalPages) {
        genCurrentPage = p;
        renderGenTable();
      }
    }

    // MODAL SKANU (3 ZAKŁADKI KANONU J40 — IDENTYCZNY Z J16)
    function openMainModal(scanNr) {
      const item = mainData.find(d => parseInt(d.nr_skanu) === parseInt(scanNr));
      if (!item) return;

      currentModalScan = item;
      document.getElementById('modalTitle').innerText = `SKAN #${item.nr_skanu} (${item.strona_pagina || ''}) – ${item.data_rok || ''}`.toUpperCase();

      const tabsBar = document.getElementById('modalTabsBar');
      if (tabsBar) tabsBar.style.display = 'flex';

      const transFormatted = item.transkrypcja
        ? escapeHtml(item.transkrypcja)
        : '<em style="color:#94a3b8;">Brak transkrypcji tekstowej dla tego skanu.</em>';
      const opis = item.opis_pozycji || item.opis_sprawy || '—';
      const kwoty = item.kwoty_miary || item.kwoty_podatki || 'Brak danych finansowych';
      const linkUrl = item.link_swa || item.link_archiwum || 'https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990198';

      document.getElementById('modalBody').innerHTML = `
        <div id="modalTabContentMeta" class="modal-tab-content">
          <div class="modal-section">
            <div class="modal-section-title">Identyfikacja archiwalna i kodykologiczna</div>
            <div><strong>Jednostka:</strong> AP Lublin, Akta miasta Kraśnika, sygn. 35/40/0/1/20 (dawny Tom 9 / mikr. 110358)</div>
            <div><strong>Oznaczenie skanu:</strong> Skan #${item.nr_skanu} &nbsp;|&nbsp; <strong>Paginacja oryginalna:</strong> ${escapeHtml(item.strona_pagina)}</div>
            <div><strong>Datacja zapisu:</strong> <span class="badge-years">${escapeHtml(item.data_rok)}</span> &nbsp;|&nbsp; <strong>Kategoria:</strong> <span class="badge-role">${escapeHtml(item.kategoria)}</span></div>
          </div>

          <div class="modal-section">
            <div class="modal-section-title">Regest i opis historyczno-dyplomatyczny</div>
            <div style="font-size:0.95rem; line-height:1.6; color:#e2e8f0; background:#0f172a; padding:0.85rem; border-radius:6px; border:1px solid var(--border);">
              ${escapeHtml(opis)}
            </div>
          </div>

          <div class="modal-section">
            <div class="modal-section-title">Występujące osoby, instytucje i urzędy</div>
            <div style="font-size:0.9rem; line-height:1.6; color:#cbd5e1;">
              ${escapeHtml(item.osoby_podmioty || 'Brak danych')}
            </div>
          </div>

          <div class="modal-section">
            <div class="modal-section-title">Wymiary finansowe, taksy i jednostki monetarne</div>
            <div style="font-family:'JetBrains Mono', monospace; font-size:0.9rem; color:var(--gold-primary);">
              ${escapeHtml(kwoty)}
            </div>
          </div>
        </div>

        <div id="modalTabContentTrans" class="modal-tab-content" style="display:none;">
          <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:0.75rem;">
            <span style="font-size:0.85rem; color:var(--text-muted);">Transkrypcja dyplomatyczna in extenso z aparatem krytycznym i kodykologicznym</span>
            ${item.transkrypcja ? '<button class="btn-copy-trans" onclick="copyTranscription()">📋 Kopiuj transkrypcję</button>' : ''}
          </div>
          <div class="transcription-box" id="transcriptionText">${transFormatted}</div>
        </div>

        <div id="modalTabContentLink" class="modal-tab-content" style="display:none;">
          <div class="modal-section">
            <div class="modal-section-title">Dostęp do skanu cyfrowego w zasobie Archiwum Państwowego</div>
            <p style="color:#cbd5e1; font-size:0.9rem; margin-bottom:1rem;">
              Oryginalny skan w pełnej rozdzielczości dostępny jest w państwowym portalu <strong>SzukajwArchiwach.gov.pl</strong> w zespole <em>35/40/0 Akta miasta Kraśnika</em>.
            </p>
            <div style="background:#0f172a; padding:1rem; border-radius:6px; border:1px solid var(--border); word-break:break-all; font-family:'JetBrains Mono', monospace; font-size:0.85rem; margin-bottom:1rem; font-weight:700; color:#f8fafc;">
              ${escapeHtml(linkUrl)}
            </div>
            <p style="color:#94a3b8; font-size:0.85rem; margin-bottom:1rem;">
              Instrukcja: Aby wyświetlić skan #${item.nr_skanu}, kliknij poniższy przycisk, przejdź do zakładki <strong>„Skany”</strong> w serwisie archiwalnym i wybierz skan numer <strong>${item.nr_skanu}</strong>.
            </p>
            <div style="display:flex; gap:10px; flex-wrap:wrap;">
              <a href="${escapeHtml(linkUrl)}" target="_blank" rel="noopener" class="btn btn-gold" style="display:inline-flex; align-items:center; gap:0.5rem; text-decoration:none; padding:0.65rem 1.25rem; font-weight:700;">
                🌐 Otwórz Skan #${item.nr_skanu} w Szukaj w Archiwach
              </a>
              <a href="https://www.szukajwarchiwach.gov.pl/zespol/-/zespol/1890" target="_blank" rel="noopener" class="btn" style="display:inline-flex; align-items:center; gap:0.5rem; text-decoration:none; padding:0.65rem 1.1rem; background:rgba(255,255,255,0.05); border:1px solid var(--border); color:#e2e8f0;">
                📁 Zespół 35/40/0 (Akta m. Kraśnika)
              </a>
            </div>
          </div>
        </div>
      `;

      switchModalTab('meta');
      document.getElementById('detailModal').style.display = 'block';
    }

    // MODAL GENEALOGICZNY (PROFIL MIESZKAŃCA — IDENTYCZNY Z J16)
    function openGenModal(lp) {
      currentModalScan = null;
      const tabsBar = document.getElementById('modalTabsBar');
      if (tabsBar) tabsBar.style.display = 'none';

      const p = genData.find(d => parseInt(d.lp) === parseInt(lp));
      if (!p) return;

      const imieStr = p.imie || '';
      const funkcjaStr = p.funkcja || 'Mieszkaniec';
      const isWidow = imieStr.endsWith('owa') || imieStr.includes('Wdowa') || funkcjaStr.toLowerCase().includes('wdowa');
      const mentions = p.liczba_wystapien || (p.wystapienia ? p.wystapienia.length : 1);

      let occsHtml = '';
      if (p.wystapienia && p.wystapienia.length > 0) {
        occsHtml = `
          <table class="occs-table">
            <thead>
              <tr>
                <th style="width:14%;">Skan</th>
                <th style="width:16%;">Rok</th>
                <th style="width:34%;">Zapis w rękopisie</th>
                <th style="width:36%;">Podatek / Rola / Kontekst</th>
              </tr>
            </thead>
            <tbody>
              ${p.wystapienia.map(o => `
                <tr>
                  <td style="font-family:'JetBrains Mono', monospace; font-weight:700; color:var(--gold-primary);"><a href="javascript:void(0)" onclick="closeModal(); setTimeout(() => openMainModal(${parseInt(o.skan)}), 150);" class="badge-scan" style="text-decoration:none; cursor:pointer;">#${o.skan}</a></td>
                  <td style="font-family:'JetBrains Mono', monospace;">${escapeHtml(o.rok)}</td>
                  <td style="font-style:italic;"><strong>${escapeHtml(o.zapis_oryginalny || (imieStr + ' ' + p.nazwisko))}</strong></td>
                  <td>${escapeHtml(o.kwota_ctx || o.rola || '—')}</td>
                </tr>
              `).join('')}
            </tbody>
          </table>
        `;
      }

      document.getElementById('modalTitle').innerText = `${imieStr} ${p.nazwisko} (${p.miejsce || 'Kraśnik'})`.toUpperCase();
      document.getElementById('modalBody').innerHTML = `
        <div class="modal-section">
          <div class="modal-section-title">Dane biograficzne i status społeczno-prawny</div>
          <div style="font-size:1.05rem; margin-bottom:0.5rem;">
            <strong>${escapeHtml(imieStr)} ${escapeHtml(p.nazwisko)}</strong>
            &nbsp;•&nbsp; <span class="badge-district">${escapeHtml(p.miejsce || 'Kraśnik')}</span>
            &nbsp;•&nbsp; <span class="badge-role ${isWidow ? 'badge-widow' : ''}">${escapeHtml(funkcjaStr)}</span>
          </div>
          <div style="font-size:0.88rem; color:var(--text-muted);">
            Zakres poświadczeń w księdze: <strong>${escapeHtml(p.zakres_lat || '—')}</strong> &nbsp;|&nbsp; Łączna liczba wzmianek źródłowych: <strong>${mentions}</strong>
          </div>
          ${p.wariant_nazwiska ? `
            <div style="background:#1e293b; border-left:3px solid var(--gold-primary); padding:0.6rem 0.85rem; border-radius:4px; margin-top:0.75rem; font-size:0.88rem; color:#e2e8f0;">
              <strong style="color:var(--gold-primary);">💡 Lekcje i warianty zapisu w rękopisie:</strong> ${escapeHtml(p.wariant_nazwiska)}
              <div style="font-size:0.78rem; color:#94a3b8; margin-top:3px;">Wpisanie dowolnej z tych form w wyszukiwarce natychmiast filtruje ten profil (zasada 1 osoba = 1 rekord).</div>
            </div>
          ` : ''}
        </div>

        ${p.notatka_biograficzna ? `
          <div class="modal-section">
            <div class="modal-section-title">Notatka biograficzna i rola historyczna</div>
            <div style="font-size:0.92rem; line-height:1.6; color:#e2e8f0; background:#0f172a; padding:0.85rem; border-radius:6px; border:1px solid var(--border);">
              ${escapeHtml(p.notatka_biograficzna)}
            </div>
          </div>
        ` : ''}

        <div class="modal-section">
          <div class="modal-section-title">Poświadczenia źródłowe w jednostce (kliknij skan aby otworzyć)</div>
          ${occsHtml}
        </div>
      `;

      document.getElementById('detailModal').style.display = 'block';
    }

    function switchModalTab(tabKey) {
      const tabs = ['meta', 'trans', 'link'];
      tabs.forEach(t => {
        const btn = document.getElementById('tabBtn' + t.charAt(0).toUpperCase() + t.slice(1));
        const pane = document.getElementById('modalTabContent' + t.charAt(0).toUpperCase() + t.slice(1));
        if (btn) btn.classList.toggle('active', t === tabKey);
        if (pane) pane.style.display = (t === tabKey) ? 'block' : 'none';
      });
    }

    function closeModal() {
      document.getElementById('detailModal').style.display = 'none';
      currentModalScan = null;
    }

    window.onclick = function(event) {
      const modal = document.getElementById('detailModal');
      if (event.target === modal) {
        closeModal();
      }
    };

    function copyTranscription() {
      if (!currentModalScan || !currentModalScan.transkrypcja) return;
      navigator.clipboard.writeText(currentModalScan.transkrypcja).then(() => {
        const btn = document.querySelector('.btn-copy-trans');
        if (btn) {
          const orig = btn.innerText;
          btn.innerText = '✅ Skopiowano do schowka!';
          setTimeout(() => { btn.innerText = orig; }, 2000);
        }
      }).catch(err => {
        console.error('Błąd kopiowania:', err);
      });
    }

    function downloadBlob(content, filename, contentType) {
      const blob = new Blob([content], { type: contentType });
      const url = URL.createObjectURL(blob);
      const pom = document.createElement('a');
      pom.href = url;
      pom.setAttribute('download', filename);
      pom.click();
      URL.revokeObjectURL(url);
    }

    function exportMainCSV() {
      const headers = ['Nr skanu', 'Paginacja', 'Datacja', 'Kategoria', 'Opis / Regest', 'Osoby / Podmioty', 'Kwoty / Miary'];
      let csv = "\\ufeff" + headers.join(';') + "\\r\\n";
      filteredMain.forEach(r => {
        const opis = r.opis_pozycji || r.opis_sprawy || '';
        const kwoty = r.kwoty_miary || r.kwoty_podatki || '';
        const row = [r.nr_skanu, r.strona_pagina, r.data_rok, r.kategoria, opis, r.osoby_podmioty, kwoty]
          .map(val => `"${String(val || '').replace(/"/g, '""')}"`)
          .join(';');
        csv += row + "\\r\\n";
      });
      downloadBlob(csv, 'krasnik_j25_indeks_skanow.csv', 'text/csv;charset=utf-8;');
    }

    function exportGenCSV() {
      const headers = ['Lp', 'Nazwisko', 'Imię', 'Miejsce', 'Funkcja społeczna / zawód', 'Skany źródłowe', 'Zakres lat', 'Liczba wzmianek', 'Warianty nazwiska'];
      let csv = "\\ufeff" + headers.join(';') + "\\r\\n";
      filteredGen.forEach(p => {
        const row = [
          p.lp,
          p.nazwisko,
          p.imie,
          p.miejsce,
          p.funkcja || '',
          p.skany_roboczo || '',
          p.zakres_lat,
          p.liczba_wystapien || 1,
          p.wariant_nazwiska || ''
        ].map(val => `"${String(val || '').replace(/"/g, '""')}"`)
          .join(';');
        csv += row + "\\r\\n";
      });
      downloadBlob(csv, 'krasnik_j25_slownik_genealogiczny.csv', 'text/csv;charset=utf-8;');
    }

    // DYNAMIC COUNTERS & INITIAL RENDER
    if (document.getElementById('mainTabBadge')) document.getElementById('mainTabBadge').innerText = mainData.length;
    if (document.getElementById('kpiMainCount')) document.getElementById('kpiMainCount').innerText = mainData.length;
    if (document.getElementById('genTabBadge')) document.getElementById('genTabBadge').innerText = genData.length;
    if (document.getElementById('kpiGenCount')) document.getElementById('kpiGenCount').innerText = genData.length;
    if (document.getElementById('genStatCount')) document.getElementById('genStatCount').innerText = genData.length;
    const totalMentionsCalc = genData.reduce((acc, p) => acc + (p.liczba_wystapien || (p.wystapienia ? p.wystapienia.length : 1)), 0);
    if (document.getElementById('genMentionsCount')) document.getElementById('genMentionsCount').innerText = totalMentionsCalc;

    const catSelect = document.getElementById('mainCategoryFilter');
    if (catSelect) {
      const categories = [...new Set(mainData.map(d => d.kategoria))].filter(Boolean).sort();
      categories.forEach(cat => {
        const opt = document.createElement('option');
        opt.value = cat;
        opt.innerText = cat;
        catSelect.appendChild(opt);
      });
    }

    const roleSelect = document.getElementById('genRoleFilter');
    if (roleSelect) {
      const roles = [...new Set(genData.map(d => d.funkcja))].filter(Boolean).sort();
      roles.forEach(role => {
        const opt = document.createElement('option');
        opt.value = role;
        opt.innerText = role;
        roleSelect.appendChild(opt);
      });
    }

    const distSelect = document.getElementById('genDistrictFilter');
    if (distSelect) {
      const dists = [...new Set(genData.map(d => d.miejsce))].filter(Boolean).sort();
      dists.forEach(d => {
        const opt = document.createElement('option');
        opt.value = d;
        opt.innerText = d;
        distSelect.appendChild(opt);
      });
    }

    renderMainTable();
    renderGenTable();
  </script>
</body>
</html>
"""
    .replace("__HEAD_PART__", head_part)
    .replace("__MAIN_COUNT__", str(len(main_data)))
    .replace("__GEN_COUNT__", str(len(gen_data)))
    .replace("__TOTAL_MENTIONS__", str(total_mentions))
    .replace("__MONOGRAPH_HTML__", monograph_html)
    .replace("__ANALYTICS_HTML__", analytics_html)
    .replace("__MAIN_DATA_JSON__", main_data_json)
    .replace("__GEN_DATA_JSON__", gen_data_json)
)

output_path = '/home/ubuntu/workspace/Gen/krasnik_j26_kompendium_calosc.html'
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(html_template)

print(f"Generated {output_path} successfully ({len(html_template)} bytes).")
