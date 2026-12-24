#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Weryfikacja składni JS (node --check), parsowalności osadzonych tablic JSON
(mainData, genData) oraz integralności sekcji DOM w plikach kompendium HTML.
Użycie: python3 verify_html_js.py plik1.html [plik2.html ...]
"""
import json
import os
import re
import subprocess
import sys
import tempfile


def check_file(path):
    name = os.path.basename(path)
    txt = open(path, encoding="utf-8").read()

    # 1. Sekcje DOM
    for sec in ["main-tab", "genealogy-tab", "monograph-tab", "analytics-tab"]:
        if f'id="{sec}"' not in txt:
            raise AssertionError(f"{name}: brak sekcji <section id=\"{sec}\">")

    # 2. JSON mainData i genData
    m_main = re.search(r"const mainData = (.*);\n", txt)
    m_gen = re.search(r"const genData = (.*);\n", txt)
    if not m_main or not m_gen:
        raise AssertionError(f"{name}: brak definicji mainData lub genData")
    main_arr = json.loads(m_main.group(1))
    gen_arr = json.loads(m_gen.group(1))

    # 3. Składnia JS przez node --check
    scripts = re.findall(r"<script[^>]*>(.*?)</script>", txt, flags=re.S | re.I)
    if not scripts:
        raise AssertionError(f"{name}: brak bloków <script>")
    for i, sc in enumerate(scripts):
        if not sc.strip():
            continue
        with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as tf:
            tf.write(sc)
            tpath = tf.name
        try:
            res = subprocess.run(["node", "--check", tpath], capture_output=True, text=True)
            if res.returncode != 0:
                raise AssertionError(f"{name} script#{i} JS SyntaxError:\n{res.stderr[:500]}")
        finally:
            os.unlink(tpath)

    # 4. Zgodność nazw pól mainData z renderowaniem JS (ochrona przed pustymi kolumnami)
    if main_arr:
        sample_keys = set(main_arr[0].keys())
        for alt_key, fallback_key in [
            ("osoby_i_podmioty", "osoby_podmioty"),
            ("pagina", "strona_pagina"),
            ("kwoty_i_podatki", "kwoty_podatki"),
        ]:
            if alt_key in sample_keys:
                js_zone = "\n".join(sc for sc in scripts if "mainData" not in sc or "function " in sc)
                if alt_key not in js_zone.replace(f'"{alt_key}"', ""):
                    raise AssertionError(
                        f"{name}: mainData używa '{alt_key}', ale JS nie odwołuje się do '{alt_key}' (sprawdza tylko '{fallback_key}'?)"
                    )

    print(f"PASS {name}: mainData={len(main_arr)}, genData={len(gen_arr)}, DOM=4/4, node --check=OK")


def main():
    targets = sys.argv[1:]
    if not targets:
        print("Podaj co najmniej jeden plik HTML.", file=sys.stderr)
        sys.exit(2)
    failed = 0
    for p in targets:
        try:
            check_file(p)
        except Exception as e:
            print(f"FAIL {e}", file=sys.stderr)
            failed += 1
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
