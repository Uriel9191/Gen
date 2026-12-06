#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Aktualizuje statystyki i opis Jednostki 26 w index.html do Partii 16 (skany 1-400 z 835)."""

import json
import os

BASE_DIR = "/home/ubuntu/workspace/Gen"
INDEX_PATH = os.path.join(BASE_DIR, "index.html")
GEN_PATH = os.path.join(BASE_DIR, "gen_data_j26_part16.json")
MAIN_PATH = os.path.join(BASE_DIR, "main_data_j26_part16.json")


def main():
    with open(MAIN_PATH, "r", encoding="utf-8") as f:
        main_data = json.load(f)
    with open(GEN_PATH, "r", encoding="utf-8") as f:
        gen_data = json.load(f)

    scans_count = len(main_data)
    profiles_count = len(gen_data)

    with open(INDEX_PATH, "r", encoding="utf-8") as f:
        html = f.read()

    old_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–15: skany 1–375 z 835):</strong><br>"
    new_hdr = "<strong>Kluczowe akta i tematyka badawcza (Partie 1–16: skany 1–400 z 835):</strong><br>"
    assert old_hdr in html, "Nie znaleziono nagłówka Partii 1-15 w index.html"
    html = html.replace(old_hdr, new_hdr, 1)

    old_end = "dochodzeniu o podpalenie domu przy burgrabim Andrzeju Boryszowskim (1725 r., #367–#370) oraz sporze o skrzynkę cechu szewskiego i ołtarze na Boże Ciało (#371–#375)."
    new_end = (
        "dochodzeniu o podpalenie domu przy burgrabim Andrzeju Boryszowskim (1725 r., #367–#370), "
        "sporze o skrzynkę cechu szewskiego i ołtarze na Boże Ciało (#371–#375), "
        "a także skazaniu cechmistrza Jana Kwasiewicza na stanie w kunie pod pręgierzem i procesach o czary (#376–#381), "
        "autografie przeora ks. Sebastyjana Korzennego i taksacji ogródka kowalikowskiego (#382–#387), "
        "apelacji do ekonoma oraz obdukcji chirurgicznej Laybusia Szmulowicza (#388–#394) "
        "i sprawach o zerwane zaręczyny, rabunek na arendarzu oraz wosk do ołtarza św. Antoniego (#395–#400)."
    )
    assert old_end in html, "Nie znaleziono końcówki opisu J26 w index.html"
    html = html.replace(old_end, new_end, 1)

    old_scans = "<li><span>📄</span> <strong>375</strong> / 835 skanów archiwalnych</li>"
    new_scans = f"<li><span>📄</span> <strong>{scans_count}</strong> / 835 skanów archiwalnych</li>"
    assert old_scans in html, "Nie znaleziono licznika skanów J26 w index.html"
    html = html.replace(old_scans, new_scans, 1)

    old_profiles = "<li><span>👥</span> <strong>1424</strong> unikalnych profili</li>"
    new_profiles = f"<li><span>👥</span> <strong>{profiles_count}</strong> unikalnych profili</li>"
    assert old_profiles in html, "Nie znaleziono licznika profili J26 w index.html"
    html = html.replace(old_profiles, new_profiles, 1)

    with open(INDEX_PATH, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"Zaktualizowano index.html dla J26: {scans_count} skanów, {profiles_count} profili.")


if __name__ == "__main__":
    main()
