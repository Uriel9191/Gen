# -*- coding: utf-8 -*-
import json

with open('/home/ubuntu/workspace/Gen/main_data_j27_part6.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j27_part6.json', encoding='utf-8') as f:
    gen_data = json.load(f)

head_part = '<!DOCTYPE html>\n<html lang="pl">\n<head>\n  <meta charset="UTF-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n  <meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate">\n  <meta http-equiv="Pragma" content="no-cache">\n  <meta http-equiv="Expires" content="0">\n  <title>Jednostka 27 – Akta Miasta Kraśnika (1700–1701) | Cyfrowe Kompendium Źródłowe</title>\n  <link rel="preconnect" href="https://fonts.googleapis.com">\n  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800&family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">\n<style>\n    :root {\n      --bg-primary: #0f172a;\n      --bg-secondary: #1e293b;\n      --bg-tertiary: #334155;\n      --text-main: #f8fafc;\n      --text-muted: #94a3b8;\n      --gold-primary: #f59e0b;\n      --gold-glow: rgba(245, 158, 11, 0.25);\n      --purple-accent: #8b5cf6;\n      --accent-cyan: #06b6d4;\n      --border: #334155;\n      --card-bg: rgba(30, 41, 59, 0.85);\n      --success: #10b981;\n    }\n\n    * { box-sizing: border-box; margin: 0; padding: 0; }\n\n    body {\n      font-family: \'Inter\', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;\n      background-color: var(--bg-primary);\n      color: var(--text-main);\n      line-height: 1.6;\n      padding-bottom: 60px;\n    }\n\n    .top-nav {\n      display: flex;\n      justify-content: space-between;\n      align-items: center;\n      padding: 0.75rem 1.5rem;\n      background: var(--bg-secondary);\n      border-bottom: 1px solid var(--border);\n      flex-wrap: wrap;\n      gap: 0.5rem;\n    }\n\n    .portal-back-link {\n      display: inline-flex;\n      align-items: center;\n      gap: 0.5rem;\n      color: var(--gold-primary);\n      text-decoration: none;\n      font-weight: 600;\n      font-size: 0.9rem;\n      padding: 0.35rem 0.85rem;\n      border-radius: 6px;\n      background: rgba(245, 158, 11, 0.1);\n      border: 1px solid rgba(245, 158, 11, 0.25);\n      transition: all 0.2s;\n    }\n    .portal-back-link:hover {\n      background: rgba(245, 158, 11, 0.2);\n      transform: translateY(-1px);\n    }\n\n    header.hero {\n      background: linear-gradient(180deg, rgba(30, 41, 59, 0.95) 0%, rgba(15, 23, 42, 0.95) 100%);\n      border-bottom: 1px solid var(--border);\n      padding: 2.5rem 1.5rem 2rem;\n      text-align: center;\n      position: relative;\n    }\n\n    h1 {\n      font-family: \'Cinzel\', serif;\n      font-size: 2.2rem;\n      font-weight: 700;\n      letter-spacing: -0.02em;\n      margin-bottom: 0.5rem;\n      color: #fff;\n    }\n\n    .subtitle {\n      color: var(--text-muted);\n      font-size: 1rem;\n      max-width: 850px;\n      margin: 0 auto;\n    }\n\n    /* NAV TABS */\n    .tabs-nav {\n      display: flex;\n      justify-content: center;\n      gap: 0.5rem;\n      padding: 1rem;\n      background: var(--bg-secondary);\n      border-bottom: 1px solid var(--border);\n      position: sticky;\n      top: 0;\n      z-index: 40;\n      flex-wrap: wrap;\n    }\n\n    .tab-btn {\n      background: transparent;\n      border: 1px solid transparent;\n      color: var(--text-muted);\n      font-family: \'Inter\', sans-serif;\n      font-weight: 600;\n      font-size: 0.9rem;\n      padding: 0.6rem 1.2rem;\n      border-radius: 8px;\n      cursor: pointer;\n      display: flex;\n      align-items: center;\n      gap: 0.5rem;\n      transition: all 0.2s ease;\n    }\n\n    .tab-btn:hover {\n      color: #fff;\n      background: rgba(255, 255, 255, 0.05);\n    }\n\n    .tab-btn.active {\n      color: #fff;\n      background: var(--bg-tertiary);\n      border-color: var(--border);\n    }\n\n    .tab-btn.gold-tab.active {\n      border-color: rgba(245, 158, 11, 0.5);\n      background: rgba(245, 158, 11, 0.15);\n      color: var(--gold-primary);\n    }\n\n    .tab-badge {\n      background: rgba(255, 255, 255, 0.1);\n      padding: 0.15rem 0.45rem;\n      border-radius: 9999px;\n      font-size: 0.75rem;\n      font-family: \'JetBrains Mono\', monospace;\n    }\n\n    /* KONTENER GŁÓWNY I ZAKŁADKI */\n    .container {\n      max-width: 1500px;\n      margin: 0 auto;\n      padding: 1.5rem;\n    }\n\n    .tab-content { display: none; }\n    .tab-content.active { display: block; }\n\n    /* KARTY KPI */\n    .stats-grid {\n      display: grid;\n      grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));\n      gap: 1rem;\n      margin-bottom: 1.5rem;\n    }\n\n    .stat-card {\n      background: var(--card-bg);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      padding: 1.25rem;\n      position: relative;\n      overflow: hidden;\n    }\n    .stat-card.gold { border-top: 3px solid var(--gold-primary); }\n    .stat-card.purple { border-top: 3px solid var(--purple-accent); }\n    .stat-card.cyan { border-top: 3px solid var(--accent-cyan); }\n    .stat-card.success { border-top: 3px solid var(--success); }\n\n    .stat-title {\n      font-size: 0.85rem;\n      color: var(--text-muted);\n      margin-bottom: 0.35rem;\n      font-weight: 500;\n    }\n    .stat-value {\n      font-size: 1.8rem;\n      font-family: \'JetBrains Mono\', monospace;\n      font-weight: 700;\n      color: #fff;\n      margin-bottom: 0.25rem;\n    }\n    .stat-desc {\n      font-size: 0.8rem;\n      color: var(--text-muted);\n    }\n\n    .info-box {\n      background: rgba(245, 158, 11, 0.08);\n      border: 1px solid rgba(245, 158, 11, 0.25);\n      border-radius: 10px;\n      padding: 1rem 1.25rem;\n      margin-bottom: 1.5rem;\n      font-size: 0.9rem;\n      line-height: 1.5;\n    }\n\n    /* KONTROLKI, WYSZUKIWARKA, PRZYCISKI */\n    .controls-panel {\n      background: var(--bg-secondary);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      padding: 1rem 1.25rem;\n      margin-bottom: 1.5rem;\n      display: flex;\n      flex-wrap: wrap;\n      gap: 1rem;\n      align-items: flex-end;\n    }\n\n    .control-group {\n      display: flex;\n      flex-direction: column;\n      gap: 0.35rem;\n      flex: 1;\n      min-width: 200px;\n    }\n    .control-group.wide {\n      flex: 2;\n      min-width: 300px;\n    }\n\n    label {\n      font-size: 0.8rem;\n      font-weight: 600;\n      color: var(--text-muted);\n    }\n\n    input[type="text"], input[type="number"], select {\n      background: var(--bg-primary);\n      border: 1px solid var(--border);\n      color: #fff;\n      padding: 0.6rem 0.85rem;\n      border-radius: 6px;\n      font-family: inherit;\n      font-size: 0.9rem;\n      outline: none;\n      transition: border 0.2s;\n    }\n    input[type="text"]:focus, input[type="number"]:focus, select:focus {\n      border-color: var(--gold-primary);\n    }\n\n    /* UNIFIED PAGINATION BAR STYLES */\n    .pagination-bar {\n      display: flex;\n      justify-content: space-between;\n      align-items: center;\n      padding: 0.85rem 1rem;\n      background: var(--bg-secondary);\n      border: 1px solid var(--border);\n      border-radius: 8px;\n      margin-bottom: 1rem;\n      flex-wrap: wrap;\n      gap: 0.75rem;\n    }\n    .pagination-info { font-size: 0.85rem; color: var(--text-muted); font-weight: 500; }\n    .pagination-controls { display: flex; align-items: center; gap: 0.4rem; }\n    .page-indicator { font-family: \'JetBrains Mono\', monospace; font-size: 0.85rem; font-weight: 600; padding: 0 0.5rem; color: #fff; }\n    .page-jump { display: flex; align-items: center; gap: 0.35rem; font-size: 0.85rem; color: var(--text-muted); margin-left: 0.5rem; }\n    .page-jump input { width: 65px; padding: 0.35rem 0.5rem; background: var(--bg-primary); border: 1px solid var(--border); color: #fff; border-radius: 4px; text-align: center; font-family: \'JetBrains Mono\', monospace; font-size: 0.85rem; }\n    .page-btn { background: var(--bg-tertiary); border: 1px solid var(--border); color: #fff; padding: 0.35rem 0.75rem; border-radius: 4px; cursor: pointer; font-size: 0.85rem; font-weight: 600; transition: all 0.15s ease; }\n    .page-btn:hover:not(:disabled) { background: #475569; border-color: var(--gold-primary); color: var(--gold-primary); }\n    .page-btn:disabled { opacity: 0.4; cursor: not-allowed; }\n\n    /* TABELA I KONTENER TABLE-WRAPPER */\n    .table-wrapper {\n      background: var(--bg-secondary);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      overflow-x: auto;\n      margin-bottom: 1rem;\n      box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);\n    }\n\n    table {\n      width: 100%;\n      border-collapse: collapse;\n      text-align: left;\n      font-size: 0.9rem;\n    }\n\n    thead th {\n      background: rgba(15, 23, 42, 0.75);\n      color: var(--text-muted);\n      font-weight: 600;\n      padding: 0.85rem 1rem;\n      border-bottom: 1px solid var(--border);\n      cursor: pointer;\n      user-select: none;\n      white-space: nowrap;\n    }\n    thead th:hover { color: #fff; }\n\n    tbody tr {\n      border-bottom: 1px solid rgba(51, 65, 85, 0.5);\n      transition: background 0.15s;\n      cursor: pointer;\n    }\n    tbody tr:hover {\n      background: rgba(255, 255, 255, 0.03);\n    }\n\n    tbody td {\n      padding: 0.85rem 1rem;\n      vertical-align: middle;\n    }\n\n    .badge-scan {\n      font-family: \'JetBrains Mono\', monospace;\n      font-weight: 600;\n      color: var(--gold-primary);\n      background: rgba(245, 158, 11, 0.1);\n      padding: 0.2rem 0.5rem;\n      border-radius: 4px;\n      border: 1px solid rgba(245, 158, 11, 0.2);\n      display: inline-block;\n    }\n\n    .badge-district {\n      display: inline-block;\n      font-size: 0.75rem;\n      background: rgba(139, 92, 246, 0.15);\n      color: #c4b5fd;\n      border: 1px solid rgba(139, 92, 246, 0.3);\n      padding: 0.1rem 0.4rem;\n      border-radius: 4px;\n      margin: 0.1rem;\n    }\n\n    .badge-variant {\n      font-size: 0.75rem;\n      color: #94a3b8;\n      margin-top: 2px;\n      display: inline-block;\n      padding: 1px 5px;\n      background: rgba(255, 255, 255, 0.05);\n      border-radius: 3px;\n      border: 1px solid #334155;\n    }\n\n    /* MODAL */\n    .modal {\n      display: none;\n      position: fixed;\n      z-index: 100;\n      left: 0;\n      top: 0;\n      width: 100%;\n      height: 100%;\n      background: rgba(0, 0, 0, 0.75);\n      backdrop-filter: blur(4px);\n    }\n\n    .modal-content {\n      background: var(--bg-secondary);\n      border: 1px solid var(--border);\n      border-radius: 12px;\n      max-width: 900px;\n      width: 90%;\n      max-height: 85vh;\n      margin: 5vh auto;\n      display: flex;\n      flex-direction: column;\n      box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);\n      overflow: hidden;\n    }\n\n    .modal-header {\n      display: flex;\n      justify-content: space-between;\n      align-items: center;\n      padding: 1.25rem 1.5rem;\n      border-bottom: 1px solid var(--border);\n      background: rgba(15, 23, 42, 0.5);\n    }\n\n    .modal-header h3 {\n      font-family: \'Cinzel\', serif;\n      font-size: 1.25rem;\n      color: #fff;\n    }\n\n    .modal-close {\n      background: transparent;\n      border: none;\n      color: var(--text-muted);\n      font-size: 1.5rem;\n      cursor: pointer;\n      line-height: 1;\n    }\n    .modal-close:hover { color: #fff; }\n\n    .modal-tabs-bar {\n      display: flex;\n      background: rgba(15, 23, 42, 0.75);\n      border-bottom: 1px solid var(--border);\n      padding: 0 1rem;\n    }\n\n    .modal-tab-btn {\n      background: transparent;\n      border: none;\n      color: var(--text-muted);\n      padding: 0.75rem 1rem;\n      font-weight: 600;\n      font-size: 0.85rem;\n      cursor: pointer;\n      border-bottom: 2px solid transparent;\n      transition: all 0.2s;\n    }\n    .modal-tab-btn:hover { color: #fff; }\n    .modal-tab-btn.active {\n      color: var(--gold-primary);\n      border-bottom-color: var(--gold-primary);\n    }\n\n    .modal-body {\n      padding: 1.5rem;\n      overflow-y: auto;\n      flex: 1;\n    }\n\n    .transcription-box {\n      background: var(--bg-primary);\n      border: 1px solid var(--border);\n      border-radius: 8px;\n      padding: 1.25rem;\n      font-family: \'JetBrains Mono\', monospace;\n      font-size: 0.88rem;\n      line-height: 1.7;\n      white-space: pre-wrap;\n      color: #e2e8f0;\n    }\n\n    .swa-box {\n      background: rgba(245, 158, 11, 0.08);\n      border: 1px solid rgba(245, 158, 11, 0.25);\n      border-radius: 8px;\n      padding: 1.25rem;\n      margin-bottom: 1rem;\n    }\n\n    .swa-btn {\n      display: inline-flex;\n      align-items: center;\n      gap: 0.5rem;\n      background: var(--gold-primary);\n      color: #000;\n      font-weight: 700;\n      padding: 0.65rem 1.25rem;\n      border-radius: 6px;\n      text-decoration: none;\n      margin-top: 0.75rem;\n      transition: all 0.2s;\n    }\n    .swa-btn:hover {\n      background: #d97706;\n      transform: translateY(-1px);\n    }\n\n    .occs-table {\n      width: 100%;\n      border-collapse: collapse;\n      margin-top: 1rem;\n    }\n    .occs-table th, .occs-table td {\n      padding: 0.6rem 0.75rem;\n      border-bottom: 1px solid var(--border);\n      font-size: 0.85rem;\n    }\n    .occs-table th {\n      background: rgba(15, 23, 42, 0.5);\n      color: var(--text-muted);\n      text-align: left;\n    }\n\n    /* MONOGRAFIA I KARTY */\n    .monograph-content, .analytics-content {\n      max-width: 1000px;\n      margin: 0 auto;\n    }\n\n    .monograph-chapter, .analytic-card {\n      background: var(--card-bg);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      padding: 2rem;\n      margin-bottom: 2rem;\n    }\n\n    .analytic-card {\n      border-left: 4px solid var(--gold-primary);\n    }\n\n    .chapter-title, .card-title {\n      font-family: \'Cinzel\', serif;\n      font-size: 1.35rem;\n      color: var(--gold-primary);\n      margin-bottom: 1rem;\n      border-bottom: 1px solid rgba(245, 158, 11, 0.25);\n      padding-bottom: 0.5rem;\n    }\n\n    .chapter-subtitle {\n      font-family: \'Cinzel\', serif;\n      font-size: 1.1rem;\n      color: #e2e8f0;\n      margin: 1.5rem 0 0.75rem;\n    }\n\n    .monograph-content p, .analytics-content p {\n      color: #cbd5e1;\n      line-height: 1.8;\n      margin-bottom: 1rem;\n    }\n\n    @media (max-width: 768px) {\n      h1 { font-size: 1.6rem; }\n      .container { padding: 0.75rem; }\n      .tabs-nav { padding: 0.5rem; }\n      .tab-btn { font-size: 0.8rem; padding: 0.4rem 0.75rem; }\n      .controls-panel { flex-direction: column; }\n      .control-group { width: 100%; }\n      .pagination-bar { flex-direction: column; align-items: stretch; }\n    }\n  \n    /* UNIFIED MODAL SECTION & BUTTON STYLES */\n    .modal-section {\n      margin-bottom: 1.25rem;\n    }\n    .modal-section-title {\n      font-size: 0.75rem;\n      font-weight: 700;\n      text-transform: uppercase;\n      letter-spacing: 0.05em;\n      color: var(--gold-primary);\n      margin-bottom: 0.4rem;\n    }\n    .btn-copy-trans {\n      background: rgba(212, 175, 55, 0.1);\n      border: 1px solid rgba(212, 175, 55, 0.3);\n      color: var(--gold-primary);\n      padding: 0.35rem 0.75rem;\n      border-radius: 4px;\n      font-size: 0.8rem;\n      font-weight: 600;\n      cursor: pointer;\n      transition: all 0.2s;\n    }\n    .btn-copy-trans:hover {\n      background: var(--gold-primary);\n      color: #0f172a;\n    }\n\n\n    .btn {\n      background: var(--bg-tertiary);\n      color: #fff;\n      border: 1px solid var(--border);\n      padding: 0.6rem 1rem;\n      border-radius: 6px;\n      cursor: pointer;\n      font-weight: 600;\n      font-size: 0.85rem;\n      display: inline-flex;\n      align-items: center;\n      gap: 0.5rem;\n      transition: all 0.2s;\n    }\n    .btn:hover { background: #475569; }\n    .btn-gold {\n      background: rgba(245, 158, 11, 0.15);\n      border-color: rgba(245, 158, 11, 0.4);\n      color: var(--gold-primary);\n    }\n    .btn-gold:hover { background: rgba(245, 158, 11, 0.25); }\n    .filter-group {\n      display: flex;\n      flex-wrap: wrap;\n      gap: 0.75rem;\n      align-items: center;\n      width: 100%;\n    }\n\n  </style>\n'

monograph_html = '''        <article id="rozdzial-1" class="chapter-card">
          <h3>Rozdział I. Kodykologia Księgi Nr 11 i pierwsze akta wójtowsko-ławnicze z 1700 r. (#1–#9)</h3>
          <p>Jednostka archiwalna <strong>35/40/0/1/27</strong> (dawna sygnatura <strong>11</strong>, mikrofilm AP Lublin nr <code>110360</code> z <code>11 IX 1959 r.</code>, przekazana do mikrofilmowania <code>1 IV 1959 r.</code>, wymiary <code>31 × 20 cm</code>, <code>157</code> skanów wobec <code>152</code> zadeklarowanych zdjęć) nosi tytuł <em>[Księga ogólna wójtowsko-ławnicza (czystopis)]</em> (na metryce mikrofilmowej: <em>Księga m. Kraśnika Protokół Dekretów</em>) z zakresem chronologicznym <strong>1700–1701</strong> (#1–#3). Karta informacyjna (#3) odnotowuje strony puste niefilmowane (<code>6v, 77v</code>).</p>
          <p>Po ciemnej karcie oprawy przedniej (#4) księgę otwierają protokoły wójtowsko-ławnicze z marca–kwietnia <strong>1700 r.</strong> (#5–#9, <code>fol. 1r–3r</code>): protestacja opiekunów i dzieci (Szymon Budzikowski, Piotr Tokarczyk, Tomasz Stasiak i matka Maryanna) o włamanie do komory (#5), rezygnacja gruntu na przedmieściu Zarzyce przez pisarza miejskiego Wojciecha Zdebiowicza na rzecz Wojciecha Kudrela i Zofii (#6), protestacja ławnika Pawła Słomkowskiego przy radcach Wojciechu Grzymałowskim i Janie Onupkowiczu (#7) oraz sprzedaż ogrodu Wojcierzowskiego przez dawnego burmistrza Stanisława Grymuzę i Annę Żebrównę Wojciechowi Zdebiowiczowi za <code>160 zł</code> (#8).</p>
        </article>
        <article id="rozdzial-2" class="chapter-card">
          <h3>Rozdział II. Elekcja magistratu z 19 I 1701 r., rachunki miejskie i ordynacja pokomisyjna (#10–#15)</h3>
          <p>Na <code>fol. 3v–6r</code> (#10–#15) wpisano kluczowy zabytek ustrojowo-skarbowy: protokół elekcji i rewizji rachunków miejskich przeprowadzonej <strong>19 stycznia 1701 r.</strong> z woli ordynatowej <strong>Anny z Gnińskich Zamoyskiej</strong>, podskarbinej wielkiej koronnej, przez komisarza Jana Świrskiego. Rozliczono w nim uchwałę poborową <code>2000 zł</code> z 1700 r. (percepty rezydentów <strong>Wojciecha Grzymałowskiego</strong> <code>1600 zł</code> i <strong>Adama Połokowicza</strong> <code>1757 zł 27 gr</code> oraz remanenty z 1699 r. po P. Małońskim <code>195 zł 17 gr</code>), wykazując spłaty długów miejskich m.in. Andrzejowi Kopeckiemu (<code>350 zł</code>), Żydom (<code>566 zł 20 gr</code>) i arendarzom Pinkwasowi (<code>33 zł</code>) i Szypkowi (<code>30 zł 10 gr</code>).</p>
          <p>W elekcji na rok <strong>1701</strong> (#13) konfirmowano na wójta <strong>Jana Majowskiego</strong>, obrano czterech burmistrzów (<strong>Adama Połokowicza</strong>, <strong>Wojciecha Grzymałowskiego</strong>, <strong>Wawrzyńca Pilaszkiewicza</strong> i <strong>Stanisława Szczutkowicza</strong>) oraz deputata do Trybunału Zamoyskiego (<strong>Jana Barankiewicza</strong>). Ordynacja komisarza w 6 punktach (#14–#15) nakazywała wybór szafarza i pisarza, dokończenie budowy ratusza (<code>50 zł</code> od Żydów), naprawę dróg oraz uchwałę <code>1000 zł</code> na spłatę długów żydowskich.</p>
        </article>
        <article id="rozdzial-3" class="chapter-card">
          <h3>Rozdział III. Sesje sądowe ze stycznia i początku lutego 1701 r.: spory o drzewo, bractwo i zwady (#16–#20)</h3>
          <p>Po pustym odwrociu <code>fol. 6v</code> księga przechodzi do regularnych rokówek sądu wójtowsko-ławniczego od <strong>28 stycznia 1701 r.</strong> (#16–#20, <code>fol. 7r–9r</code>) pod przewodnictwem wójta Jana Majowskiego i ławników Jana Barankowicza, Stefana Czutkowicza oraz Wojciecha Boszkiewicza. Rozpatrywano m.in. skargę dzierżawcy wapiennego Jakuba Żyda przeciw Wojciechowej Szyrynie o drzewo (#16), proces podskarbiego bractwa Różańca Świętego Adama Połokowicza przeciw Tomaszowi Jardzykowi (#17), spór burmistrza Wojciecha Grzymałowskiego z młynarzem Józefem Wilkiem o wymiar kapusty (#17) oraz inkwizycję w sprawie zwady braci Jardzyków przed domem Żyda Cyrla i w domu Żyda Helki (#18–#19).</p>
          <p>W sesji z środy po św. Walentym (#20) odnotowano komplanację przedmieszczanina Stanisława Bratkowskiego z Jakubem Wielhazym z Zarzyc (<code>1 zł 1 gr</code> za furę żyta), spory Jakuba Wadziana ze Stanisławem Parzyką i Stanisława Pisarzkowicza z Tomaszem Banaszkiem (<code>1 zł 10 gr</code>) oraz świadectwo młynarza Józefa Wilka.</p>
        </article>
        <article id="rozdzial-4" class="chapter-card">
          <h3>Rozdział IV. Procesy o długi, handel lubelski i egzekucja Trybunału Zamoyskiego (II 1701, #21–#25)</h3>
          <p>Końcowe karty Partii 1 (<code>fol. 9v–11v</code>, #21–#25) obejmują sesje z 18–25 lutego <strong>1701 r.</strong>: inkwizycję Wojciecha Dalmaczyka przeciw Agnieszce Barankowiczównie (córce Jana Barankowicza i Katarzyny) z zeznaniami Pawła Niedziałka i Macieja Bidy (#21), wyrok w sprawie Żyda lubelskiego Izraela przeciw Janowi Taszyńskiemu o <code>24 zł</code> z karty lubelskiej (#22) oraz proces Lejbusia Markowicza przeciw Wojciechowi Słocie o <code>12 zł</code> za skórki (#22).</p>
          <p>Na #23 zapisano rezygnację kwatery roli na Piasku przez Stanisława Pękacza (z udziałem Andrzeja Pękacza i Doroty z Kozarynów) na rzecz Jana Mielca, a na #24–#25 dekrety o <code>17 zł 22 gr</code> długu, kontumacje z powództwa Jana Barankowicza, Wojciecha Grzymałowskiego i Tomasza Banaszka oraz sprawę mieszczanina Bartłomieja Macaka przeciw Lejzorowi Dawidowiczowi o egzekucję dekretu Trybunału Zamojskiego (#25).</p>

        <article id="rozdzial-5" class="chapter-card">
          <h3>Rozdział V. Kredyt lubelsko-kraśnicki, spory obyczajowe i najście u krawca Szmula (II–III 1701, #26–#30)</h3>
          <p>Początek Partii 2 (<code>fol. 12r–14r</code>, #26–#30) dokumentuje intensywny obrót kredytowy między kupcami żydowskimi z Lublina i Kraśnika a mieszczanami: Icek z Lublina dochodził <code>160 zł</code> od Stanisława Berkiewicza, Izrael <code>70 zł</code> i <code>130 zł</code> od Macieja Parzyki, a Szmul z Lublina długu od Szymona Krotkiego (#26, #30). Równolegle sąd rozstrzygnął głośną protestację z <strong>28 II 1701 r.</strong> Jana Damraza przeciw ludziom z Wilkołaza o najście w domu żydowskiego krawca Szmula (#28) oraz skargę Pawła i Macieja Nowaków przeciw Marynie Nowackiej i Stanisławowi Lubelskiemu o życie bez małżeństwa (#29).</p>
          <p>W tej samej grupie akt znalazły się też kontumacja Katarzyny Nowackiej na <code>14</code> grzywien z powództwa burmistrza Wojciecha Grzymałowskiego i jego żony Teresy (#27, #30), spór o warsztat tkacki Jana Tułaszka ze Stanisławem Słotą (#30) oraz egzekucja dekretu przeciw arendarzowi Pinchasowi Dawidowiczowi na rzecz Józefa Macaka (#29).</p>
        </article>
        <article id="rozdzial-6" class="chapter-card">
          <h3>Rozdział VI. Narodziny nowej fundacji sióstr Obserwantek św. Klary pod patronatem Zamoyskich (III 1701, #31–#37)</h3>
          <p>Akta z początku marca <strong>1701 r.</strong> (<code>fol. 14v–17v</code>, #31–#37) otwierają kwitacje długów (Lejbuś Markowicz kwituje Wojciecha Skibkę z <code>24 zł</code> i Pawła Kłopota z <code>15 zł</code>, #31), taksa towaru w sekwestrze Pawła Słomkowskiego na <code>30 zł</code> w domu Maryanki (#34) oraz inkwizycje i dylacje między Pawłem Kłopotem a Andrzejem Gzymkiem (#33–#34).</p>
          <p>Największą wartość historyczną mają wpisy z <strong>8 marca 1701 r.</strong> (#35–#37, <code>fol. 16v–17v</code>), dokumentujące wykup gruntów pod <strong>nową fundację klasztorną Konwentu Panien Zakonnych Reguły Obserwantek św. Klary</strong> w Kraśniku z woli podskarbinej wielkiej koronnej <strong>Anny z Gnińskich Zamoyskiej</strong> i na osobę ksieni <strong>Ludwiki Salomei Zamoyskiej</strong>: młynarz grzebienny Bartłomiej Kłak z żoną Dorotą oraz synami Tomaszem i Andrzejem sprzedali połowę półłanka roli <em>Jachowski</em> za <code>240 zł</code> (#35–#36), a Tomasz Łosiek z Maryną de gente Łopasiową rolę i ogród za rzeką na Zarzyce za <code>220 zł</code> (#36–#37).</p>
        </article>
        <article id="rozdzial-7" class="chapter-card">
          <h3>Rozdział VII. Spory przed Wielkanocą, pobicie przy młynie i chałupa na Podlesiu (III 1701, #38–#44)</h3>
          <p>Sesje z 11–14 marca <strong>1701 r.</strong> (<code>fol. 18r–21r</code>, #38–#44) przynoszą wyroki w sprawach Szypka Dawidowicza przeciw Kazimierzowi Koszykowiczowi o <code>28 zł</code> (#39), protestację z 10 III 1701 r. Żyda Cyrla przeciw budzyńskiemu młynarzowi Sobkowi o pobicie przy młynie o miarkę zboża (#40), spory o <code>4 zł</code> Matyasza Zaleskiego z Piotrem Żmindą oraz o <code>12 zł</code> na chatce na Podwalu Jana Stawińskiego z wdową Elżbietą Władyszkową (#41).</p>
          <p>Na <code>fol. 20r–20v</code> (#42–#43) Paweł Abel i Anna sprzedali grunt z chałupą na przedmieściu Podlesie (między Stanisławową Parzyczyną a Stanisławem i Szymonem Połokowiczami) Kazimierzowi Połokowiczowi i Katarzynie Łypikowej za <code>110 zł</code>, a na #44 zapisano inkwizycję Matyasza Wadziana, Marcina Kępki i Ewy Sosnkowiczowej oraz dekret Matyasza Olszyńskiego z Tomaszem Kopciem.</p>
        </article>
        <article id="rozdzial-8" class="chapter-card">
          <h3>Rozdział VIII. Konflikt Dalmaczyków z Barankowiczami, kolejny zakup dla Obserwantek i komplanacja na Górach (III 1701, #45–#50)</h3>
          <p>Końcowa grupa skanów Partii 2 (<code>fol. 21v–24r</code>, #45–#50) zamyka proces o zniesławienie wytoczony przez Wojciecha i Beatę Dalmaczyków przeciw ławnikowi Janowi Barankowiczowi, jego żonie i córce Agnieszce (z wyznaczoną rotą przysięgi oczyszczającej przed Krucyfiksem, #45–#46), a także notuje ostrą protestację rezydenta Adama Połokowicza przeciw burmistrzowi Wojciechowi Grzymałowskiemu o zniewagę na urzędzie (#46–#47).</p>
          <p>Dnia <strong>15–16 marca 1701 r.</strong> (#47–#50) młynarz Kazimierz Jasieński z Anną Olkowską sprzedali dom z placem w Kraśniku Stanisławowi i Annie Luterkom za <code>130 zł</code> (#47), Grzegorz Piotrkowski z Ewą Bogdańską sprzedali ćwierć roli ksieni Ludwice Salomei Zamoyskiej dla Obserwantek za <code>160 zł</code> (#48) — w oba nabytki urząd dokonał intromisji (#49–#50). Partię zamyka komplanacja sąsiedzka o zbiory z gruntu Widorowska na Górach zawarta w domu Jana Barankowicza przy udziale wójta Piasków Marcina Rymarczyka, Jakuba Lisa, Pawła Kępki i Jakuba Młynarczyka pod zakładem <code>14</code> grzywien (#50).</p>
        </article>
        </article>
        <article id="rozdzial-9" class="chapter-card">
            <div class="chapter-header"><span class="chapter-num">Rozdział IX</span><h3>Rozrachunki sukcesyjne Grzymałowskich, Nowackich i Herszka (#51–#57)</h3></div>
            <p>W początkowych kartach Partii 3 (fol. 24v–27v) kontynuowany jest wielowątkowy dekret wójtowski dotyczący rozliczeń majątkowych między burmistrzem Wojciechem Grzymałowskim (z żoną Teresą), Katarzyną Nowacką (wdową po lentwójcie Wojciechu Nowackim) oraz Żydem kraśnickim Herszkiem (kwoty 496 zł, 155 zł, 80 zł, 57 zł i 206 zł), z prawem apelacji do Sądu Zamku Zamoyskiego i relacją bedela Macieja Magierskiego.</p>
        </article>
        <article id="rozdzial-10" class="chapter-card">
            <div class="chapter-header"><span class="chapter-num">Rozdział X</span><h3>Testament i inwentarz ruchomości Zofii z Wolaków Cnociny (#59–#65)</h3></div>
            <p>Kluczowy zespół aktów z 11 III, 16 III i 30 III 1701 r. (fol. 28v–31v) obejmuje oblatowany testament Zofii Cnociny (1v. Macieja Skrzypka, 2v. Wojciecha Cnoty kuśnierza), sprzedaż jej chałupy z ogrodem przez opiekunów Stanisława Jesiurkiewicza i Stanisława Soleckiego Grzegorzowi Wilkowi za 180 zł (z zastrzeżeniem praw syna Augustyna przebywającego w wojsku) oraz szczegółowy inwentarz sprzętu domowego i zabudowań.</p>
        </article>
        <article id="rozdzial-11" class="chapter-card">
            <div class="chapter-header"><span class="chapter-num">Rozdział XI</span><h3>Spory przedmiejskie: Jagiełkowie, Kurdupowie i Zdebik–Panek (#53, #66–#72)</h3></div>
            <p>Akta z kwietnia 1701 r. dokumentują obrót ziemią na Przedmieściu Góry (sprzedaż roli przez Andrzeja Panka Tomaszowi Zdebikowi za 150 zł) oraz dwie serie przesłuchań świadków (inkwizycji): spór Wawrzyńca Jagiełki i teścia Szymona Stolarczyka z ojcem Tomaszem Jagiełkiem o nakłady na Suchyniach oraz spór wdowy Agnieszki Kurdupowej z pasierbem Wojciechem Kurdupem o dożywocie.</p>
        </article>
        <article id="rozdzial-12" class="chapter-card">
            <div class="chapter-header"><span class="chapter-num">Rozdział XII</span><h3>Ordynacje rodzinne, zastawy i obdukcja ran z kwietnia 1701 r. (#73–#75)</h3></div>
            <p>Końcowe karty Partii 3 (fol. 35v–36v) przynoszą ordynację majątkową Pawła Madeja dla syna Szymona Madejczyka (11 IV 1701), trzyletni zastaw niwki roli Błażeja Stachowicza na rzecz Bartłomieja Piękcia za 80 zł oraz drastyczną protestację Krystyny Furkliny i jej córki Katarzyny przeciwko mężowi Katarzyny, Tomaszowi Kępce, popartą urzędową obdukcją krwawych ran.</p>
        </article>
        <article id="rozdzial-13" class="chapter-card">
            <div class="chapter-header"><span class="chapter-num">Rozdział XIII</span><h3>Komplanacje i obrót ziemią na Polesiu i Za Bramą Lubelską (#76–#79, #87)</h3></div>
            <p>Akta z kwietnia 1701 r. dokumentują długoletnie spory majątkowe: ugodę spadkobierców Jana Łopatki (z 1664 r.) z Sebastianem Łopatką o ćwierć roli na Polesiu za 35 zł, sprzedaż chałupki Za Bramą Lubelską przez wdowę Marynę Dzierlatczynę Andrzejowi Pankowi za 30 zł (wraz z intromisją urzędową) oraz kwitację Panków przez Cecylię Gucką na 46 zł.</p>
        </article>
        <article id="rozdzial-14" class="chapter-card">
            <div class="chapter-header"><span class="chapter-num">Rozdział XIV</span><h3>Zajście na podsieniu Barankowicza i konflikty w elicie miejskiej (#80–#83, #88–#91, #94)</h3></div>
            <p>W serii inkwizycji i apelacji z kwietnia i maja 1701 r. sąd rozpatruje słynną zwadę o chleb na podsieniu domu podwójciego Jana Barankowicza między jego żoną Agnieszką a krawcem Wojciechem Dalmatykiem (odesłaną do Trybunału Państwa Zamoyskiego), spór burmistrza Adama Połokowicza ze Stanisławem Grymuzą i Wojciechem Boszkiewiczem o rewizję oraz egzekucję 90 zł przez rezydenta Wojciecha Grzymałowskiego przeciw Żydowi Herszkowi.</p>
        </article>
        <article id="rozdzial-15" class="chapter-card">
            <div class="chapter-header"><span class="chapter-num">Rozdział XV</span><h3>Testament Sebastiana Mendali, młynarz Wilk i groźby w stodole (#84–#86, #92–#93, #95)</h3></div>
            <p>Wpis z 1701 r. zachował testament przedmieszczanina Sebastiana Mendali (zapisującego dwa woły na pogrzeb i stypę oraz półanek roli synowi Bartłomiejowi) wraz z późniejszym sporem wdowy Elżbiety Mendaliny o alimenty. Równolegle akta notują obdukcję ran Moszka Izaakowicza pobitego przy młynie przez Józefa Wilka oraz zeznanie Wojciecha Śniarskiego z Zaklikowa o groźbie spalenia stodoły Stanisława Tyrawskiego przez szwagra Adama Foxa.</p>
        </article>
        <article id="rozdzial-16" class="chapter-card">
            <div class="chapter-header"><span class="chapter-num">Rozdział XVI</span><h3>Pobicia, paserstwo i wielkie inkwizycje majowe (#94, #96–#100)</h3></div>
            <p>Początek maja 1701 r. przynosi protestację Stanisława Odomowskiego przeciw starszemu synagogi Lejzorowi o przyjmowanie kradzionych przedmiotów od Jakuba Kocota, dwie sprawy o krwawe pobicia (Tomasza Matkowicza przez Błażeja Stachowicza za Bramą Sandomierską oraz rzeźnika Kazimierza Maziarzyka z żoną Marianną i bratem Stanisławem na placu w mieście) wraz z zeznaniami świadków z Wyżnicy i Suchyni.</p>
        </article>
        <article id="rozdzial-17" class="chapter-card">
            <div class="chapter-header"><span class="chapter-num">Rozdział XVII</span><h3>Wielkie rozliczenie 2230 zł oraz majowe spory sąsiedzkie (#101–#106)</h3></div>
            <p>Na początku maja 1701 r. (fol. 49v–52r) Wojciech Grzymałowski i Katarzyna Nowacka kwitują arendarza Herszka z ogromnej sumy 2230 zł pod zakładem 400 grzywien. Równolegle sąd bada gwałtowną bójkę w chałupie rzeźnika Jana Strawińskiego z Szymonem Zdebą i jego żoną Agnieszką, zakończoną obdukcją rannej w izbie szpitalnej przez ławnika Stefana Cieszkowica i pisarza Adama Chmielowicza.</p>
        </article>
        <article id="rozdzial-18" class="chapter-card">
            <div class="chapter-header"><span class="chapter-num">Rozdział XVIII</span><h3>Jarmarczne bójki i konflikty graniczne w maju 1701 r. (#107–#117)</h3></div>
            <p>Akta z okresu Zielonych Świątek i św. Trójcy 1701 r. dokumentują liczne obdukcje i inkwizycje: porąbanie szablą Wojciecha Anczarka z Wilkołaza przez Chmiela, pobicie Antoniego Jagiełki przez Augustyna Pielaszkowicza koło Kopanin, bójkę rynkową o bochenek chleba między Krystyną i Anną Lenartkami a Zofią Zdebową oraz spór graniczny Tomasza Zdebika z Andrzejem Pankiem.</p>
        </article>
        <article id="rozdzial-19" class="chapter-card">
            <div class="chapter-header"><span class="chapter-num">Rozdział XIX</span><h3>Obrót ziemią na Podlesiu i zgorszenie w kościele (#118–#121)</h3></div>
            <p>Pod koniec maja i na początku czerwca 1701 r. Maciej Kłopot sprzedaje część roli Kłopotowskiej siostrze Annie i Janowi Młynarczykowi za 33 zł, a sąd umarza sprawę kłótni podczas kazania w kościele między Stanisławem Dudkiem a Janem Rycerskim. Wpisy odnotowują także rozliczenie Jana Smółki z Tomaszem Nowaczkiem za 7 korcy pszenicy oraz sprawę Żyda Borucha o spust wódki.</p>
        </article>
        <article id="rozdzial-20" class="chapter-card">
            <div class="chapter-header"><span class="chapter-num">Rozdział XX</span><h3>Przysięga na Rodał w bożnicy i czerwcowe kontrakty (#122–#125)</h3></div>
            <p>Wyjątkowy akt z 17 VI 1701 r. (fol. 60r) opisuje uroczystą przysięgę arendarza Pinchasa Dawidowicza na Rodał (Torę) w Bożnicy Kraśnickiej w obecności urzędników miejskich i szkolnika Hersza Lewkowica na żądanie rzeźnika Jacka Macały. W kolejnych wpisach Maryna Starobratowa dzierżawi rolę Pawłowi Rymarczykowi na Zarzeczu, a Jadwiga Mazurkowa z synami sprzedaje grunt Augustynowi Kłopotowi na Podlesiu za 57 zł.</p>
        </article>
        <article id="rozdzial-21" class="chapter-card">
            <div class="chapter-header"><span class="chapter-num">Rozdział XXI</span><h3>Pamięć 70-letnia przedmieszczan oraz rewizja domu Grzymałowskiego (#126–#132)</h3></div>
            <p>W lipcu 1701 r. (fol. 62r–65r) sąd wójtowski odnotowuje wyjątkową inkwizycję historyczno-gruntową z 18 VII 1701 r., w której świadek Tomasz Jayczyk? sięga pamięcią 70 lat wstecz do czasów dawnego wójta Wojciecha Baranka? oraz karczmarzy na Staromieściu. Równolegle 19 VII 1701 r. podwójci Jan Barankowicz i ławnik Stefan Cieszkowic sporządzają dla arendarza Izaaka Herszowicza szczegółową rewizję domu Wojciecha Grzymałowskiego wraz z browarem i piwnicą.</p>
        </article>
        <article id="rozdzial-22" class="chapter-card">
            <div class="chapter-header"><span class="chapter-num">Rozdział XXII</span><h3>Straż ogniowa, zwłoki w studni i zabójstwo Mikołaja Pełki (#133–#143)</h3></div>
            <p>Akta z lipca i sierpnia 1701 r. ujawniają kryminalne realia Kraśnika: odnalezienie zwłok z czterema ranami w studni w ogrodzie Wawrzyńca Błaszkiewicza?, nocne zeznania strażników przeciwpożarowych (Kazimierza Skiby, Macieja Abela, Sebastiana Palucha i Żyda Jakuba Rubinowicza) z 20 VII 1701 r. o alarmie przy Bramie Lubelskiej oraz sądową obdukcję zwłok 30-letniego Mikołaja Pełki, zamordowanego przez Wojciecha Kowala (29 VIII 1701 r.).</p>
        </article>
        <article id="rozdzial-23" class="chapter-card">
            <div class="chapter-header"><span class="chapter-num">Rozdział XXIII</span><h3>Jesienne kontrakty, spór o marchew i apelacja rzeźnika Macały (#144–#155)</h3></div>
            <p>Wpisy z września i początku października 1701 r. dokumentują ugodę spadkową Prokopków (32 zł w trzech ratach), obdukcje po bójkach z kucharzem klasztornym Jakubem Wojtalowiczem? oraz spór Michała Kopećki z Sebastianem Podzonkiem o wyrywanie marchwi. W sprawie rzeźnika Józefa Macały przeciw Żydowi Izraelowi (świadek Berek Moszkowicz) sąd skazuje Macałę na 4 grzywny na Bractwo Różańcowe i 3 dni aresztu, po czym pozwany apeluje do sądów radzieckich.</p>
        </article>
        <article id="rozdzial-24" class="chapter-card">
            <div class="chapter-header"><span class="chapter-num">Rozdział XXIV</span><h3>Kodykologia zamknięcia: poświadczenie Sądu Pokoju z 1827 r. i mikrofilm z 1959 r. (#156–#157)</h3></div>
            <p>Ostatnią kartę rękopisu (fol. 77r, skan #156) stanowi oficjalne poświadczenie Sądu Pokoju Powiatu Kraśnickiego z 10 X 1827 r. (na mocy reskryptu Trybunału Cywilnego Województwa Lubelskiego nr 3076 z 14 VII 1827 r.), podpisane przez sędziego pokoju Dolińskiego? z pieczęcią, opisujące 76 kart woluminu oprawionego w tekturkę. Całość zamyka metryka końcowa mikrofilmu nr 110360 z 11 IX 1959 r. (#157).</p>
        </article>'''

analytics_html = '''        <div class="card">
            <div class="card-header"><span>Karta 1 • Skany #1–#9 (1700; 1959)</span><span class="tag">Kodykologia / Zarzyce</span></div>
            <p><strong>Zakres:</strong> metryki z 1959 r., oprawa przednia oraz <code>fol. 1r–3r</code>. Księga czystopisu wójtowsko-ławniczego nr 11 (mikr. 110360, 31×20 cm); sprzedaż gruntu na Zarzyce przez pisarza W. Zdebiowicza (#6) oraz ogrodu Wojcierzowskiego za <code>160 zł</code> przez dawnego burmistrza S. Grymuzę (#8).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 2 • Skany #10–#15 (19 I 1701)</span><span class="tag">Elekcja / Rachunki</span></div>
            <p><strong>Zakres:</strong> <code>fol. 3v–6r</code>. Elekcja magistratu i bilans rachunków miejskich przed komisarzem Janem Świrskim z woli podskarbinej Anny Zamoyskiej: uchwała <code>2000 zł</code>, percepty W. Grzymałowskiego (<code>1600 zł</code>) i A. Połokowicza (<code>1757 zł 27 gr</code>), wójt Jan Majowski i 6-punktowa ordynacja o dokończeniu ratusza (#13–#15).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 3 • Skany #16–#20 (I–II 1701)</span><span class="tag">Sąd Wójtowski</span></div>
            <p><strong>Zakres:</strong> <code>fol. 7r–9r</code>. Sesje sądu wójta Jana Majowskiego i ławników: proces podskarbiego bractwa Różańca Świętego Adama Połokowicza (#17), spór o wymiar kapusty z młynarzem Józefem Wilkiem (#17) oraz inkwizycja o pobicie w domu Żyda Helki i przed domem Cyrla (#18–#19).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 4 • Skany #21–#25 (II 1701)</span><span class="tag">Handel / Trybunał</span></div>
            <p><strong>Zakres:</strong> <code>fol. 9v–11v</code>. Sprawa Dalmaczyka z Agnieszką Barankowiczówną (#21), dekret Żyda lubelskiego Izraela na <code>24 zł</code> (#22), sprzedaż kwatery roli na Piasku (#23) oraz egzekucja dekretu Trybunału Zamojskiego Bartłomieja Macaka z Lejzorem Dawidowiczem (#25).</p>

        <div class="card">
            <div class="card-header"><span>Karta 5 • Skany #26–#30 (II–III 1701)</span><span class="tag">Kredyt / Wilkołaz</span></div>
            <p><strong>Zakres:</strong> <code>fol. 12r–14r</code>. Sprawy kredytowe Żydów lubelskich Icka i Szmula (<code>160 zł</code>, <code>70 zł</code>, <code>130 zł</code>); protestacja Jana Damraza z 28 II 1701 r. przeciw ludziom z Wilkołaza o pobicie u krawca Szmula (#28); spór o warsztat tkacki (#30) oraz kontumacja Katarzyny Nowackiej na <code>14</code> grzywien (#30).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 6 • Skany #31–#37 (III 1701)</span><span class="tag">Fundacja Obserwantek</span></div>
            <p><strong>Zakres:</strong> <code>fol. 14v–17v</code>. Kwitacja Lejbusia Markowicza (#31); taksa u Maryanki na <code>30 zł</code> (#34); wykup gruntów z 8 III 1701 r. przez podskarbinę Annę Zamoyską dla ksieni Ludwiki Salomei Zamoyskiej i nowej fundacji Konwentu Obserwantek św. Klary w Kraśniku: rola Jachowski B. Kłaka (<code>240 zł</code>, #35–#36) i rola na Zarzyce T. Łosieka (<code>220 zł</code>, #36–#37).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 7 • Skany #38–#44 (III 1701)</span><span class="tag">Młyn / Podlesie</span></div>
            <p><strong>Zakres:</strong> <code>fol. 18r–21r</code>. Dekret Szypka Dawidowicza na <code>28 zł</code> (#39); protestacja Żyda Cyrla z 10 III 1701 r. przeciw młynarzowi budzyńskiemu Sobkowi o pobicie przy młynie (#40); sprzedaż chałupy na Podlesiu przez Pawła Abla Kazimierzowi Połokowiczowi za <code>110 zł</code> (#42–#43).</p>
        </div>
        <div class="card">
            <div class="card-header"><span>Karta 8 • Skany #45–#50 (III 1701)</span><span class="tag">Intromisje / Góry</span></div>
            <p><strong>Zakres:</strong> <code>fol. 21v–24r</code>. Rota przysięgi Agnieszki Barankowiczówny (#46); sprzedaż domu K. Jasieńskiego Luterkom za <code>130 zł</code> (#47); sprzedaż ćwierci roli Grzegorza Piotrkowskiego Obserwantkom za <code>160 zł</code> (#48) z intromisjami urzędowymi (#49–#50) oraz komplanacja o grunty Widorowska na Górach (#50).</p>
        </div>

            <div class="analytics-card">
                <span class="analytics-kicker">Karta 9 • Rozrachunki i apelacje</span>
                <h4>Sprawa Nowackiej i Grzymałowskich (#51–#57)</h4>
                <p>Złożone rozliczenia rejestrów między mieszczanami a Żydem Herszkiem na łączną sumę 496 zł oraz apelacja do Sądu Zamku Zamoyskiego.</p>
            </div>
            <div class="analytics-card">
                <span class="analytics-kicker">Karta 10 • Kultura materialna</span>
                <h4>Testament i inwentarz Zofii Cnociny (#59–#65)</h4>
                <p>Szczegółowy wykaz sprzętów (stolik, skrzynka, 11 garnców, dzbanek zielony, 6 łyżek, cepy) oraz sprzedaż chałupy Grzegorzowi Wilkowi za 180 zł.</p>
            </div>
            <div class="analytics-card">
                <span class="analytics-kicker">Karta 11 • Inkwizycje sądowe</span>
                <h4>Spory Jagiełków i Kurdupów (#66–#72)</h4>
                <p>Zeznania świadków (W. Janeczek, J. Nowaczek, Z. Madejczykowa, K. Szczęsny, T. Celej) zakończone dekretami z kwietnia 1701 r.</p>
            </div>
            <div class="analytics-card">
                <span class="analytics-kicker">Karta 12 • Obyczajowość i zastawy</span>
                <h4>Madejowie, Stachowicz i sprawa Kępki (#73–#75)</h4>
                <p>Podział majątku Pawła Madeja, zastaw roli na 80 zł oraz obdukcja ran Katarzyny Furkliny pobitej przez męża Tomasza Kępkę.</p>
            </div>

            <div class="analytics-card">
                <span class="analytics-kicker">Karta 13 • Długie trwanie i grunty</span>
                <h4>Zapis z 1664 r. i sprzedaż Dzierlatczyny (#76–#78, #87)</h4>
                <p>Odwołanie do aktu z 1664 r. w sporze Łopatków na Polesiu (35 zł) oraz intromisja Andrzeja Panka w ogród Za Bramą Lubelską (30 zł).</p>
            </div>
            <div class="analytics-card">
                <span class="analytics-kicker">Karta 14 • Zwada o chleb i apelacje</span>
                <h4>Barankowicz vs Dalmatyk i spory rajców (#80–#83, #88–#90)</h4>
                <p>Zeznania Walentego Gordela i świadków o awanturze na podsieniu przy kupowaniu chleba oraz apelacje do Trybunału Państwa Zamoyskiego.</p>
            </div>
            <div class="analytics-card">
                <span class="analytics-kicker">Karta 15 • Relacje i konflikty</span>
                <h4>Sprawa młynarza Wilka i testament Mendali (#84–#86, #92–#93)</h4>
                <p>Obdukcja ran Moszka Izaakowicza po zajściu pod młynem, testament Sebastiana Mendali (dwa woły na pogrzeb) i sprawa Tyrawski vs Fox.</p>
            </div>
            <div class="analytics-card">
                <span class="analytics-kicker">Karta 16 • Bezpieczeństwo publiczne</span>
                <h4>Majowe bójki i zarzut paserstwa (#94–#100)</h4>
                <p>Protestacja o paserstwo przeciw starszemu synagogi, najście na dom Matkowicza oraz bójka rzeźnika Maziarzyka badana przez świadków z Wyżnicy.</p>
            </div>

            <div class="analytics-card">
                <span class="analytics-kicker">Karta 17 • Wielkie kwitacje i szpital</span>
                <h4>Kwitacja 2230 zł i obdukcja w szpitalu (#101–#106)</h4>
                <p>Zamknięcie wieloletnich rozliczeń Grzymałowskiego i Nowackiej z arendarzem Herszkiem (2230 zł) oraz wizja pobitej Agnieszki Zdebowej w izbie szpitalnej.</p>
            </div>
            <div class="analytics-card">
                <span class="analytics-kicker">Karta 18 • Życie codzienne jarmarków</span>
                <h4>Szabla na jarmarku i spór o bochenek (#107–#117)</h4>
                <p>Świadkowie zeznają o porąbaniu W. Anczarka z Wilkołaza i kłótni Zdebowej z Lenartkami o bochenek chleba na rynku pod domem Barankowicza.</p>
            </div>
            <div class="analytics-card">
                <span class="analytics-kicker">Karta 19 • Dyscyplina i grunty</span>
                <h4>Kłótnia w kościele i rola Kłopotowska (#118–#121)</h4>
                <p>Zapis sprzedaży roli Kłopotowskiej ku granicy Budzynia (33 zł) oraz wyrok w sprawie gorszącej kłótni podczas kazania w bractwie kościelnym.</p>
            </div>
            <div class="analytics-card">
                <span class="analytics-kicker">Karta 20 • Kultura prawna i Żydzi</span>
                <h4>Przysięga na Rodał w Bożnicy Kraśnickiej (#122–#125)</h4>
                <p>Szczegółowy protokół przysięgi Pinchasa Dawidowicza w synagodze wobec ławnika S. Cieszkowica, pisarza A. M. Chmielowicza i szkolnika H. Lewkowica.</p>
            </div>

            <div class="analytics-card">
                <span class="analytics-kicker">Karta 21 • Pamięć lokalna i architektura</span>
                <h4>Świadek 70-letni i rewizja browaru (#128, #130–#131)</h4>
                <p>Zeznanie Tomasza Jayczyka? sięgające 70 lat wstecz do Staromieścia oraz detaliczny opis izb, browaru i piwnicy w domu Grzymałowskiego.</p>
            </div>
            <div class="analytics-card">
                <span class="analytics-kicker">Karta 22 • Bezpieczeństwo i kryminalistyka</span>
                <h4>Straż ogniowa i zabójstwo Mikołaja Pełki (#133–#135, #142)</h4>
                <p>Zeznania nocnych strażników przy Bramie Lubelskiej (20 VII 1701) oraz urzędowa obdukcja zwłok 30-letniego Mikołaja Pełki z 29 VIII 1701 r.</p>
            </div>
            <div class="analytics-card">
                <span class="analytics-kicker">Karta 23 • Sprawy bractwa i rzemieślników</span>
                <h4>Grzywny na Bractwo Różańcowe i kucharz klasztorny (#147–#155)</h4>
                <p>Wyrok na rzeźnika Józefa Macałę (4 grzywny na Bractwo Różańcowe i 3 dni aresztu), kucharz klasztorny oraz ostatni wpis z 5 X 1701 r.</p>
            </div>
            <div class="analytics-card">
                <span class="analytics-kicker">Karta 24 • Kodykologia i proweniencja</span>
                <h4>Atestacja Sądu Pokoju z 1827 r. i mikrofilm (#156–#157)</h4>
                <p>Poświadczenie sędziego pokoju Dolińskiego? z 10 X 1827 r. (76 kart, oprawa w tekturkę) oraz metryka końcowa mikrofilmu nr 110360 (11 IX 1959).</p>
            </div>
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
      AP Lublin • Zespół 35/40/0 • Sygn. 35/40/0/1/27 (dawna sygn. 11 / mikr. 110360) [1700–1701]
    </div>
  </div>

  <!-- HERO HEADER -->
  <header class="hero">
    <h1>Akta Miasta Kraśnika – Księga Ogólna Wójtowsko-Ławnicza (J27)</h1>
    <div class="subtitle">Księga ogólna wójtowsko-ławnicza (czystopis) / Protokół Dekretów (1700–1701) • Całość woluminu (157 / 157 skanów, 100%) • Sygn. 35/40/0/1/27</div>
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
      <span class="tab-badge">Rozdziały I–XXIV</span>
    </button>
    <button class="tab-btn purple-tab" onclick="switchTab('analytics-tab', this)">
      <span>💡 Karty Analityczne i Odkrycia</span>
      <span class="tab-badge">Karty 1–24</span>
    </button>
  </nav>

  <main class="container">

    <!-- SEKCJA 1: TABELA GŁÓWNA SKANÓW -->
    <section id="main-tab" class="tab-content active">
      <div class="stats-grid">
        <div class="stat-card primary">
          <div class="stat-title">Postęp Indeksacji Jednostki 27</div>
          <div class="stat-value" id="kpiMainCount">__MAIN_COUNT__</div>
          <div class="stat-desc">Całość jednostki: 157 / 157 skanów (100% — metryki, okładka, fol. 1r–77r, 1700–1701, 1827, 1959) • AP Lublin</div>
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
          <div class="stat-value">1700–1701 r.</div>
          <div class="stat-desc">24 karty analityczne • 24 rozdziały syntezy</div>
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
      const linkUrl = item.link_swa || item.link_archiwum || 'https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990213';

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

output_path = '/home/ubuntu/workspace/Gen/krasnik_j27_kompendium_calosc.html'
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(html_template)

print(f"Generated {output_path} successfully ({len(html_template)} bytes).")
