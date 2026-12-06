# -*- coding: utf-8 -*-
import json

with open('/home/ubuntu/workspace/Gen/main_data_j25_part7.json', encoding='utf-8') as f:
    main_data = json.load(f)

with open('/home/ubuntu/workspace/Gen/gen_data_j25_part7.json', encoding='utf-8') as f:
    gen_data = json.load(f)

head_part = '<!DOCTYPE html>\n<html lang="pl">\n<head>\n  <meta charset="UTF-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n  <meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate">\n  <meta http-equiv="Pragma" content="no-cache">\n  <meta http-equiv="Expires" content="0">\n  <title>Jednostka 25 – Akta Miasta Kraśnika (1689–1690) | Cyfrowe Kompendium Źródłowe</title>\n  <link rel="preconnect" href="https://fonts.googleapis.com">\n  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800&family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">\n<style>\n    :root {\n      --bg-primary: #0f172a;\n      --bg-secondary: #1e293b;\n      --bg-tertiary: #334155;\n      --text-main: #f8fafc;\n      --text-muted: #94a3b8;\n      --gold-primary: #f59e0b;\n      --gold-glow: rgba(245, 158, 11, 0.25);\n      --purple-accent: #8b5cf6;\n      --accent-cyan: #06b6d4;\n      --border: #334155;\n      --card-bg: rgba(30, 41, 59, 0.85);\n      --success: #10b981;\n    }\n\n    * { box-sizing: border-box; margin: 0; padding: 0; }\n\n    body {\n      font-family: \'Inter\', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;\n      background-color: var(--bg-primary);\n      color: var(--text-main);\n      line-height: 1.6;\n      padding-bottom: 60px;\n    }\n\n    .top-nav {\n      display: flex;\n      justify-content: space-between;\n      align-items: center;\n      padding: 0.75rem 1.5rem;\n      background: var(--bg-secondary);\n      border-bottom: 1px solid var(--border);\n      flex-wrap: wrap;\n      gap: 0.5rem;\n    }\n\n    .portal-back-link {\n      display: inline-flex;\n      align-items: center;\n      gap: 0.5rem;\n      color: var(--gold-primary);\n      text-decoration: none;\n      font-weight: 600;\n      font-size: 0.9rem;\n      padding: 0.35rem 0.85rem;\n      border-radius: 6px;\n      background: rgba(245, 158, 11, 0.1);\n      border: 1px solid rgba(245, 158, 11, 0.25);\n      transition: all 0.2s;\n    }\n    .portal-back-link:hover {\n      background: rgba(245, 158, 11, 0.2);\n      transform: translateY(-1px);\n    }\n\n    header.hero {\n      background: linear-gradient(180deg, rgba(30, 41, 59, 0.95) 0%, rgba(15, 23, 42, 0.95) 100%);\n      border-bottom: 1px solid var(--border);\n      padding: 2.5rem 1.5rem 2rem;\n      text-align: center;\n      position: relative;\n    }\n\n    h1 {\n      font-family: \'Cinzel\', serif;\n      font-size: 2.2rem;\n      font-weight: 700;\n      letter-spacing: -0.02em;\n      margin-bottom: 0.5rem;\n      color: #fff;\n    }\n\n    .subtitle {\n      color: var(--text-muted);\n      font-size: 1rem;\n      max-width: 850px;\n      margin: 0 auto;\n    }\n\n    /* NAV TABS */\n    .tabs-nav {\n      display: flex;\n      justify-content: center;\n      gap: 0.5rem;\n      padding: 1rem;\n      background: var(--bg-secondary);\n      border-bottom: 1px solid var(--border);\n      position: sticky;\n      top: 0;\n      z-index: 40;\n      flex-wrap: wrap;\n    }\n\n    .tab-btn {\n      background: transparent;\n      border: 1px solid transparent;\n      color: var(--text-muted);\n      font-family: \'Inter\', sans-serif;\n      font-weight: 600;\n      font-size: 0.9rem;\n      padding: 0.6rem 1.2rem;\n      border-radius: 8px;\n      cursor: pointer;\n      display: flex;\n      align-items: center;\n      gap: 0.5rem;\n      transition: all 0.2s ease;\n    }\n\n    .tab-btn:hover {\n      color: #fff;\n      background: rgba(255, 255, 255, 0.05);\n    }\n\n    .tab-btn.active {\n      color: #fff;\n      background: var(--bg-tertiary);\n      border-color: var(--border);\n    }\n\n    .tab-btn.gold-tab.active {\n      border-color: rgba(245, 158, 11, 0.5);\n      background: rgba(245, 158, 11, 0.15);\n      color: var(--gold-primary);\n    }\n\n    .tab-badge {\n      background: rgba(255, 255, 255, 0.1);\n      padding: 0.15rem 0.45rem;\n      border-radius: 9999px;\n      font-size: 0.75rem;\n      font-family: \'JetBrains Mono\', monospace;\n    }\n\n    /* KONTENER GŁÓWNY I ZAKŁADKI */\n    .container {\n      max-width: 1500px;\n      margin: 0 auto;\n      padding: 1.5rem;\n    }\n\n    .tab-content { display: none; }\n    .tab-content.active { display: block; }\n\n    /* KARTY KPI */\n    .stats-grid {\n      display: grid;\n      grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));\n      gap: 1rem;\n      margin-bottom: 1.5rem;\n    }\n\n    .stat-card {\n      background: var(--card-bg);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      padding: 1.25rem;\n      position: relative;\n      overflow: hidden;\n    }\n    .stat-card.gold { border-top: 3px solid var(--gold-primary); }\n    .stat-card.purple { border-top: 3px solid var(--purple-accent); }\n    .stat-card.cyan { border-top: 3px solid var(--accent-cyan); }\n    .stat-card.success { border-top: 3px solid var(--success); }\n\n    .stat-title {\n      font-size: 0.85rem;\n      color: var(--text-muted);\n      margin-bottom: 0.35rem;\n      font-weight: 500;\n    }\n    .stat-value {\n      font-size: 1.8rem;\n      font-family: \'JetBrains Mono\', monospace;\n      font-weight: 700;\n      color: #fff;\n      margin-bottom: 0.25rem;\n    }\n    .stat-desc {\n      font-size: 0.8rem;\n      color: var(--text-muted);\n    }\n\n    .info-box {\n      background: rgba(245, 158, 11, 0.08);\n      border: 1px solid rgba(245, 158, 11, 0.25);\n      border-radius: 10px;\n      padding: 1rem 1.25rem;\n      margin-bottom: 1.5rem;\n      font-size: 0.9rem;\n      line-height: 1.5;\n    }\n\n    /* KONTROLKI, WYSZUKIWARKA, PRZYCISKI */\n    .controls-panel {\n      background: var(--bg-secondary);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      padding: 1rem 1.25rem;\n      margin-bottom: 1.5rem;\n      display: flex;\n      flex-wrap: wrap;\n      gap: 1rem;\n      align-items: flex-end;\n    }\n\n    .control-group {\n      display: flex;\n      flex-direction: column;\n      gap: 0.35rem;\n      flex: 1;\n      min-width: 200px;\n    }\n    .control-group.wide {\n      flex: 2;\n      min-width: 300px;\n    }\n\n    label {\n      font-size: 0.8rem;\n      font-weight: 600;\n      color: var(--text-muted);\n    }\n\n    input[type="text"], input[type="number"], select {\n      background: var(--bg-primary);\n      border: 1px solid var(--border);\n      color: #fff;\n      padding: 0.6rem 0.85rem;\n      border-radius: 6px;\n      font-family: inherit;\n      font-size: 0.9rem;\n      outline: none;\n      transition: border 0.2s;\n    }\n    input[type="text"]:focus, input[type="number"]:focus, select:focus {\n      border-color: var(--gold-primary);\n    }\n\n    /* UNIFIED PAGINATION BAR STYLES */\n    .pagination-bar {\n      display: flex;\n      justify-content: space-between;\n      align-items: center;\n      padding: 0.85rem 1rem;\n      background: var(--bg-secondary);\n      border: 1px solid var(--border);\n      border-radius: 8px;\n      margin-bottom: 1rem;\n      flex-wrap: wrap;\n      gap: 0.75rem;\n    }\n    .pagination-info { font-size: 0.85rem; color: var(--text-muted); font-weight: 500; }\n    .pagination-controls { display: flex; align-items: center; gap: 0.4rem; }\n    .page-indicator { font-family: \'JetBrains Mono\', monospace; font-size: 0.85rem; font-weight: 600; padding: 0 0.5rem; color: #fff; }\n    .page-jump { display: flex; align-items: center; gap: 0.35rem; font-size: 0.85rem; color: var(--text-muted); margin-left: 0.5rem; }\n    .page-jump input { width: 65px; padding: 0.35rem 0.5rem; background: var(--bg-primary); border: 1px solid var(--border); color: #fff; border-radius: 4px; text-align: center; font-family: \'JetBrains Mono\', monospace; font-size: 0.85rem; }\n    .page-btn { background: var(--bg-tertiary); border: 1px solid var(--border); color: #fff; padding: 0.35rem 0.75rem; border-radius: 4px; cursor: pointer; font-size: 0.85rem; font-weight: 600; transition: all 0.15s ease; }\n    .page-btn:hover:not(:disabled) { background: #475569; border-color: var(--gold-primary); color: var(--gold-primary); }\n    .page-btn:disabled { opacity: 0.4; cursor: not-allowed; }\n\n    /* TABELA I KONTENER TABLE-WRAPPER */\n    .table-wrapper {\n      background: var(--bg-secondary);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      overflow-x: auto;\n      margin-bottom: 1rem;\n      box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);\n    }\n\n    table {\n      width: 100%;\n      border-collapse: collapse;\n      text-align: left;\n      font-size: 0.9rem;\n    }\n\n    thead th {\n      background: rgba(15, 23, 42, 0.75);\n      color: var(--text-muted);\n      font-weight: 600;\n      padding: 0.85rem 1rem;\n      border-bottom: 1px solid var(--border);\n      cursor: pointer;\n      user-select: none;\n      white-space: nowrap;\n    }\n    thead th:hover { color: #fff; }\n\n    tbody tr {\n      border-bottom: 1px solid rgba(51, 65, 85, 0.5);\n      transition: background 0.15s;\n      cursor: pointer;\n    }\n    tbody tr:hover {\n      background: rgba(255, 255, 255, 0.03);\n    }\n\n    tbody td {\n      padding: 0.85rem 1rem;\n      vertical-align: middle;\n    }\n\n    .badge-scan {\n      font-family: \'JetBrains Mono\', monospace;\n      font-weight: 600;\n      color: var(--gold-primary);\n      background: rgba(245, 158, 11, 0.1);\n      padding: 0.2rem 0.5rem;\n      border-radius: 4px;\n      border: 1px solid rgba(245, 158, 11, 0.2);\n      display: inline-block;\n    }\n\n    .badge-district {\n      display: inline-block;\n      font-size: 0.75rem;\n      background: rgba(139, 92, 246, 0.15);\n      color: #c4b5fd;\n      border: 1px solid rgba(139, 92, 246, 0.3);\n      padding: 0.1rem 0.4rem;\n      border-radius: 4px;\n      margin: 0.1rem;\n    }\n\n    .badge-variant {\n      font-size: 0.75rem;\n      color: #94a3b8;\n      margin-top: 2px;\n      display: inline-block;\n      padding: 1px 5px;\n      background: rgba(255, 255, 255, 0.05);\n      border-radius: 3px;\n      border: 1px solid #334155;\n    }\n\n    /* MODAL */\n    .modal {\n      display: none;\n      position: fixed;\n      z-index: 100;\n      left: 0;\n      top: 0;\n      width: 100%;\n      height: 100%;\n      background: rgba(0, 0, 0, 0.75);\n      backdrop-filter: blur(4px);\n    }\n\n    .modal-content {\n      background: var(--bg-secondary);\n      border: 1px solid var(--border);\n      border-radius: 12px;\n      max-width: 900px;\n      width: 90%;\n      max-height: 85vh;\n      margin: 5vh auto;\n      display: flex;\n      flex-direction: column;\n      box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);\n      overflow: hidden;\n    }\n\n    .modal-header {\n      display: flex;\n      justify-content: space-between;\n      align-items: center;\n      padding: 1.25rem 1.5rem;\n      border-bottom: 1px solid var(--border);\n      background: rgba(15, 23, 42, 0.5);\n    }\n\n    .modal-header h3 {\n      font-family: \'Cinzel\', serif;\n      font-size: 1.25rem;\n      color: #fff;\n    }\n\n    .modal-close {\n      background: transparent;\n      border: none;\n      color: var(--text-muted);\n      font-size: 1.5rem;\n      cursor: pointer;\n      line-height: 1;\n    }\n    .modal-close:hover { color: #fff; }\n\n    .modal-tabs-bar {\n      display: flex;\n      background: rgba(15, 23, 42, 0.75);\n      border-bottom: 1px solid var(--border);\n      padding: 0 1rem;\n    }\n\n    .modal-tab-btn {\n      background: transparent;\n      border: none;\n      color: var(--text-muted);\n      padding: 0.75rem 1rem;\n      font-weight: 600;\n      font-size: 0.85rem;\n      cursor: pointer;\n      border-bottom: 2px solid transparent;\n      transition: all 0.2s;\n    }\n    .modal-tab-btn:hover { color: #fff; }\n    .modal-tab-btn.active {\n      color: var(--gold-primary);\n      border-bottom-color: var(--gold-primary);\n    }\n\n    .modal-body {\n      padding: 1.5rem;\n      overflow-y: auto;\n      flex: 1;\n    }\n\n    .transcription-box {\n      background: var(--bg-primary);\n      border: 1px solid var(--border);\n      border-radius: 8px;\n      padding: 1.25rem;\n      font-family: \'JetBrains Mono\', monospace;\n      font-size: 0.88rem;\n      line-height: 1.7;\n      white-space: pre-wrap;\n      color: #e2e8f0;\n    }\n\n    .swa-box {\n      background: rgba(245, 158, 11, 0.08);\n      border: 1px solid rgba(245, 158, 11, 0.25);\n      border-radius: 8px;\n      padding: 1.25rem;\n      margin-bottom: 1rem;\n    }\n\n    .swa-btn {\n      display: inline-flex;\n      align-items: center;\n      gap: 0.5rem;\n      background: var(--gold-primary);\n      color: #000;\n      font-weight: 700;\n      padding: 0.65rem 1.25rem;\n      border-radius: 6px;\n      text-decoration: none;\n      margin-top: 0.75rem;\n      transition: all 0.2s;\n    }\n    .swa-btn:hover {\n      background: #d97706;\n      transform: translateY(-1px);\n    }\n\n    .occs-table {\n      width: 100%;\n      border-collapse: collapse;\n      margin-top: 1rem;\n    }\n    .occs-table th, .occs-table td {\n      padding: 0.6rem 0.75rem;\n      border-bottom: 1px solid var(--border);\n      font-size: 0.85rem;\n    }\n    .occs-table th {\n      background: rgba(15, 23, 42, 0.5);\n      color: var(--text-muted);\n      text-align: left;\n    }\n\n    /* MONOGRAFIA I KARTY */\n    .monograph-content, .analytics-content {\n      max-width: 1000px;\n      margin: 0 auto;\n    }\n\n    .monograph-chapter, .analytic-card {\n      background: var(--card-bg);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      padding: 2rem;\n      margin-bottom: 2rem;\n    }\n\n    .analytic-card {\n      border-left: 4px solid var(--gold-primary);\n    }\n\n    .chapter-title, .card-title {\n      font-family: \'Cinzel\', serif;\n      font-size: 1.35rem;\n      color: var(--gold-primary);\n      margin-bottom: 1rem;\n      border-bottom: 1px solid rgba(245, 158, 11, 0.25);\n      padding-bottom: 0.5rem;\n    }\n\n    .chapter-subtitle {\n      font-family: \'Cinzel\', serif;\n      font-size: 1.1rem;\n      color: #e2e8f0;\n      margin: 1.5rem 0 0.75rem;\n    }\n\n    .monograph-content p, .analytics-content p {\n      color: #cbd5e1;\n      line-height: 1.8;\n      margin-bottom: 1rem;\n    }\n\n    @media (max-width: 768px) {\n      h1 { font-size: 1.6rem; }\n      .container { padding: 0.75rem; }\n      .tabs-nav { padding: 0.5rem; }\n      .tab-btn { font-size: 0.8rem; padding: 0.4rem 0.75rem; }\n      .controls-panel { flex-direction: column; }\n      .control-group { width: 100%; }\n      .pagination-bar { flex-direction: column; align-items: stretch; }\n    }\n  \n    /* UNIFIED MODAL SECTION & BUTTON STYLES */\n    .modal-section {\n      margin-bottom: 1.25rem;\n    }\n    .modal-section-title {\n      font-size: 0.75rem;\n      font-weight: 700;\n      text-transform: uppercase;\n      letter-spacing: 0.05em;\n      color: var(--gold-primary);\n      margin-bottom: 0.4rem;\n    }\n    .btn-copy-trans {\n      background: rgba(212, 175, 55, 0.1);\n      border: 1px solid rgba(212, 175, 55, 0.3);\n      color: var(--gold-primary);\n      padding: 0.35rem 0.75rem;\n      border-radius: 4px;\n      font-size: 0.8rem;\n      font-weight: 600;\n      cursor: pointer;\n      transition: all 0.2s;\n    }\n    .btn-copy-trans:hover {\n      background: var(--gold-primary);\n      color: #0f172a;\n    }\n\n\n    .btn {\n      background: var(--bg-tertiary);\n      color: #fff;\n      border: 1px solid var(--border);\n      padding: 0.6rem 1rem;\n      border-radius: 6px;\n      cursor: pointer;\n      font-weight: 600;\n      font-size: 0.85rem;\n      display: inline-flex;\n      align-items: center;\n      gap: 0.5rem;\n      transition: all 0.2s;\n    }\n    .btn:hover { background: #475569; }\n    .btn-gold {\n      background: rgba(245, 158, 11, 0.15);\n      border-color: rgba(245, 158, 11, 0.4);\n      color: var(--gold-primary);\n    }\n    .btn-gold:hover { background: rgba(245, 158, 11, 0.25); }\n    .filter-group {\n      display: flex;\n      flex-wrap: wrap;\n      gap: 0.75rem;\n      align-items: center;\n      width: 100%;\n    }\n\n  </style>\n'

monograph_html = '''        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział I: Kodykologia Księgi Wójtowskiej Nr 14 i otwarcie roku 1689 (skany 1–6)</h2>
          <div class="chapter-content">
            <p>Jednostka archiwalna o sygnaturze <strong>35/40/0/1/25</strong> (dawna sygnatura <strong>Nr 14</strong>, mikrofilm AP Lublin nr <code>110406</code> z <code>3 XI 1959 r.</code>, przygotowana do mikrofilmowania <code>13 IV 1959 r.</code>, wymiary <code>29 × 19 cm</code>, łącznie <code>179</code> skanów) nosi tytuł archiwalny <em>Promptuarium causarum et inscriptionum coram iudicio advocatali et scabinali</em> (1689–1690). Karta informacyjna (#3) odnotowuje strony puste niefilmowane (<code>51v, 52, 54v, 55v, 62</code>). Ozdobna karta tytułowa (#5) oraz uroczyste otwarcie roku sądowego <strong>1689</strong> z 10 I 1689 r. (#6, <code>fol. 1r</code>) wymieniają wójta i sędziego ordynaryjnego <strong>Walentego Floriana Janaszkiewicza</strong>, seniora ławników <strong>Pawła Słomkowskiego</strong> oraz ławników <strong>Stanisława Soleckiego</strong>, <strong>Stanisława Skurzkiewicza</strong>, <strong>Tomasza Paszkowicza</strong> i <strong>Stanisława Grymuzę</strong>.</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział II: Dekret budzyński Paszkowskiej, czynsze kościelne i procesy z początków 1689 r. (skany 7–12)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 1v–3v</code> (#7–#12, w tym dublet mikrofilmowy karty <code>fol. 1v</code> na skanach #7–#8) otwiera obszerny dekret kompromisarski z <strong>21 I 1689 r.</strong> w sporze sukcesyjnym <strong>Paszkowskiej</strong> (córki Kazimierza Paszkowskiego) przeciw <strong>Janowi Lisowi</strong> i <strong>Sado</strong> o ćwierć roli w Budzyniu po śp. Tomaszu i Serafinie Świdnikach, nawiązujący do zapisu z <code>1632 r.</code> (#7–#8). W kolejnych protokołach pojawiają się: rozliczenie długu <strong>Stanisława Skurzkiewicza</strong> wobec Żyda <strong>Majera Lejbowicza</strong> (#9), spory <strong>Jakuba Lisa</strong> o spadek po Kieliance i dwie świnie (#9), egzekucje czynszowe z instancji ks. <strong>Walentego Malaczewskiego</strong> (#10) oraz liczne skargi o pobicia (<strong>Ewa Rączkowa</strong>, <strong>Wawrzyniec Bieliński</strong>, <strong>Józef Soból</strong> z <strong>Tomaszem Feleyczykiem</strong>, #11–#12).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział III: Uroczysta Elekcja Magistratu Kraśnickiego i Cechmistrzów na rok 1689 (skany 13–14)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 4r–4v</code> (#13–#14) zapisano pełny protokół uroczystej elekcji całego magistratu kraśnickiego (<em>Electio Solennis Totius Magistratus Civilis Crasniensis</em>), odbytej <strong>7 II 1689 r.</strong> w domu starszego burmistrza <strong>Macieja Pilaszkiewicza</strong> w obecności komisarzy ordynata <strong>Marcina Zamoyskiego</strong> (kasztelana lwowskiego) — <strong>Jakuba Michała Łętowskiego</strong> i <strong>Franciszka Zaborowskiego</strong>. Rajcami rezydentami mianowano <strong>Szymona Kosińskiego</strong> i <strong>Jana Barankiewicza</strong>, rajcami <strong>Stanisława Grymuzę</strong> (zarazem skarbnika) i <strong>Grzegorza Guckiego</strong>, potwierdzono wójta <strong>Walentego Floriana Janaszkiewicza</strong>, wybrano ławników i egzekutorów oraz zatwierdzono 5 starszych cechowych (<em>Archimagni</em>): szewców (<strong>Stanisław Solecki</strong>), kuśnierzy (<strong>Tomasz Paszkowicz</strong>), kowali (<strong>Paweł Słomkowski</strong>), tkaczy (<strong>Stanisław Skurzkiewicz</strong>) i krawców (<strong>Stanisław Skubiewicz</strong>).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział IV: Głośne procesy o bójki w kościele i na ulicy oraz legat Macieja Turzyńskiego (skany 15–25)</h2>
          <div class="chapter-content">
            <p>Ostatnia sekwencja Partii 1 (<code>fol. 5r–10r</code>, 22 II – 16 III <strong>1689 r.</strong>) dokumentuje obdukcję szewca <strong>Tomasza Dudkowicza</strong> pobitego w łaźni przez <strong>Annę Łakowską</strong> (#15), wielowątkową inkwizycję (6 świadków) w bójce ulicznej między <strong>Jakubową Kukliną</strong> a <strong>Wojciechem Janaszkiewiczem</strong> (#17–#20), proces <strong>Marcina Kępy</strong> i jego córki <strong>Anny</strong> przeciw <strong>Stanisławowi Babiarczykowi</strong> za zniewagę w kościele (kara 2 grzywien i areszt na ratuszu, #20–#21), liczne wyroki dłużne z udziałem pisarza <strong>Franciszka Opalskiego</strong> i Żyda <strong>Majera Gołobka</strong> (#22–#24) oraz ugodę egzekutorów testamentu <strong>Macieja Turzyńskiego</strong> (<strong>Jana Barankiewicza</strong> i <strong>Pawła Słomkowskiego</strong>) z <strong>Szymonem Olędzkim</strong> z Olbięcina o spłatę legatu <code>40 zł</code> na bracką skrzynkę kościoła parafialnego (#25).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział V: Młynarze, spadek rajcy Smosnowskiego i kwit synagogi od Węglińskiego (skany 26–31)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 10v–13r</code> (21 III – 22 IV <strong>1689 r.</strong>) otwiera drastyczna obdukcja młynarza grobelnego <strong>Bartłomieja Witobka</strong> pobitego przez własnego syna <strong>Adama</strong> (#26). Zbiorcza kontumacja z 1 IV 1689 r. obejmuje 7 mieszczan pozwanych przez <strong>Stanisława Babrawskiego</strong> (#28), a obszerny dział spadkowy sukcesorów śp. rajcy <strong>Jakuba Smosnowskiego</strong> dokumentuje podział domu na Rynku i gruntów w Budzyniu między wdowę <strong>Marynę</strong> oraz zięciów <strong>Bartłomieja Półchłopka</strong>, <strong>Stanisława Bakałarczyka</strong> i <strong>Wojciecha Tokarczyka</strong> (#29). Wyjątkową wartość źródłową ma oblata kwitu z 1688 r. wystawionego w Rudce przez szlachcica <strong>Andrzeja Węglińskiego</strong> dla starszego synagogi <strong>Macieja Jozefowicza</strong> (#31).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział VI: Proces o zadanie czarów przeciw Katarzynie Borowikowej i wyderkafy bractwa (skany 32–38)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 13v–16v</code> (25 IV – 9 V <strong>1689 r.</strong>) rozegrał się głośny proces z oskarżenia <strong>Kazimierza Kosińskiego [Koszykowskiego?]</strong> przeciw <strong>Katarzynie i Maciejowi Borowikowym</strong> o zadanie czarów w podarku (#32–#35). Po wysłuchaniu pięciu świadków (m.in. <strong>Grzegorza Pęcławskiego</strong>, <strong>Jana Nolaka</strong> i <strong>Maryny Dąbkowej</strong>) sąd oczyścił Borowikową z zarzutu pod warunkiem przysięgi i nakazał zgodę sąsiedzką (#35). Równolegle burmistrz i skarbnik bractwa różańcowego <strong>Szymon Kosiński</strong> egzekwował zaległe czynsze wyderkafowe (#35, #37), kuśnierz <strong>Łukasz Moraz</strong> z Dzierzkowic procesował się z cechmistrzem <strong>Tomaszem Paszkowiczem</strong> o bójkę na jarmarku (#36–#38), a ks. <strong>Malachiasz Nichnowski</strong> pokwitował <strong>Jakuba Wardęgę</strong> z <code>25 zł</code> wyderkafu (#38).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział VII: Wyderkafy Konwentu, sprawa z Zakrzówka i transakcje byłego rajcy Nawrockiego (skany 39–45)</h2>
          <div class="chapter-content">
            <p>Skany #39–#45 (<code>fol. 17r–19v</code>, w tym dublet mikrofilmowy karty <code>fol. 18r</code> na #41–#42) ukazują zapis wyderkafu <code>25 zł</code> na dobrach ławnika <strong>Stanisława Skurzkiewicza</strong> na rzecz Konwentu Kraśnickiego (#39), kwitację córek śp. rajcy <strong>Jakuba Mroczkowskiego</strong> (#39), proces szlachetnego <strong>Krzysztofa Orzechowskiego</strong> i rajcy <strong>Grzegorza Guckiego</strong> przeciw <strong>Marcinowi Kłopotowi</strong> z Zakrzówka o bezprawne wycięcie drzewa na gonty (#41–#42) oraz dwie wielkie sprzedaże nieruchomości przez byłego rajcę <strong>Stanisława Nawrockiego</strong> na rzecz braci <strong>Macieja i Piotra Kępów</strong>: zagrody <em>Kaczmarskiej</em> za <code>160 zł</code> (#44) i <em>Kraczkowskiej</em> przy gościńcu sandomierskim za <code>500 zł</code> (#45).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział VIII: Bójka na jarmarku w Modliborzycach, spór graniczny i obligacja Taraszków (skany 46–50)</h2>
          <div class="chapter-content">
            <p>Ostatnia sekwencja Partii 2 (<code>fol. 20r–22r</code>, czerwiec <strong>1689 r.</strong>) zawiera barwną inkwizycję (6 świadków: <strong>Jakub Kaczka</strong>, <strong>Stanisław Baran</strong>, <strong>Stanisław Rzepka</strong>, <strong>Adam Porczyk</strong>, <strong>Sebastian Gąska</strong> i <strong>Stanisław Kowalik</strong>) o bójce wywołanej na jarmarku w Modliborzycach przed kramem <strong>Antoniego Chmielowskiego</strong> przez <strong>Szymona Łyżkę</strong> i braci <strong>Pikułów</strong> przeciw <strong>Stanisławowi Paciorkowi</strong> (#46–#48). Wpis z 20 VI 1689 r. dokumentuje zbiorowy proces <strong>Jakuba Lisa</strong> przeciw sześciu sąsiadom o zaoranie miedzy (#49), karę <code>2 zł</code> za zniewagę rajcy <strong>Szymona Kosińskiego</strong> (#50) oraz obligację na <code>30 zł</code> spisaną przez <strong>Stanisława Taraszka</strong> i jego żonę <strong>Katarzynę Jurkównę</strong> (#50).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział IX: Kwitacje lubelskie i ugoda spadkowa przyrodnich braci Wójcika i Nowaczków (skany 51–57)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 22v–25v</code> (lipiec <strong>1689 r.</strong>) otwiera kwitacja mieszczanina lubelskiego <strong>Stanisława Grzebieniowicza</strong> i jego żony <strong>Agnieszki</strong> (wdowy po <strong>Marcinie Łazowskim</strong>) (#51). Z 6 VII 1689 r. pochodzi potrójna ugoda spadkowa po zmarłej <strong>Katarzynie Kobyłowej</strong>, w ramach której bracia przyrodni <strong>Tomasz Wójcik</strong>, <strong>Jan Nowaczek</strong> i <strong>Jakub Nowaczek</strong> wzajemnie pokwitowali się z domu, chałupki i ról (#55–#56). Równolegle toczyły się spory majątkowe rodziny <strong>Wardęgów</strong> (#53, #56–#57), wyrok przeciw <strong>Szymonowi Krągowskiemu</strong> i <strong>Pawłowi Ziomeczkowi</strong> o spasienie zboża (#54) oraz sprawa <strong>Szymona Turka</strong> i <strong>Agnieszki Jurkówny</strong> przeciw <strong>Stanisławowi Taraszkowi</strong> (#57).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział X: Śledztwo budzyńskie Jana Sado, bójka z Żydem Rubinkiem i rektor szkoły (skany 58–65)</h2>
          <div class="chapter-content">
            <p>Skany #58–#65 (<code>fol. 26r–28v</code>, w tym dublety mikrofilmowe kart <code>fol. 26r</code> na #58–#59 i <code>fol. 28r</code> na #63–#64) ukazują wyrok w sprawie spadkowej sukcesorów <strong>Tomasza Lionika</strong> (#58–#59), szczegółowe śledztwo w sprawie zgubienia pieniędzy w drodze z Budzynia przez <strong>Jana Sado</strong> (zeznania <strong>Krzysztofa Sado</strong> i <strong>Stanisława Skubika</strong>, #60), obdukcję ran <strong>Szymona Paszyki</strong> (#61), bójkę <strong>Marcina Rymarczyka</strong> z Żydem <strong>Rubinkiem</strong> o jęczmień (#63–#64) oraz bezcenną wzmiankę z 29 VII 1689 r. o rektorze szkoły <strong>Wojciechu Bernatowiczu</strong> dochodzącym <code>13 zł</code> za dzwonne od <strong>Śmigłowej</strong> i zbiorowym procesie włodarzza ze Stróży <strong>Jana Badzika</strong> przeciw mieszczanom kraśnickim (#65).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XI: Obdukcje z sierpnia 1689 r., proces szlachcica z Radomyśla i kontumacje (skany 66–70)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 29r–31r</code> (sierpień–wrzesień <strong>1689 r.</strong>) odnotowano obdukcje ran <strong>Mateusza Siwca</strong> pobitego przez <strong>Jana Koszyka</strong> z Budzynia oraz <strong>Macieja Lotta alias Koszyka</strong> (#66), sprawę wdowy <strong>Elżbiety Łyskówny</strong> z Batorza przeciw Żydowi <strong>Szmulowi Lejbowiczowi</strong> wraz z niewypełnionym nagłówkiem testamentu <strong>Stanisława Błaucza</strong> (#67), proces Żyda <strong>Erszka Lejbowicza</strong> przeciw szlachcicowi <strong>Taborowi</strong> z Radomyśla o kradzież koni (#68), manifestację szlachcica <strong>Pawła Morawskiego</strong> z żoną <strong>Katarzyną Dudekówną</strong> (#69) oraz dekret na <code>24 zł</code> między <strong>Jakubem Rymarczykowiczem</strong> a <strong>Marcinem Szymanowczykiem</strong> (#69–#70).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XII: Jesienne burdy jarmarczne, pojedynek szlachecki i napaść na rajcę Guckiego (skany 71–75)</h2>
          <div class="chapter-content">
            <p>Ostatnia sekwencja Partii 3 (<code>fol. 31v–33v</code>, koniec września – 7 X <strong>1689 r.</strong>) przynosi serię gwałtownych zajść z okresu jarmarków św. Michała i św. Franciszka: zeznania w sprawie <strong>Pezyka</strong> z <strong>Kępą</strong> (#71–#72), spór seniora ławników <strong>Pawła Słomkowskiego</strong> z <strong>Mateuszem Lisiem</strong> o łąkę (#72), wzajemne obdukcje szewca <strong>Sebastiana Dudkowicza</strong> i Żyda <strong>Lewka</strong> pobitych w gospodzie (#73), manifestację szlachcica <strong>Wolskiego</strong> przeciw szlachcicowi <strong>Aleksandrowi Trzcieńskiemu</strong> o zranienie szablą na jarmarku (#74), obdukcję <strong>Stanisława Deraka</strong> (#74) oraz dramatyczną protestację rajcy <strong>Grzegorza Guckiego</strong> ciężko pobitego na ulicy przez urodzonego <strong>Jana Błędowskiego</strong> (#75).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XIII: Wojna przedmiejska Deraka z Jesionkiem i Kępy z Pezykiem (skany 76–82)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 34r–37r</code> (7–13 X <strong>1689 r.</strong>) dokumentują serię powiązanych ze sobą sporów sąsiedzkich i obdukcji na przedmieściu: procesy <strong>Stanisława Deraka</strong> z <strong>Andrzejem Jaskowiczem / Jesionkiem</strong> o bójkę i zajście w ogrodzie (#76, #80), zeznania w sporze <strong>Macieja Kępy</strong> i <strong>Kępianki</strong> z <strong>Adamem Pezykiem</strong> oraz sprawę <strong>Macieja Łyspiaka</strong> przeciw <strong>Tomaszowi Pezykowi</strong> i <strong>Tomaszowi Bębikowi</strong> (#76–#77, #82), obdukcję ran <strong>Jana Grymużka</strong> po zajściu z udziałem szlachcica <strong>Krzysztofa Zamoyskiego</strong> (#78), a także protestację ławnika przysięgłego <strong>Franciszka Szwedzica</strong> (#82) oraz wyrok w sprawie rajcy <strong>Grzegorza Guckiego</strong> przeciw <strong>Janowi Tkaczykowi</strong> (#81).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XIV: Sprzedaż zagrody Lubiechowskiej, dublet mikrofilmowy i bójka w niedzielny wieczór (skany 83–87)</h2>
          <div class="chapter-content">
            <p>Pod datą 13 X <strong>1689 r.</strong> (<code>fol. 37v</code>) wpisano uroczystą rezygnację i sprzedaż zagrody zwanej <em>Lubiechowska</em> za kwotę <code>150 zł</code> przez wdowę <strong>Jadwigę Buśkową</strong> na rzecz rajcy <strong>Stanisława Grymuzy</strong> i jego żony <strong>Zofii</strong>; z przyczyn technicznych mikrofilm zawiera dwie klatki tej samej karty (#83–#84). Kolejne dni (14–17 X <strong>1689 r.</strong>, <code>fol. 38r–39r</code>) przynoszą przysięgę <strong>Nogajowej</strong> w sprawie przeciw <strong>Maciejowi Kłodzie</strong> (#85), zeznania świadków w sprawie nocnej bójki w domu i na ulicy między <strong>Janem Grymużkiem</strong> a <strong>Krzysztofem Zamoyskim</strong> (#86–#87) oraz spór sąsiedzki <strong>Jadwigi Butczyny</strong> z udziałem <strong>Barbary Kępianki</strong> (#87).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XV: Pożar po jarmarku w Urzędowie, bójka Bębika ze Skatką i jesienne kontumacje (skany 88–94)</h2>
          <div class="chapter-content">
            <p>Sesje z 21–31 X <strong>1689 r.</strong> (<code>fol. 39v–42v</code>) otwierają zeznania na instancję <strong>Siennickiego</strong> w sprawie nocnego pożaru i zamieszania po jarmarku w Urzędowie (#88). Wiele miejsca zajmuje gwałtowny spór <strong>Tomasza Bębika</strong> z <strong>Wojciechem Skatką</strong> (zeznanie <strong>Wojciecha Biegaja</strong> o napaści i wyrok zaoczny przeciw Skatce, #89, #91–#92), dalsze dekrety w wojnie <strong>Jesionka</strong> z <strong>Derakiem</strong> (#90, #92), sprawa <strong>Mużyka</strong> z <strong>Wojciechem Kudrelikiem</strong> o <code>15 gr</code> (#93), obdukcje ran oraz pozew Żyda <strong>Joachyma</strong> przeciw <strong>Michałowi Piotrowskiemu</strong> o <code>17 zł</code> z targu i kontumacja syna <strong>Tomasza Starobrata</strong> (#94).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XVI: Obdukcja wdowy Pietruszkowej i remissa z Wilkołaza o kradzież 285 zł (skany 95–100)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 43r–45v</code> (2–18 XI <strong>1689 r.</strong>) odnotowano obdukcję ran wdowy <strong>Zofii</strong> po śp. <strong>Marcinie Pietruszce</strong> (#95), rozliczenia majątkowe <strong>Marcina Kiermaszka</strong> z <strong>Janem Nowaczkiem</strong> o woły po matce (#96), spór <strong>Jana Malowskiego</strong> z <strong>Jakubem Wardęgą</strong> o <code>9 zł</code> pożyczki (#97, #99) oraz wyjątkowo obszerny protokół sprawy kryminalno-cywilnej przekazanej (<em>remissa</em>) z Wilkołaza przez administratora dóbr <strong>Stanisława Kazimierza Baranowskiego</strong>: pracowity <strong>Stanisław Latas</strong> oskarżył swego byłego parobka <strong>Jana Sernika [Serwinka?]</strong> o kradzież <code>285 zł</code> (#98). Partię 4 zamykają kontumacja <strong>Wojciecha Kuleczki</strong> z instancji Żyda <strong>Abraama</strong> o <code>3 zł</code> (#99) oraz protestacja wdowy <strong>Maryny Krzcińskiej (Kraszyńskiej)</strong> o pobicie na progu domu (#100).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XVII: Proces o świnię Tkaczyka z Bakalarczykiem, obdukcja z Głębocznicy i długi szpitalne (skany 101–108)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 46r–49v</code> (18 XI – 9 XII <strong>1689 r.</strong>) otwierają dalsze relacje pilności (<em>diligentia</em>) parobka <strong>Jana Serminka</strong> z Wilkołaza przeciw <strong>Stanisławowi Latasowi</strong> w obecności świadków z Wilkołaza (#102, #106), spór <strong>Jana Knotka</strong> z <strong>Janem Kłodą</strong> i <strong>Tomaszem Jagiełkiem</strong> o spasienie siana (#101, #104), a przede wszystkim wielosesyjny proces <strong>Stanisława Bakalarczyka</strong> z <strong>Janem Tkaczykiem</strong> o zginioną świnię z zeznaniami <strong>Szymona Urzęda</strong> i <strong>Pawła Nowaczka</strong> (#103–#105, #107–#108). Zapisano także obdukcję ran małoletniego <strong>Józefa Wilczka</strong>, syna młynarza <strong>Bartłomieja Wilczka</strong> z Głębocznicy (#105), proces <strong>Prowizorów Szpitala Św. Ducha</strong> przeciw <strong>Stefanowi</strong> i <strong>Stanisławowi Mroźnym [Mrocha?]</strong> o zaległe czynsze szpitalne (#106) oraz wyrok na <code>10 zł</code> w sprawie <strong>Anny Kochanowej</strong> przeciw <strong>Janowi Rycerzowi</strong> (#108–#109).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XVIII: Spór o przedawnienie 120 zł Łopatki z Zasą oraz ugoda cechów szewskich Janowa i Kraśnika (skany 109–115)</h2>
          <div class="chapter-content">
            <p>Sesje z 12–16 XII <strong>1689 r.</strong> (<code>fol. 50r–53r</code>) przynoszą wzajemne obdukcje <strong>Wojciecha Nogaja</strong> i <strong>Sebastiana Szynkarza</strong> (#109), relację z zajścia przy piwie w domu <strong>Sebastiana Szpilli</strong> (#110) oraz wyjątkowy wywód prawny o przedawnieniu (<em>praescriptio</em>) według prawa magdeburskiego w procesie <strong>Sebastiana Łopatki</strong> (syna śp. <strong>Stefana Łopatki</strong>) przeciw <strong>Wojciechowi Zasie</strong> o dawny dług <code>120 zł</code> (#112–#113). Szczególne znaczenie gospodarcze ma uroczysta manifestacja i obustronna ugoda (<em>Complanatio</em>) zawarta między cechem szewskim miasta <strong>Janowa</strong> (cechmistrz <strong>Marcin Łapilla</strong>, <strong>Jan Grymuza</strong>) a cechem szewskim miasta <strong>Kraśnika</strong> (cechmistrzowie <strong>Paweł Srok</strong>, <strong>Stanisław Błech</strong>, starszy cechu <strong>Marcin Krzyżewski</strong>) gwarantująca wzajemną wolność sprzedaży obuwia na jarmarkach obu miast (#114–#115).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XIX: Elekcja Magistratu 1690 r. i początek procesu o bójkę na weselu Macieja Siwca (skany 116–120)</h2>
          <div class="chapter-content">
            <p>Rok sądowy <strong>1690</strong> otwiera uroczysta <em>Electio Solennis et Laudabilis Magistratus</em> z 11 I <strong>1690 r.</strong> (<code>fol. 54r</code>, #116) odbyta w domu rajcy <strong>Szymona Rosińskiego</strong> z ramienia kasztelanowej kijowskiej <strong>Doroty z Leszkowa Zamoyskiej</strong> przez komisarza <strong>Stanisława Koszkowskiego</strong> i administratora <strong>Jakuba Michała Łobowskiego</strong>: rajcami wybrano <strong>Szymona Rosińskiego</strong>, <strong>Grzegorza Guckiego</strong>, <strong>Pawła Słomkowskiego</strong> i <strong>Stanisława Grymuzę</strong>, wójtem pozostał <strong>Walenty Florian Janaszkiewicz</strong>, a ławnikami <strong>Stanisław Solecki</strong>, <strong>Stanisław Szyrkiewicz</strong>, <strong>Tomasz Łukomski</strong> i <strong>Adam Potocki</strong>. Kolejne karty przynoszą obdukcję <strong>Jana Mrokomiera</strong> pobitego przez <strong>Tomasza Maślonkę</strong> (#118), nagłówek sprzedaży ogrodu za <code>100 zł</code> przez <strong>Aleksandra Mautenberka</strong> (#119) oraz uwięzienie <strong>Jana Tkacza</strong> i pierwsze zeznania (<strong>Paweł Madej</strong>, <strong>Szymon Nowak</strong>, <strong>Jakub Wójcik</strong>) o głośnej bójce na weselu syna <strong>Macieja Siwca</strong> (#117, #120).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XX: Ugoda weselna Tkacza z Rymarczykiem, długi żydowskie i sprzedaż roli Dukietki (skany 121–125)</h2>
          <div class="chapter-content">
            <p>Na kartach <code>fol. 57r–59r</code> (15–20 II <strong>1690 r.</strong>) przesłuchano świadków strony przeciwnej (<strong>Andrzej Jesionek</strong>, <strong>Jan Tkaczyk</strong>, <strong>Regina Staszkówna</strong>, <strong>Tomasz Różyk</strong>) w sprawie bójki weselnej, zakończonej ostatecznie dobrowolną ugodą sądową (<em>complanatio</em>) między <strong>Janem Tkaczem</strong> a <strong>Maciejem Rymarczykiem</strong> 20 II <strong>1690 r.</strong> (#121–#123). Odnotowano także serię spraw kredytowych i kontumacji z powództwa Żydów <strong>Wigdora</strong> i <strong>Judki Szłomowicza</strong> przeciw <strong>Tomaszowi Rzędkowskiemu</strong>, <strong>Stefanowi Malczewczykowi</strong> i <strong>Wojciechowi Grąbkowskiemu</strong> (#124) oraz uroczystą rezygnację części roli na Przedmieściu Kraśnickim przez <strong>Wawrzyńca Dukietkę</strong> i jego żonę <strong>Barbarę [Mariannę?]</strong> na rzecz <strong>Tomasza Różyka</strong> za <code>70 zł</code> z zastrzeżeniem dożywotniego mieszkania (#125).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXI: Cesja Kłopotowej, arendarz Knotek i protestacja wójta z Budzynia (skany 126–131)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 59v–62v</code> (22 II – 30 III <strong>1690 r.</strong>) rozpoczynają się cesją połowy roli przez <strong>Ewę Kłopotową</strong> z córkami <strong>Maryną</strong> i <strong>Anną Kałabuchową</strong> na rzecz zięcia <strong>Macieja Skowacza</strong> za <code>45 zł</code> (#126). Następnie sąd rozpatruje spór kupca janowskiego <strong>Franciszka Mierzwińskiego</strong> z <strong>Janem Bębikiem</strong> (#127), proces ks. <strong>Stanisława Kępskiego</strong> prepozyta Szpitala Św. Ducha przeciw arendarzowi miejskiemu <strong>Janowi Knotkowi</strong> o zaległe czynsze (#128), głośną protestację wójta gromadzkiego z Budzynia <strong>Szymona Sado</strong> i jego zięcia <strong>Szymona Krochyny</strong> przeciw <strong>Józefowi Robakowi</strong> i <strong>Maciejowi Młynarczykowi</strong> (#129), sprawę <strong>Anny Mudzyny</strong> z <strong>Grzegorzem Knapikiem</strong> z Pasieki (#130–#131) oraz zapis testamentowy śp. <strong>Katarzyny Bobli</strong> na rzecz <strong>Bractwa Różańca Świętego</strong> (#131).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXII: Wielki Sąd Gajony z kwietnia 1690 r., niwy Nawrockiego i gość z Węgier (skany 132–138)</h2>
          <div class="chapter-content">
            <p>Na posiedzeniu Wielkiego Sądu Gajonego Wyłożonego (<em>Iudicium Expositum Magnum Bannitum</em>, 7 IV <strong>1690 r.</strong>) pod przewodnictwem wójta <strong>Walentego Floriana Janaszkiewicza</strong> przesłuchano świadków (<strong>Jakub Kosik</strong>, <strong>Andrzej Jesionek</strong>) w sprawie napaści <strong>Józefa Robaka</strong> na wójta <strong>Szymona Sado</strong> (#132–#133), przyjęto przysięgę <strong>Zofii Mudzyny</strong> na <code>4 zł</code> przeciw <strong>Grzegorzowi Knapikowi</strong> z Pasieki (#133–#134) oraz rozstrzygnięto leśny spór <strong>Tomasza Bębika</strong> ze <strong>Stanisławem Sochwatą</strong> (#134–#135). W kolejnych wpisach dawny rajca <strong>Stanisław Nawrocki</strong> sprzedał dwie niwy na Podlesiu <strong>Stefanowi i Agnieszce Kwasowiczom</strong> za <code>250 zł</code> (#136), ławnicy spisali obdukcję ran Żyda cyrulika <strong>Moszka</strong> pobitego przez syna starego <strong>Wydora</strong>, a <strong>Marcin Piekarski</strong> złożył protestację przeciw <strong>Iwanowi Węgrowi</strong> z Królestwa Węgierskiego o pobicie w gościnie (#137).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXIII: Inwestycje rajcy Guckiego, wyderkaf Grymużka i dział Piotrowczyków (skany 139–145)</h2>
          <div class="chapter-content">
            <p>Kwiecień <strong>1690 r.</strong> (<code>fol. 66v–69v</code>) obfitował w transakcje gruntowe i rozliczenia rodzinne: <strong>Jan Chudzik</strong> sprzedał ogród <strong>Kazimierzowi i Katarzynie Łozińskim</strong> za <code>30 zł</code> (#139), <strong>Stanisław Pożek</strong> sprzedał łan <em>Bojarski</em> na Podlesiu rajcy <strong>Grzegorzowi Guckiemu</strong> za <code>90 zł</code> (#140–#141), a tenże rajca zakupił jeszcze łąkę na Łokicinie od <strong>Szymona Starobratcika</strong> za <code>24 zł</code> (#144). Równolegle <strong>Jan Grymużek</strong> (syn śp. ławnika <strong>Jana Grymuzy</strong>, w asystencji stryja rajcy <strong>Stanisława Grymuzy</strong>) sprzedał grunt przy Fortce Lubelskiej za <code>20 zł</code> (#141) i uznał dług <code>260 zł</code> na wyderkaf szpitalny wobec <strong>Grzegorza Guckiego</strong> (#142–#143), a <strong>Anna Piotrowczykowa</strong> (obecnie żona <strong>Szymona Krzyżewskiego</strong>) skwitowała szwagra <strong>Michała Piotrowczyka</strong> z działu spadkowego na <code>60 zł</code> (#143–#144).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXIV: Sługa szlachecki Gromski, wyderkaf konwentu i procesy spadkowe z maja 1690 r. (skany 146–150)</h2>
          <div class="chapter-content">
            <p>Majowe sesje z <strong>1690 r.</strong> (<code>fol. 70r–72r</code>) przynoszą obdukcję ran chłopca służebnego <strong>Kazimierza Maślanczyka</strong> pobitego szablą przez szlachetnego <strong>Józefa Gromskiego</strong> sługę pana <strong>Gałczyńskiego</strong> (zgłoszoną przez wdowę po rajcy <strong>Marynę Orowiczównę</strong>, #146–#148), proces ks. <strong>Jana Rudnickiego</strong> promotora Bractwa Różańca Świętego i prokuratora Konwentu Kraśnickiego przeciw <strong>Karolowi Mrożowskiemu</strong> o <code>35 zł</code> wyderkafu (#147), submisję wdowy <strong>Katarzyny Wygnanowskiej</strong> (#148) oraz dwa duże procesy rodzinno-spadkowe: <strong>Macieja Kępki</strong> przeciw szwagrowi <strong>Adamowi Bębikowi</strong> i jego córkom o grunt na Podlesiu po śp. <strong>Jadwidze Kępiance</strong> (zasądzono <code>30 zł</code> spłaty, #149–#150) oraz <strong>Sebastiana Łopatki</strong> przeciw siostrze <strong>Mariannie Siwcowej</strong> o <code>30 zł</code> (#150).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXV: Dragoni kasztelana krakowskiego Andrzeja Potockiego i wyrok pod pręgierzem (skany 151–161)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 72v–77r</code> (29 V – 19 VI <strong>1690 r.</strong>) otwiera niezwykły zapis wojskowy: kapitan <strong>Stanisław Dąbrowski</strong> z regimentu dragońskiego kasztelana krakowskiego <strong>Andrzeja Potockiego</strong> zgłosił obdukcję ran żołnierza <strong>Jana Wiśniowskiego</strong> pobitego w gospodzie przez towarzyszy spod chorągwi pana <strong>Sieniawskiego</strong> (<strong>Marcina Korzeniowskiego</strong> i <strong>Marcina Koslińskiego</strong>, #151, #153; skan #152 jest drugim dubletem mikrofilmowym). W czerwcu sąd rozpatrzył skargę ubogiej <strong>Zofii Maroszkowej</strong> przeciw rajcy <strong>Stanisławowi Nawrockiemu</strong> i jego żonie <strong>Annie</strong> o <code>20 zł</code> (ostatecznie uwolnionych od przysięgi, #157–#158, #160) oraz wydał surowy wyrok kryminalny w sprawie o cudzołóstwo przeciw <strong>Jadwidze Gmiełowej</strong> i <strong>Krzysztofowi Zarzyckiemu</strong>: skazanie na chłostę pod pręgierzem i wygnanie z miasta (<em>banitio</em>), po czym <strong>Krzysztof Zarzycki</strong> złożył 16 VI <strong>1690 r.</strong> uroczystą przysięgę banity (#154, #159, #161).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXVI: Spadki Jasieńców i Bębików, dobra Konwentu oraz pozew przedmieszczan (skany 162–171)</h2>
          <div class="chapter-content">
            <p>W drugiej połowie czerwca <strong>1690 r.</strong> (<code>fol. 77v–82r</code>) sąd rozstrzygnął proces o trzecią część roli <em>Jasieńcowskiej</em> na rzecz <strong>Marianny Jasieńczówny</strong> przeciw <strong>Wojciechowi Dubajowi</strong> i <strong>Janowi Jasieńcowi</strong> (#162–#163, #168), sfinalizował ugodę rodzinną <strong>Adama Bębika</strong> z córkami <strong>Marianną Łukaszczykową</strong> i <strong>Anną Bębikówną</strong> oraz wujem <strong>Maciejem Kępką</strong> na <code>60 zł</code> (#163–#165), a połączony urząd radziecko-wójtowski (23 VI) zatwierdził sprzedaż roli <em>Szpakówki</em> przez przeora <strong>Stanisława Kobierskiego</strong> i ks. <strong>Jana Rudnickiego</strong> dla <strong>Tomasza Bębika</strong> za <code>20 zł</code> (#165) oraz wznowienie zapisu <code>200 zł</code> na <em>Niwce Kałmachowskiej</em> dla Konwentu (#167). Odnotowano także zbiorowy proces <strong>Magdaleny Janaszkiewiczowej</strong> i rajcy <strong>Pawła Słomkowskiego</strong> przeciw gromadzie przedmieszczan (#169), dział spadkowy dzieci śp. <strong>Jana Jasiołka</strong> (#170) oraz obrót wyderkafem <code>50 zł</code> <strong>Szpitala Św. Ducha</strong> (#171–#172).</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXVII: Protestacja przeciw Synagodze, obdukcje sierpniowe i plaga szarańczy z 19 VIII 1690 r. (skany 172–175)</h2>
          <div class="chapter-content">
            <p>Karty <code>fol. 82v–84r</code> (28 VII – 19 VIII <strong>1690 r.</strong>) dokumentują wizję szkód i obdukcję chłopca <strong>Jakuba Maryniaka</strong> zgłoszoną przez <strong>Tomasza Kopytkę</strong> przeciw <strong>Janowi Skarbowiczowi</strong> (#172–#173), niewypełniony nagłówek rzadkiego sporu Żyda <strong>Sendera</strong> przeciwko <strong>Synagodze Żydów Kraśnickich</strong> (1 VIII, #173), trzy obdukcje ran jednego dnia (<strong>Agnieszki Derakowej</strong> z córką <strong>Anną</strong>, <strong>Macieja Kałki</strong> i <strong>Łukasza Kilianka</strong>, #174) oraz końcową część testamentu z legatami na rolę <em>Kuśnierzówkę</em> (<code>200 zł</code>) i <code>10 zł</code> dla Szpitala (#175). Szczególną wartość kronikarską ma wpis na dole <code>fol. 84r</code> (#175) opisujący naocznie <strong>wielką plagę szarańczy</strong>, która 19 VIII <strong>1690 r.</strong> jak największa chmura ciągnęła przez dwa dni nad Kraśnikiem aż za Wisłę, czyniąc ogromne szkody w zbożu.</p>
          </div>
        </article>
        <article class="monograph-chapter">
          <h2 class="chapter-title">Rozdział XXVIII: Ostatnie sesje września 1690 r., proces o tymfa oraz synteza całości woluminu Nr 14 (skany 176–179)</h2>
          <div class="chapter-content">
            <p>Księgę zamykają sesje z sierpnia i września <strong>1690 r.</strong> (<code>fol. 84v–85v</code>, #176–#178): proces <strong>Tomasza Piaseckiego</strong> przeciw <strong>Janowi Bębikowi</strong> o znalezionego na stole tymfa z zeznaniami <strong>Anny Marcinkowskiej [Bańki?]</strong> i <strong>Macieja Łojkowskiego</strong> (#176–#178), dług <code>12 zł</code> Żyda <strong>Jakuba Aronowicza</strong> (#176), kontumacja Żyda <strong>Mosiego Kopłowicza</strong> (#177), sprawa <strong>Zofii Mudzyny</strong> z <strong>Maciejem Pionikiem</strong> o śliwki oraz ostatni wpis o nieposzanowaniu matki <strong>Bębikowej</strong> (#178), po czym następuje metryka końcowa mikrofilmu nr <code>110406</code> z 3 XI <strong>1959 r.</strong> (#179). <strong>Synteza całości (179/179 skanów, 763 profile)</strong>: <em>Promptuarium Causarum</em> z lat <strong>1689–1690</strong> (wójt <strong>Walenty Florian Janaszkiewicz</strong>, rajcy <strong>Szymon Rosiński</strong>, <strong>Grzegorz Gucki</strong>, <strong>Paweł Słomkowski</strong>, <strong>Stanisław Grymuza</strong>) stanowi pełny obraz sądownictwa cywilnego i kryminalnego Kraśnika, relacji z Konwentem i Szpitalem Św. Ducha, współpracy cechowej z Janowem, obecności wojsk koronnych oraz codziennego życia przedmieść (Budzyń, Podlesie, Piaski) i okolicznych wsi (Wilkołaz, Suchynia, Pasieka, Głębocznica).</p>
          </div>
        </article>'''

analytics_html = '''        <article class="analytic-card">
          <h2 class="card-title">📖 1. Metryki mikrofilmu 110406 i otwarcie Promptuarium z 1689 r. (#1–#6)</h2>
          <div class="card-content">
            <p>Księga <strong>35/40/0/1/25</strong> (dawna sygn. <code>Nr 14</code>, format <code>29 × 19 cm</code>, <code>179</code> skanów) otwiera się uroczystym nagłówkiem <em>Novus Annus Domini 1689</em> pod przewodnictwem wójta <strong>Walentego Floriana Janaszkiewicza</strong> (#5–#6). Karta informacyjna (#3) precyzyjnie wymienia strony puste niefilmowane.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🏡 2. Spór o rolę budzyńską po Świdnikach z nawiązaniem do 1632 r. (#7–#8)</h2>
          <div class="card-content">
            <p>Dekret kompromisarski z <strong>21 I 1689 r.</strong> (#7, zdublowany fotograficznie na #8) rozstrzyga wieloletni spór spadkowy <strong>Paszkowskiej</strong> z <strong>Janem Lisem</strong> i <strong>Sado</strong> o ćwierć roli w Budzyniu, przywołując zapisy sięgające roku <code>1632</code>.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🏛️ 3. Pełny skład magistratu i 5 cechmistrzów z elekcji 7 II 1689 r. (#13–#14)</h2>
          <div class="card-content">
            <p>Protokół elekcji zwołanej przez komisarzy ordynata <strong>Marcina Zamoyskiego</strong> w domu <strong>Macieja Pilaszkiewicza</strong> ukazuje pełną strukturę władz miejskich i pięciu starszych cechowych (szewców, kuśnierzy, kowali, tkaczy i krawców) w Kraśniku w 1689 r.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⚖️ 4. Życie obyczajowe, sąsiedzkie inkwizycje i legat kościelny z Olbięcina (#15–#25)</h2>
          <div class="card-content">
            <p>Akta z lutego i marca 1689 r. rejestrują bogaty materiał społeczny: od obdukcji w łaźni (#15) i bójki z udziałem 6 świadków (#17–#18), przez karę aresztu za awanturę w kościele (#21), po spłatę legatu <code>40 zł</code> przez <strong>Szymona Olędzkiego</strong> z Olbięcina (#25).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🏠 5. Dział spadkowy rajcy Jakuba Smosnowskiego i kwit synagogi (#29, #31)</h2>
          <div class="card-content">
            <p>Inwentarz spadkowy po rajcy <strong>Jakubie Smosnowskim</strong> (#29) opisuje podział domu przy Rynku i ról w Budzyniu, a oblata kwitu szlachcica <strong>Andrzeja Węglińskiego</strong> z Rudki (#31) dokumentuje rozliczenia prowizyjne kahału kraśnickiego.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🕯️ 6. Uniewinniający wyrok w procesie o zadanie czarów (#32–#35)</h2>
          <div class="card-content">
            <p>Po wysłuchaniu <code>5 świadków</code> w sprawie <strong>Kazimierza Kosińskiego</strong> przeciw <strong>Katarzynie Borowikowej</strong> sąd miejski uwolnił oskarżoną od zarzutu czarów pod przysięgą oczyszczającą (#35).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">💰 7. Transakcje byłego rajcy Nawrockiego na kwotę 660 zł (#44–#45)</h2>
          <div class="card-content">
            <p>Jednego dnia (<strong>8 VI 1689 r.</strong>) były rajca <strong>Stanisław Nawrocki</strong> sprzedał przedmieszczanom <strong>Maciejowi i Piotrowi Kępom</strong> dwie zagrody przy gościńcu sandomierskim za <code>160 zł</code> oraz <code>500 zł</code>.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⚔️ 8. Awantura na jarmarku w Modliborzycach i spór o drogę (#46–#50)</h2>
          <div class="card-content">
            <p>Zeznania <code>6 świadków</code> z okolicznych wsi odtwarzają bójkę na jarmarku w Modliborzycach (#46–#48), a skarga <strong>Jakuba Lisa</strong> przeciw sześciu sąsiadom ukazuje lokalne spory o zaorane miedze (#49).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🤝 9. Potrójna ugoda spadkowa Wójcika i braci Nowaczków (#55–#56)</h2>
          <div class="card-content">
            <p>Przyrodni bracia <strong>Tomasz Wójcik</strong>, <strong>Jan Nowaczek</strong> i <strong>Jakub Nowaczek</strong> wzajemnie pokwitowali się przed urzędem wójtowskim ze spadku po matce <strong>Katarzynie Kobyłowej</strong> (#55–#56).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🎓 10. Rektor szkoły Wojciech Bernatowicz i gromada ze Stróży (#65)</h2>
          <div class="card-content">
            <p>Sesja z <strong>29 VII 1689 r.</strong> dokumentuje roszczenie rektora szkoły <strong>Wojciecha Bernatowicza</strong> o <code>13 zł</code> za dzwonne oraz zbiorowy pozew włodarzza <strong>Jana Badzika</strong> ze Stróży przeciw mieszczanom kraśnickim (#65).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🐎 11. Proces Żyda Erszka ze szlachcicem z Radomyśla i kontumacje (#68–#70)</h2>
          <div class="card-content">
            <p>Niewierny <strong>Erszko Lejbowicz</strong> pozwał przed sąd miejski szlachcica <strong>Tabora z Radomyśla</strong> o kradzież koni (#68), a seria kontumacji Żyda <strong>Wydora</strong> objęła kilku zadłużonych mieszczan (#69–#70).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⚔️ 12. Pojedynek szlachecki na jarmarku i pobicie rajcy Guckiego (#73–#75)</h2>
          <div class="card-content">
            <p>Akta z początku października <strong>1689 r.</strong> odnotowują zranienie szablą szlachcica <strong>Wolskiego</strong> przez <strong>Aleksandra Trzcieńskiego</strong> (#74) oraz ciężkie pobicie rajcy <strong>Grzegorza Guckiego</strong> przez <strong>Jana Błędowskiego</strong> (#75).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⚔️ 13. Konflikty przedmiejskie: Derak–Jesionek i Kępa–Pezyk (#76–#82)</h2>
          <div class="card-content">
            <p>W październiku <strong>1689 r.</strong> przed sądem wójtowskim toczyła się wielowątkowa seria spraw o pobicia w ogrodach i na drogach między <strong>Stanisławem Derakiem</strong> a <strong>Andrzejem Jesionkiem (Jaskowiczem)</strong> oraz między rodziną <strong>Kępów</strong> i <strong>Łyspiakiem</strong> a <strong>Pezykami</strong> i <strong>Bębikami</strong>.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🏡 14. Zagroda Lubiechowska za 150 zł i dublet fol. 37v (#83–#87)</h2>
          <div class="card-content">
            <p>Wdowa <strong>Jadwiga Buśkowa</strong> sprzedała 13 X <strong>1689 r.</strong> zagrodę <em>Lubiechowską</em> rajcy <strong>Stanisławowi Grymuzie</strong> za <code>150 zł</code> (#83); skan #84 stanowi dokładny dublet techniczny tej samej karty mikrofilmu.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🔥 15. Pożar po jarmarku w Urzędowie i sprawa Bębik–Skatka (#88–#94)</h2>
          <div class="card-content">
            <p>Zeznania na instancję <strong>Siennickiego</strong> rzucają światło na nocny pożar po jarmarku w Urzędowie (#88), a protokoły z końca października opisują bójkę <strong>Tomasza Bębika</strong> z <strong>Wojciechem Skatką</strong> (#91–#92) i targowy dług <code>17 zł</code> wobec Żyda <strong>Joachyma</strong> (#94).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⚖️ 16. Remissa z Wilkołaza o 285 zł i protestacja Krzcińskiej (#95–#100)</h2>
          <div class="card-content">
            <p>Sprawa z Wilkołaza między <strong>Stanisławem Latasem</strong> a parobkiem <strong>Janem Sernikiem</strong> o kradzież <code>285 zł</code> (#98) pokazuje współpracę sądu miejskiego z administracją dóbr ziemskich <strong>Stanisława Kazimierza Baranowskiego</strong>.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🏥 17. Prowizorowie Szpitala Św. Ducha i młynarz z Głębocznicy (#105–#108)</h2>
          <div class="card-content">
            <p>Akta z przełomu listopada i grudnia <strong>1689 r.</strong> dokumentują dochodzenie zaległych czynszów przez <strong>Prowizorów Szpitala Św. Ducha</strong> (#106) oraz obdukcję syna młynarza <strong>Bartłomieja Wilczka</strong> z Głębocznicy (#105).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🥾 18. Traktat jarmarczny cechów szewskich Kraśnika i Janowa (#114–#115)</h2>
          <div class="card-content">
            <p>Po proteście cechu janowskiego (<strong>Marcin Łapilla</strong>) oba cechy zawarły uroczystą ugodę (<em>Complanatio</em>) znoszącą szykany i gwarantującą wzajemną wolność handlu obuwiem na jarmarkach w Kraśniku i Janowie (#114–#115).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🏛️ 19. Elekcja Magistratu na 1690 r. i wesele Macieja Siwca (#116–#120)</h2>
          <div class="card-content">
            <p>11 I <strong>1690 r.</strong> pod patronatem kasztelanowej kijowskiej <strong>Doroty z Leszkowa Zamoyskiej</strong> zatwierdzono magistrat na rok 1690 (#116), a wkrótce potem przesłuchano świadków bójki na weselu syna <strong>Macieja Siwca</strong> (#117, #120).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">📜 20. Prawo magdeburskie o przedawnieniu i sprzedaż roli za 70 zł (#112, #124–#125)</h2>
          <div class="card-content">
            <p>Proces <strong>Sebastiana Łopatki</strong> z <strong>Wojciechem Zasą</strong> o <code>120 zł</code> (#112) przywołuje artykuły o przedawnieniu (<em>praescriptio</em>), a partię zamyka sprzedaż roli przez <strong>Wawrzyńca Dukietkę</strong> za <code>70 zł</code> z dożywotnim pomieszkaniem (#125).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⛪ 21. Bractwo Różańca Świętego i arendarz Jan Knotek (#128, #131–#132, #147)</h2>
          <div class="card-content">
            <p>Akta z <strong>1690 r.</strong> ukazują silną aktywność gospodarczą instytucji kościelnych: ks. prepozyt <strong>Stanisław Kępski</strong> dochodzi czynszów od arendarza <strong>Jana Knotka</strong> (#128), <strong>Katarzyna Bobla</strong> zapisuje rolę Bractwu Różańca Św. (#131), a ks. <strong>Jan Rudnicki</strong> egzekwuje <code>35 zł</code> wyderkafu (#147).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🩺 22. Żyd cyrulik Moszko i gość z Węgier Iwan Węgier (#137)</h2>
          <div class="card-content">
            <p>Karta z kwietnia <strong>1690 r.</strong> odnotowuje obdukcję ran żydowskiego cyrulika (<em>Chirurgus</em>) <strong>Moszka</strong> pobitego przez syna starego <strong>Wydora</strong> oraz protestację <strong>Marcina Piekarskiego</strong> przeciw <strong>Iwanowi Węgrowi</strong> z Królestwa Węgierskiego (#137).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🏡 23. Ekspansja gruntowa rajcy Guckiego i obligacja Grymużka (#136, #140–#144)</h2>
          <div class="card-content">
            <p>Wiosną <strong>1690 r.</strong> dawny rajca <strong>Stanisław Nawrocki</strong> sprzedał dwie niwy za <code>250 zł</code> (#136), rajca <strong>Grzegorz Gucki</strong> kupił łan <em>Bojarski</em> za <code>90 zł</code> (#140) i łąkę za <code>24 zł</code> (#144), a <strong>Jan Grymużek</strong> zabezpieczył na niwie <em>Kruczej</em> <code>260 zł</code> długu szpitalnego (#142).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⚖️ 24. Spory spadkowe Kępka–Bębik i Łopatka–Siwcowa (#149–#150)</h2>
          <div class="card-content">
            <p>Sąd wójtowsko-ławniczy w obecności rady rozstrzygnął 24 V <strong>1690 r.</strong> spory o spłaty rodzinne po <code>30 zł</code> między <strong>Maciejem Kępką</strong> a <strong>Adamem Bębikiem</strong> oraz między <strong>Sebastianem Łopatką</strong> a <strong>Marianną Siwcową</strong> (#149–#150).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⚔️ 25. Dragoni kasztelana Andrzeja Potockiego w Kraśniku (#151–#153)</h2>
          <div class="card-content">
            <p>29 V <strong>1690 r.</strong> kapitan <strong>Stanisław Dąbrowski</strong> z regimentu dragońskiego kasztelana krakowskiego <strong>Andrzeja Potockiego</strong> zgłosił obdukcję ran żołnierza <strong>Jana Wiśniowskiego</strong> pobitego w gospodzie przez towarzystwo spod chorągwi pana <strong>Sieniawskiego</strong> (#151, #153; #152 dublet).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">⛓️ 26. Chłosta pod pręgierzem i banicja Krzysztofa Zarzyckiego (#154, #159, #161)</h2>
          <div class="card-content">
            <p>W sprawie o cudzołóstwo (<em>moechium</em>) z powództwa <strong>Jakuba Gmieły</strong> sąd skazał <strong>Jadwigę Gmiełową</strong> i <strong>Krzysztofa Zarzyckiego</strong> na chłostę pod pręgierzem i wygnanie z miasta; 16 VI <strong>1690 r.</strong> Zarzycki złożył przysięgę banity (#159, #161).</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🦗 27. Plaga szarańczy nad Kraśnikiem z 19 sierpnia 1690 r. (#175)</h2>
          <div class="card-content">
            <p>Unikalny zapis kronikarski na <code>fol. 84r</code> (#175) dokumentuje naoczną relację o wielkiej chmurze szarańczy, która 19 VIII <strong>1690 r.</strong> przez dwa dni ciągnęła nad Kraśnikiem aż za Wisłę, niszcząc zboża.</p>
          </div>
        </article>
        <article class="analytic-card">
          <h2 class="card-title">🕍 28. Spór Żyda Sendera z Synagogą i proces o tymfa (#173, #177–#179)</h2>
          <div class="card-content">
            <p>Księgę zamykają rzadki nagłówek protestacji Żyda <strong>Sendera</strong> przeciw <strong>Synagodze Żydów Kraśnickich</strong> (#173), proces <strong>Tomasza Piaseckiego</strong> z <strong>Janem Bębikiem</strong> o tymfa (#177–#178) oraz metryka mikrofilmu nr <code>110406</code> (#179) — <strong>100% woluminu (179/179 skanów, 763 profile)</strong>.</p>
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
      AP Lublin • Zespół 35/40/0 • Sygn. 35/40/0/1/25 (dawna sygn. 14 / mikr. 110406) [1689–1690]
    </div>
  </div>

  <!-- HERO HEADER -->
  <header class="hero">
    <h1>Akta Miasta Kraśnika – Księga Wójtowska (J25)</h1>
    <div class="subtitle">Promptuarium Causarum et Inscriptionum coram Iudicio Aduocatali et Scabinali (1689–1690) • 100% Woluminu (skany 1–179 z 179) • Sygn. 35/40/0/1/25</div>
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
      <span class="tab-badge">Rozdziały I–XXVIII</span>
    </button>
    <button class="tab-btn purple-tab" onclick="switchTab('analytics-tab', this)">
      <span>💡 Karty Analityczne i Odkrycia</span>
      <span class="tab-badge">Karty 1–28</span>
    </button>
  </nav>

  <main class="container">

    <!-- SEKCJA 1: TABELA GŁÓWNA SKANÓW -->
    <section id="main-tab" class="tab-content active">
      <div class="stats-grid">
        <div class="stat-card primary">
          <div class="stat-title">Postęp Indeksacji Jednostki 25</div>
          <div class="stat-value" id="kpiMainCount">__MAIN_COUNT__</div>
          <div class="stat-desc">Pełne Kompendium: skany 1–179 z 179 (100% — metryki, okładka, fol. 1r–85v) • AP Lublin</div>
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
          <div class="stat-value">1689–1690 r.</div>
          <div class="stat-desc">28 kart analitycznych • 28 rozdziałów syntezy</div>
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
            <option value="1656">Rok 1656</option>
            <option value="1657">Rok 1657</option>
            <option value="1658">Rok 1658</option>
            <option value="1664">Rok 1664</option>
            <option value="1668">Rok 1668</option>
            <option value="1683">Rok 1683</option>
            <option value="1686">Rok 1686</option>
            <option value="1695">Rok 1695</option>
            <option value="1697">Lata 1697–1700</option>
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
      const linkUrl = item.link_swa || item.link_archiwum || 'https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990171';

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

output_path = '/home/ubuntu/workspace/Gen/krasnik_j25_kompendium_calosc.html'
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(html_template)

print(f"Generated {output_path} successfully ({len(html_template)} bytes).")
