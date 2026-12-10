# -*- coding: utf-8 -*-
import json

with open('/home/ubuntu/workspace/Gen/main_data_j28_part10.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j28_part10.json', encoding='utf-8') as f:
    gen_data = json.load(f)

head_part = '<!DOCTYPE html>\n<html lang="pl">\n<head>\n  <meta charset="UTF-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n  <meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate">\n  <meta http-equiv="Pragma" content="no-cache">\n  <meta http-equiv="Expires" content="0">\n  <title>Jednostka 28 – Liber Electionum Miasta Kraśnika (1708–1768) | Cyfrowe Kompendium Źródłowe</title>\n  <link rel="preconnect" href="https://fonts.googleapis.com">\n  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800&family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">\n<style>\n    :root {\n      --bg-primary: #0f172a;\n      --bg-secondary: #1e293b;\n      --bg-tertiary: #334155;\n      --text-main: #f8fafc;\n      --text-muted: #94a3b8;\n      --gold-primary: #f59e0b;\n      --gold-glow: rgba(245, 158, 11, 0.25);\n      --purple-accent: #8b5cf6;\n      --accent-cyan: #06b6d4;\n      --border: #334155;\n      --card-bg: rgba(30, 41, 59, 0.85);\n      --success: #10b981;\n    }\n\n    * { box-sizing: border-box; margin: 0; padding: 0; }\n\n    body {\n      font-family: \'Inter\', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;\n      background-color: var(--bg-primary);\n      color: var(--text-main);\n      line-height: 1.6;\n      padding-bottom: 60px;\n    }\n\n    .top-nav {\n      display: flex;\n      justify-content: space-between;\n      align-items: center;\n      padding: 0.75rem 1.5rem;\n      background: var(--bg-secondary);\n      border-bottom: 1px solid var(--border);\n      flex-wrap: wrap;\n      gap: 0.5rem;\n    }\n\n    .portal-back-link {\n      display: inline-flex;\n      align-items: center;\n      gap: 0.5rem;\n      color: var(--gold-primary);\n      text-decoration: none;\n      font-weight: 600;\n      font-size: 0.9rem;\n      padding: 0.35rem 0.85rem;\n      border-radius: 6px;\n      background: rgba(245, 158, 11, 0.1);\n      border: 1px solid rgba(245, 158, 11, 0.25);\n      transition: all 0.2s;\n    }\n    .portal-back-link:hover {\n      background: rgba(245, 158, 11, 0.2);\n      transform: translateY(-1px);\n    }\n\n    header.hero {\n      background: linear-gradient(180deg, rgba(30, 41, 59, 0.95) 0%, rgba(15, 23, 42, 0.95) 100%);\n      border-bottom: 1px solid var(--border);\n      padding: 2.5rem 1.5rem 2rem;\n      text-align: center;\n      position: relative;\n    }\n\n    h1 {\n      font-family: \'Cinzel\', serif;\n      font-size: 2.2rem;\n      font-weight: 700;\n      letter-spacing: -0.02em;\n      margin-bottom: 0.5rem;\n      color: #fff;\n    }\n\n    .subtitle {\n      color: var(--text-muted);\n      font-size: 1rem;\n      max-width: 850px;\n      margin: 0 auto;\n    }\n\n    /* NAV TABS */\n    .tabs-nav {\n      display: flex;\n      justify-content: center;\n      gap: 0.5rem;\n      padding: 1rem;\n      background: var(--bg-secondary);\n      border-bottom: 1px solid var(--border);\n      position: sticky;\n      top: 0;\n      z-index: 40;\n      flex-wrap: wrap;\n    }\n\n    .tab-btn {\n      background: transparent;\n      border: 1px solid transparent;\n      color: var(--text-muted);\n      font-family: \'Inter\', sans-serif;\n      font-weight: 600;\n      font-size: 0.9rem;\n      padding: 0.6rem 1.2rem;\n      border-radius: 8px;\n      cursor: pointer;\n      display: flex;\n      align-items: center;\n      gap: 0.5rem;\n      transition: all 0.2s ease;\n    }\n\n    .tab-btn:hover {\n      color: #fff;\n      background: rgba(255, 255, 255, 0.05);\n    }\n\n    .tab-btn.active {\n      color: #fff;\n      background: var(--bg-tertiary);\n      border-color: var(--border);\n    }\n\n    .tab-btn.gold-tab.active {\n      border-color: rgba(245, 158, 11, 0.5);\n      background: rgba(245, 158, 11, 0.15);\n      color: var(--gold-primary);\n    }\n\n    .tab-badge {\n      background: rgba(255, 255, 255, 0.1);\n      padding: 0.15rem 0.45rem;\n      border-radius: 9999px;\n      font-size: 0.75rem;\n      font-family: \'JetBrains Mono\', monospace;\n    }\n\n    /* KONTENER GŁÓWNY I ZAKŁADKI */\n    .container {\n      max-width: 1500px;\n      margin: 0 auto;\n      padding: 1.5rem;\n    }\n\n    .tab-content { display: none; }\n    .tab-content.active { display: block; }\n\n    /* KARTY KPI */\n    .stats-grid {\n      display: grid;\n      grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));\n      gap: 1rem;\n      margin-bottom: 1.5rem;\n    }\n\n    .stat-card {\n      background: var(--card-bg);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      padding: 1.25rem;\n      position: relative;\n      overflow: hidden;\n    }\n    .stat-card.gold { border-top: 3px solid var(--gold-primary); }\n    .stat-card.purple { border-top: 3px solid var(--purple-accent); }\n    .stat-card.cyan { border-top: 3px solid var(--accent-cyan); }\n    .stat-card.success { border-top: 3px solid var(--success); }\n\n    .stat-title {\n      font-size: 0.85rem;\n      color: var(--text-muted);\n      margin-bottom: 0.35rem;\n      font-weight: 500;\n    }\n    .stat-value {\n      font-size: 1.8rem;\n      font-family: \'JetBrains Mono\', monospace;\n      font-weight: 700;\n      color: #fff;\n      margin-bottom: 0.25rem;\n    }\n    .stat-desc {\n      font-size: 0.8rem;\n      color: var(--text-muted);\n    }\n\n    .info-box {\n      background: rgba(245, 158, 11, 0.08);\n      border: 1px solid rgba(245, 158, 11, 0.25);\n      border-radius: 10px;\n      padding: 1rem 1.25rem;\n      margin-bottom: 1.5rem;\n      font-size: 0.9rem;\n      line-height: 1.5;\n    }\n\n    /* KONTROLKI, WYSZUKIWARKA, PRZYCISKI */\n    .controls-panel {\n      background: var(--bg-secondary);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      padding: 1rem 1.25rem;\n      margin-bottom: 1.5rem;\n      display: flex;\n      flex-wrap: wrap;\n      gap: 1rem;\n      align-items: flex-end;\n    }\n\n    .control-group {\n      display: flex;\n      flex-direction: column;\n      gap: 0.35rem;\n      flex: 1;\n      min-width: 200px;\n    }\n    .control-group.wide {\n      flex: 2;\n      min-width: 300px;\n    }\n\n    label {\n      font-size: 0.8rem;\n      font-weight: 600;\n      color: var(--text-muted);\n    }\n\n    input[type="text"], input[type="number"], select {\n      background: var(--bg-primary);\n      border: 1px solid var(--border);\n      color: #fff;\n      padding: 0.6rem 0.85rem;\n      border-radius: 6px;\n      font-family: inherit;\n      font-size: 0.9rem;\n      outline: none;\n      transition: border 0.2s;\n    }\n    input[type="text"]:focus, input[type="number"]:focus, select:focus {\n      border-color: var(--gold-primary);\n    }\n\n    /* UNIFIED PAGINATION BAR STYLES */\n    .pagination-bar {\n      display: flex;\n      justify-content: space-between;\n      align-items: center;\n      padding: 0.85rem 1rem;\n      background: var(--bg-secondary);\n      border: 1px solid var(--border);\n      border-radius: 8px;\n      margin-bottom: 1rem;\n      flex-wrap: wrap;\n      gap: 0.75rem;\n    }\n    .pagination-info { font-size: 0.85rem; color: var(--text-muted); font-weight: 500; }\n    .pagination-controls { display: flex; align-items: center; gap: 0.4rem; }\n    .page-indicator { font-family: \'JetBrains Mono\', monospace; font-size: 0.85rem; font-weight: 600; padding: 0 0.5rem; color: #fff; }\n    .page-jump { display: flex; align-items: center; gap: 0.35rem; font-size: 0.85rem; color: var(--text-muted); margin-left: 0.5rem; }\n    .page-jump input { width: 65px; padding: 0.35rem 0.5rem; background: var(--bg-primary); border: 1px solid var(--border); color: #fff; border-radius: 4px; text-align: center; font-family: \'JetBrains Mono\', monospace; font-size: 0.85rem; }\n    .page-btn { background: var(--bg-tertiary); border: 1px solid var(--border); color: #fff; padding: 0.35rem 0.75rem; border-radius: 4px; cursor: pointer; font-size: 0.85rem; font-weight: 600; transition: all 0.15s ease; }\n    .page-btn:hover:not(:disabled) { background: #475569; border-color: var(--gold-primary); color: var(--gold-primary); }\n    .page-btn:disabled { opacity: 0.4; cursor: not-allowed; }\n\n    /* TABELA I KONTENER TABLE-WRAPPER */\n    .table-wrapper {\n      background: var(--bg-secondary);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      overflow-x: auto;\n      margin-bottom: 1rem;\n      box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);\n    }\n\n    table {\n      width: 100%;\n      border-collapse: collapse;\n      text-align: left;\n      font-size: 0.9rem;\n    }\n\n    thead th {\n      background: rgba(15, 23, 42, 0.75);\n      color: var(--text-muted);\n      font-weight: 600;\n      padding: 0.85rem 1rem;\n      border-bottom: 1px solid var(--border);\n      cursor: pointer;\n      user-select: none;\n      white-space: nowrap;\n    }\n    thead th:hover { color: #fff; }\n\n    tbody tr {\n      border-bottom: 1px solid rgba(51, 65, 85, 0.5);\n      transition: background 0.15s;\n      cursor: pointer;\n    }\n    tbody tr:hover {\n      background: rgba(255, 255, 255, 0.03);\n    }\n\n    tbody td {\n      padding: 0.85rem 1rem;\n      vertical-align: middle;\n    }\n\n    .badge-scan {\n      font-family: \'JetBrains Mono\', monospace;\n      font-weight: 600;\n      color: var(--gold-primary);\n      background: rgba(245, 158, 11, 0.1);\n      padding: 0.2rem 0.5rem;\n      border-radius: 4px;\n      border: 1px solid rgba(245, 158, 11, 0.2);\n      display: inline-block;\n    }\n\n    .badge-district {\n      display: inline-block;\n      font-size: 0.75rem;\n      background: rgba(139, 92, 246, 0.15);\n      color: #c4b5fd;\n      border: 1px solid rgba(139, 92, 246, 0.3);\n      padding: 0.1rem 0.4rem;\n      border-radius: 4px;\n      margin: 0.1rem;\n    }\n\n    .badge-variant {\n      font-size: 0.75rem;\n      color: #94a3b8;\n      margin-top: 2px;\n      display: inline-block;\n      padding: 1px 5px;\n      background: rgba(255, 255, 255, 0.05);\n      border-radius: 3px;\n      border: 1px solid #334155;\n    }\n\n    /* MODAL */\n    .modal {\n      display: none;\n      position: fixed;\n      z-index: 100;\n      left: 0;\n      top: 0;\n      width: 100%;\n      height: 100%;\n      background: rgba(0, 0, 0, 0.75);\n      backdrop-filter: blur(4px);\n    }\n\n    .modal-content {\n      background: var(--bg-secondary);\n      border: 1px solid var(--border);\n      border-radius: 12px;\n      max-width: 900px;\n      width: 90%;\n      max-height: 85vh;\n      margin: 5vh auto;\n      display: flex;\n      flex-direction: column;\n      box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);\n      overflow: hidden;\n    }\n\n    .modal-header {\n      display: flex;\n      justify-content: space-between;\n      align-items: center;\n      padding: 1.25rem 1.5rem;\n      border-bottom: 1px solid var(--border);\n      background: rgba(15, 23, 42, 0.5);\n    }\n\n    .modal-header h3 {\n      font-family: \'Cinzel\', serif;\n      font-size: 1.25rem;\n      color: #fff;\n    }\n\n    .modal-close {\n      background: transparent;\n      border: none;\n      color: var(--text-muted);\n      font-size: 1.5rem;\n      cursor: pointer;\n      line-height: 1;\n    }\n    .modal-close:hover { color: #fff; }\n\n    .modal-tabs-bar {\n      display: flex;\n      background: rgba(15, 23, 42, 0.75);\n      border-bottom: 1px solid var(--border);\n      padding: 0 1rem;\n    }\n\n    .modal-tab-btn {\n      background: transparent;\n      border: none;\n      color: var(--text-muted);\n      padding: 0.75rem 1rem;\n      font-weight: 600;\n      font-size: 0.85rem;\n      cursor: pointer;\n      border-bottom: 2px solid transparent;\n      transition: all 0.2s;\n    }\n    .modal-tab-btn:hover { color: #fff; }\n    .modal-tab-btn.active {\n      color: var(--gold-primary);\n      border-bottom-color: var(--gold-primary);\n    }\n\n    .modal-body {\n      padding: 1.5rem;\n      overflow-y: auto;\n      flex: 1;\n    }\n\n    .transcription-box {\n      background: var(--bg-primary);\n      border: 1px solid var(--border);\n      border-radius: 8px;\n      padding: 1.25rem;\n      font-family: \'JetBrains Mono\', monospace;\n      font-size: 0.88rem;\n      line-height: 1.7;\n      white-space: pre-wrap;\n      color: #e2e8f0;\n    }\n\n    .swa-box {\n      background: rgba(245, 158, 11, 0.08);\n      border: 1px solid rgba(245, 158, 11, 0.25);\n      border-radius: 8px;\n      padding: 1.25rem;\n      margin-bottom: 1rem;\n    }\n\n    .swa-btn {\n      display: inline-flex;\n      align-items: center;\n      gap: 0.5rem;\n      background: var(--gold-primary);\n      color: #000;\n      font-weight: 700;\n      padding: 0.65rem 1.25rem;\n      border-radius: 6px;\n      text-decoration: none;\n      margin-top: 0.75rem;\n      transition: all 0.2s;\n    }\n    .swa-btn:hover {\n      background: #d97706;\n      transform: translateY(-1px);\n    }\n\n    .occs-table {\n      width: 100%;\n      border-collapse: collapse;\n      margin-top: 1rem;\n    }\n    .occs-table th, .occs-table td {\n      padding: 0.6rem 0.75rem;\n      border-bottom: 1px solid var(--border);\n      font-size: 0.85rem;\n    }\n    .occs-table th {\n      background: rgba(15, 23, 42, 0.5);\n      color: var(--text-muted);\n      text-align: left;\n    }\n\n    /* MONOGRAFIA I KARTY */\n    .monograph-content, .analytics-content {\n      max-width: 1000px;\n      margin: 0 auto;\n    }\n\n    .monograph-chapter, .analytic-card {\n      background: var(--card-bg);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      padding: 2rem;\n      margin-bottom: 2rem;\n    }\n\n    .analytic-card {\n      border-left: 4px solid var(--gold-primary);\n    }\n\n    .chapter-title, .card-title {\n      font-family: \'Cinzel\', serif;\n      font-size: 1.35rem;\n      color: var(--gold-primary);\n      margin-bottom: 1rem;\n      border-bottom: 1px solid rgba(245, 158, 11, 0.25);\n      padding-bottom: 0.5rem;\n    }\n\n    .chapter-subtitle {\n      font-family: \'Cinzel\', serif;\n      font-size: 1.1rem;\n      color: #e2e8f0;\n      margin: 1.5rem 0 0.75rem;\n    }\n\n    .monograph-content p, .analytics-content p {\n      color: #cbd5e1;\n      line-height: 1.8;\n      margin-bottom: 1rem;\n    }\n\n    @media (max-width: 768px) {\n      h1 { font-size: 1.6rem; }\n      .container { padding: 0.75rem; }\n      .tabs-nav { padding: 0.5rem; }\n      .tab-btn { font-size: 0.8rem; padding: 0.4rem 0.75rem; }\n      .controls-panel { flex-direction: column; }\n      .control-group { width: 100%; }\n      .pagination-bar { flex-direction: column; align-items: stretch; }\n    }\n  \n    /* UNIFIED MODAL SECTION & BUTTON STYLES */\n    .modal-section {\n      margin-bottom: 1.25rem;\n    }\n    .modal-section-title {\n      font-size: 0.75rem;\n      font-weight: 700;\n      text-transform: uppercase;\n      letter-spacing: 0.05em;\n      color: var(--gold-primary);\n      margin-bottom: 0.4rem;\n    }\n    .btn-copy-trans {\n      background: rgba(212, 175, 55, 0.1);\n      border: 1px solid rgba(212, 175, 55, 0.3);\n      color: var(--gold-primary);\n      padding: 0.35rem 0.75rem;\n      border-radius: 4px;\n      font-size: 0.8rem;\n      font-weight: 600;\n      cursor: pointer;\n      transition: all 0.2s;\n    }\n    .btn-copy-trans:hover {\n      background: var(--gold-primary);\n      color: #0f172a;\n    }\n\n\n    .btn {\n      background: var(--bg-tertiary);\n      color: #fff;\n      border: 1px solid var(--border);\n      padding: 0.6rem 1rem;\n      border-radius: 6px;\n      cursor: pointer;\n      font-weight: 600;\n      font-size: 0.85rem;\n      display: inline-flex;\n      align-items: center;\n      gap: 0.5rem;\n      transition: all 0.2s;\n    }\n    .btn:hover { background: #475569; }\n    .btn-gold {\n      background: rgba(245, 158, 11, 0.15);\n      border-color: rgba(245, 158, 11, 0.4);\n      color: var(--gold-primary);\n    }\n    .btn-gold:hover { background: rgba(245, 158, 11, 0.25); }\n    .filter-group {\n      display: flex;\n      flex-wrap: wrap;\n      gap: 0.75rem;\n      align-items: center;\n      width: 100%;\n    }\n\n  </style>\n'

monograph_html = '''        <article id="rozdzial-1" class="chapter-card">
          <h3>Rozdział I. Kodykologia Księgi Nr 12 i założenie «Liber Electionum» (27 VII 1708, #1–#7)</h3>
          <p>Jednostka archiwalna <strong>35/40/0/1/28</strong> (dawna sygnatura <strong>12</strong>, mikrofilm AP Lublin nr <code>110361</code> z <code>11 IX 1959 r.</code>, przekazana do mikrofilmowania <code>2 IV 1959 r.</code>, wymiary <code>32 × 20 cm</code>, <code>237</code> skanów wobec <code>228</code> zadeklarowanych zdjęć) nosi tytuł <em>Liber electionum miasta Kraśnika</em> (na metryce mikrofilmowej: <em>Księga Elekcjonalna m. Kraśnika</em>) z zakresem chronologicznym <strong>1708–1768</strong> (#1–#3). Karta informacyjna (#3) odnotowuje strony puste niefilmowane (<code>7v, 11v, 15v, 22, 22v, 34v, 62v, 95v, 101, 118v</code>).</p>
          <p>Po oprawie przedniej (#4) i wyklejce z podpisem <strong>Wojciecha Frankiewicza</strong> oraz notą archiwalną (#5) księgę otwiera ozdobna karta tytułowa <em>Liber Electionum Miasta Kraśnika</em> z <strong>27 lipca 1708 r.</strong> (#6, <code>fol. 1r</code>), spisana za starostwa i ordynacji <strong>Tomasza Józefa Zamoyskiego</strong>, ordynata zamojskiego. Na <code>fol. 2r</code> (#7) wpisano prolog komisarza ekonomicznego wyznaczonego do przeprowadzenia elekcji po klęskach wojennych i zamęcie.</p>
        </article>
        <article id="rozdzial-2" class="chapter-card">
          <h3>Rozdział II. Wielki rejestr długów miasta Kraśnika i elekcja z 1708 r. (#8–#10)</h3>
          <p>Na <code>fol. 2v–3r</code> (#8–#9) po dokończeniu prologu (ze wzmianką o <strong>Szczepanie Kłęku?</strong> i karze <code>50 grzywien</code>) wpisano dwukolumnowy rejestr długów miasta Kraśnika: po stronie pierwszej m.in. wierzytelności <strong>Mokotowskiego / Podczaszego Winnickiego</strong> (<code>500 zł</code>, uznane <code>300 zł</code>) i konwentu kraśnickiego (<code>400 zł</code>), a na <code>fol. 3r</code> (#9) listę wierzycieli chrześcijańskich (<strong>Połokowicz</strong> <code>60 zł</code>, <strong>Majowski</strong> <code>266 zł</code>, <strong>Wątroba</strong> <code>60 zł</code>, <strong>Wróblowa</strong> <code>20 zł</code>, <strong>Frankowicz</strong> <code>71 zł</code>, <strong>Jakub Żak</strong> <code>30 zł</code>, suma <code>1412 zł</code>) i sumę ogólną pretensji (<code>10 472 zł</code> / <code>11 465 zł 27 gr</code>).</p>
          <p>Na <code>fol. 3v</code> (#10) zapisano protokół elekcji nowego Magistratu w 1708 r.: urząd wójtowski (<strong>Stefanowicz?</strong>), czterech burmistrzów/ławników (<strong>Stefan Boszkowicz</strong>, <strong>Paweł Słomkowski</strong>, <strong>Stanisław Grymuza</strong>, <strong>Tomasz Kłęk?</strong>), szafarze chrześcijańscy (<strong>Jan Majowski</strong>, <strong>Wojciech Boszkowicz</strong>) oraz szafarze żydowscy (<strong>Szmul</strong> i <strong>Eliasz</strong>).</p>
        </article>
        <article id="rozdzial-3" class="chapter-card">
          <h3>Rozdział III. Ordynacja 30-punktowa z 1708 r.: finanse, morowe powietrze i Synagoga (#11–#17)</h3>
          <p>Na <code>fol. 4r–7r</code> (#11–#17) rozciąga się obszerna, <strong>30-punktowa ordynacja pokomisyjna</strong> z 1708 r. Reguluje ona ochronę ubogich przed niesprawiedliwymi składkami i nakaz przechowywania ksiąg pod kluczami w skrzynce u wójta (#11–#12), zakaz bezprawnego więzienia mieszczan pod karą <code>50 grzywien</code> (#13), uregulowanie długu <code>400 zł</code> po <strong>Stefanie Nawrockim</strong> i wyderkafu <code>82 zł</code> dla Konwentu Panien Zakonnych (#14) oraz obowiązki cechowe rzeźników i piekarzy (#15).</p>
          <p>Szczególne znaczenie mają punkty 20–25 (#15–#16): punkt 20 poświęcony ochronie miasta w czasie <strong>morowego powietrza</strong> (<em>pestis</em>) z zakazem przyjmowania obcych z miejsc zapowietrzonych, punkt 21 zakazujący wykupu domów na przedmieściach przez Żydów oraz punkt 24 rozliczający <code>5833 zł 28 gr</code> wydatków wojennych Synagogi Kraśnickiej. Ordynację kończą punkty 26–30 (m.in. sprawa rzeźnika <strong>Gordola?</strong>) wraz z pieczęcią i podpisem komisarza <strong>Krzysztofa Mycielskiego</strong> (#17).</p>
        </article>
        <article id="rozdzial-4" class="chapter-card">
          <h3>Rozdział IV. Elekcja i rachunek z 12 VII 1709 r. oraz początek elekcji z 24 III 1711 r. (#18–#25)</h3>
          <p>Po pustym odwrociu <code>fol. 7v</code> na <code>fol. 8r–11r</code> (#18–#24) wpisano elekcję z <strong>12 lipca 1709 r.</strong> (piątek przed św. Małgorzatą) przed komisarzem <strong>Krzysztofem Mycielskim</strong>. W rachunku przedelekcyjnym za rok 1708/1709 (#19–#20) odnotowano <em>Perceptę</em> <code>2230 zł 20 gr</code> i <em>Expensę</em> <code>2751 zł 26 gr 3 den.</code> z wyraźną dystynkcją podatków: <code>1/3</code> przypadała na Żydów (<code>743 zł 11 gr</code>), a <code>2/3</code> na Chrześcijan (<code>1487 zł 8 gr 12 den.</code>).</p>
          <p>W elekcji z 12 VII 1709 r. (#21) obrano wójta <strong>Jana Majowskiego</strong> oraz burmistrzów <strong>Jana Barankowicza</strong>, <strong>Wawrzyńca Pielaszkiewicza</strong>, <strong>Wojciecha Boszkowicza</strong> i <strong>Pawła Słomkowicza</strong>, wydając następnie 15-punktową ordynację o naprawie palisad, bram i dachów, uwolnieniu domu arendarskiego od podwód oraz wykupieniu zastawionego konia żołnierskiego (#21–#24). Ostatni skan Partii 1 (<code>fol. 12r</code>, #25) otwiera prolog kolejnej elekcji z <strong>24 marca 1711 r.</strong> (wtorek po niedzieli <em>Judica</em>).</p>
        </article>
        <article id="rozdzial-5" class="chapter-card">
          <h3>Rozdział V. Rachunki i elekcja z 24 III 1711 r. oraz dublety mikrofilmu (#26–#33)</h3>
          <p>Na <code>fol. 12v–15r</code> (#26–#33) rozliczono wielki rachunek przedelekcyjny za lata 1709–1710 (<em>Percepta</em> <code>6990 zł 15 gr</code>), podzielony według listu Stolnika Buskiego po połowie między Chrześcijan i Żydów (po <code>3495 zł 7,5 gr</code>), przy łącznej <em>Expensie</em> <code>8598 zł 14 gr 12 den.</code> (Chrześcianie <code>3490 zł 12 gr 2 den.</code> vs Żydzi <code>5108 zł 2 gr</code>). W elekcji z <strong>24 marca 1711 r.</strong> (#28) wójtem obrano <strong>Adama Połokowicza</strong>, pisarzem <strong>Adama Wilka</strong>, a szafarzami <strong>Stanisława Opatowskiego</strong> i Żyda <strong>Felixa Szmula</strong>.</p>
          <p>Po przysiędze na Rotę z Saxonów (#29) spisano rejestr długów miejskich (<code>211 zł 27 gr</code>) oraz 4-punktową dyspozycję komisarza <strong>Pawła Stanisława Piotrowskiego</strong> o arendzie Ratusza przez <strong>Berka Żyda</strong> (#30). Klatki #31–#32 stanowią dublety mikrofilmowe kart <code>fol. 14r–14v</code>, a nota na <code>fol. 15r</code> (#33) potwierdza przekazanie regestrów do rąk wójta Połokowicza przed pustą stroną <code>15v</code>.</p>
        </article>
        <article id="rozdzial-6" class="chapter-card">
          <h3>Rozdział VI. Elekcja z 10–12 XI 1712 r.: rozliczenie przedmieść i nowa sympla (#34–#40)</h3>
          <p>Kolejna sesja elekcyjna odbyła się po półtorarocznej przerwie w dniach <strong>10–12 listopada 1712 r.</strong> (<code>fol. 16r–19r</code>, #34–#40). Przeprowadzono drobiazgowe rozliczenie szafarza <strong>Stanisława Opatowskiego</strong> z sześciu uchwał (m.in. <code>199 zł 3 gr</code>, <code>125 zł 20 gr</code>, <code>160 zł 18 gr</code>) oraz exactorów miejskich i przedmiejskich: <strong>Mikołaja Żaka</strong> (<code>238 zł 28 gr</code>), wójta gromadzkiego z Piasku <strong>Jakuba Zychy?</strong> (<code>502 zł 18 gr</code>), <strong>Matyasza Jeść</strong> (<code>417 zł 20 gr</code>), <strong>Szymona Kwiatka</strong> (<code>151 zł</code>), <strong>Stanisława Kieliszka?</strong> (<code>229 zł 29 gr 1 den.</code>), <strong>Jana Rodzonka</strong> (<code>693 zł 8 gr</code>) i <strong>Andrzeja Szymka</strong> z Gór i Podlesia (<code>1142 zł 8 gr</code>) — łączna expensa chrześcijańska osiągnęła <code>3706 zł 1,5 gr</code>.</p>
          <p>W sobotę 12 XI 1712 r. (#38–#39) wójtem ponownie obrano <strong>Adama Połokowicza</strong>, lentwójtem i szafarzem <strong>Jana Barankowicza</strong> (z <strong>Kazimierzem Soleckim</strong>), a pisarzem <strong>Kacpra Frankowicza</strong> z pensją <code>80 zł</code> rocznie. W ordynacji (#39–#40) wprowadzono nową symplę podatkową przeciw nadużyciom i uchwalono <code>2</code> symple z Synagogą na spłatę długów.</p>
        </article>
        <article id="rozdzial-7" class="chapter-card">
          <h3>Rozdział VII. Arenda Ratusza, spłata długów i wkładka z 1786 r. (#41–#46)</h3>
          <p>Na <code>fol. 19v–21v</code> (#41–#46) komisarz <strong>Paweł Stan. Piotrowski</strong> uregulował zwrot wygonu miejskiego od <strong>Jana Zmindy</strong>, nakazał restaurację podupadłego domu wdowy <strong>Marońskiej?</strong>, potwierdził dawny dług <code>903 zł 8 gr</code> z dyspozycji <strong>Morelowskiego</strong> (#41) oraz odnowił kontrakt na arendę Ratusza z <strong>Berkiem Żydem</strong> na <code>200 zł</code> rocznie na spłatę długu <strong>Stańczyka?</strong> (#42). Poniżej podpisu komisarza (#43) wpisano sprawę wołów pisarza Kacpra Frankowicza.</p>
          <p>Między <code>fol. 20v</code> a <code>21r</code> (#44) zachowała się luźna, wyblakła karteczka (schedula) z <strong>1786 r.</strong> dotycząca pozwu w Kraśniku. Na <code>fol. 21r–21v</code> (#45–#46) wpisano szczegółową konnotację spłaconych długów z 12 XI 1712 r., obejmującą m.in. wypłaty dla młynarza <strong>Józefa Wilka</strong>, <strong>Szmula Moszkowicza</strong>, <strong>Abrama Ickowicza</strong> (<code>60 zł</code>) oraz spłaty dla arendarza <strong>Pinkwasa</strong> od M. Żaka (<code>150 zł</code>), Leśka (<code>100 zł</code>), J. Rodzonka (<code>65 zł</code>) i A. Wysołka (<code>110 zł</code>).</p>
        </article>
        <article id="rozdzial-8" class="chapter-card">
          <h3>Rozdział VIII. Wielka Kalkulacja z 3 II – 8 IV 1717 r. i tabela Pisarza Głazewskiego (#47–#50)</h3>
          <p>Po pustych kartach <code>22r–22v</code> otwiera się na <code>fol. 23r–24v</code> (#47–#50) wielka kalkulacja rachunków z lat 1712–1717 rozpoczęta <strong>3 lutego 1717 r.</strong> za ordynata <strong>Tomasza Józefa Zamoyskiego</strong>. Zestawiono remanenty z lat 1709–1712 na sumę <code>1396 zł 22 gr 12 den.</code> (wraz z naganą dla <strong>Matyasza Żuryńskiego</strong> za zagubienie sympli, #48) oraz rozliczono 4 lata i kwartał arendy Ratusza <strong>Berka Moszkowicza</strong> (<code>850 zł</code>), uzyskując <em>Latus Percepty combinatum</em> <code>2246 zł 22 gr 12 den.</code> (#49).</p>
          <p>Na skanie #50 (<code>fol. 24v</code>) wpisano wielokolumnową tabelę kombinacji rachunków szafarzy <strong>Jana Barankowicza</strong>, <strong>Kazimierza Soleckiego</strong> i <strong>Mikołaja Żaka</strong> z lat 1712–1715 przed Pisarzem Generalnym Prowentowym <strong>JM Panem Głazewskim</strong> (m.in. pozycje <code>840 zł 20 gr</code>, <code>2033 zł 10 gr</code>, <code>1865 zł 10 gr</code>; sumy zbiorcze kolumn: <code>4307 zł 12 gr</code> i <code>5514 zł 19 gr 12 den.</code>).</p>
        </article>
        <article id="rozdzial-9" class="chapter-card">
          <h3>Rozdział IX. Rozliczenie przedmieść (1712–1716) i bilans żydowsko-katolicki (#51–#55)</h3>
          <p>Na <code>fol. 25r–27r</code> (#51–#55) zamknięto tabelaryczną kombinację <strong>JM Pana Głazewskiego</strong> dla wszystkich przedmieść Kraśnika za lata 1712–1716: <strong>Piasek</strong> (dziesiętnicy <strong>Matyasz Jeś</strong>, <strong>Jakub Zycha</strong>, <strong>Matyasz Branka?</strong>, <strong>Jakub Świątek</strong>, <strong>Kazimierz Bartoszek</strong>), <strong>Góry i Podlesie</strong> (<strong>Andrzej Szymek</strong>, <strong>Jan Porożak?</strong>) oraz <strong>Zarzecze</strong> (<strong>Jan Rodzonek</strong>, <strong>Szymon Kwiatek</strong>, <strong>Stanisław Desiatek?</strong>, <strong>Stanisław Kieliszek</strong>, <strong>Józef Gardyń?</strong>, <strong>Marcin Myga?</strong>). Łączne <em>Summae Generales</em> ze `136` składek objęły <code>35 967 zł 17 gr 3 den.</code> uchwał i <code>20 469 zł 4 gr 12 den.</code> ekspensy katolickiej (#52–#53).</p>
          <p>W rozliczeniu z Żydami (szkolnicy <strong>Lachman</strong> i <strong>Majer</strong>, #53–#55) wykazano <code>12 628 zł 26 gr 6 den.</code> wydatków żydowskich na pół z katolikami, wobec <code>11 287 zł 20 gr 12 den.</code> ekspensy katolickiej do podziału (po odliczeniu <code>9181 zł 14 gr</code> wydatków własnych), co dało nadwyżkę żydowską <code>1341 zł 5 gr 12 den.</code> (#55).</p>
        </article>
        <article id="rozdzial-10" class="chapter-card">
          <h3>Rozdział X. Potrąty, rejestr wielkich długów miasta i kwity wojenne (#56–#62)</h3>
          <p>Karty <code>fol. 27v–30v</code> (#56–#62) dokumentują szczegółowe potrąty w naturze na przedmieściach (słonina dla Sasów, chleb, siano, podwody, owies), remanenty dłużne szafarzy oraz katalog długów miasta wobec wierzycieli chrześcijańskich i żydowskich (#58–#60): dawny dług <strong>Czyżyka?</strong> z 1706 r. (<code>993 zł 8 gr</code> i <code>1254 zł</code> prowizji), <strong>Berka Batuta?</strong> (<code>607 zł</code>), wielki dług arendarza <strong>Pinkwasa</strong> z 1706 r. (<code>2313 zł 11 gr</code> + prowizja i pszenica = <code>3054 zł</code>), <strong>Wegnera</strong> (<code>450 zł</code>), <strong>P. Wasilewskiego?</strong> (<code>2623 zł</code>) i <strong>Lachmana Żyda</strong> (<code>311 zł 15 gr</code>).</p>
          <p>Niezwykle cennym świadectwem kosztów Wielkiej Wojny Północnej jest wykaz kwitów saskich z pieczęcią (<code>22 577 zł 9 gr 16 den.</code>) i polskich (<code>8346 zł 3 gr</code>) złożonych we dworze na zawrotną sumę <strong>30 923 zł 19 gr</strong> (#62), obok nakazów zwrotu zagrabionych fantów, odbudowy jatek rzeźniczych oraz naprawy wag i garców ratuszowych.</p>
        </article>
        <article id="rozdzial-11" class="chapter-card">
          <h3>Rozdział XI. Przysięga 21 urzędników, domy zakupione przez Żydów i 50-punktowy Summaryusz (#63–#69)</h3>
          <p>Na <code>fol. 31r–34r</code> (#63–#69) uchwalono nową symplę podatkową i spisano uroczystą przysięgę (<em>Juramentum</em>, #64) złożoną przez <code>19</code> szafarzy i dziesiętników chrześcijańskich (na czele z <strong>Janem Barankowiczem</strong>, <strong>Kazimierzem Soleckim</strong>, <strong>Mikołajem Żakiem</strong>, <strong>Janem Grymuzą</strong> i <strong>Matyaszem Żuryńskim</strong>) oraz `2` szkolników żydowskich (<strong>Lachmana</strong> i <strong>Majera</strong>).</p>
          <p>Ważny przepis (#65) nakazywał spisanie domów i gruntów chrześcijańskich zakupionych przez Żydów bez konsensu pańskiego i złożenie wykazu <em>ad Archivum</em>. Całość wielkiej kalkulacji zamknął <strong>50-punktowy Summaryusz</strong> (#66–#69), w którym m.in. odnotowano śmierć komisarza <strong>Pawła Stanisława Piotrowskiego</strong> (<em>Nieboszczyka</em>, p. 5) oraz fakt zabrania regestrów przez Żydów bez oddania ich do archiwum (p. 50).</p>
        </article>
        <article id="rozdzial-12" class="chapter-card">
          <h3>Rozdział XII. Elekcja z 12 I 1719 r.: odbudowa murów miejskich i ordynacja porządkowa (#70–#75)</h3>
          <p>Po pustej stronie <code>34v</code> księga przechodzi na <code>fol. 35r–37v</code> (#70–#75) do elekcji z <strong>12 stycznia 1719 r.</strong> (odwołującej się do wcześniejszej kalkulacji przed <strong>P. Langiewiczem</strong>). Rozliczono <code>7038 zł</code> percepty i expensy (w tym <code>1809 zł 29 gr</code> pogłównego, <code>1854 zł 15 gr</code> zaległych długów oraz <code>1013 zł 3 gr</code> niedobranych retent, #70–#71).</p>
          <p>Na nowy Magistrat (#72) obrano wójta <strong>Adama Wilka</strong>, burmistrzów <strong>Wawrzyńca Pilaszkiewicza</strong>, <strong>Michała Zmindę</strong>, <strong>Jana Barankowicza</strong> (zarazem lentwójta) i <strong>Kazimierza Soleckiego</strong>, deputata <strong>Adama Połokowicza</strong>, pisarza <strong>Kacpra Frankowicza</strong> oraz szafarzy <strong>Antoniego Morowskiego?</strong> i <strong>Szymona Jankowicza</strong>. W ordynacji (#73–#75) nakazano naprawę murów miejskich na wzór Zamościa, konfiskatę gruntów zbiegłych mieszczan po 4 niedzielach, wydalenie osób bezprawnie podających się za szlachtę, zakaz trzymania kucharek chrześcijańskich przez Żydów oraz odebranie prowentu ratusznego <strong>Heyzykowi Berczowiczowi?</strong>.</p>
        </article>
        <article id="rozdzial-13" class="chapter-card">
          <h3>Rozdział XIII. Kłoda miar lubelskich i likwidacja długów miejskich (1719, #76–#83)</h3>
          <p>Na <code>fol. 38r–41v</code> (#76–#83) dokończono ordynację z 12 I 1719 r. Komisarz ustalił przyłączone dochody Ratusza (solne <code>60 zł</code>, waga <code>24 zł</code>, łaniowe <code>64 zł</code>) oraz nakazał wójtowi <strong>Wawrzyńcowi Pilaszkiewiczowi</strong> i pisarzowi wystawienie pod Ratuszem kłody na korce miary lubelskiej cechowane herbem Pana Dziedzicznego (#77). W zestawieniu reszt długów miejskich od 1708 r. (#77–#80) ustalono należności na sumę <strong>2142 zł 22 gr</strong>, m.in. dla <strong>Pinkwasa Dawidowicza</strong> (<code>867 zł 11 gr</code>), <strong>Wigdora Herszkowicza</strong> (<code>300 zł</code>), <strong>Borucha Herszkowicza</strong> (<code>127 zł</code>), <strong>Herszka Szymowicza</strong> (<code>92 zł</code>), <strong>Lachmana</strong> (<code>34 zł 17 gr</code>), <strong>Józefa Macały</strong> (<code>90 zł</code>), <strong>Jakuba Zychy</strong> (<code>254 zł 18 gr</code>) i młynarza <strong>Józefa Wilka</strong> (<code>90 zł</code>).</p>
          <p>Po nakazie szarwarków do młyna miejskiego i uregulowaniu regestrów Synagogi (#81) rozliczono pretensję <strong>JM Pana Rojskiego</strong> na <code>260 zł</code> (zostało <code>166 zł</code>) oraz długi <strong>Kacpra Frankowicza</strong> (#82). Dokument z 1719 r. zamknęły własnoręczne podpisy komisarzy <strong>Samuela Wierzbowskiego</strong> i <strong>Jana Żochowskiego</strong> (#83).</p>
        </article>
        <article id="rozdzial-14" class="chapter-card">
          <h3>Rozdział XIV. Elekcja z 21 XI 1722 r. i rozliczenie długów u Dzierżawcy (#84–#89)</h3>
          <p>Kolejna elekcja odbyła się <strong>21 listopada 1722 r.</strong> (<code>fol. 42r–44v</code>, #84–#89) z woli ordynata <strong>Tomasza Józefa Zamoyskiego</strong>. W bilansie za lata 1719–1722 (<code>11 782 zł 19 gr</code> percepty i expensy, #84–#85) rozliczono `52` symple (<code>5239 zł 18 gr</code>) i kolejne `8` sympel (<code>805 zł 26 gr</code>), pogłówne (<code>3691 zł 28 gr</code>), arendę Ratusza (<code>800 zł</code>) oraz <code>2029 zł 28 gr</code> długów żydowskich zapisanych u <strong>WJP Dzierżawcy</strong>.</p>
          <p>Na nowy Magistrat (#86) obrano wójta <strong>Kaspra Frankiewicza [Frankowicza]</strong>, burmistrzów <strong>Szymona Szankiewicza</strong>, <strong>Giżyńskiego</strong>, <strong>Wawrzyńca Pilaszkiewicza</strong> i <strong>Adama Wilczyńskiego</strong>, pisarza <strong>Andrzeja Sadowskiego</strong> oraz szafarzy <strong>Andrzeja Jankowicza</strong> i <strong>Adama Głowackiego</strong>. Ustępujących rajców (Wilczyńskiego, Soleckiego, Barankowicza) ukarano grzywną `20` grzywien i `4` niedzielami więzienia za zaniedbanie bram i parkanów (#86), nałożono na Synagogę <code>300 zł</code> na naprawę murów (#87) i wysłano `2` ławników do Lublina po sprawiedliwą miarę (#88), zatwierdzając rejestr długów na <code>835 zł 7 gr</code> (#89).</p>
        </article>
        <article id="rozdzial-15" class="chapter-card">
          <h3>Rozdział XV. Wielka Sympla z 1722 r. (100 zł 10 gr) i rezolucja T. Zamoyskiego (#90–#92)</h3>
          <p>Na <code>fol. 45r–46r</code> (#90–#92) po dopisaniu długu <strong>Berka Moszkowicza</strong> (<code>434 zł</code> -> razem <code>1269 zł 7 gr</code>) wpisano kompletną dwukolumnową taryfę podatkową (<em>Symplę</em>) z <strong>21 listopada 1722 r.</strong> obejmującą Miasto, Podwale, Winiarze oraz przedmieścia Piasek, Zarzecze i Góry z Podlesiem — łącznie na sumę <strong>100 zł 10 gr</strong> (#90–#91), stanowiącą bezcenny spis imienny ponad 140 gospodarstw.</p>
          <p>Na <code>fol. 46r</code> (#92) komisarz <strong>Samuel Wierzbowski</strong> odesłał wielotysięczne roszczenia Synagogi Kraśnickiej do decyzji Ordynata oraz zarządził konfiskatę domu <strong>Berka Felixa</strong>. U dołu karty widnieje własnoręczna rezolucja <strong>Tomasza Józefa Zamoyskiego</strong> z <strong>30 stycznia 1723 r.</strong>, nakazująca katolikom zapłatę długów żydowskich wyłącznie proporcjonalnie do ich zmniejszonego stanu posiadania w mieście.</p>
        </article>
        <article id="rozdzial-16" class="chapter-card">
          <h3>Rozdział XVI. Elekcja z 27 II 1728 r. za ordynata Michała Zdzisława Zamoyskiego (#93–#100)</h3>
          <p>Na <code>fol. 46v–50r</code> (#93–#100) otwiera się okres rządów nowego ordynata <strong>Michała Zdzisława Zamoyskiego</strong>, łowczego koronnego. W bilansie za lata 1722–1728 rozliczono aż <code>16 049 zł 6 gr</code> percepty i expensy (w tym `72` symple = <code>7224 zł</code>, <code>1600 zł</code> pożyczki od dzierżawcy <strong>Borysowskiego?</strong>, wydatki na granadierów konnych i pogorzelców budzyńskich, #93–#95).</p>
          <p>W elekcji z <strong>27 lutego 1728 r.</strong> (#96) wójtem ponownie obrano <strong>Kaspra Frankiewicza [Frankowicza]</strong>, pisarzem <strong>Jana Chrzanowskiego</strong>, a szafarzami <strong>Adama Nowackiego</strong> i <strong>Józefa Zadałę?</strong>. Ordynacja (#96–#99) nakazała zakup księgi <em>Saxona alias Porządku Prawa Magdeburskiego</em> w ciągu 6 niedziel (#97), utrzymanie dwóch stróżów nocnych (chrześcijańskiego i żydowskiego, #98) oraz ochronę <strong>Winiarzy</strong> przed służbą wartowniczą (#99). Partię zamyka pierwsza karta nowej <em>Sympli</em> z <strong>2 marca 1728 r.</strong> (#100, kolumny: <code>5 zł 20 gr</code> i <code>7 zł 9 gr</code>).</p>
        </article>
        <article id="rozdzial-17" class="chapter-card">
          <h3>Rozdział XVII. Dokładne ukończenie Sympli z 1728 r. i elekcja z 28 XI 1730 r. (#101–#108)</h3>
          <p>Na <code>fol. 50v–51v</code> (#101–#103) dokończono dwukolumnową <em>Symplę</em> z <strong>2 III 1728 r.</strong> dla Miasta, Piasku, Zarzecza, Gór i Podlesia oraz Pod Zamca, uzyskując łączną sumę taryfy <strong>76 zł 23 gr</strong> (z podpisem komisarza <strong>Samuela Wierzbowskiego</strong> i spłatą długów dla Opatowskiego, Wilczyńskiego, Pielaszkiewicza i Icka Jarosławskiego).</p>
          <p>Kolejna elekcja odbyła się <strong>28 listopada 1730 r.</strong> (<code>fol. 52r–54r</code>, #104–#108). Rozliczono bilans <code>5930 zł</code> percepty i expensy (w tym podróże <strong>Adama Wilczyńskiego</strong> do Lublina i Zamościa w procesie z <strong>JM X. Proboszczem Kraśnickim</strong>, #106). Wójtem obrano <strong>Wawrzyńca Pilaszkiewicza</strong>, radnymi <strong>Szymona Szankiewicza</strong>, <strong>Adama Wilczyńskiego</strong>, <strong>Benedykta Strzałkowskiego</strong> i <strong>Szymona Marszałka</strong>, deputatem <strong>Adama Głowackiego</strong>, a pisarzem <strong>Andrzeja Sadowskiego</strong> (#106). Po wielkim pożarze miasta z 1730 r. wydano rygorystyczne przepisy przeciwpożarowe (drabina i kadź wody w Rynku pod karą `50` grzywien, #107).</p>
        </article>
        <article id="rozdzial-18" class="chapter-card">
          <h3>Rozdział XVIII. Sympla 1730 r., czterech strażników nocnych i ugoda z Konwentem (#109–#113)</h3>
          <p>Na <code>fol. 54v–56v</code> (#109–#113) po sporze o dziesięciny dla Proboszcza Kraśnickiego i zakazie prywatnego handlu nieruchomościami wpisano kompletną taryfę podatkową (<em>Regestr Simplowy</em> z 1730 r.) obejmującą ponad 150 gospodarstw (#110–#112). W odpowiedzi na pożar i tajemniczą śmierć kobiety w ogniu (odnalezionej na cmentarzu) powołano <strong>czterech strażników nocnych</strong> opłacanych po <code>82 zł</code> na kwartał (<code>328 zł</code> rocznie) z placów żydowskich (#112).</p>
          <p>Na <code>fol. 56v</code> (#113) uregulowano wyłączność wagi w Ratuszu, dług <code>26 zł</code> Żyda <strong>Magera</strong> oraz kluczową ugodę (kondescencję) z <strong>Konwentem Kraśnickim</strong> o kapitał <code>1225 zł</code> na <code>7%</code> wyderkafu (do zapłaty <code>791 zł 22,5 gr</code> zaległej prowizji w ciągu 2 niedziel, podpisaną przez <strong>Samuela Wierzbowskiego</strong> i <strong>Jana Żochowskiego</strong>).</p>
        </article>
        <article id="rozdzial-19" class="chapter-card">
          <h3>Rozdział XIX. Elekcja z 4 IX 1733 r.: proces pisarza Sadowskiego i komin Saulka (#114–#120)</h3>
          <p>W sesji z <strong>4 września 1733 r.</strong> (<code>fol. 57r–60r</code>, #114–#120) rozliczono <code>3802 zł 16 gr</code> percepty i expensy (m.in. reszty u <strong>Franka Jardzyka</strong>, któremu spłonęły regestra, #115). Przed elekcją wybuchł ostry konflikt: sąd skazał pisarza <strong>Andrzeja Sadowskiego</strong> i burmistrza <strong>Benedykta Strzałkowskiego</strong> na <strong>2 niedziele więzienia miejskiego</strong> i po `14` grzywien kary za niewpisywanie uchwał i arogancką odpowiedź komisarzowi (#116). Mimo to po wotywie Sadowskiego przywrócono na urząd pisarski przy wójcie <strong>Wawrzyńcu Pilaszkiewiczu</strong> i deputacie <strong>Mikołaju Okoniewiczu</strong> (#116–#117).</p>
          <p>W ordynacji (#118–#120) nakazano spisanie uchwał pod karą `50` grzywien, składkę <code>300 zł</code> Synagogi na mury, zakaz służby kucharek chrześcijańskich u Żydów, zburzenie komina na piętrze u <strong>Saulka Wigdorowicza</strong> pod karą `100` grzywien oraz zakup księgi <em>Saxona</em> w ciągu tygodnia (#120).</p>
        </article>
        <article id="rozdzial-20" class="chapter-card">
          <h3>Rozdział XX. Sympla 1733 r. (76 zł 21 gr) i otwarcie kalkulacji z 17–18 XII 1737 r. (#121–#125)</h3>
          <p>Na <code>fol. 60v–61v</code> (#121–#123) wpisano nową taryfę podatkową (<em>Symplę</em> z <strong>4 IX 1733 r.</strong>) na łączną sumę <strong>76 zł 21 gr</strong> oraz wykaz długów do zapłacenia (m.in. <strong>Jakub Giżyński</strong> <code>25 zł 5 gr</code>, <strong>Pinkwas Dawidowicz</strong> <code>108 zł</code>, <strong>Icko Jarosławski</strong> <code>29 zł 15 gr</code>, <strong>JM Pan Borzęcki</strong> <code>60 zł</code>) z podpisem <strong>Samuela Wierzbowskiego</strong> (#123).</p>
          <p>Po czteroletniej przerwie spowodowanej wojną o sukcesję polską (<em>nieszczęśliwey w Oyczyźnie rewolucyi</em>) <strong>17 grudnia 1737 r.</strong> (#124, <code>fol. 62r</code>) rozpoczęto kolejną kalkulację z ramienia nowego ordynata <strong>Tomasza Antoniego Zamoyskiego</strong>, starosty płoskirowskiego. Na <code>fol. 63r</code> (#125) zestawiono rozliczenie 9 poborców przedmiejskich za lata 1733–1737 (<strong>Mikołaj Grzymek</strong>, <strong>Sebastyan Bartoszek</strong>, <strong>Paweł Wiatrek</strong>, <strong>Tomasz Młynarczyk</strong> i in.) na sumę <strong>5035 zł 6 gr</strong>.</p>
        </article>
        <article id="rozdzial-21" class="chapter-card">
          <h3>Rozdział XXI. Elekcja z XII 1737 r. przed komisarzem F. Grzymałą Dzierżanowskim i dekret na Synagogę (#126–#135)</h3>
          <p>Na <code>fol. 63v–67v</code> (#126–#135) zamknięto kalkulację roku 1737 sumą <strong>5705 zł 17 gr</strong> (z rozliczeniem poborców <strong>Wojciecha Jardzyka</strong> i <strong>Kazimierza Łysaka</strong> oraz nakazem spłaty długu po <strong>Pinkwasie</strong>, #126). Sąd przedelekcyjny skazał <strong>Mikołaja Grzymka</strong> na więzienie i podwójną grzywnę (#127, dublet #128), a ustępujący Magistrat (<strong>Wawrzyńca Pilaszkiewicza</strong>, <strong>Szymona Szankiewicza</strong>, <strong>Szymona Marszałka</strong>, <strong>Jędrzeja Zdybowicza</strong>) ukarał więzieniem do Nowego Roku 1738, leżeniem krzyżem i oddaniem <strong>50 funtów wosku</strong> za tolerowanie naruszania świąt i brak sprzętu przeciwpożarowego (#129–#130).</p>
          <p>Na Synagogę Kraśnicką nałożono <strong>200 grzywien</strong> na reparację kościoła do rąk <strong>JM Księdza Proboszcza</strong>, <code>14 grzywien</code> sądowi i 4 niedziele więzienia (#131). W elekcji z XII 1737 r. (#132) wójtem został <strong>Szymon Szankiewicz</strong>, burmistrzami <strong>Szymon Marszałek</strong>, <strong>Jędrzej Zdybowicz</strong>, <strong>Franciszek Kowal</strong> i <strong>Stanisław Sidacz</strong>, a pisarzem <strong>Andrzej Sadowski</strong>. Dokumenty zamknął dekret z <strong>3 stycznia 1738 r.</strong> (#134–#135) w sporze o <code>300 zł</code> na parkany i <code>324 zł</code> z taryfy, podpisany przez komisarza <strong>F. Grzymałę Dzierżanowskiego</strong>.</p>
        </article>
        <article id="rozdzial-22" class="chapter-card">
          <h3>Rozdział XXII. Komisja z 30 XII 1738 r. Stefana Sawicza: rachunki, elekcja i ordynacja kwitowa (#136–#144)</h3>
          <p>Dnia <strong>30 grudnia 1738 r.</strong> (#136–#144, <code>fol. 68r–72r</code>) komisję elekcyjno-rachunkową z ramienia ordynata <strong>Tomasza Antoniego Zamoyskiego</strong> przeprowadził <strong>Stefan Sawicz</strong>, miecznik buski i komisarz generalny. W bilansie rocznym rozliczono szafarzy i egzaktorów (<strong>Mikołaja Biegaja</strong>, <strong>Jana Czeleję</strong> i <strong>Matyasza Taraszkiewicza</strong>, <strong>Bartosza Białkowskiego</strong> oraz egzaktora z Gór i Podlesia) na sumę <strong>1843 zł 20 gr / 2167 zł 25 gr</strong> (#137–#138), wykazując dodatkowo remanenty gotówkowe na <code>55 zł 10 gr</code> (#143).</p>
          <p>Na rok 1739 wójtem ponownie obrano <strong>Szymona Szankiewicza</strong>, a do Magistratu powołano m.in. <strong>Strzałkowskiego</strong> i <strong>Adama Łożoniaka</strong> (#138). W obszernej ordynacji komisarz <strong>Stefan Sawicz</strong> wprowadził obowiązek wydawania podpisanych kwitów każdemu płatnikowi pod rygorem nieważności pretensji (#139), nakazał wcześniejsze zbieranie pogłównego (#140), sprzęt przeciwpożarowy w 6 niedziel pod karą <code>300 grzywien</code> (#141), kwartalne urzędowanie burmistrzów, płacenie sympli przez pisarza z gruntów ponad pensję łanową oraz zakaz ukrywania włóczęgów zwanych <em>biegarami</em> pod karą <code>100 grzywien</code> (#142).</p>
        </article>
        <article id="rozdzial-23" class="chapter-card">
          <h3>Rozdział XXIII. Komisja z 25 IV 1744 r. i wielka Sympla 8 koekwatorów (109 zł 20 gr, #145–#148)</h3>
          <p>Po sześcioletniej przerwie, w sobotę <strong>25 kwietnia 1744 r.</strong> (dzień św. Marka Ewangelisty, #145, <code>fol. 72v</code>), komisarz <strong>Stefan Sawicz</strong> wznowił posiedzenia elekcyjno-rachunkowe. Na wstępie sprostowano błąd rachunkowy o <strong>30 zł</strong> w regestrach szafarza <strong>Mikołaja Biegaja</strong> (zamiast <code>95 zł 28 gr</code> zsumowano <code>65 zł 28 gr</code>, pozostawiając do zwrotu tylko <code>17 gr</code>, #145).</p>
          <p>Aby położyć kres kłótniom o niesprawiedliwy rozkład podatków, powołano <strong>8 zaprzysiężonych koekwatorów / taksatorów</strong> (<strong>Mikołaj Okoń</strong>, <strong>Jan Sroka</strong>, pisarz <strong>Andrzej Sadowski</strong>, <strong>Augustyn Piotrowczyk</strong>, <strong>Stanisław Kilianek</strong>, <strong>Antoni Tokarczyk z Zalków</strong>, <strong>Antoni Tokarczyk z Piasku</strong>, <strong>Jan Czeleja</strong>). Ułożona przez nich nowa <em>Sympla 1744 r.</em> (#146–#148, <code>fol. 73r–74r</code>) objęła Miasto, Piasek, Zarzecze oraz Góry i Podlesie na sumę <strong>109 zł 20 gr</strong>, z zakazem podawania retentów oraz nakazem jawnego wpisywania wszelkich transakcji nieruchomościami do ksiąg miejskich (#148).</p>
        </article>
        <article id="rozdzial-24" class="chapter-card">
          <h3>Rozdział XXIV. Salarium Magistratu (20 zł/os.) i początek Regestru Pogłównego 1744 r. (#149–#150)</h3>
          <p>Na <code>fol. 74v–75r</code> (#149–#150) komisarz <strong>Stefan Sawicz</strong> uregulował tryb wybierania pogłównego przez wójtów przedmiejskich (w całości do rąk szafarzy za kwitami, pod rygorem odpowiedzialności majątkowej), zobowiązał pisarza <strong>Andrzeja Sadowskiego</strong> do rzetelnego prowadzenia regestrów szafarskich oraz wyznaczył członkom Sławetnego Magistratu stałą roczną pensję po <strong>20 zł</strong> na osobę z podatków publicznych (#149).</p>
          <p>Poniżej rozpoczęto wpis dwukolumnowego <strong>Regestru Pogłównego pierwszej raty marcowej 1744 r.</strong> dla nacji chrześcijańskiej: po karcie miejskiej (#149, <code>Latus 11 zł 26 gr</code> i <code>24 zł 22 gr</code>) na <code>fol. 75r</code> (#150) spisano dalszą część Miasta (z komornicami, czeladnikami i wdowami, <code>Latus 92 zł 15 gr</code>) oraz początek Przedmieścia Piasek (<code>Latus 137 zł 17 gr</code>; ciąg dalszy w Partii 7).</p>
        </article>
        <article id="rozdzial-25" class="chapter-card">
          <h3>Rozdział XXV. Zakończenie Regestru Pogłównego 1744 r., Saxon polski i rachunki 7315 zł (#151–#156)</h3>
          <p>Na <code>fol. 75v–76r</code> (#151–#152) zamknięto <em>Regestr Pogłównego 1744 r.</em> sumą ogólną <strong>289 zł 10 gr</strong> (słownie: <em>dwieście ośmdziesiąt dziewięć, groszy dziesięć</em>) i wydano ordynację o spisywaniu regestrów na 3 tygodnie przed terminem oraz o zakazie tumultów na sądach. W dalszej części (#153, <code>fol. 76v</code>) nakazano zakup <strong>polskiego Saxona in Quarto</strong> w ciągu ćwierci roku (ponieważ posiadany łaciński był niezrozumiały) oraz potwierdzono zakaz sprzedaży gruntów katolickich Żydom bez konsensu Ordynata.</p>
          <p>Na <code>fol. 77r–78r</code> (#154–#156) wpisano wielki rachunek percepty i expensy zamykający się sumą <strong>7315 zł 21 gr 1 szel.</strong>: rozliczono m.in. 25 sympel szafarzy <strong>Wojciecha Wilczyńskiego</strong> i <strong>Grzegorza Pilaszkiewicza</strong> (<code>856 zł 21 gr</code>), 11 rat pogłównego (<code>2811 zł 7 gr</code>), puszkarzy za 22 kwartały (<code>528 zł</code>), dragonię nadworną (<code>520 zł</code>), spłaty długów żydowskich (<strong>Szachna Bakałarz</strong> <code>145 zł 15 gr</code>, <strong>Szloma Wigdorowicz</strong> <code>152 zł</code>, <strong>Pinkwasowa Stara</strong> <code>30 zł</code>) oraz retenta (<code>996 zł 1 gr</code>).</p>
        </article>
        <article id="rozdzial-26" class="chapter-card">
          <h3>Rozdział XXVI. Elekcja z udziałem Jakuba Piotrowskiego i ugoda z Szachną Bakałarzem (#157–#159)</h3>
          <p>Na <code>fol. 78v–79v</code> (#157–#159) wobec wymarcia i zubożenia części dłużników kwitowano poborców i przeprowadzono elekcję Magistratu: wójtem został <strong>Szymon Marszałek</strong>, radzieckimi <strong>Franciszek Połokowicz</strong>, <strong>Antoni Petrykowski</strong>, <strong>Grzegorz Pilaszkiewicz</strong> i <strong>Mikołaj Biegaj</strong>, deputatem <strong>Szymon Szankiewicz</strong>, pisarzem <strong>Andrzej Sadowski</strong>, a szafarzami <strong>Józef Sadowski</strong> i <strong>Michał Łożoniak</strong> (#157).</p>
          <p>Ordynacja (#158) nakazała zachowanie wyderkafu kościelnego w wysokości <code>7 zł</code> od <code>100 zł</code> (zamiast bezprawnie branych <code>8 zł</code>) oraz walkę z chodzeniem z lulkami i łuczywem po rynku. Na <code>fol. 79v</code> (#159) komisarz <strong>Jakub Piotrowski</strong> zatwierdził ugodę z <strong>Szachną Bakałarzem</strong> na <code>50 zł</code> prowizji od pożyczki kościelnej <code>110 zł</code> i odesłał postulaty podatkowe wobec Żydów do marszałka <strong>JP Blumberga</strong>.</p>
        </article>
        <article id="rozdzial-27" class="chapter-card">
          <h3>Rozdział XXVII. Komisja z 11 VII 1746 r. F. Grzymały Dzierżanowskiego: bilans 3167 zł i elekcja (#160–#167)</h3>
          <p>Dnia <strong>11 lipca 1746 r.</strong> (#160, <code>fol. 80r</code>) z ramienia ordynata <strong>Tomasza Zamoyskiego</strong>, już jako <strong>Wojewody Lubelskiego</strong>, na skargę pospólstwa chrześcijańskiego i żydowskiego zwołano komisję rozliczającą lata <code>1744–1746</code>. Na <code>fol. 80v–83r</code> (#161–#166) zestawiono <em>Perceptę</em> na sumę <strong>3167 zł 25 gr</strong> (w tym 18 sympel, 4 raty pogłównego i pożyczki u <strong>JP Kamińskiego</strong> i <strong>Bractwa Ś. Różańca</strong>) oraz <em>Expensę z retentami</em> na sumę <strong>3153 zł 10 gr 1 szel.</strong> (puszkarze do Fortecy Zamojskiej <code>216 zł</code>, podwody po wino do Węgier <code>240 zł</code>, wyrobienie nowej kłody zbożowej z dachem <code>9 zł 12 gr</code>, spłaty długów <code>110 zł 1 gr</code>, retenta symplowe <code>180 zł 8 gr</code> i pogłówniane <code>26 zł 21 gr</code>).</p>
          <p>W nowej elekcji (#166) wójtem ponownie został <strong>Szymon Marszałek</strong>, radzieckimi <strong>Szymon Szankiewicz</strong>, <strong>Grzegorz Pilaszkiewicz</strong>, <strong>Antoni Petrykowski</strong> i <strong>Wojciech Połokowicz</strong>, a deputatem <strong>Mikołaj Okoń</strong>. Na <code>fol. 83v</code> (#167) nakazano sądy wyłącznie w piątki i rozpatrzono skargę proboszcza o gwałcenie świąt.</p>
        </article>
        <article id="rozdzial-28" class="chapter-card">
          <h3>Rozdział XXVIII. Studnia w Rynku, taksa chleba, Sympla 1746 r. i dekret dla Berka Abrahamowicza (#168–#175)</h3>
          <p>Na <code>fol. 84r–85v</code> (#168–#171) komisarz <strong>Franciszek Grzymała Dzierżanowski</strong> (łowczy ziemi liwskiej) nakazał zakup <em>Saxona</em> w 4 tygodnie pod karą <code>100 grzywien</code>, rozstrzygnął spór <strong>Lejbusia Chaimka</strong> z <strong>Szachną Moszkowiczem</strong> i <strong>Szymonem Szankiewiczem</strong> o wyderkaf z placu Giżycowskiego (zwrot <code>69 zł 10 gr</code>, #168–#169) oraz sprawę <strong>Bractwa Różańcowego</strong> (podskarbi <strong>Maciej Strug</strong>) o <code>25 zł</code> po nieboszczyku <strong>Jakubie Zychu</strong> (#169–#170). Wobec fali pożarów w okolicznych miastach nakazał wykopanie <strong>studni na środku Rynku</strong> (<code>2/3</code> kosztów Żydzi, <code>1/3</code> Chrześcianie, #170) oraz próby wypieku chleba przy ławniku z konfiskatą zbyt małych bochenków na Szpital (#171).</p>
          <p>Na <code>fol. 86r–87r</code> (#172–#174) wpisano kompletną <strong>Symplę 1746 r.</strong> na łączną sumę <strong>93 zł 15 gr</strong> (Miasto, Piasek, Zarzecze, Góry i Podlesie). Partię zamyka dekret z <strong>24 października 1746 r.</strong> (#175, <code>fol. 87v</code>) uniewinniający arendarza <strong>Berka Abrahamowicza</strong> od zarzutu zaprószenia pożaru miasta (świadectwo cieśli oraz nieobecność Berka przebywającego wówczas w Ułanowie).</p>
        </article>
        <article id="rozdzial-29" class="chapter-card">
          <h3>Rozdział XXIX. Dekret o świętach (1746) oraz komisja z 11 II 1749 r.: rachunki 3941 zł i retenta (#176–#182)</h3>
          <p>Na <code>fol. 88r</code> (#176) komisarz <strong>Franciszek Grzymała Dzierżanowski</strong> rozpatrzył skargę <strong>JM Xiędza Proboszcza Kraśnickiego</strong> przeciwko Żydom kurzącym gorzałkę po szabacie, zakazując pracy w niedziele i święta po godzinie 6 rano pod rygorem konfiskaty pokrywy aparatu gorzałczanego oraz szynkowania przed ranną mszą pod karą <code>10 funtów wosku</code>. Dnia <strong>11 lutego 1749 r.</strong> (#177, <code>fol. 88v</code>) rozpoczęto kolejną komisję po blisko trzyletnich rządach Magistratu bez alternaty.</p>
          <p>W rachunku za okres <code>20 VII 1746 – 11 II 1749</code> (#178–#182, <code>fol. 89r–91r</code>) zamknięto <em>Perceptę</em> sumą <strong>3941 zł 2 gr</strong> (23 symple po <code>93 zł 15 gr</code>, rzeźnicy <code>54 zł</code>, szarwarki Żydów <code>140 zł</code>, prowent ratuszny <code>160 zł</code>, 5 rat pogłównego) oraz <em>Expensę z retentami</em> (<code>2712 zł 8 gr</code> + <code>621 zł 22 gr</code> + retenta symplowe <code>281 zł 20 gr</code> i pogłówniane <code>62 zł</code> = <code>3677 zł 20 gr</code>; niedobór <code>263 zł 12 gr</code>). Odnotowano też wyrżnięcie nowej pieczęci miejskiej za <code>30 zł</code> (#179) oraz spłatę <code>234 zł</code> <strong>Berkowi Abrahamowiczowi</strong> (#180).</p>
        </article>
        <article id="rozdzial-30" class="chapter-card">
          <h3>Rozdział XXX. Elekcja z 11 II 1749 r., szarwarki grobelne i Sympla 1749 r. (89 zł 23 gr, #183–#190)</h3>
          <p>W elekcji z <strong>11 lutego 1749 r.</strong> odbytej w domu <strong>Sławetnego Szankiewicza</strong> (#183, <code>fol. 91v</code>) wójtem został <strong>Szymon Marszałkowski</strong>, radzieckimi <strong>Grzegorz Pilaszkiewicz</strong>, <strong>Antoni Petrykowski</strong>, <strong>Franciszek Połokowicz</strong> i <strong>Mikołaj Biegaj</strong>, deputatem <strong>Szymon Szankiewicz</strong>, a pisarzem <strong>Andrzej Sadowski</strong>. Ordynacja (#184–#187) zakazała burmistrzom biesiad trunkowych z lekkimi ludźmi, nakazała dokończenie upustu przy młynie oraz równe prowadzenie szarwarków grobelnych na tablicy z zakazem wysyłania małych dzieci („co przy domu w piasku gmyrzą”, #185), pod rygorem 4 niedziel w <strong>Wieży Zamoyskiej</strong> za brak kwartalnych rozliczeń (#187).</p>
          <p>Na <code>fol. 94r–95r</code> (#188–#190) wpisano kompletną <strong>Symplę 1749 r.</strong> obejmującą Miasto, Piasek, Zarzecze oraz Góry i Podlesie na sumę <strong>89 zł 23 gr</strong>, z podpisem komisarza <strong>Dzierżanowskiego</strong>.</p>
        </article>
        <article id="rozdzial-31" class="chapter-card">
          <h3>Rozdział XXXI. Komisja z 26 IX 1750 r.: bilans 3669 zł, nowe księgi z Lublina i elekcja (#191–#196)</h3>
          <p>Po opuszczonej przez mikrofilm pustej karcie <code>fol. 95v</code> otwiera się na <code>fol. 96r–98v</code> (#191–#196) komisja z <strong>26 września 1750 r.</strong> W rozliczeniu za okres <code>11 II 1749 – 26 IX 1750</code> <em>Percepta</em> wyniosła <strong>3669 zł 19 gr</strong> (14 sympel po <code>89 zł 23 gr</code>, 4 raty pogłównego chrześcijańskiego oraz 4 raty pogłównego od <strong>Synagogi Kraśnickiej</strong> na sumę <code>1022 zł 8 gr</code>, #192). W <em>Expensie</em> (#193–#194) wykazano m.in. zakup nowych ksiąg w Lublinie (<code>24 zł 4 gr</code>), przepisanie prawa w Zamościu (<code>4 zł</code>) i retenta na <code>179 zł 11 gr</code> (#195).</p>
          <p>W elekcji z <strong>26 IX 1750 r.</strong> (#196) wójtem został <strong>Szymon Szankiewicz</strong>, radzieckimi <strong>Szymon Marszałkowski</strong>, <strong>Grzegorz Pilaszkiewicz</strong>, <strong>Mikołaj Biegaj</strong> i <strong>Antoni Tokarczyk</strong>, deputatem <strong>Franciszek Połokowicz</strong>, a wobec braku mieszczanina zdolnego do pisarstwa funkcję tę powierzono <strong>Szlachetnie Urodzonemu Antoniemu Janickiemu</strong>.</p>
        </article>
        <article id="rozdzial-32" class="chapter-card">
          <h3>Rozdział XXXII. Walka z fajkami na jarmarkach, sprawa Walentego Jorgiela, cena żyta i Sympla 1750 r. (#197–#200)</h3>
          <p>W ordynacji z <strong>26 IX 1750 r.</strong> (#197–#198, <code>fol. 99r–99v</code>) komisarz <strong>Dzierżanowski</strong> zaostrzył przepisy przeciwpożarowe: zakazał chodzenia z fajkami po mieście podczas jarmarków i targów (konfiskata fajki i turmą dla „hultajów”), nałożył karę <code>50 postronków</code> na rynku na winiarzy pracujących w święta w winnicy żydowskiej oraz nakazał cechom dostarczanie światła do kościoła na Wielką Mszę. Zastępcy pisarza <strong>Antoniemu Janickiemu</strong> przyznał <code>10 zł</code> kwartalnie, a majstra stolarskiego <strong>Walentego Jorgiela</strong> oczyścił z zarzutów wójta Szankiewicza pod karą <code>30 grzywien</code>.</p>
          <p>U dołu <code>fol. 99v</code> (#198) zachowała się cenna nota gospodarcza z <code>20 IX 1750 r.</code>: <em>„na targu było korzec Żyta po półpięta złotego”</em> (<code>4,5 zł</code>). Na <code>fol. 100r–100v</code> (#199–#200) wpisano pierwsze dwie karty <strong>Sympli 1750 r.</strong> (Miasto, Piasek, Zarzecze; dokończenie w Partii 9).</p>
        </article>
        <article id="rozdzial-33" class="chapter-card">
          <h3>Rozdział XXXIII. Zamknięcie Sympli 1750 r. (89 zł 28 gr) i komisja z 22 III 1752 r.: Prawo Miejskie i pożar u Czarnej Żydówki (#201–#207)</h3>
          <p>Na <code>fol. 101v</code> (#201) zamknięto <em>Symplę 1750 r.</em> sumą <strong>89 zł 28 gr</strong> (data <code>27 IX 1750 r.</code>, podpis komisarza <strong>F. Dzierżanowskiego</strong>). Dnia <strong>22 marca 1752 r.</strong> (#202–#207, <code>fol. 102r–104v</code>) odbyła się kolejna komisja z udziałem szafarzy <strong>Wojciecha Frankiewicza</strong> i <strong>Kazimierza Tokarskiego</strong>: bilans <code>1750–1752</code> zamknął się sumą <strong>2557 zł 7 gr</strong> (z 12 symplami, prowentem ratusznym i 2 ratami pogłównego). W <em>Expensie</em> (#204–#205) odnotowano wydatek <code>25 gr</code> na pergamin na Prawo, <code>32 zł</code> za podpisanie Prawa Miejskiego oraz spłatę dawnych długów (<strong>Jasperski</strong> <code>126 zł 20 gr</code>, <strong>Beruś</strong> <code>130 zł 7 gr</code>).</p>
          <p>W elekcji z <code>22 III 1752 r.</code> (#205) wójtem został <strong>Szymon Marszałkowski</strong>, a pisarzem <strong>Stanisław Bryśkiewicz</strong>. Tuż po elekcji zapaliły się sadze w kominie u <strong>Czarnej Żydówki</strong> (#207), za co skazano ją na tydzień więzienia pod karą <code>500 grzywien</code>.</p>
        </article>
        <article id="rozdzial-34" class="chapter-card">
          <h3>Rozdział XXXIV. Sympla 1752 r. (93 zł 6 gr) i komisja z 1 IX 1753 r.: upadek ludnościowy i sesje czytania Saxona (#208–#220)</h3>
          <p>Na <code>fol. 105r–106v</code> (#208–#211) wpisano kompletną <strong>Symplę 1752 r.</strong> na sumę <strong>93 zł 6 gr</strong>, z podpisem <strong>F. Grzymały Dzierżanowskiego</strong> jako łowczego ziemi liwskiej, burgrabiego zamoyskiego i opiekuna. Dnia <strong>1 września 1753 r.</strong> (#212–#217, <code>fol. 107r–109v</code>) w rachunkach za <code>1752–1753</code> wykazano <code>2435 zł 14 gr</code> percepty i <code>2414 zł 26 gr</code> expensy (m.in. manifest do Lublina przeciwko chorągwi <code>7 zł 10 gr</code>, haki do szubienicy i skuble do więzienia <code>4 zł 26 gr</code>, #215).</p>
          <p>W elekcji (#216) wobec wyludnienia miasta potwierdzono dotychczasowych rajców, a pisarzem obrano <strong>Urodzonego Marcina Jodłowskiego</strong>, któremu nakazano czytać <em>Saxona</em> dwa razy w tygodniu po 2 godziny na prywatnych sesjach (#217). Całość zamknięto <strong>Symplą 1753 r.</strong> na sumę <strong>89 zł 12 gr</strong> (#218–#220).</p>
        </article>
        <article id="rozdzial-35" class="chapter-card">
          <h3>Rozdział XXXV. Kryzys 5 maja 1755 r.: zawieszenie elekcji i brak 575 zł 26 gr w kasie (#221–#222)</h3>
          <p>Dnia <strong>5 maja 1755 r.</strong> (#221–#222, <code>fol. 111v–112r</code>) na ustawiczne skargi mieszczan i przedmieszczan o krzywdy ze strony urzędu komisarz <strong>F. Dzierżanowski</strong> przeprowadził rewizję regestrów: wobec <code>3839 zł 27 gr 2 szel.</code> percepty i <code>3058 zł 13 gr 2 szel.</code> expensy oraz <code>205 zł 18 gr</code> retentów stwierdzono brak aż <strong>575 zł 26 gr</strong> gotówki (<em>„tak że nec vestigium summy utraconey”</em>).</p>
          <p>Komisarz zawiesił elekcję nowego Magistratu i nakazał przygotowanie nieskazitelnych, przepisanych na czysto (<em>munde</em>) regestrów wraz z wykazem retentów i decesów do czasu swojego ponownego przyjazdu.</p>
        </article>
        <article id="rozdzial-36" class="chapter-card">
          <h3>Rozdział XXXVI. Komisja z 9 maja 1757 r.: wielki bilans 1753–1757 na sumę 7335 zł (#223–#225)</h3>
          <p>Dnia <strong>9 maja 1757 r.</strong> (#223–#225, <code>fol. 112v–113v</code>), realizując dwuletni dekret z 5 V 1755 r., pisarz miejski <strong>Stanisław Bryśkiewicz</strong> złożył skorygowane regestra za okres od 1753 do 1757 r. (w tym zaległe rachunki dawnego pisarza <strong>Krzywińskiego</strong>). Łączna <em>Percepta</em> osiągnęła <strong>7335 zł 29 gr 2 szel.</strong> (17 sympel na <code>2056 zł 6 gr</code>, 8 rat pogłównego chrześcijańskiego <code>2597 zł 10 gr</code> oraz 8 rat pogłównego od Żydów <code>2044 zł 16 gr</code> i <code>96 zł</code> puszkarskiego, #223–#224).</p>
          <p>W rozliczeniu <em>Expensy</em> (do sumy <code>6700 zł 26 gr 2 szel.</code>) wykazano m.in. <code>4089 zł 2 gr</code> pogłównego, <code>388 zł</code> porcji granatierów, <code>480 zł</code> puszkarskiego, <code>21 zł 27 gr</code> na utrzymanie <strong>Jardzykówny</strong> siedzącej w więzieniu oraz <code>1 zł 8 gr</code> za siekierę zginioną w zastawie (#225).</p>
        </article>
        <article id="rozdzial-37" class="chapter-card">
          <h3>Rozdział XXXVII. Wyrok Sądu Opiekuńczego z 9 V 1757 r., reforma egzaktora i dekrety szczegółowe (#226–#231)</h3>
          <p>Na <code>fol. 114r–116v</code> (#226–#231) zamknięto rachunek z lat <code>1753–1757</code> (<code>Rationis Summa 7189 zł 16 gr 2 szel.</code>, niedobór <code>146 zł 13 gr</code> wyrównany do <code>7335 zł 29 gr 2 szel.</code>). Sąd Opiekuńczy skazał ustępujących burmistrzów na grzywny po <code>14 grzywien</code> na miasto i po <code>14 grzywien</code> na fabrykę Kościoła Farnego oraz tydzień wieży za chodzenie po 3 razy na jedną wizję i lekceważenie urzędu (#227).</p>
          <p>W elekcji z <strong>9 maja 1757 r.</strong> (#228) wójtem obrano <strong>Michała Krzywińskiego</strong>, burmistrzami <strong>Szymona Szankiewicza</strong>, <strong>Łukasza Krzeszowskiego</strong>, <strong>Grzegorza Pilaszkiewicza</strong> i <strong>Stanisława Bryśkiewicza</strong>, a jako kluczową reformę ustrojową powołano stałego, płatnego <strong>Egzaktora</strong> (<strong>Antoni Mazurkiewicz</strong>, pensja <code>60 zł</code> rocznie), by raz na zawsze ukrócić chaos w rachunkach i narastanie retentów (#231).</p>
        </article>
        <article id="rozdzial-38" class="chapter-card">
          <h3>Rozdział XXXVIII. Wielka Sympla z maja 1757 r. (95 zł 13 gr) i kwity wyderkafu kościelnego z lat 1763–1769 (#232–#235)</h3>
          <p>Na <code>fol. 117r–118r</code> (#232–#234) ośmiu zaprzysiężonych symplarzy ułożyło ostatnią w księdze <strong>Symplę miejską z maja 1757 r.</strong> na sumę <strong>95 zł 13 gr</strong> (Piasek <code>18 zł 14 gr</code> + <code>16 zł</code>, Zarzecze <code>20 zł 24 gr</code>, Góry i Podlesie <code>19 zł 24 gr</code>, Miasto <code>12 zł 18 gr</code> + <code>7 zł 23 gr</code>), zatwierdzoną przez komisarza <strong>F. Dzierżanowskiego</strong>.</p>
          <p>Karta <code>fol. 119r</code> (#235) zawiera siedem kolejnych rocznych pokwitowań odbioru czynszu wyderkafowego od Miasta Kraśnika dla Konwentu Kanoników Regularnych Laterańskich za lata <strong>1763–1769</strong> po <strong>71 zł 25 gr 1 szel.</strong> rocznie (w tym z własnoręcznymi podpisami proboszcza <strong>X. Bernarda Skrzyszewskiego</strong> oraz notą <em>Konopacki Pisarz Sądu</em>).</p>
        </article>
        <article id="rozdzial-39" class="chapter-card">
          <h3>Rozdział XXXIX. Nota lustracyjna Sądu Pokoju z 1827 r. i metryka końcowa mikrofilmu z 1959 r. (#236–#237)</h3>
          <p>Na odwrociu ostatniej karty (<code>fol. 119v</code>, #236) wpisano urzędową notę lustracyjną z <strong>14 lipca 1827 r.</strong> (na polecenie Trybunału Cywilnego Województwa Lubelskiego nr <code>3076</code>), podpisaną przez <strong>Dolińskiego</strong> z Sądu Pokoju Powiatu Kraśnickiego, potwierdzającą objętość księgi nr 12 (karty <code>1–118</code> z lat <code>1708–1757</code> oraz karta <code>119</code> z kwitami wyderkafu do <code>1769 r.</code>) i dobrą oprawę skórzaną.</p>
          <p>Wolumin zamyka końcowa metryka mikrofilmowa Wojewódzkiego Archiwum Państwowego w Lublinie z <strong>11 września 1959 r.</strong> (#237, mikrofilm nr <code>110361</code>).</p>
        </article>
        <article id="rozdzial-40" class="chapter-card">
          <h3>Rozdział XL. Synteza końcowa i Aneks Badawczy Jednostki 28 (1708–1769)</h3>
          <p><strong>Pełna tablica chronologiczna komisji elekcyjnych i głównych aktów (1708–1769):</strong> <code>27 VII 1708</code> (założenie księgi, K. Mycielski, #6–#17) → <code>12 VII 1709</code> (#18–#24) → <code>24 III 1711</code> (P. S. Piotrowski, #25–#33) → <code>10–12 XI 1712</code> (#34–#46) → <code>3 II – 8 IV 1717</code> (wielka kalkulacja Głazewskiego, kwity saskie 30 923 zł, #47–#69) → <code>12 I 1719</code> (S. Wierzbowski, J. Żochowski, #70–#83) → <code>21 XI 1722</code> (#84–#92) → <code>27 II 1728</code> (#93–#103) → <code>28 XI 1730</code> (#104–#113) → <code>4 IX 1733</code> (#114–#123) → <code>17–18 XII 1737 – 3 I 1738</code> (F. Dzierżanowski, #124–#135) → <code>30 XII 1738</code> (S. Sawicz, #136–#144) → <code>25 IV 1744</code> (S. Sawicz, Sympla 109 zł 20 gr, Pogłówne 1744, #145–#153) → <code>ok. 1744</code> (J. Piotrowski, #154–#159) → <code>11 VII – 24 X 1746</code> (F. Dzierżanowski, #160–#176) → <code>11 II 1749</code> (#177–#190) → <code>26 IX 1750</code> (#191–#201) → <code>22 III 1752</code> (#202–#211) → <code>1 IX 1753</code> (#212–#220) → <code>5 V 1755</code> (kryzys kasowy, #221–#222) → <code>9 V 1757</code> (#223–#234) → <code>1763–1769</code> (wyderkaf, #235) → <code>14 VII 1827</code> (nota Sądu Pokoju, #236).</p>
          <p><strong>Kluczowe osie badawcze woluminu:</strong> (1) <em>Ustrój i administracja</em> — ewolucja od niestabilnych rozliczeń powojennych do instytucji stałego płatnego Egzaktora (1757) i prób walki z analfabetyzmem prawniczym poprzez nakazy zakupu polskiego <em>Saxona in Quarto</em> (1744) i obowiązkowych sesji czytania prawa przez pisarza (1753); (2) <em>Skarbowość i demografia</em> — kompletny ciąg 7 pełnych taryf podatkowych (<em>Sympli</em> z lat 1722, 1728, 1730, 1733, 1744, 1746, 1749, 1750, 1752, 1753, 1757) oraz <em>Regestru Pogłównego 1744</em> dający ponad tysiąc profili mieszkańców Miasta i przedmieść; (3) <em>Bezpieczeństwo ogniowe i relacje wyznaniowe</em> — budowa studni rynkowej (1746, <code>2/3</code> Żydzi / <code>1/3</code> Chrześcianie), powołanie straży nocnej, procesy o zaprószenie ognia (Berko Abrahamowicz 1746, Czarna Żydówka 1752) oraz stała regulacja współżycia miasta i kahału.</p>
        </article>'''

analytics_html = '''        <div class="card">
            <div class="card-header"><span>Karta 1 • Skany #1–#9 (1708; 1959)</span><span class="tag">Kodykologia / Długi</span></div>
            <p><strong>Zakres:</strong> metryki z 1959 r., oprawa, wyklejka oraz <code>fol. 1r–3r</code>. Księga nr 12 <em>Liber Electionum</em> założona 27 VII 1708 r. za ordynata Tomasza Józefa Zamoyskiego; podpis Wojciecha Frankiewicza (#5) oraz wielki rejestr długów miasta na sumę <code>1412 zł</code> i <code>10 472 / 11 465 zł 27 gr</code> (#8–#9).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 2 • Skany #10–#17 (27 VII 1708)</span><span class="tag">Ordynacja / Zaraza</span></div>
            <p><strong>Zakres:</strong> <code>fol. 3v–7r</code>. Elekcja wójta i szafarzy chrześcijańskich (J. Majowski, W. Boszkowicz) oraz żydowskich (Szmul, Eliasz), a następnie 30-punktowa ordynacja komisarza Krzysztofa Mycielskiego: wyderkaf <code>82 zł</code> dla Konwentu, środki ostrożności przeciwko morowemu powietrzu (<em>pestis</em>, #15) i wydatki wojenne Synagogi (<code>5833 zł 28 gr</code>, #16).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 3 • Skany #18–#24 (12 VII 1709)</span><span class="tag">Elekcja / Podatki 1:2</span></div>
            <p><strong>Zakres:</strong> <code>fol. 8r–11r</code>. Rachunek miejski przed komisarzem K. Mycielskim: <em>Percepta</em> <code>2230 zł 20 gr</code> i <em>Expensa</em> <code>2751 zł 26 gr 3 den.</code> z proporcją podatkową <code>1/3</code> Żydzi / <code>2/3</code> Chrześcijanie (#20). Elekcja wójta Jana Majowskiego oraz 15-punktowa ordynacja miejska (#21–#24).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 4 • Skan #25 (24 III 1711)</span><span class="tag">Elekcja 1711</span></div>
            <p><strong>Zakres:</strong> <code>fol. 12r</code>. Po opuszczonej przez mikrofilm pustej karcie <code>11v</code> rozpoczyna się prolog komisarza ekonomicznego na elekcję z 24 marca 1711 r. (wtorek po niedzieli <em>Judica</em>), otwierający kolejny etap prac magistratu (ciąg dalszy w Partii 2).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 5 • Skany #26–#33 (24 III 1711)</span><span class="tag">Rachunki / Dublety</span></div>
            <p><strong>Zakres:</strong> <code>fol. 12v–15r</code> (w tym dublety #31–#32). Bilans <em>Percepty</em> <code>6990 zł 15 gr</code> (połowa Chrześcianie / Żydzi po <code>3495 zł 7,5 gr</code>) i <em>Expensy</em> <code>8598 zł 14 gr 12 den.</code>; wybór wójta Adama Połokowicza, rejestr długów <code>211 zł 27 gr</code> oraz arenda Ratusza Berka Żyda.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 6 • Skany #34–#40 (10–12 XI 1712)</span><span class="tag">Przedmieścia / Sympla</span></div>
            <p><strong>Zakres:</strong> <code>fol. 16r–19r</code>. Szczegółowy rachunek miasta i przedmieść (Piasek, Zarzecze, Góry i Podlesie) na łączną sumę <code>3706 zł 1,5 gr</code> expensy; pensja pisarza Kacpra Frankowicza (<code>80 zł</code>) oraz uchwała nowej sympli podatkowej przeciw defektom.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 7 • Skany #41–#46 (1712; wkładka 1786)</span><span class="tag">Długi / Ratusz</span></div>
            <p><strong>Zakres:</strong> <code>fol. 19v–21v</code> (z luźną wkładką #44 z 1786 r.). Wygon u J. Zmindy, dom wdowy Marońskiej?, kontrakt z Berkiem na <code>200 zł/rok</code> (#42) oraz rejestr spłaconych długów (J. Wilk, Sz. Moszkowicz, A. Ickowicz, Pinkwas #45–#46).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 8 • Skany #47–#50 (3 II – 8 IV 1717)</span><span class="tag">Kalkulacja 1717</span></div>
            <p><strong>Zakres:</strong> <code>fol. 23r–24v</code>. Wielka kalkulacja za lata 1712–1717 przed Pisarzem Generalnym Głazewskim: remanenty <code>1396 zł 22 gr 12 den.</code> + arenda Berka <code>850 zł</code> = <code>2246 zł 22 gr 12 den.</code> (#48–#49) oraz tabela zbiorcza szafarzy J. Barankowicza, K. Soleckiego i M. Żaka (#50).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 9 • Skany #51–#55 (1717)</span><span class="tag">Summae Generales</span></div>
            <p><strong>Zakres:</strong> <code>fol. 25r–27r</code>. Zamknięcie kombinacji Pisarza Głazewskiego dla Piasku, Gór i Podlesia oraz Zarzecza (<code>136</code> składek, <code>35 967 zł 17 gr</code> uchwał) i bilans żydowsko-katolicki: <code>12 628 zł 26 gr 6 den.</code> vs <code>11 287 zł 20 gr 12 den.</code> (nadwyżka Żydów <code>1341 zł 5 gr 12 den.</code>).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 10 • Skany #56–#62 (1717)</span><span class="tag">Długi / Kwity Saskie</span></div>
            <p><strong>Zakres:</strong> <code>fol. 27v–30v</code>. Rejestr wielkich długów miasta (Pinkwas <code>3054 zł</code>, P. Wasilewski? <code>2623 zł</code>, Czyżyk? <code>993 zł 8 gr</code>, Berko <code>607 zł</code>) oraz wykaz 7 kwitów saskich i polskich na gigantyczną sumę <strong>30 923 zł 19 gr</strong> (#62).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 11 • Skany #63–#69 (1717)</span><span class="tag">Juramentum / 50 pkt</span></div>
            <p><strong>Zakres:</strong> <code>fol. 31r–34r</code>. Przysięga 19 szafarzy/dziesiętników chrześcijańskich i 2 szkolników żydowskich (#64), spis domów chrześcijańskich zajętych przez Żydów (#65) oraz 50-punktowy Summaryusz z notą o śmierci P. S. Piotrowskiego (#66–#69).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 12 • Skany #70–#75 (12 I 1719)</span><span class="tag">Elekcja / Mury</span></div>
            <p><strong>Zakres:</strong> <code>fol. 35r–37v</code>. Bilans <code>7038 zł</code> (#70–#71), wybór wójta Adama Wilka (#72), nakaz naprawy murów miejskich na wzór Zamościa (#73–#74), zakaz kucharek chrześcijańskich u Żydów oraz rozliczenie Heyzyka Berczowicza? (#75).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 13 • Skany #76–#83 (1719)</span><span class="tag">Miary / Długi 2142 zł</span></div>
            <p><strong>Zakres:</strong> <code>fol. 38r–41v</code>. Kłoda miar lubelskich pod Ratuszem (#77), likwidacja długów miejskich z lat 1708–1718 na <strong>2142 zł 22 gr</strong> (Pinkwas <code>867 zł 11 gr</code>, Wigdor <code>300 zł</code>, Boruch <code>127 zł</code>, J. Zycha <code>254 zł 18 gr</code>) oraz podpisy S. Wierzbowskiego i J. Żochowskiego (#83).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 14 • Skany #84–#89 (21 XI 1722)</span><span class="tag">Elekcja / Kary</span></div>
            <p><strong>Zakres:</strong> <code>fol. 42r–44v</code>. Bilans <strong>11 782 zł 19 gr</strong> (#84–#85), wybór wójta Kaspra Frankowicza, ukaranie poprzednich rajców więzieniem za zaniedbanie bram (#86), składka Synagogi <code>300 zł</code> na mury (#87) oraz rejestr długów na <code>835 zł 7 gr</code> (#89).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 15 • Skany #90–#92 (1722–1723)</span><span class="tag">Sympla / Rezolucja</span></div>
            <p><strong>Zakres:</strong> <code>fol. 45r–46r</code>. Kompletna <em>Sympla</em> z 21 XI 1722 r. na sumę <strong>100 zł 10 gr</strong> obejmująca ponad 140 gospodarstw Kraśnika i przedmieść (#90–#91) oraz własnoręczna rezolucja ordynata Tomasza Józefa Zamoyskiego z 30 I 1723 r. o proporcjonalnej spłacie długów żydowskich (#92).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 16 • Skany #93–#100 (27 II – 2 III 1728)</span><span class="tag">M. Z. Zamoyski / Saxon</span></div>
            <p><strong>Zakres:</strong> <code>fol. 46v–50r</code>. Bilans <strong>16 049 zł 6 gr</strong> za nowego ordynata Michała Zdzisława Zamoyskiego (#93–#95), nakaz zakupu księgi <em>Prawa Magdeburskiego</em> (#97), ochrona winiarzy (#99) oraz pierwsza strona nowej <em>Sympli</em> z 2 III 1728 r. (#100).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 17 • Skany #101–#108 (1728–1730)</span><span class="tag">Pożar / Elekcja 1730</span></div>
            <p><strong>Zakres:</strong> <code>fol. 50v–54r</code>. Zakończenie <em>Sympli</em> z 1728 r. (<strong>76 zł 23 gr</strong>, #101–#102), bilans <strong>5930 zł</strong> z 28 XI 1730 r. (#104–#106), spór z Proboszczem Kraśnickim (#106) oraz przepisy przeciwpożarowe (drabiny i kadzie z wodą w Rynku pod karą <code>50</code> grzywien, #107).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 18 • Skany #109–#113 (28 XI 1730)</span><span class="tag">Straż / Konwent</span></div>
            <p><strong>Zakres:</strong> <code>fol. 54v–56v</code>. Pełny <em>Regestr Simplowy</em> z 1730 r. (#110–#112), powołanie 4 strażników nocnych (<code>328 zł/rok</code>) po pożarze i tragicznej śmierci kobiety (#112) oraz ugoda z Konwentem Kraśnickim o <code>1225 zł</code> kapitału (#113).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 19 • Skany #114–#120 (4 IX 1733)</span><span class="tag">Więzienie / Komin</span></div>
            <p><strong>Zakres:</strong> <code>fol. 57r–60r</code>. Bilans <strong>3802 zł 16 gr</strong> (#114–#115), skazanie pisarza A. Sadowskiego i burmistrza B. Strzałkowskiego na 2 niedziele więzienia za zniewagę sądu (#116) oraz nakaz zburzenia komina u Saulka Wigdorowicza pod karą <code>100</code> grzywien (#120).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 20 • Skany #121–#125 (1733–1737)</span><span class="tag">Sympla / T. A. Zamoyski</span></div>
            <p><strong>Zakres:</strong> <code>fol. 60v–63r</code>. Kompletna <em>Sympla</em> z 4 IX 1733 r. (<strong>76 zł 21 gr</strong>, #121–#123), prolog z 17 XII 1737 r. za nowego ordynata Tomasza Antoniego Zamoyskiego (#124) oraz percepta 9 poborców przedmiejskich za lata 1733–1737 (<strong>5035 zł 6 gr</strong>, #125).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 21 • Skany #126–#135 (XII 1737 – I 1738)</span><span class="tag">Dzierżanowski / Kary</span></div>
            <p><strong>Zakres:</strong> <code>fol. 63v–67v</code> (w tym dublet #128). Zamknięcie percepty <strong>5705 zł 17 gr</strong> (#126), kary na Magistrat (więzienie, leżenie krzyżem, <code>50</code> funtów wosku) i Synagogę (<code>200</code> grzywien, #130–#131), elekcja z XII 1737 r. (#132) i dekret z 3 I 1738 r. (#134–#135).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 22 • Skany #136–#144 (30 XII 1738)</span><span class="tag">Sawicz / Ordynacja</span></div>
            <p><strong>Zakres:</strong> <code>fol. 68r–72r</code>. Komisja generalna Stefana Sawicza: bilans <strong>1843 zł 20 gr / 2167 zł 25 gr</strong> (#137–#138), elekcja na 1739 r., ordynacja o kwitach, kwartalnym urzędowaniu burmistrzów, sprzęcie ppoż. (<code>300</code> grzywien kary) i remanentach <code>55 zł 10 gr</code> (#143).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 23 • Skany #145–#148 (25 IV 1744)</span><span class="tag">Sympla 1744 / 109 zł</span></div>
            <p><strong>Zakres:</strong> <code>fol. 72v–74r</code>. Wznowienie komisji przez S. Sawicza, korekta błędu <code>30 zł</code> M. Biegaja (#145), przysięga 8 koekwatorów oraz pełna <em>Sympla 1744 r.</em> na sumę <strong>109 zł 20 gr</strong> z zakazem podawania retentów i tajnych transakcji (#146–#148).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 24 • Skany #149–#150 (1744)</span><span class="tag">Pogłówne / Pensje</span></div>
            <p><strong>Zakres:</strong> <code>fol. 74v–75r</code>. Wyznaczenie stałego salarium dla Magistratu po <strong>20 zł</strong> rocznie na osobę (#149) oraz pierwsze dwie karty <em>Regestru Pogłównego</em> raty marcowej 1744 r. dla Miasta i Piasku (<code>Latus 137 zł 17 gr</code>, #149–#150).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 25 • Skany #151–#156 (1744)</span><span class="tag">Pogłówne / 7315 zł</span></div>
            <p><strong>Zakres:</strong> <code>fol. 75v–78r</code>. Zakończenie <em>Regestru Pogłównego 1744</em> (<strong>289 zł 10 gr</strong>, #151–#152), nakaz zakupu polskiego <em>Saxona in Quarto</em> (#153) oraz wielki bilans <strong>7315 zł 21 gr 1 szel.</strong> (#154–#156).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 26 • Skany #157–#159 (ok. 1744)</span><span class="tag">Piotrowski / Szachna</span></div>
            <p><strong>Zakres:</strong> <code>fol. 78v–79v</code>. Elekcja wójta Szymona Marszałka (#157), ograniczenie wyderkafu kościelnego do <code>7 zł</code> od sta (#158), ugoda z Szachną Bakałarzem na <code>50 zł</code> i podpis komisarza Jakuba Piotrowskiego (#159).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 27 • Skany #160–#167 (11 VII 1746)</span><span class="tag">Elekcja / Bilans 3167 zł</span></div>
            <p><strong>Zakres:</strong> <code>fol. 80r–83v</code>. Komisja za wojewody lubelskiego T. A. Zamoyskiego: rachunki <strong>3167 zł 25 gr</strong> (#161–#165), elekcja wójta Sz. Marszałka (#166) oraz nakaz sądzenia wyłącznie w piątki (#167).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 28 • Skany #168–#175 (VII–X 1746)</span><span class="tag">Studnia / Sympla 93 zł</span></div>
            <p><strong>Zakres:</strong> <code>fol. 84r–87v</code>. Spór Lejbusia Chaimka (<code>69 zł 10 gr</code>, #168–#169), budowa studni na Rynku (<code>2/3</code> Żydzi / <code>1/3</code> Chrześcianie, #170), próby chleba (#171), <em>Sympla 1746</em> (<strong>93 zł 15 gr</strong>, #172–#174) oraz uniewinnienie Berka Abrahamowicza 24 X 1746 r. (#175).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 29 • Skany #176–#182 (1746–1749)</span><span class="tag">Bilans 3941 zł / Pieczęć</span></div>
            <p><strong>Zakres:</strong> <code>fol. 88r–91r</code>. Zakaz gorzałki w święta po godz. 6 rano (#176), komisja z 11 II 1749 r. po 2,5-letniej przerwie (#177), bilans <strong>3941 zł 2 gr</strong> (#178–#182), nowa pieczęć za <code>30 zł</code> (#179) oraz niedobór <code>263 zł 12 gr</code> (#182).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 30 • Skany #183–#190 (11 II 1749)</span><span class="tag">Szarwarki / Sympla 89 zł</span></div>
            <p><strong>Zakres:</strong> <code>fol. 91v–95r</code>. Elekcja wójta Sz. Marszałkowskiego w domu Szankiewicza (#183), zakaz wysyłania dzieci na szarwarki grobelne (#185), rygor 4 niedziel Wieży Zamoyskiej (#187) oraz kompletna <em>Sympla 1749</em> (<strong>89 zł 23 gr</strong>, #188–#190).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 31 • Skany #191–#196 (26 IX 1750)</span><span class="tag">Bilans 3669 zł / Janicki</span></div>
            <p><strong>Zakres:</strong> <code>fol. 96r–98v</code>. Komisja z 26 IX 1750 r.: <em>Percepta</em> <strong>3669 zł 19 gr</strong> (z 4 ratami Synagogi <code>1022 zł 8 gr</code>, #192), zakup nowych ksiąg w Lublinie za <code>24 zł 4 gr</code> (#193) i powołanie szlachcica Antoniego Janickiego na zastępstwo pisarza (#196).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 32 • Skany #197–#200 (IX 1750)</span><span class="tag">Jorgiel / Cena żyta / Sympla</span></div>
            <p><strong>Zakres:</strong> <code>fol. 99r–100v</code>. Zakaz fajek na jarmarkach i <code>50</code> postronków za winnicę w święta (#197), rehabilitacja stolarza Walentego Jorgiela (#198), cena korca żyta <code>4,5 zł</code> z 20 IX 1750 r. (#198) oraz pierwsze dwie karty <em>Sympli 1750</em> (#199–#200).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 33 • Skany #201–#207 (1750–1752)</span><span class="tag">Prawo / Pożar sadzy</span></div>
            <p><strong>Zakres:</strong> <code>fol. 101v–104v</code>. Zamknięcie <em>Sympli 1750</em> (<strong>89 zł 28 gr</strong>, #201), komisja z 22 III 1752 r. (<strong>2557 zł 7 gr</strong>, <code>32 zł</code> za podpisanie Prawa Miejskiego, #202–#205) oraz wyrok tygodnia więzienia na Czarną Żydówkę za pożar sadzy (#207).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 34 • Skany #208–#220 (1752–1753)</span><span class="tag">Symple / Saxon</span></div>
            <p><strong>Zakres:</strong> <code>fol. 105r–111r</code>. Kompletna <em>Sympla 1752</em> (<strong>93 zł 6 gr</strong>, #208–#211), komisja z 1 IX 1753 r. (<strong>2435 zł 14 gr</strong>, #212–#216), nakaz czytania <em>Saxona</em> 2 razy w tygodniu przez pisarza M. Jodłowskiego (#217) oraz <em>Sympla 1753</em> (<strong>89 zł 12 gr</strong>, #218–#220).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 35 • Skany #221–#222 (5 V 1755)</span><span class="tag">Deficyt 575 zł</span></div>
            <p><strong>Zakres:</strong> <code>fol. 111v–112r</code>. Komisja śledcza z 5 V 1755 r. na skargi mieszczan: wykrycie braku <strong>575 zł 26 gr</strong> gotówki przy <code>3839 zł 27 gr 2 szel.</code> percepty, zawieszenie elekcji i nakaz przepisania regestrów na czysto.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 36 • Skany #223–#225 (9 V 1757)</span><span class="tag">Bilans 7335 zł</span></div>
            <p><strong>Zakres:</strong> <code>fol. 112v–113v</code>. Korekta rachunków 1753–1757 przez pisarza Stanisława Bryśkiewicza: <em>Percepta</em> <strong>7335 zł 29 gr 2 szel.</strong> (17 sympel, 8 rat pogłównego chrześcijan i Żydów) oraz <em>Expensa</em> <code>6700 zł 26 gr 2 szel.</code> (m.in. utrzymanie Jardzykówny w więzieniu).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 37 • Skany #226–#231 (9 V 1757)</span><span class="tag">Sąd Opiekuńczy / Egzaktor</span></div>
            <p><strong>Zakres:</strong> <code>fol. 114r–116v</code>. Wyrok na przeszły Magistrat (po <code>14</code> grzywien na miasto i kościół + tydzień wieży, #227), elekcja wójta Michała Krzywińskiego (#228), seria dekretów szczegółowych (#229–#230) oraz ustanowienie stałego Egzaktora z pensją <code>60 zł/rok</code> (#231).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 38 • Skany #232–#234 (V 1757)</span><span class="tag">Sympla 1757 / 95 zł</span></div>
            <p><strong>Zakres:</strong> <code>fol. 117r–118r</code>. Ostatnia w księdze kompletna <em>Taxa Sympli</em> ułożona przez 8 przysięgłych symplarzy dla Piasku, Zarzecza, Gór i Podlesia oraz Miasta na sumę <strong>95 zł 13 gr</strong> z podpisem F. Dzierżanowskiego.</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 39 • Skany #235–#237 (1763–1959)</span><span class="tag">Wyderkaf / Sąd Pokoju</span></div>
            <p><strong>Zakres:</strong> <code>fol. 119r–119v</code> i metryka końcowa. 7 kwitów wyderkafu kościelnego z lat <code>1763–1769</code> po <code>71 zł 25 gr 1 szel.</code> (X. Bernard Skrzyszewski, #235), nota lustracyjna Sądu Pokoju z 14 VII 1827 r. (Doliński SPK, #236) i metryka mikrofilmu <code>110361</code> z 1959 r. (#237).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 40 • Całość J28 (#1–#237)</span><span class="tag">100% Woluminu</span></div>
            <p><strong>Bilans końcowy Jednostki 28:</strong> <strong>237 / 237</strong> skanów w pełnej transkrypcji, <strong>1058</strong> unikalnych profili mieszkańców w słowniku genealogicznym (<code>0</code> duplikatów, <code>3070/3070</code> tokenów = <code>100%</code>), 40 rozdziałów monografii i 40 kart analitycznych.</p>
        </div>'''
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
      AP Lublin • Zespół 35/40/0 • Sygn. 35/40/0/1/28 (dawna sygn. 12 / mikr. 110361) [1708–1768]
    </div>
  </div>

  <!-- HERO HEADER -->
  <header class="hero">
    <h1>Akta Miasta Kraśnika – Liber Electionum Miasta Kraśnika (J28)</h1>
    <div class="subtitle">Liber electionum miasta Kraśnika (1708–1768) • Partie 1–10 (100% woluminu • skany 1–237 z 237) • Sygn. 35/40/0/1/28</div>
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
      <span class="tab-badge">Rozdziały I–XL (Kompletna Monografia)</span>
    </button>
    <button class="tab-btn purple-tab" onclick="switchTab('analytics-tab', this)">
      <span>💡 Karty Analityczne i Odkrycia</span>
      <span class="tab-badge">Karty 1–40 (Pełna Synteza)</span>
    </button>
  </nav>

  <main class="container">

    <!-- SEKCJA 1: TABELA GŁÓWNA SKANÓW -->
    <section id="main-tab" class="tab-content active">
      <div class="stats-grid">
        <div class="stat-card primary">
          <div class="stat-title">Postęp Indeksacji Jednostki 27</div>
          <div class="stat-value" id="kpiMainCount">__MAIN_COUNT__</div>
          <div class="stat-desc">Partie 1–10: 237 / 237 skanów (100% woluminu: metryki, oprawa, fol. 1r–119v) • AP Lublin • AP Lublin</div>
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
          <div class="stat-value">1708–1768 r.</div>
          <div class="stat-desc">4 karty analityczne • 4 rozdziały syntezy</div>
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
            <option value="1700">Rok 1700</option>
            <option value="1701">Rok 1701</option>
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
      const linkUrl = item.link_swa || item.link_archiwum || 'https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990228';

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

output_path = '/home/ubuntu/workspace/Gen/krasnik_j28_kompendium_calosc.html'
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(html_template)

print(f"Generated {output_path} successfully ({len(html_template)} bytes).")
