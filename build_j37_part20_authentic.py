import json

SWA_URL = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990317"

records = [
    {
        "nr_skanu": 476,
        "pagina": "fol. 234v",
        "data_rok": "1760 (24 XII? / przed św. Jana)",
        "osoby_i_podmioty": (
            "Szymon Moszkowicz (starozakonny, manifestant); "
            "Ryfka Moszkowiczowa [Ryfka de giente Jaskówny] (żona Szymona); "
            "Kazimierz Młynarski (cechmistrz kunsztu szewskiego, pozwany); "
            "Pan Cichy [Cichy] (gubernator); "
            "Szymon Scapharia [Szymon dawny wójt] (dawny wójt)"
        ),
        "kategoria": "Manifestacja",
        "opis_sprawy": (
            "Sesja z Feria 4ta ante Festum S. Joannis (1760 r.): manifestacja starozakonnego Szymona Moszkowicza z żoną "
            "Ryfką przeciwko cechmistrzowi Kazimierzowi Młynarskiemu, który bez opowiedzenia się magistratowi przyszedł "
            "z braćmi cechowymi do domu manifestanta, zrabował go, zelżył i zarzucił żonie złamanie prawa fundatorskiego; "
            "świadkowie: gubernator Pan Cichy i dawny wójt Szymon Scapharia."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "Actum Coram Officyo Advocatiali et Scabinali Jurato Crasnicensi Ferya 4ta ante Festum Sacti Joannis "
            "proxima 1760 anno.\n"
            "Przed Urzędem y aktami ninieyszemi stanowszy personaliter starozakonny Szymon Moszkowicz z żoną swoią "
            "Ryfką de giente Jaskówny solennie y iak naysolenniey manifestował się y protestował przeciwko sławet: "
            "Kazimierza Młynarskiego kunsztu szewskiego Cechmistrza, ktory lubo będąc w kunszcie tym pierwszym "
            "Cechmistrzem według Prawa Cechowego stawać się powinien, ponieważ stał się rabownikiem y stąd Mieyskiemu "
            "odebrał prawa, a do tego Magistratowi według dawnego zwyczaiu nie opowiedział się, ale z swemi bracio "
            "Manifestanta nasedłszy na dom zrabował y niegodziwemi słowy łajał jak mu się podobało, y do tego zadał "
            "manifestanta żonie jakoby miała lżyć Prawo Fundatorskie y pozwany będąc zeznał, że lubo zadał, ale tylko "
            "sam słyszał żadnego świadka przy tym nie było; Jgomość Pan Cichy na ten czas Gubernator był, sław: Szymon "
            "Scapharia Dawny Woyt jako rzetelnie zeznał w ktory materyi qtem manifest[atur] et protest[atur]."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 477,
        "pagina": "fol. 235r (popr. 234)",
        "data_rok": "1757 (9 IX) i 1760",
        "osoby_i_podmioty": (
            "Beruś Szymonowicz (starozakonny mieszczanin lubelski i obywatel kraśnicki, prowadzący wizję); "
            "Jan Szubertowski (ławnik kraśnicki, przy wizji); "
            "Szymon Knieszowski (ławnik kraśnicki, przy wizji); "
            "Mikołaj Biegaj (dawny rajca, sąsiad); "
            "Matyasz Fruga (mieszczanin kraśnicki, sąsiad); "
            "Anna Krzanowska (wdowa, aresztująca wieprzka); "
            "Michał Krzanowski [Michał] (syn Anny Krzanowskiej); "
            "Marcinowa Morelowa (wdowa, pozwana)"
        ),
        "kategoria": "Wizja winiarni i areszt",
        "opis_sprawy": (
            "Sesja z 9 IX 1757 r. (Feria 6ta post Festum Nativitatis B.V. Mariae): wizja winiarni starozakonnego Berusia "
            "Szymonowicza (mieszczanina lubelskiego i obywatela kraśnickiego) przy ławnikach Janie Szubertowskim i "
            "Szymonie Knieszowskim oraz sąsiadach Mikołaju Biegaju i Matyaszu Frudze — potwierdzono, że browar stoi na "
            "jego własnym placu, a winiarnia istnieje od 60 lat. Poniżej dopisany wpis z 1760 r.: areszt Anny Krzanowskiej "
            "wdowy z synem Michałem na wieprzka u Marcinowej Morelowej wdowy (cd. na skanie #478)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "Actum Coram Officyo Advocatiali et Scabinali Jurato Crasn: Ferya 6ta post Festum Nativitatis B.V. Mariae Anno Domini 1757.\n"
            "Wizya Winiarni Starozakonnego Berusia Szymonowicza Miesz: Lubel: obywat: kras: ktory uprosił sobie urzędu "
            "naszego sławetnych mężów Jana Szubertowskiego, Szymona Knieszowskiego, a do tego sąsiadów wiadomych "
            "sławet: Mikołaia Biegaja dawnego raycy, uczciwego Matyasza Frugi Mies: krasni: ktorzy to mężowie przyznali "
            "wyżey wyrażonemu Berusiowi jako od browaru jegoż do węgiel samych stawała sciana browaru plac jego własny, "
            "y jak stoyi spichlerz sciany plac tegoż Berusia równi y tym plac zachodzi co y sama winiarnia będąca przy "
            "tym browarze sześćdziesiąt lat przyznał co jest do akt przyjęto y per Ex[tractum] wydany.\n"
            "Sub eodem actu.\n"
            "Areszt założony od uczciwey Anny Krzanowski wdowy y synem swoim na jmie Michała ktory areszt położyła "
            "na wieprzka u sław: Marcinowy Morelowy wdowy..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 478,
        "pagina": "fol. 235v",
        "data_rok": "1760 (po 27 X)",
        "osoby_i_podmioty": (
            "Anna Krzanowska (wdowa, obywatelka kraśnicka, aktorka); "
            "Franciszek Dziad (mieszkający w browarze XX Kanoników Lateraneńskich, pozwany); "
            "Kanonicy Regularni Lateraneńscy w Kraśniku [XX Kanonicy Lateraneńscy] (właściciele browaru); "
            "Marcinowa Morelowa (wzmiankowana)"
        ),
        "kategoria": "Areszt i dekret",
        "opis_sprawy": (
            "Dokończenie aresztu Anny Krzanowskiej na wieprzka (wartego 20 złt) u Dziada. 'Sub eodem actu': sprawa Anny "
            "Krzanowskiej wdowy przeciwko Franciszkowi Dziadowi z browaru XX Kanoników Lateraneńskich o sprzedanie "
            "targowanego wcześniej za 23 złt 15 gr wieprzka Marcinowej Morelowej — pozwany ma dać 3 grzywny sądowi "
            "per medium, odsiedzieć 1 dzień w więzieniu za kładką, przeprosić aktorkę i zwrócić pieniądze."
        ),
        "kwoty_i_podatki": "20 złt (areszt); 23 złt 15 gr (cena wieprzka); 3 grzywny (kara sądowa)",
        "transkrypcja": (
            "...na ktorego wieprzka dała złot 20 a reszta ma być u Dziada ktory jest bydła y puty zabijać nie "
            "powinna puki się nie rozsądzi.\n"
            "Sub eodem actu.\n"
            "W sprawie przez uczciwą Annę Krzanowską wdowę obywat: kras: aktorkę sprawy osobiscie iedney, a pozwanego "
            "Franciszka Dziada ktory mieszka w browarze u Jch: XX Kanoników Later: a to racyone wieprzka stargowanego "
            "u pozwanego za złot 23 y gr 15. y targ stanął a po tym innym komu innemu przedał y zawód uczynił, y nie "
            "winney wexy przyprowadził, że sławet: Morelowa jest Dekretem zdana ponieważ grzywny dała sądowi. Sąd "
            "sprawiedliwości obopulny schiliwszy się do sprawiedliwości nakazuie ażeby pozwany Dziad za to że trzymał "
            "u siebie pieniądze ma dać grzywien 3. sądowi per medium y wieży dzień jeden siedzieć powinien y solenną "
            "aktorce uczynić powinien Deprekacyą po przeczytanym Dekrecie pozwany ma puść na więzienie za kładką "
            "y puty siedzieć będzie puki według sądu sprawiedliwości nie uczyni."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 479,
        "pagina": "fol. 236r (przekr. 235)",
        "data_rok": "1757 (25 VI)",
        "osoby_i_podmioty": (
            "Pan Jasieński [urodzony Pan Jasieński] (przywożący kotły do wagi miejskiej); "
            "Orocha [Wielmożny JMć Pan Orocha] (skarbnik chełmski, dzierżawca Blinowski)"
        ),
        "kategoria": "Rewizja i ważenie kotłów (Blinów)",
        "opis_sprawy": (
            "Zapis z 25 VI 1757 r.: ważenie w urzędzie miejskim dwóch kotłów miedzianych przywiezionych przez urodzonego "
            "Pana Jasieńskiego z folwarku Blinowskiego (dzierżawy skarbnika chełmskiego Orochy): kocioł gorzałczany "
            "z rurami trzema (82 funty 2,5 ćwierci brutto; 80 funtów 2,5 ćwierci czystej miedzi po wytrąceniu 2 funtów "
            "na brud) oraz kocioł piwny (45 funtów brutto; 44 funty czystej miedzi po wytrąceniu 1 funta na brud)."
        ),
        "kwoty_i_podatki": "Brak (wagi: 82 5/8 funta -> 80 5/8 funta netto; 45 funtów -> 44 funty netto)",
        "transkrypcja": (
            "Działo się w Krasniku Dnia 25 miesiąca czerwca anno 1757.\n"
            "Przywieziono z folwarku Blinowskiego kotłów dwa. Jeden gorzałczany putoraczni z rurami trzema, drugi "
            "kocioł piwny, z tych kotłów gorzałczany ważył z brudem funtów 82 ćwierci dwie y pół ćwierci, wytrąca się "
            "na brud funtów dwa, miedzy ważą funtów 80 ćwierci dwie y pół ćwierci; kocioł piwny ważył funtów 45 "
            "ćwierci 0, na brud wytrąca się funt jeden, zostaie się na miedzi funtów 44 ćwierci 0. Z reparacyą tego "
            "kotła ktore kotły przywiózł urodzony P. Jasieński do urzędu naszego y ważone są przy urzędzie na "
            "prawdziwey wadze y takie odebrał od arendarza że żadney skazy w tych kotłach nie było dla dzierżawy "
            "Wiel: Jgomości Pana Orocha Skarbnika Chełmskiego dzierżawcy Blinowskiego."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 480,
        "pagina": "fol. 236v",
        "data_rok": "1759",
        "osoby_i_podmioty": (
            "Grzegorz Pilaszkiewicz (posiadacz w Wygani); "
            "Tomasz (wspomniany, Wyganie Tomaszowe); "
            "Stanisław (wspomniany, Wyganie Stanisławowe); "
            "Michał Zdybł (wspomniany); "
            "Sebastian Zdybł (posiadacz zatkniętych stai); "
            "Chibnicki [Chibowski / Chibnicki?] (notariusz przysięgły)"
        ),
        "kategoria": "Rewizja Wygania Miejskiego",
        "opis_sprawy": (
            "Rewizja Wygania Miejskiego z 1759 r.: wykaz zasiewów i zatkniętych stai Grzegorza Pilaszkiewicza (8 stai "
            "w Wygani Tomaszowym i Stanisławowym, 2 staje Michała Zdybła, 4 staje żytniska zatknięte) oraz 2 pooranych "
            "stai Sebastiana Zdybła zatkniętych przez urząd wójtowski; podpis: Chibnicki [?] Notarius Juratus."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "Rewizya Wygania Mieyskiego 1759.\n"
            "Imo Grzegorz Pilaszkiewicz w Wygani Tomaszowo y Stanisławowo zasiał stay 8. rzepy, poranych stay dwie "
            "Michała Zdybła do ktorych niema pretensyi y sgrał szkodę. Zytniska stay czworo zatknięte.\n"
            "Sobestyana Zdybła poorane staye dwie zatknięte od urzędu woytowskiego.\n"
            "Chibnicki [Chibowski?] Notarius Juratus."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 481,
        "pagina": "fol. 237v",
        "data_rok": "1827 (14 VII)",
        "osoby_i_podmioty": (
            "F. Doliński [Feliks Doliński] (S.P.P.Kras — Sędzia Pokoju Powiatu Kraśnickiego)"
        ),
        "kategoria": "Klauzula rewizyjna (1827)",
        "opis_sprawy": (
            "Klauzula urzędowa Sądu Pokoju Powiatu Kraśnickiego z 14 VII 1827 r. (na polecenie Trybunału Cywilnego "
            "Województwa Lubelskiego nr 3076), stwierdzająca oprawienie w półskórek księgi nr 21 Miasta Kraśnika "
            "(1757–1760) liczącej karty 1–235; podpis: Feliks Doliński S.P.P.Kras oraz odcisk pieczęci."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "Ninieysza Księga Nro 21. Miasta Krasnika Dekreta Manifesta Wizye Rezygnacye Aresta Od Roku 1757. do 1760. "
            "Obeymuiąca, od Karty Nro 1. do 235. liczbą wtórnie oznaczoną, Nowo w półskórek oprawna dobra. Co wskutek "
            "polecenia Wyższego Trybunału Cywilnego Woiewództwa Lubelskiego z dnia 14. Lipca 1827. roku Nro 3076. przy "
            "podpisaniu y przyciśnieniu Pieczęci Sądu Pokoiu Powiatu Krasnickiego uskutecznione.\n"
            "Felix Doliński S.P.P.Kras [pieczęć]"
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 482,
        "pagina": "Metryka końcowa mikrofilmu",
        "data_rok": "1959 (29 XII)",
        "osoby_i_podmioty": (
            "Wojewódzkie Archiwum Państwowe w Lublinie (instytucja mikrofilmująca)"
        ),
        "kategoria": "Metryka archiwalna",
        "opis_sprawy": (
            "Metryka końcowa mikrofilmu nr 110370 z Wojewódzkiego Archiwum Państwowego w Lublinie (Akta miasta Kraśnika, "
            "tom nr 21, koniec, dn. 29 XII 1959 r.)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "WOJEWÓDZKIE ARCHIWUM PAŃSTWOWE LUBLIN\n"
            "AKTA MIASTA: KRAŚNIKA\n"
            "NR TOMU 21\n"
            "NR MIKROFILMU 110370\n"
            "LAB. MIKROFILM. ARCH. DOKUM. MECHANICZNEJ\n"
            "Koniec\n"
            "DN. 29 M. 12 ROK 1959 r."
        ),
        "link_swa": SWA_URL,
    },
]

out_path = "/home/ubuntu/workspace/Gen/main_data_j37_part20.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)
print(f"Zapisano {len(records)} rekordów do {out_path}")
