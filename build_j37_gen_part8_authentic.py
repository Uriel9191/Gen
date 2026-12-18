#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Jednostka 37 (sygn. 35/40/0/1/37) — Partie 1–8 (skany #1–#200 z 482)
Generator bazy genealogicznej genData oraz słownika CSV (Wariant 2).
"""
import csv
import json
import re

main_data = []
for i in range(1, 9):
    with open(f"/home/ubuntu/workspace/Gen/main_data_j37_part{i}.json", "r", encoding="utf-8") as f:
        main_data.extend(json.load(f))

with open("/home/ubuntu/workspace/Gen/main_data_j37_part1_8.json", "w", encoding="utf-8") as f:
    json.dump(main_data, f, ensure_ascii=False, indent=2)

CANON = {
    # Partia 1
    "Stanisław Bryszkiewicz": ("Stanisław", "Bryszkiewicz", "Bryszkiewicz, Briszkiewicz, Briskiewicz", "Kraśnik", "Sławetny burmistrz, rajca, rezydent i pisarz miejski kraśnicki (1757–1758)"),
    "Antoni Kołton": ("Antoni", "Kołton", "Kołton", "Kraśnik", "Uczciwy obywatel / majster kunsztu szewskiego (1757)"),
    "Mikołaj Kawka": ("Mikołaj", "Kawka", "Kawka, Kawko", "Kraśnik", "Uczciwy obywatel / przedmieszczanin kraśnicki (1757)"),
    "Jan Szubertowski": ("Jan", "Szubertowski", "Szubertowski", "Kraśnik", "Sławetny ławnik kraśnicki (1757–1759)"),
    "Łukasz Trzeszkowski": ("Łukasz", "Trzeszkowski", "Trzeszkowski", "Kraśnik", "Sławetny rajca kraśnicki (1757)"),
    "Grzegorz Jardzik": ("Grzegorz", "Jardzik", "Jardzik, Gardzik?", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki (1757–1758)"),
    "Wojciech Laska": ("Wojciech", "Laska", "Laska", "Kraśnik", "Uczciwy pozwany w sprawie o 16 złt (1757)"),
    "Kazimierz Laska": ("Kazimierz", "Laska", "Laska", "Kraśnik", "Świadek / strona w sprawie z Łukaszem Trzeszkowskim (1757)"),
    "Łukasz Pałka": ("Łukasz", "Pałka", "Pałka", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki (1757–1759)"),
    "Antoni Panek": ("Antoni", "Panek", "Panek", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki (1757–1759)"),
    "Wojciech Drąś": ("Wojciech", "Drąś", "Drąś, Drąg?, Drąs, Droś", "Kraśnik (przedmieście)", "Uczciwy obywatel / przedmieszczanin kraśnicki (1757–1760)"),
    "Wojciech Pałka": ("Wojciech", "Pałka", "Pałka, Adalbertus", "Kraśnik", "Uczciwy obywatel kraśnicki, brat Łukasza (1757–1759)"),
    "Wawrzyniec Jardzik": ("Wawrzyniec", "Jardzik", "Jardzik, Gardzik?", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki (1757)"),
    "Jan Łypa": ("Jan", "Łypa", "Łypa", "Kraśnik", "Uczciwy mieszczanin kraśnicki, świadek wizji (1757)"),
    "Mateusz Łapka": ("Mateusz", "Łapka", "Łapka, Matyasz", "Kraśnik", "Uczciwy mieszczanin kraśnicki, świadek wizji (1757)"),
    "Matyasz Łapka": ("Mateusz", "Łapka", "Łapka, Matyasz", "Kraśnik", "Uczciwy mieszczanin kraśnicki, świadek wizji (1757–1759)"),
    "Antoni Mazurkiewicz": ("Antoni", "Mazurkiewicz", "Mazurkiewicz, Marakiewicz?", "Kraśnik", "Sławetny obywatel kraśnicki, posiadacz ćwierci Chmarowiczowskiej (1757–1759)"),
    "Antoni Wilk": ("Antoni", "Wilk", "Wilk", "Kraśnik (Podlesie)", "Uczciwy przedmieszczanin z Podlesia (1757)"),
    "Józef Gyska": ("Józef", "Gyska", "Gyska", "Kraśnik (Podlesie)", "Uczciwy przedmieszczanin z Podlesia (1757)"),
    "Wojciech Bzuś": ("Wojciech", "Bzuś", "Bzuś, Buś?, Bzduch?", "Kraśnik (Podlesie)", "Uczciwy przedmieszczanin z Podlesia (1757–1759)"),
    "Franciszek Barankiewicz": ("Franciszek", "Barankiewicz", "Barankiewicz", "Kraśnik", "Sławetny ławnik kraśnicki, szwagier Kazimierza Młynarskiego (1757–1759)"),
    "Kazimierz Młynarski": ("Kazimierz", "Młynarski", "Młynarski", "Kraśnik", "Sławetny cechmistrz pierwszy kunsztu szewskiego, szwagier F. Barankiewicza (1757–1759)"),
    "Krzysztof Rupak": ("Krzysztof", "Rupak", "Rupak", "Kraśnik", "Uczciwy dłużnik i strona spłaty ćwierci pola (1757)"),
    "Szymon Koszowski": ("Szymon", "Koszowski", "Koszowski, Kroszowski?", "Kraśnik", "Sławetny ławnik kraśnicki (1757)"),
    "Szymon Kroszowski": ("Szymon", "Koszowski", "Koszowski, Kroszowski?", "Kraśnik", "Sławetny ławnik kraśnicki (1757)"),
    "Franciszek Grabowski": ("Franciszek", "Grabowski", "Grabowski", "Kraśnik", "Uczciwy obywatel kraśnicki, nabywca chałupki (1757)"),
    "Jakub Latoszkowicz": ("Jakub", "Latoszkowicz", "Latoszkowicz", "Kraśnik", "Uczciwy zbywca chałupki (1757)"),
    "Stanisław Wójcik": ("Stanisław", "Wójcik", "Wójcik, Woycik", "Kraśnik", "Uczciwy obywatel kraśnicki, poszkodowany przez J. Kozę (1757)"),
    "Józef Koza": ("Józef", "Koza", "Koza", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki, zięć Tomaszowej Piotrkowskiej (1757–1759)"),
    "Maciej Łapka": ("Maciej", "Łapka", "Łapka, Mathias", "Kraśnik", "Uczciwy mieszczanin kraśnicki (1757)"),
    "Mikołaj Nowak": ("Mikołaj", "Nowak", "Nowak, Nicolaus", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki (1757–1759)"),
    "Grzegorz Grymusa": ("Grzegorz", "Grymusa", "Grymusa, Grymus?, Grymuska?", "Kraśnik", "Oskarżony o kradzież krowy (1757)"),
    "Adam Wyszyski": ("Adam", "Wyszyski", "Wyszyski, Wyszyński?", "Kraśnik", "Osadzony w detencji, świadek w sprawie kradzieży krowy (1757)"),
    "Józef Kośka": ("Józef", "Kośka", "Kośka, Koska?", "Kraśnik", "Oskarżony o podżeganie do kradzieży krowy Majera Ickowicza (1757)"),
    "Majer Ickowicz": ("Majer", "Ickowicz", "Ickowicz", "Kraśnik", "Starozakonny obywatel kraśnicki (1757)"),
    "Żona Majera Ickowicza": ("Majerowa", "Ickowicz", "Ickowiczowa", "Kraśnik", "Żona starozakonnego Majera Ickowicza (1757)"),
    "Michał Stachowicz": ("Michał", "Stachowicz", "Stachowicz", "Kraśnik", "Świadek w sprawie o kradzież krowy (1757)"),
    "Sebastian Piotrkowski": ("Sebastian", "Piotrkowski", "Piotrkowski, Sobestyan", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki (1757–1758)"),
    "Tomaszowa Piotrkowska?": ("Tomaszowa", "Piotrkowski", "Piotrkowska?", "Kraśnik", "Pozwana matka w sprawie działu rodzinnego z S. Piotrkowskim (1757–1758)"),
    "Tomaszowa Piotrkowska": ("Tomaszowa", "Piotrkowski", "Piotrkowska?", "Kraśnik", "Pozwana matka w sprawie działu rodzinnego z S. Piotrkowskim (1757–1758)"),
    "Marianna Młynarczykówna": ("Marianna", "Młynarczyk", "Młynarczykówna, Młynarczikówna, Młynarczykowa, Maryanna", "Kraśnik", "Córka Tomaszowej Piotrkowskiej (1757–1758)"),
    "Małgorzata Sekułówna": ("Małgorzata", "Sekuła", "Sekułówna, Sekyłówna?", "Kraśnik", "Córka Tomaszowej Piotrkowskiej (1757)"),
    "Małgorzata Kozina": ("Małgorzata", "Koza", "Kozina, Sekułówna?", "Kraśnik", "Żona Józefa Kozy, córka Tomaszowej Piotrkowskiej (1758)"),
    "Wawrzyniec Starobrat": ("Wawrzyniec", "Starobrat", "Starobrat", "Kraśnik", "Uczciwy obywatel kraśnicki (1757)"),
    "Wulf Witkoławski": ("Wulf", "Witkoławski", "Witkoławski", "Kraśnik", "Niewierny obywatel kraśnicki, skazany za kontumację (1757)"),
    "Walenty Szafrański": ("Walenty", "Szafrański", "Szafrański", "Kraśnik", "Uczciwy majster kunsztu szewskiego (1757)"),
    "Jakub Pałka": ("Jakub", "Pałka", "Pałka, Jakób", "Kraśnik", "Uczciwy obywatel kraśnicki, aresztujący pole W. Pałki (1757)"),
    "Antoni Suliczyński": ("Antoni", "Suliczyński", "Suliczyński", "Kraśnik", "Sławetny ławnik kraśnicki (1757–1759)"),
    "Wojciech Latoszkowicz": ("Wojciech", "Latoszkowicz", "Latoszkowicz", "Kraśnik", "Sławetny rajca dawny kraśnicki (1757)"),
    "Wojciech Marszałkowski": ("Wojciech", "Marszałkowski", "Marszałkowski", "Kraśnik", "Urodzony, syn sławetnego Szymona Marszałkowskiego (1757)"),
    "Szymon Marszałkowski": ("Szymon", "Marszałkowski", "Marszałkowski", "Kraśnik", "Sławetny mieszczanin kraśnicki, deputat Trybunału Zamoyskiego (1757)"),
    "Antoni Okoń": ("Antoni", "Okoń", "Okoń", "Kraśnik", "Uczciwy / sławetny majster kunsztu szewskiego (1757–1759)"),
    "Dawid Ulanowski": ("Dawid", "Ulanowski", "Ulanowski", "Kraśnik", "Starozakonny majster kunsztu krawieckiego, obywatel kraśnicki (1757)"),
    "Andrzej Kosecki": ("Andrzej", "Kosecki", "Kosecki", "Kraśnik / okolice", "Jegomość Pan, właściciel roli i dłużnik mieszczan kraśnickich (1757)"),
    "Srul Rzeźnik": ("Srul", "Rzeźnik", "Rzeźnik", "Kraśnik", "Niewierny rzeźnik, obywatel kraśnicki (1757)"),
    "Dominik Frankiewicz": ("Dominik", "Frankiewicz", "Frankiewicz", "Kraśnik", "Urodzony, organista konwentu kraśnickiego (1757–1759)"),
    "Marcin Koza": ("Marcin", "Koza", "Koza", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki, posiadacz ćwierci pola i chałupy (1757–1759)"),
    "Wawrzyniec Janczorkiewicz": ("Wawrzyniec", "Janczorkiewicz", "Janczorkiewicz, Janczarek?", "Kraśnik", "Uczciwy strona sporu o sukcesję ćwierci pola i chałupy (1757)"),
    "Wawrzyniec Janczarek": ("Wawrzyniec", "Janczorkiewicz", "Janczorkiewicz, Janczarek?", "Kraśnik", "Uczciwy strona sporu o sukcesję ćwierci pola i chałupy (1757)"),
    "Andrzej Janczorkiewicz": ("Andrzej", "Janczorkiewicz", "Janczorkiewicz, Jędrzej, Janczorek", "Kraśnik", "Uczciwy strona w tekście polskim sporu z Marcinem Kozą (1757)"),
    "Zofia Witkowska": ("Zofia", "Witkowska", "Witkowska", "Kraśnik", "Starozakonna aktorka w sporze o długi z W. Szafrańskim (1757)"),
    "Lejba Pantolowicz": ("Lejba", "Pantolowicz", "Pantolowicz, Pantełowicz?, Lepon?", "Kraśnik", "Starozakonny aktor w sprawie z F. Barankiewiczem o 10 złt (1757)"),

    # Partia 2
    "Teresa Słomkowska": ("Teresa", "Słomkowski", "Słomkowska", "Kraśnik", "Uczciwa wdowa, uwolniona od fur i narzutów dworskich na rok (1757)"),
    "Krzysztof Pilaszkiewicz": ("Krzysztof", "Pilaszkiewicz", "Pilaszkiewicz", "Kraśnik", "Uczciwy szwagier Franciszka Barankiewicza (1757)"),
    "Antoni Pilaszkiewicz": ("Antoni", "Pilaszkiewicz", "Pilaszkiewicz", "Kraśnik", "Sławetny ławnik kraśnicki (1757)"),
    "Bartłomiej Zdybł": ("Bartłomiej", "Zdybł", "Zdybł, Zdyb, Bartosz", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki, posesor niwki Jardzikowskiej (1757)"),
    "Bartosz Zdybł": ("Bartłomiej", "Zdybł", "Zdybł, Zdyb, Bartosz", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki, posesor niwki Jardzikowskiej (1757)"),
    "Józef Gąska": ("Józef", "Gąska", "Gąska, Gonska", "Kraśnik (Pasieka / przedmieście)", "Uczciwy przedmieszczanin kraśnicki, nabywca placu pod Pasieką i pszczelarz (1757–1759)"),
    "Antoni Zdybł": ("Antoni", "Zdybł", "Zdybł, Zdyb, Zdyblicki", "Kraśnik", "Uczciwy mieszczanin kraśnicki, posesor części niwki Jardzikowskiej (1757)"),
    "Andrzej Domański": ("Andrzej", "Domański", "Domański", "Kraśnik", "Uczciwy cieśla, mieszczanin kraśnicki (1757)"),
    "Szymon Kobiałka": ("Szymon", "Kobiałka", "Kobiałka, Kobiłka?", "Kraśnik (przedmieście)", "Parobek starobracika, przedmieszczanin kraśnicki (1757–1759)"),
    "Andrzej Surowiak": ("Andrzej", "Surowiak", "Surowiak", "Kraśnik", "Opatrzny sługa miejski kraśnicki (1757)"),
    "Adam Posuniak": ("Adam", "Posuniak", "Posuniak, Posoniak", "Kraśnik", "Uczciwy majster kunsztu szewskiego i mieszczanin kraśnicki (1757–1759)"),
    "Maciejowa Latosiewiczowa": ("Maciejowa", "Latosiewicz", "Latosiewiczowa", "Kraśnik", "Uczciwa wdowa, mieszczka kraśnicka (1757–1758)"),
    "Wojciech Ćwich": ("Wojciech", "Ćwich", "Ćwich, Cwicha, Woyciech", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki (1757–1759)"),
    "Antoni Olechowski": ("Antoni", "Olechowski", "Olechowski", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki (1757)"),
    "Andrzej Rzatkowski": ("Andrzej", "Rzatkowski", "Rzatkowski, Rzadkowski, Andrzey", "Kraśnik (przedmieście)", "Sławetny szafarz i exaktor miejski, przedmieszczanin kraśnicki (1757–1759)"),
    "Naucjowa Latosiewiczowa": ("Naucjowa", "Latosiewicz", "Latosiewiczowa, Latoszowiczowa?", "Kraśnik", "Córka Bartłomieja Zdybła, strona sporu o niwkę (1757)"),
    "Marianna Zduńkowa": ("Marianna", "Zduńkow", "Zduńkowa, Zdunkowa", "Kraśnik", "Uczciwa aktorka przeciw zięciowi Szymonowi Krzeszowskiemu (1757)"),
    "Szymon Krzeszowski": ("Szymon", "Krzeszowski", "Krzeszowski", "Kraśnik", "Sławetny ławnik kraśnicki, zięć Marianny Zduńkowej (1757–1759)"),
    "Jakub Bielecki": ("Jakub", "Bielecki", "Bielecki", "Kraśnik", "Uczciwy skazany za kontumację (1757)"),
    "Andrzej Feś": ("Andrzej", "Feś", "Feś, Fesio?", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki (1757)"),
    "Jakub Wróbel": ("Jakub", "Wróbel", "Wróbel, Wrubel, Wrobel, Jakob", "Kraśnik", "Uczciwy mieszczanin kraśnicki (1757)"),
    "Marcin Morel": ("Marcin", "Morel", "Morel", "Kraśnik", "Sławetny dawny deputat i majster płóciennicki (1757–1759)"),
    "Dawid Majerowicz": ("Dawid", "Majerowicz", "Majerowicz, Maiorowicz", "Kraśnik", "Niewierny obywatel kraśnicki (1757)"),
    "Welwio Herkowicz": ("Welwio", "Herkowicz", "Herkowicz, Welwia?", "Kraśnik", "Niewierny wierny kahału kraśnickiego (1757)"),
    "Hałka Gierszonowy": ("Hałka", "Gierszonowy", "Gierszonowy, Chałka?", "Kraśnik", "Niewierny obywatel kraśnicki (1757)"),
    "Icek Jarosławski": ("Icek", "Jarosławski", "Jarosławski, Jcek", "Kraśnik", "Niewierny obywatel kraśnicki, arendator (1757)"),
    "Chawa Gierszonowa": ("Chawa", "Gierszon", "Gierszonowa, Hawa?", "Kraśnik", "Niewierna żona Gierszona, obywatelka kraśnicka (1757)"),
    "Moszek Piaszczowicz": ("Moszek", "Piaszczowicz", "Piaszczowicz, Piaskowicz?", "Kraśnik", "Niewierny syn Gierszona (1757)"),
    "Majer Dawidowicz": ("Majer", "Dawidowicz", "Dawidowicz", "Kraśnik", "Niewierny syn Dawida Majerowicza (1757)"),
    "Jan Przestawski": ("Jan", "Przestawski", "Przestawski, Prestawski", "Kraśnik", "Sławetny ławnik dawny i cechmistrz wtóry szewski (1757–1758)"),
    "Marcyanna Kozina": ("Marcyanna", "Koza", "Kozina, Marcjanna", "Kraśnik", "Uczciwa mieszczka kraśnicka, poszkodowana pobiciem (1757)"),
    "Grzegorz Pilaszkiewicz": ("Grzegorz", "Pilaszkiewicz", "Pilaszkiewicz, Piliński", "Kraśnik", "Sławetny burmistrz i rezydent kraśnicki (1757–1759)"),
    "Antoni Polaczyk": ("Antoni", "Polaczyk", "Polaczyk, Podarczyk?", "Kraśnik", "Sławetny ławnik dawny kraśnicki (1757)"),
    "Mikołaj Biegaj": ("Mikołaj", "Biegaj", "Biegaj", "Kraśnik", "Sławetny rajca i burmistrz dawny kraśnicki (1757)"),
    "Herszko Clickowicz": ("Herszko", "Clickowicz", "Clickowicz, Ickowicz?, Herszek", "Kraśnik", "Niewierny w sporze z Sebastianem Zdybłem (1757)"),
    "Sebastian Zdybł": ("Sebastian", "Zdybł", "Zdybł, Sobestyan, Zdybicki", "Kraśnik", "Uczciwy obywatel kraśnicki (1757)"),
    "Walenty Zdybł": ("Walenty", "Zdybł", "Zdybł", "Kraśnik", "Krewny Sebastiana Zdybła, którego dokumenty okazano (1757)"),
    "Antoni Kawecki": ("Antoni", "Kawecki", "Kawecki", "Kraśnik", "Uczciwy magister kunsztu tkackiego / płóciennego (1757–1758)"),
    "Szloma Ostrowicz": ("Szloma", "Ostrowicz", "Ostrowicz", "Kraśnik", "Niewierny winiarz, aktor w sprawie o kradzież pieniędzy (1757)"),
    "Andrzej Aniołek?": ("Andrzej", "Aniołek", "Aniołek?, Anierko?", "Kraśnik", "Pozwany brat rodzony w sprawie o kradzież pieniędzy (1757)"),
    "Wawrzyniec Aniołek?": ("Wawrzyniec", "Aniołek", "Aniołek?, Anierko?", "Kraśnik", "Pozwany brat rodzony w sprawie o kradzież pieniędzy (1757)"),
    "Grzegorz Januszek": ("Grzegorz", "Januszek", "Januszek, Janowska?", "Kraśnik", "Nieboszczyk wspomniany w sprawie Szlomy Ostrowicza (1757)"),
    "Stanisław Przybyła": ("Stanisław", "Przybyła", "Przybyła, Prybyła?", "Kraśnik", "Wspomniany w sprawie Szlomy Ostrowicza (1757)"),
    "Adam Radła": ("Adam", "Radła", "Radła, Zandel?", "Kraśnik", "Sławetny ławnik kraśnicki (1757–1759)"),
    "Matyasz Fruga": ("Matyasz", "Fruga", "Fruga", "Kraśnik", "Uczciwy obywatel kraśnicki (1757–1759)"),
    "Antoni Latosiewicz": ("Antoni", "Latosiewicz", "Latosiewicz", "Kraśnik", "Uczciwy / sławetny mieszczanin kraśnicki (1757–1759)"),
    "Antoni Wilczyński": ("Antoni", "Wilczyński", "Wilczyński", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki (1757)"),
    "Franciszka Bryszkiewiczowa": ("Franciszka", "Bryszkiewicz", "Bryszkiewiczowa, Briszkiewiczowa", "Kraśnik", "Sławetna żona rajcy Stanisława Bryszkiewicza (1757)"),
    "Franciszek Czukrowski": ("Franciszek", "Czukrowski", "Czukrowski, Cukrowski?, Krakowski?", "Kraśnik", "Uczciwy magister kunsztu płóciennickiego (1757–1758)"),
    "Wawrzyniec Wróbel": ("Wawrzyniec", "Wróbel", "Wróbel, Wrubel", "Kraśnik", "Ojciec Jana Wróbla, pozwany o pobicie F. Czukrowskiego (1757)"),
    "Jan Wróbel": ("Jan", "Wróbel", "Wróbel, Wrubel", "Kraśnik", "Syn Wawrzyńca Wróbla, pozwany o pobicie F. Czukrowskiego (1757)"),
    "Michał Krzywicki": ("Michał", "Krzywicki", "Krzywicki, Michał Ignacy", "Kraśnik", "Sławetny wójt, sędzia i pisarz przysięgły kraśnicki (1757–1759)"),
    "Michał Ignacy Krzywicki": ("Michał", "Krzywicki", "Krzywicki, Michał Ignacy", "Kraśnik", "Sławetny wójt, sędzia i pisarz przysięgły kraśnicki (1757–1759)"),
    "Szymon Frankiewicz": ("Szymon", "Frankiewicz", "Frankiewicz", "Kraśnik", "Sławetny rezydent i pisarz przysięgły kraśnicki (1757–1759)"),
    "Łukasz Krzeszowski": ("Łukasz", "Krzeszowski", "Krzeszowski", "Kraśnik", "Sławetny burmistrz i rezydent kraśnicki (1757–1759)"),
    "Antoni Tokarczyk": ("Antoni", "Tokarczyk", "Tokarczyk", "Kraśnik", "Sławetny rajca stary kraśnicki (1757–1758)"),
    "Jan Ćwicha": ("Jan", "Ćwicha", "Ćwicha, Cwicha", "Kraśnik (przedmieście)", "Sąsiad przy nadaniu gruntu Józefowi Gąsce (1757)"),
    "Mateusz Surowiec": ("Mateusz", "Surowiec", "Surowiec, Matusz Suroca?", "Blinów", "Pracowity poddany z Blinowa, oskarżony o pobicie J. Kozy (1757)"),
    "Stanisław Jędrzejczak": ("Stanisław", "Jędrzejczak", "Jędrzejczak", "Blinów", "Pracowity poddany z Blinowa, oskarżony o pobicie J. Kozy (1757)"),
    "Sebastian Cieśla": ("Sebastian", "Cieśla", "Cieśla, Cieślak?, Sobestyan", "Blinów", "Pracowity poddany z Blinowa, oskarżony o pobicie J. Kozy (1757)"),
    "Nawtyl Leyzorowicz": ("Nawtyl", "Leyzorowicz", "Leyzorowicz, Nawsyt Leyzurowicz?", "Kraśnik", "Niewierny obywatel kraśnicki, strona banicji z Zamku Zamoyskiego (1757)"),
    "Andrzej Mazurkiewicz": ("Andrzej", "Mazurkiewicz", "Mazurkiewicz, Marczewicz?, Marcowicz?", "Kraśnik", "Uczciwy magister kunsztu bednarskiego, nabywca placu za winiarnią (1757)"),

    # Partia 3
    "Antoni Ostrowski": ("Antoni", "Ostrowski", "Ostrowski", "Kraśnik", "Uczciwy magister kunsztu zegarmistrzowskiego, naprawiający zegar konwentu (1757)"),
    "Beruś Szymonowicz": ("Beruś", "Szymonowicz", "Szymonowicz", "Kraśnik", "Starozakonny obywatel kraśnicki (1757)"),
    "Faweł": ("Faweł", "Szymonowicz?", "Faweł, Paweł?", "Kraśnik", "Starozakonny sąsiad Berusia Szymonowicza (1757)"),
    "Paweł Szachnowicz": ("Paweł", "Szachnowicz", "Szachnowicz, Szacknowicz?", "Kraśnik", "Sąsiad przy placu Berusia Szymonowicza (1757)"),
    "Michał Grymar?": ("Michał", "Grymar?", "Grymar?, Kruman?", "Kraśnik", "Sławetny burmistrz dawny / świadek wizji (1757)"),
    "Janowa Garczyńska": ("Janowa", "Garczyński", "Garczyńska", "Kraśnik", "Uczciwa matka poszkodowanego syna, strona ugody z J. Bielecką (1757)"),
    "Jakubowa Bielecka": ("Jakubowa", "Bielecki", "Bielecka", "Kraśnik", "Uczciwa młynarka grzebienna, strona ugody z J. Garczyńską (1757)"),
    "Józef Jardzik": ("Józef", "Jardzik", "Jardzik, Gardzik?", "Kraśnik", "Świadek ugody J. Garczyńskiej z J. Bielecką (1757)"),
    "Kazimierz Tokarczyk": ("Kazimierz", "Tokarczyk", "Tokarczyk", "Kraśnik", "Świadek ugody J. Garczyńskiej z J. Bielecką (1757)"),
    "Jan Wiatr": ("Jan", "Wiatr", "Wiatr, Wiatek?, Wiatrek", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki, posiadacz zastawu ogrodu (1757)"),
    "Jan Wiatrek": ("Jan", "Wiatr", "Wiatr, Wiatek?, Wiatrek", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki, posiadacz zastawu ogrodu (1757)"),
    "Walenty Jorgiel": ("Walenty", "Jorgiel", "Jorgiel, Gorgiel?", "Kraśnik", "Uczciwy obywatel kraśnicki (1757)"),
    "Maciej Walczyński": ("Maciej", "Walczyński", "Walczyński", "Kraśnik", "Sprzedawca śliwek, skazany na karę za wywołanie kłótni (1757)"),
    "Marcinowa Morelowa": ("Marcinowa", "Morel", "Morelowa", "Kraśnik", "Sławetna żona Marcina Morela (1757–1759)"),
    "Samuel Kosecki": ("Samuel", "Kosecki", "Kosecki", "Kraśnik / okolice", "Urodzony, brat Andrzeja Koseckiego (1757)"),
    "Wawrzyniec Królikiewicz": ("Wawrzyniec", "Królikiewicz", "Królikiewicz", "Krzeszów / Kraśnik", "Uczciwy posesor krzeszowski, sprzedawca sit i przetaków (1757)"),
    "Wojciech Potokowicz": ("Wojciech", "Potokowicz", "Potokowicz", "Kraśnik", "Sławetny rajca stary i mieszczanin kraśnicki (1757)"),
    "Walenty Rachoń": ("Walenty", "Rachoń", "Rachoń, Rachun", "Kraśnik", "Uczciwy szwagier Marcina Morela (1757)"),
    "Beruś": ("Beruś", "N. (starozakonny)", "Beruś, Berko?", "Kraśnik", "Starozakonny aktor w sprawie o 8 złt przeciw A. Tokarzowej (1757)"),
    "Adamowa Tokarzowa": ("Adamowa", "Tokarz", "Tokarzowa", "Kraśnik (Zarzecze)", "Żona Adama Tokarczyka, wykupująca zastaw ogrodu na Zarzeczu (1757)"),
    "Antoni Patkowicz": ("Antoni", "Patkowicz", "Patkowicz", "Kraśnik", "Dłużnik zbiegły za eksces (1757)"),
    "Mikołaj Koza": ("Mikołaj", "Koza", "Koza, Sukoca?", "Kraśnik", "Uczciwy aktor w sprawie z Walentym Jorgielem (1757)"),
    "Antoni Trojczak": ("Antoni", "Trojczak", "Trojczak, Troyczak", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki (1757–1758)"),
    "Piotr Gołębiowski": ("Piotr", "Gołębiowski", "Gołębiowski", "Kraśnik", "Uczciwy poręczyciel i przyjaciel przy wizji (1757–1759)"),
    "Maciej Wilczyński": ("Maciej", "Wilczyński", "Wilczyński", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki, strona ugody z J. Gąską (1757)"),
    "Tomaszowa Krzeszowska": ("Tomaszowa", "Krzeszowski", "Krzeszowska, Krajowska?", "Kraśnik", "Siostra żony Antoniego Trojczaka, strona spłaty ćwierci pola (1757)"),
    "Łucja Bielecka": ("Łucja", "Bielecka", "Bielecka, Lucya", "Kraśnik", "Uczciwa młynarka stara grzebienna (1757)"),
    "Łukasz Pilaszkiewicz?": ("Łukasz", "Pilaszkiewicz", "Pilaszkiewicz, Kazimierz?", "Kraśnik", "Uczciwy wspomniany w sporze Krzeszowskiego z Młynarskim (1757)"),

    # Partia 4
    "Kazimierz Pilaszkiewicz": ("Kazimierz", "Pilaszkiewicz", "Pilaszkiewicz", "Kraśnik", "Uczciwy strona sprawy z Kazimierzem Młynarskim (1757)"),
    "Jan Lubartowski": ("Jan", "Lubartowski", "Lubartowski", "Kraśnik", "Sławetny ławnik i mieszczanin kraśnicki (1757)"),
    "Michał Grymusa": ("Michał", "Grymusa", "Grymusa, Grymuza?", "Kraśnik", "Sławetny magister kunsztu szewskiego (1757)"),
    "Jakub Grzybka": ("Jakub", "Grzybka", "Grzybka, Jakob", "Kraśnik", "Uczciwy poszkodowany przez W. Jardzika (1757)"),
    "Katarzyna Grzybczyna": ("Katarzyna", "Grzybka", "Grzybczyna", "Kraśnik", "Uczciwa żona Jakuba Grzybki (1757)"),
    "Maciej Fruga": ("Maciej", "Fruga", "Fruga", "Kraśnik", "Uczciwy ojciec Pawła Frugi (1757)"),
    "Paweł Fruga": ("Paweł", "Fruga", "Fruga", "Kraśnik", "Uczciwy mieszczanin kraśnicki, syn Macieja Frugi (1757–1759)"),
    "Józef Nowak": ("Józef", "Nowak", "Nowak", "Kraśnik (przedmieście)", "Syn Mikołaja Nowaka (1757)"),
    "Antoni Poniatowski": ("Antoni", "Poniatowski", "Poniatowski, Pontowski?", "Kraśnik", "Wspomniany w manifeście Mikołaja Nowaka (1757)"),
    "Herszko z Chrzanowa?": ("Herszko", "z Chrzanowa?", "Herszek", "Chrzanów / Kraśnik", "Żyd wspomniany w manifeście Mikołaja Nowaka (1757)"),
    "Adam Tokarczyk": ("Adam", "Tokarczyk", "Tokarczyk", "Kraśnik (Zarzecze)", "Mąż Adamowej Tokarzowej, wzięty na żołnierza króla Augusta III (1757)"),
    "Antoni Janicki": ("Antoni", "Janicki", "Janicki", "Kraśnik", "Jegomość Pan, pierwszy wierzyciel na ogrodzie A. Tokarczyka (1757)"),
    "Michał Posuniak": ("Michał", "Posuniak", "Posuniak", "Kraśnik", "Uczciwy brat chorego Adama Posuniaka (1758)"),
    "Wawrzyniec Biegaj?": ("Wawrzyniec", "Biegaj?", "Biegaj?, Siergaj?, Piegaj?", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki, pozwany przez S. Piotrkowskiego (1758)"),
    "Glusia": ("Glusia", "N. (starozakonna)", "Glusia, Husia?", "Kraśnik", "Niewierna żydówka wdowa, aktorka przeciw A. Trojczakowi (1758)"),
    "Herszko Herszkowicz": ("Herszko", "Herszkowicz", "Herszkowicz", "Kraśnik", "Niewierny cyrulik żydowski w Kraśniku (1758)"),
    "Katarzyna Popowiczowa Bogucinka": ("Katarzyna", "Popowicz Bogucinka", "Popowiczowa Bogucinka", "Kraśnik", "Uczciwa wdowa, wierzycielka Adama Radły (1758)"),
    "Matyasz Piotroszczyk": ("Matyasz", "Piotroszczyk", "Piotroszczyk, Mateusz", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki, donator kaplicy Pana Jezusa (1758)"),
    "Helena Piotroszczykowa": ("Helena", "Piotroszczyk", "Piotroszczykowa", "Kraśnik (przedmieście)", "Małżonka Matyasza Piotroszczyka, donatorka (1758)"),
    "Berko Moszkowicz Pichara": ("Berko", "Moszkowicz Pichara", "Moszkowicz Pichara, Picharra", "Kraśnik", "Niewierny obywatel kraśnicki, dłużnik M. Piotroszczyka (1758)"),
    "Józef Laska": ("Józef", "Laska", "Laska", "Kraśnik", "Uczciwy aktor przeciw Marcinowi Kołtonowi (1758)"),
    "Marcin Kołton": ("Marcin", "Kołton", "Kołton", "Kraśnik", "Uczciwy pozwany przez Józefa Laskę o ćwierć pola (1758)"),
    "Maciej Łysak": ("Maciej", "Łysak", "Łysak", "Kraśnik", "Uczciwy aktor w sporze o sznur na Rokicinie (1758)"),
    "Bartłomiej Rzatkowski": ("Bartłomiej", "Rzatkowski", "Rzatkowski, Rzadkowski", "Kraśnik", "Uczciwy świadek w sprawie Marcina Kołtona (1758)"),
    "Antoni Dudkowski": ("Antoni", "Dudkowski", "Dudkowski", "Kraśnik", "Brat cechowy szewski raniony przez Adama Posuniaka (1758)"),
    "Stanisław Pilaszkiewicz": ("Stanisław", "Pilaszkiewicz", "Pilaszkiewicz", "Kraśnik", "Brat cechowy / strona kosztów w sprawie z A. Posuniakiem (1758)"),

    # Partia 5
    "Maciej Decyk": ("Maciej", "Decyk", "Decyk", "Kraśnik", "Uczciwy pozwany przez Macieja Łysaka o sznur na Rokicinie (1758)"),
    "Wawrzyniec Biegaj": ("Wawrzyniec", "Biegaj", "Biegaj", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki, zwolniony od ciężarów na rok i 6 niedziel (1758–1759)"),
    "Marcin Starobrat": ("Marcin", "Starobrat", "Starobrat", "Kraśnik", "Zmarły pradziad Macieja Łysaka i świadek (1758)"),
    "Szymon Starobrat": ("Szymon", "Starobrat", "Starobrat", "Kraśnik", "Zmarły dziad Macieja Łysaka, właściciel sznura na Rokicinie (1758)"),
    "Franciszek Pełka": ("Franciszek", "Pełka", "Pełka", "Kraśnik", "Uczciwy nowo budujący się, zwolniony od podatków pospolitych na pół roku (1758)"),
    "Piotr Rodzonek": ("Piotr", "Rodzonek", "Rodzonek", "Kraśnik", "Uczciwy obwiniony o pobicie i poszkodowany w zbożu (1758–1759)"),
    "Marcin Rymarczyk": ("Marcin", "Rymarczyk", "Rymarczyk", "Kraśnik", "Sławetny deputowany do wizji i świadek (1758–1759)"),
    "Bartłomiej Celek": ("Bartłomiej", "Celek", "Celek", "Kraśnik", "Uczciwy oskarżony o szkodę w tatarce Piotra Rodzonka (1758)"),
    "Stanisław Rodzonek": ("Stanisław", "Rodzonek", "Rodzonek", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki, brat Piotra Rodzonka (1758–1759)"),
    "Antoni Potokowicz": ("Antoni", "Potokowicz", "Potokowicz", "Kraśnik", "Sławetny mieszczanin kraśnicki, obdarowany pół sznurkiem łąki na Rokicinie (1759)"),
    "Grzegorz Gromko": ("Grzegorz", "Gromko", "Gromko", "Kraśnik", "Uczciwy kwitujący szwagra Sebastiana Pawlickiego z 19 złt (1759)"),
    "Sebastian Pawlicki": ("Sebastian", "Pawlicki", "Pawlicki", "Kraśnik", "Uczciwy szwagier Grzegorza Gromka (1759)"),
    "Franciszek Pankiewicz": ("Franciszek", "Pankiewicz", "Pankiewicz", "Kraśnik", "Urodzony, manifestant przeciw Wojciechowi Wilkowi (1759)"),
    "Wojciech Wilk": ("Wojciech", "Wilk", "Wilk", "Kraśnik", "Uczciwy mieszczanin kraśnicki (1759)"),
    "Piotr Tokarczyk młodszy": ("Piotr", "Tokarczyk (młodszy)", "Tokarczyk", "Kraśnik (Piaski)", "Uczciwy młodzian z Przedmieścia Piasków (1759)"),
    "Stanisław Wolak": ("Stanisław", "Wolak", "Wolak", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki (1759)"),
    "Matyasz Ptaszyk": ("Matyasz", "Ptaszyk", "Ptaszyk, Mateusz", "Stróża", "Pracowity poddany ze wsi Stróży, pobity przez Pawła Frugę (1759)"),
    "Marianna Ptaszykowa": ("Marianna", "Ptaszyk", "Ptaszykowa", "Stróża", "Żona Matyasza Ptaszyka ze Stróży, pobita przez Pawła Frugę (1759)"),
    "Szymon Nowacki": ("Szymon", "Nowacki", "Nowacki", "Kraśnik", "Uczciwy magister kunsztu szewskiego, komornik u W. Stachowicza (1759)"),
    "Wojciech Stachowicz": ("Wojciech", "Stachowicz", "Stachowicz", "Kraśnik", "Gospodarz domu, w którym mieszkał Szymon Nowacki (1759)"),
    "Jan Jajczyk": ("Jan", "Jajczyk", "Jajczyk", "Kraśnik", "Przyjaciel przy wizji tatarki Wojciecha Ćwichy (1759)"),
    "Jan Lonart": ("Jan", "Lonart", "Lonart", "Kraśnik", "Mieszczanin kraśnicki, przyjaciel przy wizji (1759)"),
    "Wawrzyniec Tokarz": ("Wawrzyniec", "Tokarz", "Tokarz", "Kraśnik (Podlesie)", "Uczciwy oskarżony o szkodę w tatarce W. Ćwichy (1759)"),
    "Antoni Witek": ("Antoni", "Witek", "Witek", "Kraśnik (Podlesie)", "Uczciwy oskarżony o szkodę w tatarce W. Ćwichy (1759)"),
    "Mateusz Zdybł": ("Mateusz", "Zdybł", "Zdybł", "Kraśnik (Podlesie)", "Uczciwy przedmieszczanin kraśnicki (1759)"),
    "Matyasz Zdybł z Pasieki": ("Matyasz", "Zdybł (z Pasieki)", "Zdybł", "Kraśnik (Pasieka)", "Pracowity poddany z Pasieki, pobity przez J. Skarzyńskiego (1759)"),
    "Józef Skarzyński": ("Józef", "Skarzyński", "Skarzyński, Skarżyński", "Kraśnik", "Ślusarczyk, sprawca pobicia Matyasza Zdybła z Pasieki (1759)"),
    "Matyasz Fruziński": ("Matyasz", "Fruziński", "Fruziński, Krusiński?", "Kraśnik", "Uczciwy obecny przy pobiciu Matyasza Zdybła (1759)"),
    "Andrzej Piątek": ("Andrzej", "Piątek", "Piątek, Piatek", "Kraśnik", "5-letnie dziecko, syn Zofii, pokąsane przez wieprza (1759)"),
    "Zofia Piątkowa": ("Zofia", "Piątek", "Piątkowa", "Kraśnik", "Matka 5-letniego Andrzeja Piątka (1759)"),
    "Mateusz Głosik": ("Mateusz", "Głosik", "Głosik", "Kraśnik (przedmieście)", "Parobek u Wojciecha Tokarza, pobity przez poddanych z Wyżnicy (1759)"),
    "Wojciech Tokarz": ("Wojciech", "Tokarz", "Tokarz", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki, gospodarz M. Głosika (1759)"),
    "Jan Młynarczyk": ("Jan", "Młynarczyk", "Młynarczyk", "Wyżnica", "Pracowity poddany ze wsi Wyżnicy, oskarżony o pobicie M. Głosika (1759)"),
    "Paweł Kołtak": ("Paweł", "Kołtak", "Kołtak, Koszak?", "Wyżnica", "Pracowity poddany ze wsi Wyżnicy, oskarżony o pobicie M. Głosika (1759)"),
    "Mateusz Marek": ("Mateusz", "Marek", "Marek", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki, pobity z żoną na gruncie Rzatkowskiego (1759)"),
    "Krystyna Markowa": ("Krystyna", "Marek", "Markowa", "Kraśnik (przedmieście)", "Żona Mateusza Marka (1759)"),
    "Szymon Marzec": ("Szymon", "Marzec", "Marzec", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki (1759)"),
    "Marcin Kwiatkowski": ("Marcin", "Kwiatkowski", "Kwiatkowski", "Kraśnik", "Uczciwy mieszczanin kraśnicki, pozwany przez A. Okonia (1759)"),
    "Andrzej Majewski": ("Andrzej", "Majewski", "Majewski, Maiewski, Andrzey", "Kraśnik", "Uczciwy magister kunsztu kowalskiego (1759)"),
    "Franciszek Olcha": ("Franciszek", "Olcha", "Olcha", "Kraśnik", "Świadek przy kłótni A. Panka z A. Majewskim i J. Szubertowskim (1759)"),

    # Partia 6
    "Sebastian Sudolski": ("Sebastian", "Sudolski", "Sudolski, Sudelski?, Sobestyan", "Kraśnik", "Uczciwy donator zrzekający się placu na rzecz Antoniego Potokowicza (1759)"),
    "Szmul Leybusiewicz": ("Szmul", "Leybusiewicz", "Leybusiewicz", "Kraśnik", "Niewierny obywatel kraśnicki, poszkodowany przez Szymona Kobiałkę (1759)"),
    "Szmula Leybusiewicz": ("Szmul", "Leybusiewicz", "Leybusiewicz", "Kraśnik", "Niewierny obywatel kraśnicki, poszkodowany przez Szymona Kobiałkę (1759)"),
    "Wojciech Hayda": ("Wojciech", "Hayda", "Hayda", "Sercin", "Pracowity poddany ze wsi Sercina, nabywca wołów od Łukasza Pałki (1759)"),
    "Jan Żak": ("Jan", "Żak", "Żak", "Wyżnica", "Pracowity świadek z Wyżnicy (1759)"),
    "Jakub Hayda": ("Jakub", "Hayda", "Hayda", "Wyżnica", "Pracowity świadek z Wyżnicy (1759)"),
    "Jakiel Rzeźnik": ("Jakiel", "Rzeźnik", "Rzeźnik, Jakub", "Kraśnik", "Niewierny aktor przeciwko A. Suliczyńskiemu i A. Posuniakowi (1759)"),
    "Matyasz Marek": ("Matyasz", "Marek", "Marek", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki, strona ugody z A. Rzatkowskim (1759)"),
    "Chaimek": ("Chaimek", "N. (starozakonny)", "Chaimek", "Kraśnik", "Starozakonny obywatel kraśnicki, wierzyciel D. Frankiewicza (1759)"),
    "Jadwiga Rzatkowska": ("Jadwiga", "Rzatkowski", "Rzatkowska, Hedvigis", "Kraśnik", "Sławetna świadek w sprawie Marcina Morela przeciw Matyaszowi Frudze (1759)"),
    "Agnieszka Pieniakowska": ("Agnieszka", "Pieniakowski", "Pieniakowska, Agnes", "Kraśnik", "Uczciwa świadek w sprawie Marcina Morela przeciw Matyaszowi Frudze (1759)"),
    "Wojciech Wydomski": ("Wojciech", "Wydomski", "Wydomski, Woyciech", "Kraśnik", "Pracowity manifestant przeciw Sz. Szajewskiemu o wadliwe buty (1759)"),
    "Szymon Szajewski": ("Szymon", "Szajewski", "Szajewski, Czajkowski?", "Kraśnik", "Uczciwy mieszczanin kraśnicki, szewc (1759)"),
    "Franciszka Warmińska": ("Franciszka", "Warmiński", "Warmińska", "Kraśnik", "Urodzona, żona Marcina Warmińskiego (1759)"),
    "Marcin Warmiński": ("Marcin", "Warmiński", "Warmiński", "Kraśnik", "Urodzony, mąż Franciszki Warmińskiej (1759)"),
    "Anna Tokarzowa": ("Anna", "Tokarz", "Tokarzowa, Tokarowa", "Kraśnik", "Uczciwa świadek w sprawie A. Mazurkiewicza przeciw M. Warmińskiemu (1759)"),
    "Jan Okoń": ("Jan", "Okoń", "Okoń", "Kraśnik", "Uczciwy mieszczanin kraśnicki, skazany za znieważenie ks. Proboszcza (1759)"),
    "Tomasz Łukasiewicz": ("Tomasz", "Łukasiewicz", "Łukasiewicz", "Kraśnik", "Jegomość Pan gubernator miejski XX Kanoników Regularnych Lateraneńskich (1759)"),
    "Paweł Piasecki": ("Paweł", "Piasecki", "Piasecki", "Kraśnik", "Pozwany przez ławnika Adama Radłę o szkody w sadzie (1759)"),
    "Marianna Jędrzejkowa": ("Marianna", "Jędrzejek", "Jędrzejkowa", "Wyżnica", "Pracowita świadek z Wyżnicy w sprawie Mazurkiewicza z Warmińskim (1759)"),
    "Marcin Rymarz": ("Marcin", "Rymarz", "Rymarz", "Kraśnik (przedmieście)", "Uczciwy sąsiad Wawrzyńca Biegaja (1759)"),
    "Wojciech Ziemba": ("Wojciech", "Ziemba", "Ziemba", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki, sąsiad W. Biegaja (1759)"),
    "Andrzej Rymarczyk": ("Andrzej", "Rymarczyk", "Rymarczyk", "Kraśnik", "Sąsiad sznura na Rokicinie kupionego przez F. Barankiewicza (1759)"),
    "Elżbieta Morelowa": ("Elżbieta", "Morel", "Morelowa", "Kraśnik", "Donatorka wieczysta (1759)"),
    "Piotr Tokarz młodszy": ("Piotr", "Tokarz (młodszy)", "Tokarz", "Kraśnik", "Uczciwy aresztujący ćwierć pola Fiedora Kowalczyka (1759)"),
    "Frydor Kowalczyk": ("Frydor", "Kowalczyk", "Kowalczyk, Fiedor, Fiedor Kowalczyk", "Kraśnik (przedmieście Piaski)", "Uczciwy przedmieszczanin kraśnicki, posiadacz na Piaskach (1759)"),
    "Kazimierz Żukowicz": ("Kazimierz", "Żukowicz", "Żukowicz, Żukowski?", "Modliborzyce", "Uczciwy mieszczanin modliborski, aktor o zgubioną piłę (1759)"),
    "Fiszka Zelman Lewkowicz": ("Fiszka", "Zelman Lewkowicz", "Zelman Lewkowicz, Firka, Birka", "Kraśnik", "Starozakonny obywatel kraśnicki, pozwany o zgubioną piłę (1759)"),
    "Katarzyna Piotrowska": ("Katarzyna", "Piotrowski", "Piotrowska", "Kraśnik", "Jmć Pani kwitująca Marcinową Morelową z 48 złt (1759)"),
    "Antoni Piotrowski": ("Antoni", "Piotrowski", "Piotrowski", "Kraśnik", "Syn Katarzyny Piotrowskiej (1759)"),
    "Marcinowa Kozina": ("Marcinowa", "Koza", "Kozina", "Kraśnik", "Uczciwa mieszczka kraśnicka, pobita przez Marcina i Józefa Kozów (1759)"),
    "Izaak Kotlarz": ("Izaak", "Kotlarz", "Kotlarz", "Kraśnik", "Starozakonny obywatel kraśnicki, manifestant przeciw M. Żukowskiemu (1759)"),
    "Maciej Żukowski": ("Maciej", "Żukowski", "Żukowski, Sułkowski?", "Kraśnik", "Uczciwy magister kotlarski, pozwany przez Izaaka Kotlarza (1759)"),
    "Antoni Pyzik": ("Antoni", "Pyzik", "Pyzik, Pirik?", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki (1759)"),
    "Szymon Antonik": ("Szymon", "Antonik", "Antonik", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki, pozwany przez A. Pyzika (1759)"),
    "Ewa Pieńkowa": ("Ewa", "Pieńko", "Pieńkowa, Pienkowa", "Kraśnik (przedmieście)", "Uczciwa świadek w sprawie Pyzika przeciw Antonikowi (1759)"),
    "Piotr Kilianek": ("Piotr", "Kilianek", "Kilianek", "Kraśnik (przedmieście)", "Sąsiad przy sprawie Pyzika przeciw Antonikowi (1759)"),
    "Marianna Kiliankowa": ("Marianna", "Kilianek", "Kiliankowa", "Kraśnik (przedmieście)", "Świadek w sprawie Pyzika przeciw Antonikowi (1759)"),
    "Marcin Zdybł": ("Marcin", "Zdybł", "Zdybł, Zdyb, Martinus Zdyb", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki, poręczyciel i świadek (1759)"),
    # Partia 7
    "Kazimierz Tokarski": ("Kazimierz", "Tokarski", "Tokarski", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki, wierzyciel z dekretu (1759)"),
    "Matyasz Łypa": ("Matyasz", "Łypa", "Łypa", "Kraśnik (przedmieście)", "Młodzian, syn Wojciecha Łypy, obwiniony o pobicie exaktora (1759)"),
    "Wojciech Łypa": ("Wojciech", "Łypa", "Łypa", "Kraśnik (przedmieście)", "Ojciec Matyasza Łypy (1759)"),
    "Wojciech Szubertowski": ("Wojciech", "Szubertowski", "Szubertowski", "Kraśnik", "Uczciwy świadek w sprawie exaktora A. Rzatkowskiego (1759)"),
    "Antoni Tokarz": ("Antoni", "Tokarz", "Tokarz, Antoni Tokarczyk", "Kraśnik", "Uczciwy młodzian, syn Pawłowej Tokarowej, świadek kwitacji (1759–1760)"),
    "Maciej Lonart": ("Maciej", "Lonart", "Lonart, Maciey Lonart, Matyasz Lonart", "Kraśnik (przedmieście)", "Uczciwy młodzian z Przedmieścia Kraśnickiego, poszkodowany (1759)"),
    "Izaak Boruchowicz": ("Izaak", "Boruchowicz", "Boruchowicz", "Kraśnik", "Niewierny obywatel kraśnicki, zastawnik rzeczy z Popkowic (1759)"),
    "Stanisław Jarzycki": ("Stanisław", "Jarzycki", "Jarzycki, Pan Stanisław z Popkowic", "Popkowice", "Szlachetny pan z Popkowic, zastawiający u Izaaka Boruchowicza (1759)"),
    "Szymon Pniewowski": ("Szymon", "Pniewowski", "Pniewowski", "Kraśnik", "Sławetny ławnik kraśnicki (1759)"),
    "Wojciech Pora": ("Wojciech", "Pora", "Pora", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki, świadek graniczny od 40 lat (1759)"),
    "Matyasz Latosiewicz": ("Matyasz", "Latosiewicz", "Latosiewicz", "Kraśnik", "Uczciwy młodzian, syn Grzegorza Pilaszkiewicza (1759)"),
    "Antoni Sulikowski": ("Antoni", "Sulikowski", "Sulikowski", "Kraśnik", "Posłaniec sądowy z obysłaniem do Grzegorza Pilaszkiewicza (1759)"),
    "Szlama": ("Szlama", "N. (starozakonny)", "Szlama", "Kraśnik", "Starozakonny obywatel kraśnicki, handlarz skórami (1759)"),
    "Jan Zdybł": ("Jan", "Zdybł", "Zdybł, Jan Zdybeł", "Kraśnik", "Uczciwy mieszczanin kraśnicki, pozwany przez Szlamę (1759)"),
    "Wawrzyniec Paluchowski": ("Wawrzyniec", "Paluchowski", "Paluchowski", "Sieniawa", "Uczciwy mistrz murarski, mieszczanin sieniawski, szwagier J. Kaczorowskiego (1759)"),
    "Józef Kaczorowski": ("Józef", "Kaczorowski", "Kaczorowski", "Sieniawa", "Uczciwy młodzian, mieszczanin sieniawski, szwagier W. Paluchowskiego (1759)"),
    "Kazimierz Michalski": ("Kazimierz", "Michalski", "Michalski", "Sieniawa", "Uczciwy mistrz murarski, mieszczanin sieniawski (1759)"),
    "Lejbuś": ("Lejbuś", "N. (starozakonny)", "Lejbuś, Laybuś", "Kraśnik", "Niewierny obywatel kraśnicki, gospodarz domu (1759)"),
    "Bartłomiej Michalski": ("Bartłomiej", "Michalski", "Michalski", "Kraśnik / Liśnik", "Uczciwy mistrz murarski (1759)"),
    "Sora": ("Sora", "N. (starozakonna)", "Sora", "Kraśnik", "Żydówka, wierzycielka (1759)"),
    "Krzysztof Wąsik": ("Krzysztof", "Wąsik", "Wąsik, Wąsyk", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki, manifestant przeciw M. Wiatrównie (1759)"),
    "Maria Wiatrówna": ("Maria", "Wiatrówna", "Wiatrówna, Marya Wiatrowna", "Kraśnik", "Uczciwa panna, pozwana przez Krzysztofa Wąsika (1759)"),
    "Tomasz Młynarczyk": ("Tomasz", "Młynarczyk", "Młynarczyk", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki, taksator (1759)"),
    "Bartłomiej Obyła": ("Bartłomiej", "Obyła", "Obyła", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki, taksator i nabywca pola (1759)"),
    "Marcin Drozdek": ("Marcin", "Drozdek", "Drozdek", "Kraśnik (przedmieście)", "Uczciwy sąsiad miedzy na Zarzeczu (1759)"),
    "Łukasz Rymarz": ("Łukasz", "Rymarz", "Rymarz", "Kraśnik (przedmieście)", "Sąsiad miedzy na Zarzeczu (1759)"),
    "Sobestyan Knołoski": ("Sobestyan", "Knołoski", "Knołoski, Knokosy", "Kraków / Kraśnik", "Sławetny woźny miejski kraśnicki, rodem z Krakowa (1759)"),
    "Józef Zagórski": ("Józef", "Zagórski", "Zagórski, Zagurski", "Kraśnik", "Uczciwy mistrz kunsztu stolarskiego, poszkodowany (1759)"),
    "Andrzej Marczewicz": ("Andrzej", "Marczewicz", "Marczewicz", "Kraśnik", "Uczciwy mistrz kunsztu bednarskiego (1759)"),
    "Maciej Taraszkiewicz": ("Maciej", "Taraszkiewicz", "Taraszkiewicz, Mathias Taraszkiewicz", "Kraśnik", "Uczciwy świadek w sprawie Mikołaja Nowaka przeciw W. Pałce (1759)"),
    "Marcinowa Zdybłowa": ("Marcinowa", "Zdybł", "Zdybłowa", "Kraśnik (przedmieście)", "Przedmieszczanka kraśnicka, żona Marcina Zdybła, kucharka na weselu (1759)"),
    "Mateusz Szkoracz": ("Mateusz", "Szkoracz", "Szkoracz, Mathaeus Skoracz", "Kraśnik", "Uczciwy aktor przeciw Jakubowi Rzatkowskiemu (1759)"),
    "Jakub Rzatkowski": ("Jakub", "Rzatkowski", "Rzatkowski, Jacobus Rzatkowski", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki, pozwany przez M. Szkoracza (1759)"),
    "Zofia Grymkowa": ("Zofia", "Grymek", "Grymkowa", "Kraśnik", "Uczciwa wdowa, świadek w sprawie Szkoracza z Rzatkowskim (1759)"),
    "Antoni Pawłowski": ("Antoni", "Pawłowski", "Pawłowski", "Kraśnik", "Uczciwy mieszczanin kraśnicki, wnioskodawca kondescensji (1759)"),
    "Matyaszowa Brychowa": ("Matyaszowa", "Brych", "Brychowa", "Kraśnik", "Uczciwa zmarła posiadaczka domostwa w Kraśniku (1759)"),
    "Bartłomiejowa Łazarzowa": ("Bartłomiejowa", "Łazarz", "Łazarzowa", "Kraśnik", "Pracowita posiadaczka secundi voti domostwa po Brychowej (1759)"),
    # Partia 8
    "Paweł Frączek": ("Paweł", "Frączek", "Frączek, Frąszka?, Paweł Frącka?", "Kraśnik", "Uczciwy sprawca zapruszenia ognia w domostwie Brychowej/Łazarzowej (1759)"),
    "Antoni Rzepecki": ("Antoni", "Rzepecki", "Rzepecki", "Koprzywnica", "Uczciwy mieszczanin koprzywnicki, aktor w sprawie o dług (1759)"),
    "Mikołaj Pawka": ("Mikołaj", "Pawka", "Pawka", "Kraśnik", "Uczciwy mieszczanin kraśnicki, pozwany o dług przez A. Rzepeckiego (1759)"),
    "Kacper Jasek": ("Kacper", "Jasek", "Jasek, Kacper Jaśko?", "Popkowice", "Pracowity z Popkowic, zastawiający żupan u I. Leybusiewicza (1759)"),
    "Izrael Leybusiewicz": ("Izrael", "Leybusiewicz", "Leybusiewicz", "Kraśnik", "Niewierny obywatel kraśnicki, zastawnik żupana (1759)"),
    "Maciej Pokornicki": ("Maciej", "Pokornicki", "Pokornicki", "Kraśnik (przedmieście Wójtowskie)", "Uczciwy przedmieszczanin wójtowski, poszkodowany przez Majera Rzeźnika (1759)"),
    "Majer Rzeźnik": ("Majer", "Rzeźnik", "Rzeźnik, Magier Rzeźnik", "Kraśnik", "Niewierny obywatel kraśnicki, rzeźnik (1759)"),
    "Paweł Rajca": ("Paweł", "Rajca", "Rajca, Rayca", "Kraśnik", "Mieszczanin kraśnicki aresztujący ćwierć pola na Łoposzce (1759)"),
    "Wojciech Pas": ("Wojciech", "Pas", "Pas", "Kraśnik", "Uczciwy mieszczanin kraśnicki aresztujący ćwierć pola na Łoposzce (1759)"),
    "Albert Zarzycki": ("Albert", "Zarzycki", "Zarzycki, Alberty Zarzycki", "Lublin / Kraśnik", "Serviens bez autentyku lubelskiego obwiniony o poranienie Żydów (1755–1759)"),
    "Dawid Krawiec": ("Dawid", "Krawiec", "Krawiec", "Kraśnik", "Starozakonny obywatel kraśnicki, poszkodowany przez A. Zarzyckiego (1759)"),
    "Wojciech Zarzycki": ("Wojciech", "Zarzycki", "Zarzycki", "Lublin", "Uczony balwierz lubelski opatrujący rany Dawida Krawca (1759)"),
    "Joachim Karabasz": ("Joachim", "Karabasz", "Karabasz, Joachim Karabacz?", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki, pozwany przez K. Wąsika (1760)"),
    "Katarzyna Janiewska": ("Katarzyna", "Janiewska", "Janiewska, Gośkowiczówna", "Kraśnik (przedmieście Zarzecze)", "Uczciwa donatorka ćwierci roli na Zarzeczu na pogrzeb matki (1760)"),
    "Józef Pulanek": ("Józef", "Pulanek", "Pulanek", "Kraśnik (przedmieście Zarzecze)", "Kuśnierz, sąsiad miedzy na Zarzeczu (1760)"),
    "Adam Zalewski": ("Adam", "Zalewski", "Zalewski", "Kraśnik", "Sławetny ławnik kraśnicki, sąsiad miedzy na Zarzeczu (1760)"),
    "Józef Pałka": ("Józef", "Pałka", "Pałka", "Kraśnik (przedmieście Zarzecze)", "Uczciwy nabywca ćwierci roli na Zarzeczu od K. Janiewskiej (1760)"),
    "Katarzyna Pałkowa": ("Katarzyna", "Pałka", "Pałkowa", "Kraśnik (przedmieście Zarzecze)", "Żona Józefa Pałki, nabywczyni ćwierci roli na Zarzeczu (1760)"),
    "Józef Skórzyński": ("Józef", "Skórzyński", "Skórzyński, Józef Skurzyński", "Kraśnik", "Szewczyk nieprzysięgły miejski, poszkodowany (1760)"),
    "Wojciech Droś": ("Wojciech", "Drąś", "Drąś, Drąg?, Drąs, Droś", "Kraśnik (przedmieście)", "Uczciwy obywatel / przedmieszczanin kraśnicki (1757–1760)"),
    "Katarzyna Wójcikowa": ("Katarzyna", "Wójcik", "Wójcikowa, Tokarówna", "Kraśnik", "Żona Krzysztofa Wójcika, z domu Tokarówna (1760)"),
    "Krzysztof Wójcik": ("Krzysztof", "Wójcik", "Wójcik", "Kraśnik", "Mąż Katarzyny z Tokarów, pozwany przez M. Nowaka (1760)"),
    "Pawłowa Tokarowa": ("Pawłowa", "Tokarz", "Tokarowa", "Kraśnik", "Matka młodziana Antoniego Tokarza (1760)"),
    "Mikołaj Nowacki": ("Mikołaj", "Nowacki", "Nowacki", "Kraśnik", "Uczciwy mieszczanin kraśnicki, świadek anonsu przeciw A. Sulikowskiemu (1760)"),
    "Moszek Bracznowicz": ("Moszek", "Bracznowicz", "Bracznowicz, Moszek", "Kraśnik", "Starozakonny obywatel kraśnicki, zastawnik fantów A. Posuniaka (1760)"),
    "Wiktoria Tokarówna": ("Wiktoria", "Tokarówna", "Tokarówna", "Kraśnik", "Panna de giente Tokarówna, pozwana przez M. Nowaka (1760)"),
    "Wojciech Koza": ("Wojciech", "Koza", "Koza", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki, manifestant przeciw A. Pance (1760)"),
    "Bartłomiej Celey": ("Bartłomiej", "Celey", "Celey, Bartłomiej Celay", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki, nabywca kwatery pola na Zarzeczu (1760)"),
    "Marcin Droś": ("Marcin", "Droś", "Droś, Marcin Drąś", "Kraśnik (przedmieście Zarzecze)", "Uczciwy sąsiad miedzy na Zarzeczu (1760)"),
    "Maciej Piotroszczyk": ("Maciej", "Piotroszczyk", "Piotroszczyk", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki, sąsiad przy intromisji B. Celeya (1760)"),
    "Andrzej Piotroszczyk": ("Andrzej", "Piotroszczyk", "Piotroszczyk", "Kraśnik (przedmieście)", "Przedmieszczanin kraśnicki, sąsiad przy intromisji B. Celeya (1760)"),
    "Marianna Mandatka": ("Marianna", "Mandatka", "Mandatka", "Kraśnik", "Zmarła żona, po której nastąpiła sukcesja (1760)"),
    "Agnieszka Kawecka": ("Agnieszka", "Kawecka", "Kawecka", "Kraśnik", "Uczciwa wdowa, pozwana przez ławnika Sz. Pniewowskiego (1760)"),
    "Kawecka wdowa": ("Agnieszka", "Kawecka", "Kawecka", "Kraśnik", "Uczciwa wdowa, pozwana przez ławnika Sz. Pniewowskiego (1760)"),
    "Łapina wdowa": ("Bartłomiejowa", "Łapka", "Łapina wdowa, Łapczyna", "Kraśnik", "Uczciwa wdowa, matka służącej u ławnika Sz. Pniewowskiego (1760)"),
    "Bartłomiejowa Łapczyna": ("Bartłomiejowa", "Łapka", "Łapina wdowa, Łapczyna", "Kraśnik", "Uczciwa wdowa, matka służącej u ławnika Sz. Pniewowskiego (1760)"),
    "Franciszek Pała": ("Franciszek", "Pała", "Pała, Franciszek Pałka", "Kraśnik", "Uczciwy manifestant pobity przez Antoniego Maćka (1760)"),
    "Antoni Maciek": ("Antoni", "Maciek", "Maciek, alias wdowy synek", "Kraśnik (przedmieście)", "Pozwany o pobicie Franciszka Pały w gospodzie (1760)"),
    "Monika Grzegorzowa": ("Monika", "Grzegorzowa", "Grzegorzowa, Gryszyni Myśliczki?", "Kraśnik", "Pozwana przez Sz. Pniewowskiego o plotki (1760)"),
    "Wojciech Trujczak": ("Wojciech", "Trujczak", "Trujczak, Wojciech Trojczak", "Kraśnik (przedmieście)", "Uczciwy przedmieszczanin kraśnicki, strona ugody z G. Jardzikiem (1760)"),
    "Jan Śliwa": ("Jan", "Śliwa", "Śliwa, Jan Śliski?", "Kraśnik", "Uczciwy aktor przeciw S. Pawlickiemu i G. Grąbce (1760)"),
    "Grzegorz Grąbka": ("Grzegorz", "Grąbka", "Grąbka, Grzegorz Gronka", "Kraśnik", "Uczciwy pozwany w sprawie Jana Śliwy (1760)"),
}

SKIP_NO_FULLNAME = {
    "Wojewódzkie Archiwum Państwowe w Lublinie",
    "F. Doliński",
    "Konopacki",
    "Rojza",
    "Kachna wdowa",
    "Wójt kraśnicki",
    "Bractwo Różańcowe",
    "Moszek",
    "Gierszon",
    "Żona Jana Wróbla",
    "Franciszka Czukrowskiego żona",
    "Ordynat Zamoyski",
    "Frejda",
    "Syn Janowej Garczyńskiej",
    "Icek",
    "Chrzanowski",
    "Kownacki",
    "Kanonicy Regularni Lateraneńscy w Kraśniku",
    "Żona Adama Radły",
    "Żona Adama Posuniaka",
    "Bartłomiej",
    "Etlina",
    "Szachna wdowa",
    "Starosta Lipnicki",
    "Suchodolski",
    "Żona Mateusza Zdybła",
    "Żona Marcina Warmińskiego",
    "Żona Antoniego Mazurkiewicza",
    "Ksiądz Proboszcz kraśnicki",
    "Ksiądz Zagórski",
    "Żona Szymona Antonika",
    "Żona Antoniego Pyzika",
    "Pan Architekt",
    "Żona Wojciecha Pałki",
    "Żona Mateusza Szkoracza",
    "Żona Jakuba Rzatkowskiego",
    "Córka Łapinej wdowy",
}

gen_data = []
index_map = {}


def merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, wystapienia):
    key = (imie, nazwisko)
    if key not in index_map:
        rec = {
            "lp": 0,
            "imie": imie,
            "nazwisko": nazwisko,
            "wariant_nazwiska": wariant,
            "miejsce": miejsce,
            "funkcja": funkcja,
            "skany_roboczo": "",
            "zakres_lat": "",
            "liczba_wystapien": 0,
            "wystapienia": [],
        }
        gen_data.append(rec)
        index_map[key] = rec
    rec = index_map[key]
    existing = {(w["skan"], w["rok"], w["rola"]) for w in rec["wystapienia"]}
    for w in wystapienia:
        tup = (w["skan"], w["rok"], w["rola"])
        if tup not in existing:
            rec["wystapienia"].append(w)
            existing.add(tup)
    rec["liczba_wystapien"] = len(rec["wystapienia"])
    seen_skany = []
    for w in sorted(rec["wystapienia"], key=lambda x: x["skan"]):
        tag = f"#{w['skan']}"
        if tag not in seen_skany:
            seen_skany.append(tag)
    rec["skany_roboczo"] = ", ".join(seen_skany)
    years = sorted({int(w["rok"]) for w in rec["wystapienia"] if str(w["rok"]).isdigit()})
    if years:
        rec["zakres_lat"] = str(years[0]) if years[0] == years[-1] else f"{years[0]}–{years[-1]}"


for rec in main_data:
    nr = int(rec["nr_skanu"])
    raw = rec.get("osoby_i_podmioty", "")
    if "Brak podmiotów" in raw or "Brak nowych podmiotów" in raw:
        continue
    rok_match = re.findall(r"\b17\d{2}\b|\b18\d{2}\b", rec.get("data_rok", ""))
    rok = rok_match[0] if rok_match else "1757"
    for item in [x.strip() for x in raw.split(";") if x.strip()]:
        role_match = re.search(r"\(([^)]+)\)\s*$", item)
        rola = role_match.group(1).strip() if role_match else "Wystąpienie"
        entity_part = item[:role_match.start()].strip() if role_match else item
        entity = re.sub(r"\[[^\]]+\]", "", entity_part).strip()
        entity = re.sub(r"\s+", " ", entity).strip()
        if entity in SKIP_NO_FULLNAME:
            continue
        if entity not in CANON:
            raise ValueError(f"Nieznany podmiot w skanie #{nr}: {entity!r}")
        imie, nazwisko, wariant, miejsce, funkcja = CANON[entity]
        merge_or_add(imie, nazwisko, wariant, miejsce, funkcja, [{"skan": nr, "rok": rok, "rola": rola}])

gen_data.sort(key=lambda x: (x["nazwisko"].lower(), x["imie"].lower()))
for idx, p in enumerate(gen_data, 1):
    p["lp"] = idx

out_json = "/home/ubuntu/workspace/Gen/gen_data_j37_part1_8.json"
with open(out_json, "w", encoding="utf-8") as f:
    json.dump(gen_data, f, ensure_ascii=False, indent=2)

out_csv = "/home/ubuntu/workspace/Gen/krasnik_j37_slownik_genealogiczny.csv"
with open(out_csv, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow(["Lp", "Nazwisko", "Imię", "Miejsce", "Funkcja społeczna / zawód", "Skany źródłowe", "Zakres lat", "Liczba wzmianek", "Warianty nazwiska"])
    for p in gen_data:
        writer.writerow([
            p["lp"],
            p["nazwisko"],
            p["imie"],
            p["miejsce"],
            p["funkcja"],
            p["skany_roboczo"],
            p["zakres_lat"],
            p["liczba_wystapien"],
            p["wariant_nazwiska"],
        ])

total_mentions = sum(p["liczba_wystapien"] for p in gen_data)
print(f"Zapisano {len(gen_data)} profili ({total_mentions} wzmianek) do {out_json} i {out_csv}")
