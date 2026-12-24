#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Aktualizuje statystyki i opis Jednostki 26 w index.html do Partii 12 (skany 1-300 z 835)."""

import json
import os

BASE_DIR = "/home/ubuntu/workspace/Gen"
INDEX_PATH = os.path.join(BASE_DIR, "index.html")
GEN_PATH = os.path.join(BASE_DIR, "gen_data_j26_part12.json")
MAIN_PATH = os.path.join(BASE_DIR, "main_data_j26_part12.json")


def main():
    with open(MAIN_PATH, "r", encoding="utf-8") as f:
        main_data = json.load(f)
    with open(GEN_PATH, "r", encoding="utf-8") as f:
        gen_data = json.load(f)

    scans_count = len(main_data)
    profiles_count = len(gen_data)

    with open(INDEX_PATH, "r", encoding="utf-8") as f:
        html = f.read()

    old_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–11: skany 1–275 z 835):</strong><br>"
    new_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–12: skany 1–300 z 835):</strong><br>"
    assert old_hdr in html, "Nie znaleziono nagłówka Partii 1-11 w index.html"
    html = html.replace(old_hdr, new_hdr, 1)

    old_end = "oraz sprawach sądowych o napaść u Maryanki i rozbój w dzień Popielcowy 1724 r. (#274–#275)."
    new_end = (
        "sprawach sądowych o napaść u Maryanki i rozbój w dzień Popielcowy 1724 r. (#274–#275), "
        "a także inkwizycjach obyczajowych i egzekucji dekretu Biskupa Krakowskiego (#278–#279), "
        "sporze o niedźwiedzia konwentu kraśnickiego (#281), taksacji stodół po Wojciechu Peroniu (#283), "
        "wyderkafie różańcowym ks. Sebastyjana Korzennego (#284), pobiciu kowalki Hendlowej (#286–#289), "
        "legacie mszalnym Marcina Sępy i sprzedaży roli Młynarczykowskiej (#292–#294) oraz skazaniu Pawła Jedencarza i bójce Decykowej z Pyzikową (#296–#300)."
    )
    assert old_end in html, "Nie znaleziono końcówki opisu J26 w index.html"
    html = html.replace(old_end, new_end, 1)

    old_scans = "<li><span>📄</span> <strong>275</strong> / 835 skanów archiwalnych</li>"
    new_scans = f"<li><span>📄</span> <strong>{scans_count}</strong> / 835 skanów archiwalnych</li>"
    assert old_scans in html, "Nie znaleziono licznika skanów J26 w index.html"
    html = html.replace(old_scans, new_scans, 1)

    old_profiles = "<li><span>👥</span> <strong>1136</strong> unikalnych profili</li>"
    new_profiles = f"<li><span>👥</span> <strong>{profiles_count}</strong> unikalnych profili</li>"
    assert old_profiles in html, "Nie znaleziono licznika profili J26 w index.html"
    html = html.replace(old_profiles, new_profiles, 1)

    with open(INDEX_PATH, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"Zaktualizowano {INDEX_PATH}: {scans_count} skanów, {profiles_count} profili.")


if __name__ == "__main__":
    main()
