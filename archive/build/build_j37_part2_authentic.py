#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Jednostka 37 (sygn. 35/40/0/1/37) — Partia 2 (skany #26–#50 z 482)
Autentyczne transkrypcje dyplomatyczne całych stron i metadane.
"""
import json

SWA_LINK = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990317"

records = [
    {
        "nr_skanu": 26,
        "pagina": "fol. 12r",
        "data_rok": "1757 (1 VII)",
        "osoby_i_podmioty": "Wawrzyniec Janczorkiewicz [Janczarek?] (Aresztujący); Marcin Koza (Pozwany); Łukasz Pałka (Uczciwy aktor); Wojciech Pałka (Uczciwy brat rodzony, pozwany); Teresa Słomkowska (Uczciwa wdowa); Franciszek Barankiewicz (Sławetny ławnik kraśnicki); Krzysztof Pilaszkiewicz (Uczciwy szwagier Barankiewicza)",
        "kategoria": "Dylacja / Libertacja / Wizja szkód",
        "opis_sprawy": "Dokończenie aresztu Wawrzyńca Janczorkiewicza przeciw Marcinowi Kozie, dylacja w sporze braci Łukasza i Wojciecha Pałków o kopaninę na kwaterze pola, roczna libertacja wdowy Teresy Słomkowskiej od fur i narzutów dworskich (szóstaków i trojaków) oraz początek wizji szkód w jęczmieniu, pszenicy i kapuście ławnika Franciszka Barankiewicza.",
        "kwoty_i_podatki": "4 snopy jęczmienia, 2 snopy pszenicy",
        "transkrypcja": (
            "12  11 [przekreślone]\n"
            "rym arestem. naznacza się stronom ażeby z go-\n"
            "towemi dokumentami y bez pozwu\n"
            "stawali.\n\n"
            "Sub eodem actu.\n"
            "W sprawie między uciwym Łukaszem Pał-\n"
            "ką aktorem sprawy, a pozwanymi uciwym\n"
            "woyciechem Pałką Bracią rodzonemi. ato racione\n"
            "kopaniny na grancie alias kwatery pola. sąd\n"
            "ninieyszy uważywszy między stronami\n"
            "kontrowersią a że aktor odwołuje się na\n"
            "swiadkow y sąsiadow ktorym płacił\n"
            "od tey kopaniny aktor. nakazuie Dyla-\n"
            "cyią na przyszłą srodę następuiącą po\n"
            "niedzieli następuiącey ażeby obie stro-\n"
            "ny bez pozwu na termin następuiący\n"
            "stawali z gotowemi dokumentami.\n\n"
            "Sub eodem actu.\n"
            "Do urzędu y aktow ninieyszych P. K: przy-\n"
            "szedłszy Personaliter uciwa Teresa Słom-\n"
            "kowska wdowa upraszała o libertacyią\n"
            "y folgę od fur y narzutow dworskich\n"
            "to Jest szostakow y troiakow którą wy-\n"
            "ży wyrażoną wdowę urząd nasz uwal-\n"
            "nia na Rok cały podatki zaś sądowe\n"
            "czynsz dworski oddac powinna.\n\n"
            "Sub eodem actu.\n"
            "Wizya w ięczmieniu Pszenicy y kapus-\n"
            "cie sławet: Franciszka Barankiewicza\n"
            "Ław: kras. którey szkody niży wyrażo-\n"
            "ni uznali w ięczmieniu snop: 4 w psze-\n"
            "nicy snopow 2 w kapuscie szkoda\n"
            "o którą szkodę daie winę uciwemu\n"
            "Krzyszto-"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 27,
        "pagina": "fol. 12v",
        "data_rok": "1757 (1–4 VII)",
        "osoby_i_podmioty": "Krzysztof Pilaszkiewicz (Szwagier F. Barankiewicza); Stanisław Bryszkiewicz [Briszkiewicz] (Burmistrz kraśnicki, świadek); Antoni Suliczyński (Sławetny świadek); Antoni Pilaszkiewicz (Sławetny świadek); Bartłomiej Zdybł [Bartłomiej Zdyb] (Uczciwy przedmieszczanin kraśnicki); Józef Gąska [Gonska] (Uczciwy); Antoni Zdybł [Antoni Zdyb] (Uczciwy mieszczanin kraśnicki); Andrzej Domański (Uczciwy cieśla, mieszczanin kraśnicki)",
        "kategoria": "Wizja / Areszty gruntowe / Manifestacja",
        "opis_sprawy": "Dokończenie wizji Franciszka Barankiewicza przeciw szwagrowi Krzysztofowi Pilaszkiewiczowi oraz wpisy z 4 VII 1757 r. (poniedziałek po Nawiedzeniu NMP): areszty Bartłomieja Zdybła i Antoniego Zdybła na intromisję niwki Jardzikowskiej na rzecz Józefa Gąski oraz początek manifestacji cieśli Andrzeja Domańskiego.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "12v\n"
            "Krzysztofowi Pilaszkiewiczowi swagrowi swe-\n"
            "mu na którey wizyi byli sławet mężo-\n"
            "wie Stanisław Briszkiewicz Bur. kras:\n"
            "antoni suliczyński, antoni Pilaszkie-\n"
            "wicz.\n\n"
            "Actum Coram Officio Advocatiali et\n"
            "Scabinali Jurato Cras: Feria Secunda\n"
            "Post Festum Visitationis B. V. Mariae Pro-\n"
            "xima anno 1757.\n\n"
            "Do urzędu y aktow ninieyszych P. K:\n"
            "przyszedłszy personaliter. uciwy Bartło-\n"
            "miey zdybł przedmieszczanin kras: pro-\n"
            "sił o arest na Jntromissyją gruntu swego\n"
            "niwki Jardzikowskiey którą dotych czas\n"
            "trzyma jako prawdziwy Posesor żoną\n"
            "swoią. więz uciwy Jozef Gonska tark\n"
            "uczynił z córką [?] wyżej wyrażonego zdybła\n"
            "y Jest arest przyięty od urzędu naszego.\n\n"
            "Sub eodem actu.\n"
            "Przyszedłszy do tegoż urzędu P. K: persona-\n"
            "liter uciwy antoni zdybł mieszczanin kras:\n"
            "jako będąc bliższym tey niwki aresztował\n"
            "Jntromissyją uciwemu Jozefowi Gonsce y Jest\n"
            "arest przyięty od urzędu naszego.\n\n"
            "Sub eodem actu.\n"
            "Do urzędu y aktow ninieyszych P. K: przy-\n"
            "szedłszy personaliter. uciwy andrzey Domański\n"
            "ciesla mieszczanin kras: solennie\n"
            "y jak nay solenni manifestował się prze-\n"
            "ciwko"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 28,
        "pagina": "fol. 13r",
        "data_rok": "1757 (4 VII)",
        "osoby_i_podmioty": "Andrzej Domański (Cieśla, manifestant); Szymon Kobiałka [Kobiłka?] (Parobek starobracika, przedmieszczanin kraśnicki); Andrzej Surowiak (Sługa miejski, świadek); Adam Posuniak (Uczciwy mieszczanin kraśnicki); Antoni Zdybł (Uczciwy); Józef Gąska [Gonska] (Uczciwy przedmieszczanin kraśnicki); Maciejowa Latosiewiczowa (Uczciwa wdowa, mieszczka kraśnicka)",
        "kategoria": "Manifestacja / Areszty gruntowe",
        "opis_sprawy": "Dokończenie manifestacji Andrzeja Domańskiego przeciw parobkowi Szymonowi Kobiałce [Kobiłce?] o pobicie (w obecności sługi miejskiego Andrzeja Surowiaka), areszty Adama Posuniaka i Antoniego Zdybła w sprawie niwki Jardzikowskiej oraz początek manifestacji Józefa Gąski przeciw wdowie Maciejowej Latosiewiczowej.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "13  12 [przekreślone]\n"
            "szymona kobiałki [kobiłki?] parobka starobracika przed-\n"
            "mieszczanina kras: który nie miawszy racyi do\n"
            "manifestanta po dwa razy pogębkowal y\n"
            "ostot uderzył w czym andrzey surowiak\n"
            "sługa mieyski przysiadczył y wyznał pod\n"
            "sumnieniem jako manifestant żadney\n"
            "racyi szymonowi nie dał okazyi w czym protes-\n"
            "tant maiąc wielką krzywdę Iterum atque\n"
            "Iterum manifestat et protestat.\n\n"
            "Sub eodem actu\n"
            "Do urzędu y aktow ninieyszych P. K:\n"
            "przyszedłszy personaliter. uciwy adam\n"
            "Posuniak mieszczanin kras: aresztował\n"
            "Jntromissyją uciwemu antoniemu zdyb-\n"
            "lickiemu który Jest arest przyięty.\n\n"
            "Sub eodem actu.\n"
            "Do urzędu y aktow ninieyszych P. K:\n"
            "przyszedłszy personaliter uciwy antoni\n"
            "zdybł arest założył ażeby komu inne-\n"
            "mu nie przedawał tylko do Lini nale-\n"
            "żącey jardzikowskiey z którey Linij ten\n"
            "grunt wyszedł.\n\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi P. K:\n"
            "stanąwszy Personaliter uciwy Jozef Gonska\n"
            "przed: kras: solennie się manifestował prze-\n"
            "ciwko uciwey macieiowey Latosiewiczowey wdowy\n"
            "mieszczce kras: ktora nie winnie manifesta-\n"
            "nta do kosztow przyprowadziła zgodziwszy\n"
            "się na niwkę jardzikowską na którey zgo-"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 29,
        "pagina": "fol. 13v",
        "data_rok": "1757 (4–5 VII)",
        "osoby_i_podmioty": "Józef Gąska [Gonska] (Manifestant); Bartosz Zdybł [Bartłomiej Zdybł] (Uczciwy); Antoni Zdybł [Antoni Zdyb] (Uczciwy); Wojciech Ćwich [Cwicha] (Uczciwy przedmieszczanin kraśnicki); Łukasz Pałka (Uczciwy przedmieszczanin kraśnicki)",
        "kategoria": "Manifestacja / Zniewaga",
        "opis_sprawy": "Dokończenie manifestacji Józefa Gąski o odstąpienie od ugody przez Bartosza i Antoniego Zdybłów oraz wpis z 5 VII 1757 r. (wtorek po 5. niedzieli po Zesłaniu Ducha Świętego): manifestacja Wojciecha Ćwicha przeciw Łukaszowi Pałce o publiczne zniesławienie go słowami „ty złodzieju prabracie z twoim całym narodem”.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "13v\n"
            "dzy uciwy Bartosz zdybł y z manifestantem\n"
            "zgodę uczyniwszy z tymże zgody uczynita [?]\n"
            "to Jest z uciwym antonim zdyblickim w\n"
            "czym manifestant maiąc krzywdę wielką\n"
            "Iterum atque Iterum manifestat.\n\n"
            "Actum Coram Officio Advocatiali\n"
            "et Scabinali Jurato Cras: Feria 3tia Post\n"
            "Dominicam Quintam post Pentecosten\n"
            "anno Domini 1757.\n\n"
            "Przed urzędem y aktami ninieyszemi P. K:\n"
            "stanąwszy Personaliter. uciwy Woyciech\n"
            "cwicha przedmieszczanin kras: solennie\n"
            "y jak nay solenni manifestował się. Preci-\n"
            "wko uciwego Łukasza Pałki przed-\n"
            "mieszczanina krasnickiego który zapom-\n"
            "niawszy boiazni Pana Boga y miłosci\n"
            "Blizniego y rygoru Prawa które wiel-\n"
            "kiemi Jest zaostrzone karami. Bez\n"
            "żadney racyi dania manifestanta nie-\n"
            "ugodziwemi łajał słowami, mowięc ty\n"
            "złodzieiu prabracie z twoim całym na-\n"
            "rodem! co kilkarazy powtarzając y do tego\n"
            "ydąc do domu bez całą drogę manifestan-\n"
            "ta łajał y szpecił. co mu się podobało\n"
            "w czym manifestant Inkwizycyami do-\n"
            "wiedzie o co manifestant maiąc tak wiel-\n"
            "ką krzywdę Iterum atque Iterum manifestat\n"
            "et protestat."
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 30,
        "pagina": "fol. 14r",
        "data_rok": "1757 (5–7 VII)",
        "osoby_i_podmioty": "Antoni Olechowski (Uczciwy przedmieszczanin kraśnicki); Andrzej Rzatkowski (Uczciwy przedmieszczanin kraśnicki)",
        "kategoria": "Manifestacja / Dylacja",
        "opis_sprawy": "Manifestacja z 5 VII 1757 r. uczciwego Antoniego Olechowskiego przeciw Andrzejowi Rzatkowskiemu o znieważenie na gruncie wygonowym („ty chultaju psie...”) i zganianie z pola oraz dylacja z 7 VII 1757 r. (czwartek po Nawiedzeniu NMP) w tej samej sprawie.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "13 [przekreślone]  14.\n"
            "Sub eodem actu.\n"
            "Do urzędu y aktow ninieyszych P. K: sta-\n"
            "nąwszy Personaliter uciwy antoni olecho-\n"
            "wski przedmieszczanin kras: solennie y jak\n"
            "nay solenni manifestował się przeciwko uc-\n"
            "ciwego andrzeia Rzatkowskiego przedmiesz-\n"
            "czanina kras: ktory zapomniawszy Boiaz-\n"
            "ni Pana Boga y miłosci Blizniego Tud-\n"
            "zież o rygorze Prawa zapomniawszy któ-\n"
            "ry wielkiemi Jest zaostrzone karami,\n"
            "Bez żadney racyi manifestanta niego-\n"
            "dziwemi łajał słowami, mowięc te sło-\n"
            "wa na gruncie wygonowym. Ty chulta-\n"
            "iu psie, obteytuchu [?], co tu masz robic na\n"
            "tym polu y manifestanta z tego pola sa-\n"
            "mo trzec zganiał. manifestant wszystko\n"
            "cierpliwie zniósł w czym maiąc krzyw-\n"
            "dę Iterum atque Iterum manifestat et\n"
            "protestat.\n\n"
            "Actum In Officio Composito\n"
            "Jurato Crasnicensi Fra 5ta\n"
            "post Festum Visitationis B. V.\n"
            "Mariae proxima 1757 Anno\n\n"
            "Między Uczciwym Antonim Olechowskim y\n"
            "Jędrzeiem Rzatkowskim Sąd Daie dilacyą\n"
            "do tygodnia od Actu dzisieyszego aby Strony\n"
            "Stawiły Swiadkow na publikę pod którą dila-\n"
            "cyą Obydwie Strony Maią Stawac do Sądu bez\n"
            "Pozwu na termin Wyży Wyrażony.\n"
            "Sub Eodem Actu"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 31,
        "pagina": "fol. 14v",
        "data_rok": "1757 (7 VII)",
        "osoby_i_podmioty": "Józef Gąska [Gonska] (Uczciwy aktor); Bartłomiej Zdybł (Uczciwy pozwany); Naucjowa Latosiewiczowa [Latoszowiczowa?] (Córka B. Zdybła); Adam Posuniak [Posoniak] (Uczciwy bliższy kupiec i sukcesor); Antoni Zdybł (Uczciwy posesor); Marianna Zduńkowa [Zdunkowa] (Uczciwa aktorka)",
        "kategoria": "Dekret o pierwszeństwo kupna (bliższość)",
        "opis_sprawy": "Dekret z 7 VII 1757 r. w sprawie Józefa Gąski przeciw Bartłomiejowi Zdybłowi i jego córce Latosiewiczowej o niwkę pod Czołną/Satarami — sąd przyznaje prawo bliższości kupna i sukcesji Adamowi Posuniakowi jako najbliższemu krewnemu po ciotce rodzonej oraz początek sprawy Marianny Zduńkowej.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "14\n"
            "Między Uczciwym Jozefem Gąską Aktorem Spra-\n"
            "wy z Jedny a Pozwanym Uczciwym Bartłomieiem\n"
            "Zdybłem y Córką Jego Naucjową [?] Latoszowiczową z dru-\n"
            "gy Strony Sąd Ninieyszy Oboyga Przybyłych Między\n"
            "Stronami Kontrowersye Wysłuchawszy y preten-\n"
            "sye Zważywszy ato ratione Targu strony Kupna Niw-\n"
            "ki o którą w tey weszli Pozwani z Aktorem którego\n"
            "teraz do Kupna tey Niwki Gąska y Zdybł oba niedo-\n"
            "puszczaią ponieważ przed Sądem słusznie Oświad-\n"
            "czył Pozwany z Córką Swoią że Aktora niedopusz-\n"
            "cza bliskim Kupna tych Dobr tylko z Krewnych\n"
            "kto kolwiek bliskich z ktorych Według Prawa\n"
            "Na bliższym Jest Sukcessorem tych Dobr U-\n"
            "czciwy Adam Posoniak W czym Stosuie się\n"
            "Sąd do Woli Pozwanego Uznaie Naybliższym Kup-\n"
            "cem Uczciwego Adama Posoniaka Jako po\n"
            "Ciotce Swoiey Rodzoney Ponieważ przes podział ta\n"
            "Niwka Dostała się Dwom Siostrom a Satarach [?]\n"
            "Dwom Braci którego teraz Jest Posesorem U-\n"
            "czciwy Antoni Zdyb Ktore dobra Uczciwy Adam\n"
            "Posoniak ma Zastawic Pozwanemu Bartłomie-\n"
            "iowi Zdybłowi Koszta zaś Jakie tylko Mogł miec\n"
            "Aktor tudzież opatrzenie Czasu ma rekompenso-\n"
            "wac Uczciwy Adam Posoniak Jako Naybliższy\n"
            "tych Dobr Kupiec y Sukcessor przyznany Według Pra-\n"
            "wa Tym Dekretem Obydwie Strony Kontentowa-\n"
            "ły się.\n\n"
            "Sub Eodem Actu\n"
            "Między Uczciwą Maryanną Zdunkową Aktorką z Jedny"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 32,
        "pagina": "fol. 15r",
        "data_rok": "1757 (7 VII)",
        "osoby_i_podmioty": "Marianna Zduńkowa [Zdunkowa] (Uczciwa aktorka); Szymon Krzeszowski (Sławetny ławnik kraśnicki, pozwany); Bractwo Różańcowe; Jakub Bielecki (Uczciwy kontumaks); Andrzej Feś [Fesio?] (Uczciwy przedmieszczanin kraśnicki); Jakub Wróbel [Jakub Wrubel] (Uczciwy mieszczanin kraśnicki); Łukasz Pałka (Uczciwy aktor); Wojciech Pałka (Uczciwy pozwany)",
        "kategoria": "Dekret o dług / Kontumacja / Dylacja",
        "opis_sprawy": "Dokończenie dekretu między Marianną Zduńkową a ławnikiem Szymonem Krzeszowskim o dług 53 zł 12 gr (nakaz zapłaty 31 zł po przysiędze z uwzględnieniem 30 zł dla Bractwa Różańcowego), wyrok kontumacyjny przeciw Jakubowi Bieleckiemu na rzecz Andrzeja Fesia i Jakuba Wróbla (3 grzywny i wieża) oraz początek dylacji braci Pałków.",
        "kwoty_i_podatki": "53 zł 12 gr (zasądzone 31 zł, Bractwo Różańcowe 30 zł); 3 grzywny",
        "transkrypcja": (
            "14 [przekreślone]  15\n"
            "Pozwanym Sław: Szymonem Krzeszowskim Ławnikiem\n"
            "Kras: a Zięciem Aktorki Z drugą Stronę a Ratione długu\n"
            "ktorego pretenduie aktorka od Pozwanego Złt 53 gr 12\n"
            "Pozwany zaś Stawiąc w obronie odpowiada ze ta preten-\n"
            "sya sądzona była y Wyrażona w Dekrecie Sub Actu\n"
            "Fra 5ta Ante Dcam Palmarum proxima 1755 Anno czego\n"
            "Neguie Aktorka Jako z Jnnych pretensyi Naznaczo-\n"
            "no Dekretem aby Pozwany oddał do Bractwa Nay-\n"
            "swiętszey Panny Złt 30 Ktore aby oddał Aktora do\n"
            "rych Dnia Jutrzeyszego y przysięgł uti nota Jako ta\n"
            "pretensya podana y Wyrażona w przeszłym Dekre-\n"
            "cie y Jako Nic z Jnnych pretensyi tylko Złt Eky [?]\n"
            "nikto Złt 31 Ktore powykonanym Juramencie\n"
            "Instantanee oddac powinien Pozwany Aktorce Na\n"
            "potym Zas Zadney Pretensyi Aktorka do Pozwa-\n"
            "nego Miec Niepowinna ponieważ Wszelkie pre-\n"
            "tensye Pozwany płaci Summieniem Co mocą Zwierz-\n"
            "chnosci Naszey przykazuiemy.\n\n"
            "Sub eodem actu.\n"
            "Ponieważ uciwy Jakub Bielecki za trzema poz-\n"
            "wami nie stanoł. do sądow naszych na Jnsta-\n"
            "ncyją uciwych andrzeia fesia przedmieszcza-\n"
            "nina kras: y Jakuba wrobla mieszczanina\n"
            "kras: racione porękupu za którego zapłacili\n"
            "koszta prawne. więc pro Janobedyencyia Con-\n"
            "tumax factus. Parti et Judycyią grzywien\n"
            "trzy et turris poki nie uspokoi tak strony\n"
            "Jako y sąd.\n\n"
            "Sub eodem actu.\n"
            "W sprawie wniesioney przez uciwego Łukasza\n"
            "Pałki aktora sprawy a pozwanego uciwego woy-\n"
            "ciecha"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 33,
        "pagina": "fol. 15v",
        "data_rok": "1757 (7 VII)",
        "osoby_i_podmioty": "Łukasz Pałka (Uczciwy aktor); Wojciech Pałka (Uczciwy pozwany, brat rodzony); Jakub Wróbel [Jakob Wrobel] (Uczciwy aktor); Marcin Morel (Sławetny pozwany); Wojciech Ćwich (Uczciwy aktor)",
        "kategoria": "Dylacja / Dekret",
        "opis_sprawy": "Dokończenie dylacji braci Łukasza i Wojciecha Pałków (odwołanie do dokumentów matki po ojcu na kwaterę pola), dylacja tygodniowa na świadków i zgodę między Jakubem Wróblem a sławetnym Marcinem Morelem oraz początek dekretu w sprawie Wojciecha Ćwicha przeciw Łukaszowi Pałce o zniesławienie.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "15v\n"
            "ciecha Pałki Braci rodzonych ato racyione kwa-\n"
            "tery pola na którey sobie Aktor wykopał y do tego\n"
            "do pozwanego o żonę maiąc racyią a że matka ich\n"
            "rodzona w sądzie naszym odezwała się że na tę\n"
            "kwaterę pola ma dokumenta po oyczu swoim\n"
            "rodzonym. Sąd nasz ninieyszy daie Dylacyią\n"
            "od dzisieyszego aktu za tydzień to Jest na przysz-\n"
            "łą srodę po niedzieli następuiącey ażeby obie\n"
            "strony lepszymi do sądu naszego przystąpili\n"
            "Dokumentami y bez pozwu Stawali na termin\n"
            "następuiący.\n\n"
            "Sub Eodem Actu\n"
            "W sprawie Między Uczci: Jakobem Wroblem a Pozwa-\n"
            "nym Sław: Marcinem Morelem Sąd Daie dilacyą\n"
            "do Tygodnia aby obydwie Strony Stawiły Swiadec-\n"
            "two lub Wzięli Sobie podwoch Ludzi do Zgo-\n"
            "dy ktorzy Jeżeli Jch Niezgodzą Maią Stawac do\n"
            "Sądu bez Pozwu na termin Wyży Wyrażony.\n\n"
            "Sub Eodem Actu\n"
            "Między Uczciwym Woyciechem Cwichem Aktorem Spra-\n"
            "wy z Jedny a Pozwanym Uczciwym Łukaszem Pał-\n"
            "ką z Drugy Strony Sąd Ninieyszy Oboygą Przy-\n"
            "sługę Kontrowersye Wysłuchawszy Jnkwizycye\n"
            "poprzysiężone przeczytawszy z których się pokazało\n"
            "iż Jako Pozwany Aktora w kilko Mieyscach\n"
            "Nachodząc publikował Niegodziwymi Słowy\n"
            "Zadaiąc Złodzieystwo Jako Swiadczy Manifest przez\n"
            "Aktora Uczyniony o Zadanie Tegoż Złodzieystwa\n"
            "y Jnne publiki Czego żadnym Swiadectwem\n"
            "Pozwany Niedowiodł Aktorowi Którego bez da-\n"
            "nia Okazyi publikował Następuiąc na Niego"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 34,
        "pagina": "fol. 16r",
        "data_rok": "1757 (7 VII)",
        "osoby_i_podmioty": "Wojciech Ćwich (Uczciwy aktor); Łukasz Pałka (Uczciwy pozwany); Dawid Majerowicz [Maiorowicz] (Niewierny obywatel kraśnicki, manifestant); Welwio Herkowicz [Welwia?] (Niewierny wierny kahału kraśnickiego); Hałka Gierszonowy [Chałka?] (Niewierny obywatel kraśnicki); Icek Jarosławski [Jcek] (Niewierny obywatel kraśnicki)",
        "kategoria": "Dekret / Manifestacja w kahałe",
        "opis_sprawy": "Dokończenie dekretu Wojciech Ćwich vs Łukasz Pałka (kara 7 grzywien dla aktora, 4? sądowi, deprekacja i wieża; apelacja Pałki do Trybunału Zamoyskiego) oraz manifestacja niewiernego Dawida Majerowicza przeciw wiernemu kahału kraśnickiego Welwiowi Herkowiczowi i Hałce Gierszonowemu o wyrzucenie z arendowanego domu Icka Jarosławskiego mimo płacenia ciężarów.",
        "kwoty_i_podatki": "Grzywien siedm (aktorowi/sądowi)",
        "transkrypcja": (
            "16  15v [przekreślone]\n"
            "y bic chciał gdyby go sąsiad etc. Aktora niedo-\n"
            "fendował Jako y sam się Aktor eskubował ale y\n"
            "prosił Pozwanego Czego [?] zato za publikę y jako\n"
            "y Koszta Zadney opatrzenia Czasu niebocie ma\n"
            "Dac Aktorowi Grzywien Siedm Sądowi Grzywien czter-\n"
            "y y deprekacyą Uczynic z Ludzmi godnymi te-\n"
            "muż Aktorowi Teraz ma Zasieśc wieżę oba Pozwany\n"
            "Nie wynidzie poki Zadosyc Nieuczyni tak\n"
            "Stronie Jako y Sądowi Mocą Zwierzchnosci\n"
            "Naszey przykazuiemy Aktor Kontentował się De-\n"
            "kretem Pozwany Appellował do Sądow Naywyż-\n"
            "szych Przes: Trybunału Zamoyskiego.\n\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi P. K:\n"
            "stanąwszy Personaliter niewierny Dawid\n"
            "maiorowicz obywatel kras: ktory się ma-\n"
            "nifestował przeciwko niewiernego Welwia\n"
            "Herkowicza wiernego kahału kras: y niewier-\n"
            "ney hałki Gierszonowey obywatela kras: ktory\n"
            "nie maiąc żadney racyi do manifestanta z do-\n"
            "moswa który arendował od niewiernego\n"
            "Jcka Jarosławskiego przedtym obywatela\n"
            "kras: kazali wyrzucic ze wszystkiem ktory\n"
            "manifestant wszystkie do kahału kras:\n"
            "niczego odbywa ciężary y podatki y do tego\n"
            "starszy krasnicki posyłał szkolnika ażeby\n"
            "się manifestant pogodził z wyży wyrażonemi\n"
            "Herkowiczem Welwiem y hałką Gierszonową\n"
            "w czym oydz sami nie chcieli słuchać starszego\n"
            "y nie chcieli suchać y z manifestantem niech-\n"
            "cieli się sądzić w czym manifestant urzędą\n"
            "wizyią wyprowadził co sławet: mężowie\n"
            "Dessynowani"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 35,
        "pagina": "fol. 16v",
        "data_rok": "1757 (7 VII)",
        "osoby_i_podmioty": "Dawid Majerowicz [Maiorowicz] (Niewierny obywatel kraśnicki); Moszek (Arendujący); Icek Jarosławski (Zięć, poprzedni arendator); Chawa Gierszonowa [Hawa?] (Niewierna żona Gierszona); Gierszon (Mąż Chawy / szwagier); Moszek Piaszczowicz [Piaskowicz?] (Syn Gierszona); Majer Dawidowicz (Syn Dawida Majerowicza)",
        "kategoria": "Manifestacja / Spór wewnątrzżydowski",
        "opis_sprawy": "Dokończenie manifestacji Dawida Majerowicza (odbił zamek i kłódkę w komorze, zapłacił za cały rok Moszkowi i Ickowi) oraz kontrmanifestacja niewiernej Chawy [Hawy?] Gierszonowej (w imieniu męża) przeciwko Dawidowi Majerowiczowi i jego synowi Majerowi Dawidowiczowi o bezprawne wprowadzenie się i aresztowanie rzeczy.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "16v\n"
            "Dessynowani uznali Jako z komory wszystko\n"
            "wyrzucono y do tey komory żołnierski zamek y\n"
            "kłutkę kładli odbił. o maic manifestant\n"
            "tak wielką krzywdę a że zaarendowawszy\n"
            "do Moszka y dawszy Jckowi zakwastował do\n"
            "tychże y cały rok maiąwszy zapłaconych. co\n"
            "Iterum atque Iterum manifestat et protestat.\n\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi P. K:\n"
            "stanąwszy Personaliter niewierna Chawa [Hawa?]\n"
            "Gierszonowa ymieniem męża swego y swo-\n"
            "im solennie się manifestowała y protes-\n"
            "towała przeciwko niewiernego Dawida\n"
            "maiorowicza obywatela kras: ktory z tyme\n"
            "się oświadczył przed obywatelami krasnic-\n"
            "kiemi że jak się wyprowadzi do ryczywo-\n"
            "ła na arendę to Gierszona chłostami za-\n"
            "bierze y zaaresztuie y woreczki zrobione ma\n"
            "y ważył się niewiernego szwagra Gierszona\n"
            "y syna Moszka Piaszczowicza [Piaskowicza?] y zięcia\n"
            "Jcka Jarosławskiego z komory wygnać y\n"
            "do domostwa własnego nie kto by mu prawo\n"
            "nie swoiey ma summę na rna [?] oryginał co\n"
            "nie gwałt opowiada y jako bliski obydzie\n"
            "do tego domostwa wprowadził się y kon-\n"
            "fuzyią odebrał w czym manifestantka y\n"
            "ymieniem swoim y męża swego przeciw\n"
            "niewiernego wyży wyrażonego Majera Da-\n"
            "widowicza Iterum atque Iterum manifestat\n"
            "et protestat."
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 36,
        "pagina": "fol. 17r",
        "data_rok": "1757 (12 VII)",
        "osoby_i_podmioty": "Jan Przestawski [Prestawski] (Sławetny pan, wierzyciel); Andrzej Kosecki (Zastawiający rolę); Marcyanna Kozina [Marcjanna Kozina] (Uczciwa mieszczka kraśnicka, poszkodowana)",
        "kategoria": "Zastaw roli / Obdukcja ran",
        "opis_sprawy": "Wpis z 12 VII 1757 r. (wtorek w wigilię św. Małgorzaty): zastaw pół stajka roli za murowaną bożnicą dany przez Andrzeja Koseckiego sławetnemu Janowi Przestawskiemu za 8 złt 15 gr oraz początek obdukcji pobitej uczciwej Marcyanny Koziny, mieszczki kraśnickiej.",
        "kwoty_i_podatki": "8 złt 15 gr",
        "transkrypcja": (
            "16 [przekreślone]  17\n"
            "Actum Coram Officio Advocatiali et Sca-\n"
            "binali Jurato Cras: Feria 3tia In Vigi-\n"
            "lya S. Margarithae Virginis et Martyris\n"
            "Anno 1757.\n\n"
            "W Roku 1757 Dnia 12 Julij Pusciłem Sławet-\n"
            "nemu Panu Janowi Prestawskiemu Roli\n"
            "put stayka za murowaną bożnią zastaw-\n"
            "nym sposobem na które to Pole Wziołem\n"
            "złot: osme y groszy 15. który to powinien\n"
            "trzymać puty poki pieniędzy nie oddam\n"
            "Lub dziedzic naco się podpisuie\n"
            "w Krasniku Dnia 12 Julij Andrzey Kosecki mp.\n\n"
            "Sub eodem actu.\n"
            "Obdukcyia uciwey Marciany Koziny\n"
            "mieszczki kras: ktora przyszedłszy do Urzędu na-\n"
            "szego prezentowała rany swoie Sino skrwawione\n"
            "Zaszłe na prawey ręce od Ramienia\n"
            "do łokcia Siniak na dwa Cale skrwawione\n"
            "zaszły drugi Siniak na Cale trzy wzdłuż\n"
            "Aż ku dłoni zaszły na łokciu Siniak\n"
            "krwią zaszły zapuchły z bit raz od łokcia\n"
            "krwią zaszły zapuchły y w środku zasiniony\n"
            "na Lewey ręce na ramieniu krwią zaszły Siniak\n"
            "y zapuchły zapuchły napuch Cała wzdłuż\n"
            "wzdłuż krzyża napuch Cała pod Łopatkę na ręce\n"
            "tej od Ramienia do Łokcia zbity na obie\n"
            "strony spuchły zasiniały siny zaszły tak\n"
            "że Cała ręka prawie zbita y spuchnięta\n"
            "od Łokcia lewey ręki na tej Cale od Łokcia"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 37,
        "pagina": "fol. 17v",
        "data_rok": "1757 (12 VII)",
        "osoby_i_podmioty": "Marcyanna Kozina (Uczciwa); Grzegorz Pilaszkiewicz (Sławetny burmistrz kraśnicki, świadek obdukcji); Antoni Polaczyk [Podarczyk?] (Sławetny ławnik dawny, świadek); Mikołaj Biegaj (Sławetny rajca dawny, świadek); Herszko Clickowicz [Herszek Ickowicz?] (Niewierny); Sebastian Zdybł [Sobestyan Zdybł] (Uczciwy); Walenty Zdybł (Krewny); Jan Przestawski [Prestawski] (Sławetny mieszczanin kraśnicki); Antoni Kawecki (Uczciwy pozwany)",
        "kategoria": "Obdukcja / Dylacje sądowe",
        "opis_sprawy": "Dokończenie obdukcji Marcyanny Koziny (świadkowie: burmistrz Grzegorz Pilaszkiewicz, Antoni Polaczyk i Mikołaj Biegaj), dylacja między niewiernym Herszkiem Clickowiczem [Ickowiczem?] a Sebastianem Zdybłem o dokumenty Walentego Zdybła oraz dylacja między Janem Przestawskim a Antonim Kaweckim o wygrodzenie ścieżki.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "17v\n"
            "do samych palcow zbita Siniata od Kosci\n"
            "odbita Siniak w srodku od Palka Małego\n"
            "na kwiecie Cała ta ręka zbita tak że że\n"
            "i Kości nienaruszył na lewey Łopatce Sinia-\n"
            "kow krwawych Dwa na dwa Cale wzdłuż\n"
            "wszy napuch Cała na prawey Łopatce Siniak\n"
            "napuch Cała krwawy Siny na ktorej obduk-\n"
            "cyi byli sławetni Mężowie Grzegorz Pilasz-\n"
            "kiewicz Burm: kras: Antoni Polaczyk [Podarczyk?] Ław:\n"
            "dawny kras: y sław: Woyt kras daw: sła-\n"
            "wetnemu Mikołaiowi Biegaiowi dawnemu\n"
            "Raycy kras.\n\n"
            "Sub Eodem Actu\n"
            "Między Niewiernym Herszkiem Clickowiczem [Ickowiczem?]\n"
            "Daie się dilacya Do Sądow Następuiących\n"
            "z Uczciwym Sobestyanem Zdybłem aby Sobe-\n"
            "styan Zdyb pokazał dokumenta Walentego\n"
            "Zdybła Stawaty Obydwie Strony na termin wyży\n"
            "Wyrażony bez Pozwu.\n\n"
            "Sub eodem actu.\n"
            "W sprawie wniesioney przez sławet-\n"
            "nego Jana Prestawskiego mieszczanina\n"
            "kras: aktora sprawy a pozwanego uciwego an-\n"
            "toniego kaweckiego racionę wygrodzenia\n"
            "scyzki. Daie się Dylacyia od aktu dzi-\n"
            "sieyszego na przyszły piontek następ-\n"
            "puiący ażeby obie strony Dokumenta\n"
            "pokazali y starych ludzi stawili y\n"
            "bez pozwu na termin następuiący stawali."
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 38,
        "pagina": "fol. 18r",
        "data_rok": "1757 (12–15 VII)",
        "osoby_i_podmioty": "Marcin Koza (Uczciwy aktor); Mikołaj Biegaj (Sławetny rajca dawny, pozwany); Jakub Wróbel [Jakob Wrubel] (Uczciwy); Jakub Bielecki (Uczciwy kontumaks); Łukasz Pałka (Uczciwy aktor); Wojciech Pałka (Uczciwy pozwany)",
        "kategoria": "Dylacja / Kontumacja",
        "opis_sprawy": "Dylacja w sprawie Marcina Kozy przeciw Mikołajowi Biegajowi o pobicie żony i zadanie grabieży/otrucia, czwarta kontumacja Jakuba Bieleckiego na instancję Jakuba Wróbla oraz początek wpisu z 15 VII 1757 r. (piątek po św. Małgorzacie) w sporze braci Łukasza i Wojciecha Pałków o ćwierć pola.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "17 [przekreślone]  18\n"
            "Sub eodem actu.\n"
            "W sprawie wniesioney przez uciwego marci-\n"
            "na kozy o żony swoiey pobicie, aktora spra-\n"
            "wy, a pozwanego sławetnego mikołaia Bie-\n"
            "gaia Rayci dawnego, ato racyione zadania\n"
            "otrucia grabieża jakoby pozwany miał to\n"
            "zrobic w czym aktora żona zadała poz-\n"
            "wanemu. Sąd ninieyszy uważywszy mię-\n"
            "dzy stronami kontrowersyie Daie Dyla-\n"
            "cyią od aktu dzisieyszego na przyszły pion-\n"
            "tek następuiący ażeby obie strony z lep-\n"
            "szemi stawali Dokumentami na Inkwy-\n"
            "zycyie y bez pozwu na termin następ-\n"
            "puiący stawali.\n\n"
            "Sub eodem actu\n"
            "na Instancyio uciwego Jakuba wrubla\n"
            "ponieważ uciwy Jakub Bielecki nie\n"
            "stanoł do kondemnaty za pozwem 4te\n"
            "m Contumax zostaie.\n\n"
            "Actum Coram Officio Composito\n"
            "Jurato Cras: Feria 6ta post Fes-\n"
            "tum S. Margarithae V. et Martiris Proxima\n"
            "anno 1757.\n\n"
            "W sprawie wniesioney przez uciwego Łu-\n"
            "kasza Pałki y woyciecha Pałki Braci ro-\n"
            "dzonych Inco: kras: ato racyione cwierci\n"
            "Pola kwatery staia którą aktor zasiewał\n"
            "Sąd ninieyszy uważywszy między stronami\n"
            "kontro-"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 39,
        "pagina": "fol. 18v",
        "data_rok": "1757 (15 VII)",
        "osoby_i_podmioty": "Łukasz Pałka (Uczciwy); Wojciech Pałka (Uczciwy); Szloma Ostrowicz (Niewierny winiarz, aktor); Andrzej Aniołek? [Anierko?] (Pozwany brat rodzony); Wawrzyniec Aniołek? [Anierko?] (Pozwany brat rodzony); Marcin Koza (Uczciwy przedmieszczanin kraśnicki); Grzegorz Januszek [Janowska?] (Nieboszczyk); Stanisław Przybyła [Prybyła?] (Wspomniany); Kazimierz Młynarski (Sławetny cechmistrz kunsztu szewskiego); Adam Radła (Sławetny ławnik kraśnicki)",
        "kategoria": "Dylacja / Sprawa o kradzież / Manifestacja cechowa",
        "opis_sprawy": "Dokończenie dylacji Łukasza i Wojciecha Pałków (z aresztem na tę sprawę), dylacja w sprawie winiarza Szlomy Ostrowicza przeciw braciom Andrzejowi i Wawrzyńcowi oraz Marcinowi Kozie o kradzież pieniędzy po nieboszczyku Grzegorzu Januszku i Stanisławie Przybyle oraz początek manifestacji cechmistrza szewskiego Kazimierza Młynarskiego przeciw ławnikowi Adamowi Radle.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "18v\n"
            "kontrowersyie Daie Dylacyią po limicie\n"
            "ażeby obie strony dokumenta sprawiedli-\n"
            "we Sądowi naszemu pokazali y bez poz-\n"
            "wu na termin następuiący stawali.\n"
            "y pod to Delacyią arestuie aktor te\n"
            "sprawę.\n\n"
            "Sub eodem actu.\n"
            "W sprawie wniesioney przez niewiernego\n"
            "Szlomy Ostrowicza winiarza aktora spra-\n"
            "wy a pozwanych Anierkow [Aniołkow?] Andrzeia y\n"
            "Wawrzynca Braci Rodzonych y uciwego\n"
            "marcina kozy Przed: kras: ato racione\n"
            "pokradzionych pieniędzy aktorowych\n"
            "od nieboszczyka Grzegorza Januszka\n"
            "y stanisława Przybyła [Prybyła?]. Sąd ninieyszy obo-\n"
            "pulny przysięgły zważywszy między stro-\n"
            "nami kontrowersią nakazuie dylacyią po\n"
            "limicie ażeby pozwany każdego od-\n"
            "wołał na Inkwizycyie stawił sądowi na-\n"
            "szemu sprawiedliwie y żeby obie strony\n"
            "bez pozwu na termin następuiący sta-\n"
            "wali.\n\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi P.\n"
            "K: stanąwszy Personaliter sławet: kazimie-\n"
            "rza mlynarski cechmistrz konsztu szewskiego\n"
            "magister ktory się manifestuie przeciw sła-\n"
            "wet: adama radła Ław: kras: który ma-\n"
            "nifestantowi ze szkody wziowszy wołu do tych\n"
            "czas trzyma y głodem y niepoieniem\n"
            "morzy w czym manifestant maiąc krzy-\n"
            "wdę"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 40,
        "pagina": "fol. 19r",
        "data_rok": "1757 (15 VII)",
        "osoby_i_podmioty": "Kazimierz Młynarski (Sławetny cechmistrz szewski); Adam Radła (Sławetny ławnik kraśnicki); Jan Przestawski [Prestawski] (Sławetny ławnik dawny); Antoni Olechowski (Uczciwy przedmieszczanin kraśnicki); Andrzej Rzatkowski (Uczciwy przedmieszczanin kraśnicki); Marcin Morel (Sławetny dawny deputat); Matyasz Fruga (Uczciwy); Antoni Latosiewicz (Sławetny)",
        "kategoria": "Areszt / Manifestacja",
        "opis_sprawy": "Dokończenie manifestacji Kazimierza Młynarskiego przeciw Adamowi Radle (o zagłodzonego wołu), areszt Adama Radły w sprawie szkody w ogrodzie, areszt Jana Przestawskiego na kondescenzję gruntową, manifestacja Antoniego Olechowskiego przeciw Andrzejowi Rzatkowskiemu o zadanie złodziejstwa na Rynku oraz początek manifestacji Jana Przestawskiego.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "18 [przekreślone]  19\n"
            "wdę ubydleniu swoimo Iterum atque Iterum\n"
            "manifestat et protestat.\n\n"
            "Sub eodem actu.\n"
            "Przyszedłszy do urzędu naszego sławet: adam\n"
            "radła strony swoiey szkody ogrodu swego y\n"
            "manifestu uczynionego arest uczynił y Jest\n"
            "uczyniony y przyięty.\n\n"
            "Sub eodem actu.\n"
            "Przyszedłszy do urzędu naszego sławet Jan\n"
            "Prestawski Ław: Dawny kondescencyią\n"
            "który wyprowadził na grunt y pali wód-\n"
            "kę kabili [?] sprawę ad futurum tempus a-\n"
            "restuie y Jest arest przyięty.\n\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi P. K:\n"
            "stanąwszy Personaliter uciwy antoni ole-\n"
            "chowski Przed: kras: solennie y jak nay\n"
            "solenni manifestował się przeciw uciwe-\n"
            "go andrzeia Rzatkowskiego Przed: kras:\n"
            "który zapomniawszy Boiazni Pana Boga\n"
            "y Miłosci Bliźniego ważył się manifes-\n"
            "tanta na Rynku publicznie łajać y zło-\n"
            "dzieystwo zadac w czym manifestant\n"
            "Inkwizycyami dowiedzie w czym Iterum\n"
            "atque Iterum manifestat et protestat.\n\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi\n"
            "P. K: stanąwszy Personaliter sławet: Jan\n"
            "Prestawski Ław: dawny kras: solennie\n"
            "y jak nay solenni manifestował się przeciw\n"
            "sławet:"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 41,
        "pagina": "fol. 19v",
        "data_rok": "1757 (15 VII)",
        "osoby_i_podmioty": "Jan Przestawski [Prestawski] (Sławetny ławnik dawny, manifestant); Marcin Morel (Sławetny dawny deputat); Matyasz Fruga (Uczciwy); Antoni Latosiewicz (Sławetny); Antoni Kawecki (Uczciwy magister kunsztu tkackiego, manifestant)",
        "kategoria": "Manifestacje",
        "opis_sprawy": "Dokończenie manifestacji Jana Przestawskiego przeciw Marcinowi Morelowi, Matyaszowi Frudze i Antoniemu Latosiewiczowi o niewłaściwe prowadzenie duktu i aresztowanie sprawy do wyższej decyzji oraz manifestacja majstra tkackiego Antoniego Kaweckiego przeciw Janowi Przestawskiemu o wciąganie w koszty prawne.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "19v\n"
            "sławet: marcina morela dawnego Deputata\n"
            "y uciwego matyasza frugi y sławet: antoniego\n"
            "Latosiewicza którzy zapomniawszy Boiazni\n"
            "Pana Boga y Miłosci Blizniego tudzież\n"
            "o prawie które wielkiemi Jest zaostrzone ka-\n"
            "rami śmieli przyurzędzie dukt prowa-\n"
            "dzić nie według zeznania antoniego la-\n"
            "tosiewicza który zeznał w urzędzie na-\n"
            "szym sub conscientia y przyszedłszy ak-\n"
            "tor do urzędu naszego arestował sprawę\n"
            "do dalszey Decyzyi wyższey głowy ażeby\n"
            "w tym nie było mankamentu albo jakiey\n"
            "kary urzędowi destinowanemu na tę\n"
            "kondescencyią w czym manifestant ma-\n"
            "iąc sobie za krzywdę na wyży wyrażo-\n"
            "nych Iterum atque Iterum manifestat et\n"
            "protestat.\n\n"
            "Sub eodem actu.\n"
            "Do urzędu y aktow ninieyszych Przyszed-\n"
            "szy Personaliter uciwy antoni kawecki ko-\n"
            "nsztu tkaciennego [tkackiego] magister solennie y jak\n"
            "nay solenni manifestował się przeciw\n"
            "sławet: Jana Prestawskiego Jż on ma-\n"
            "nifestanta do kosztow prawnych aż z za-\n"
            "tem [?] zaciągnąwszy przyprowadził y spra-\n"
            "wę w delacyią puscił chcąc mieć sprawę\n"
            "diwote [?] y ludzi na kondescencyi i żydowskiej\n"
            "wiary nie dał w czym manifestant maiąc\n"
            "krzywdę Iterum atque Iterum manifestat et\n"
            "protestat."
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 42,
        "pagina": "fol. 20r",
        "data_rok": "1757 (15 VII)",
        "osoby_i_podmioty": "Antoni Wilczyński (Uczciwy przedmieszczanin kraśnicki); Józef Gąska [Gonska] (Uczciwy przedmieszczanin kraśnicki); Wojciech Ćwich [Cwicha] (Uczciwy manifestant); Łukasz Pałka (Uczciwy przedmieszczanin kraśnicki)",
        "kategoria": "Manifestacje",
        "opis_sprawy": "Manifestacja Antoniego Wilczyńskiego przeciw Józefowi Gąsce o samowolne zaoranie piątego kawałka/raty gruntu wbrew dekretowi przyznającemu tylko cztery raty oraz manifestacja Wojciecha Ćwicha przeciw Łukaszowi Pałce o dalsze lżenie go złodziejem po wyroku i apelacji do Trybunału Zamoyskiego.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "19 [przekreślone]  20\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi P. K:\n"
            "stanąwszy Personaliter uciwy antoni wilczy-\n"
            "nski Przed: kras: solennie y jak nay soleni\n"
            "manifestował się przeciwko uciwego Jozefa\n"
            "Gąski przed: kras: który maiąc z aktorem\n"
            "sprawę przez Dekret strony pięciu zagon\n"
            "zwolnieniem aktora cztery raty kazał porac\n"
            "z gruntu aktorowego y piątym razem sam\n"
            "sobie pozwolił więcej porać z gruntu aktoro-\n"
            "wego bez pozwolenia aktora co przeciw\n"
            "prawu Maydeburskiemu uczynił w czym\n"
            "manifestant maiąc krzywdę Iterum atque Ite-\n"
            "rum manifestat et protestat.\n\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi\n"
            "stanąwszy Personaliter uciwy woy-\n"
            "ciech cwicha solennie y jak nay so-\n"
            "lenni manifestował się przeciwko uciwe-\n"
            "go Łukasza Pałki Przed: kras: Jż on\n"
            "po Dekrecie nie maiąc racyi żadney ma-\n"
            "nifestanta uczynił złodzieiem w którey\n"
            "okazyi manifestant kontentował się De-\n"
            "kretem a pozwany appellacyią uczy-\n"
            "nił do nay wyższych Sądow Trybuna-\n"
            "łu Zamoyskiego y dotych czas szkaluje\n"
            "nie godziwemi słowy więc manifesta-\n"
            "nt maiąc krzywdę Jako Iterum atque\n"
            "Iterum manifestat et protestat."
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 43,
        "pagina": "fol. 20v",
        "data_rok": "1757 (16–18 VII)",
        "osoby_i_podmioty": "Adam Radła (Sławetny ławnik kraśnicki); Antoni Pilaszkiewicz (Sławetny ławnik kraśnicki, świadek wizji); Jan Szubertowski (Sławetny ławnik kraśnicki, świadek wizji); Kazimierz Młynarski (Sławetny cechmistrz szewski); Józef Gąska [Gonska] (Uczciwy przedmieszczanin kraśnicki); Antoni Wilczyński (Uczciwy przedmieszczanin kraśnicki)",
        "kategoria": "Wizja ogrodowa / Manifestacja",
        "opis_sprawy": "Wizja z 16 VII 1757 r. (sobota w święto NMP Szkaplerznej) na żądanie ławnika Adama Radły przeciw cechmistrzowi szewskiemu Kazimierzowi Młynarskiemu o zniszczenie ogrodu (pasternak, pietruszka na 5 łokci, sałata na 4 łokcie, ćwierć bani i ogórki) przeprowadzona przez ławników Antoniego Pilaszkiewicza i Jana Szubertowskiego oraz początek manifestacji z 18 VII 1757 r. Józefa Gąski przeciw Antoniemu Wilczyńskiemu.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "20v\n"
            "Actum Coram Officio Advocatiali\n"
            "et Scabinali Jurato Cras: Ipso die Sabat-\n"
            "hi in festo B. V. Mariae Scapularis anno\n"
            "Domini 1757.\n\n"
            "Wyzia sławet: adama radła Ław: kras: któ-\n"
            "ry przyszedłszy do urzędu naszego y wypro-\n"
            "wadziwszy wyzyią urzędową sławet mężow\n"
            "anto: Pilaszkiewicza y Jana szubertowskiego Ław:\n"
            "kras: którzy uznali sadzenia Pasternaku\n"
            "nro 3 krzakow roskoszonych [?] oskubanych [?] zaś\n"
            "zaś z pietruszki na łokci pięć na drugim\n"
            "zaś kawałku łokci 4 y cwierc Banie\n"
            "y ogurki zderolowane daie winę sław:\n"
            "kazimierzowi mlynarskiemu cechmistrzo-\n"
            "wi szewskiemu na tey wyzyi byli sław:\n"
            "mężowie ant: Pilaszkiewicz Jan szu-\n"
            "bertowski Ław: kras:\n\n"
            "Actum Coram Officio Advocatiali\n"
            "et Scabinali Jurato Cras: Feria secun-\n"
            "da post Festum B. V. Mariae Scapula-\n"
            "ris proxima anno 1757.\n\n"
            "Honestus Josephus Gonska manifestat Con-\n"
            "tra Honestum Antonium Wilczynski.\n"
            "Przed urzędem y aktami ninieyszemi P. K: sta-\n"
            "nąwszy Personaliter uciwy Jozef Gonska Przed-\n"
            "miesz-"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 44,
        "pagina": "fol. 21r",
        "data_rok": "1757 (18 VII)",
        "osoby_i_podmioty": "Józef Gąska [Gonska] (Uczciwy przedmieszczanin kraśnicki); Antoni Wilczyński (Uczciwy przedmieszczanin kraśnicki); Stanisław Bryszkiewicz [Briszkiewicz] (Sławetny rajca kraśnicki, mąż Franciszki); Franciszka Bryszkiewiczowa [Briszkiewiczowa] (Sławetna żona rajcy); Jan Szubertowski (Sławetny ławnik kraśnicki)",
        "kategoria": "Manifestacje",
        "opis_sprawy": "Dokończenie manifestacji Józefa Gąski przeciw Antoniemu Wilczyńskiemu o zasianie i zoranie miedzy oraz niedopuszczenie do pracy na gruncie oraz początek manifestacji Franciszki Bryszkiewiczowej (w nieobecności męża Stanisława Bryszkiewicza) przeciwko ławnikowi Janowi Szubertowskiemu i jego żonie.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "20 [przekreślone]  21\n"
            "mieszczanin kras: solennie y jak nay solenni\n"
            "manifestuie się. Przeciw antoniego wilczyńskiego\n"
            "Przed: kras: ktory przeciwko prawu uczynił\n"
            "Boskiemu y Blizniego nie wiedzieć na jako\n"
            "pamiontke bez dwa piontki przed schodem\n"
            "słońca odoriwał miedzę y grunt manifest-\n"
            "tantowi poroty zaś które kolwiek się wybrali\n"
            "na grunt antoniego wilczyńskiego Już y Je-\n"
            "den ray osiadł na gruntu rychowszczy [?] y siedział\n"
            "godzin trzy manifestant sąsiadem obsidał\n"
            "antoniego wilczyńskiego y tej orac nie poz-\n"
            "wolił więc wilczynski manifestantowi\n"
            "y ten ray odbiwszy się w gurę poszedł w las\n"
            "manifestant obaczywszy poszedł zanim lecz\n"
            "antoni wilczynski przody bigł przed mani-\n"
            "festantem y przyszedłszy manifestant na\n"
            "to mieysce gdzie ray osiadł chciał ma-\n"
            "nifestant wziąc jako własną pracę swoią\n"
            "ale antoni wilczynski nie dał manifestan-\n"
            "towi brać boroty w czym manifestant maiąc\n"
            "tak wielką krzywdę Iterum atque Iterum\n"
            "manifestat et protestat.\n\n"
            "Sub eodem actu.\n"
            "Famatus Stanislaus Briszkiewicz Cons: Cras:\n"
            "uxor Franciszka Briszkiewiczowa Cons: Cras:\n"
            "in absentia mariti sui manifestat Contra\n"
            "Famatum Joannem Szubertowski et uxorem eius\n"
            "Przed urzędem y aktami ninieyszey P. K: sta-\n"
            "nąwszy In absentia mariti sui Famata\n"
            "Franciszka"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 45,
        "pagina": "fol. 21v",
        "data_rok": "1757 (18–20 VII)",
        "osoby_i_podmioty": "Franciszka Bryszkiewiczowa [Briszkiewiczowa] (Sławetna żona rajcy); Jan Szubertowski (Sławetny ławnik kraśnicki); Franciszek Czukrowski [Cukrowski?] (Uczciwy magister kunsztu płóciennickiego); Wawrzyniec Wróbel [Wrubel] (Pozwany); Jan Wróbel [Wrubel] (Syn Wawrzyńca, pozwany); Żona Jana Wróbla",
        "kategoria": "Manifestacja o pobicie i zniesławienie",
        "opis_sprawy": "Dokończenie manifestacji Franciszki Bryszkiewiczowej przeciw Janowi Szubertowskiemu i jego żonie o uderzenie w twarz i zniesławienie („że twoie życie nie podściwe...”) oraz początek manifestacji z 20 VII 1757 r. (środa przed św. Marią Magdaleną) majstra płóciennickiego Franciszka Czukrowskiego [Cukrowskiego?] przeciw Wawrzyńcowi i Janowi Wróblom oraz żonie Jana.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "21v\n"
            "Briszkiewiczowa solennie y jak nay solenni\n"
            "manifestowała się. Przeciwko sławet Jano-\n"
            "wi szubertowskiemu Ław: kras: y żonie\n"
            "Jego który nie maiąc racyi do Drwienicyia\n"
            "manifestantki śmiał dac Jey w gembę\n"
            "y do tego bez racyi dania manifestan-\n"
            "ce mowił Jan szubertowski że twoie\n"
            "życie nie podściwe ponieważ miałas\n"
            "przed slubem y dotaresz [?] tego w czym\n"
            "manifestantka użaliwszy się przed urzę-\n"
            "dem naszym y taki odebrawszy dyz-\n"
            "honor Iterum atque Iterum manifestat\n"
            "protestat.\n\n"
            "Actum Coram Officio Advocatiali\n"
            "et Scabinali Jurato Cras: Feria 4ta\n"
            "ante Festum S. Mariae Magdalenae\n"
            "Proxima anno 1757.\n\n"
            "Przed urzędem y aktami ninieyszemi P. K:\n"
            "stanąwszy Personaliter. uciwy Franciszek\n"
            "Czukrowski [Cukrowski?] konsztu Płociennickiego magister\n"
            "solennie y jak nay solenni manifestował\n"
            "się Przeciwko Wawrzyncowi Wrublowi y\n"
            "Janowi synowi tegoż wrubla przeciw\n"
            "wrubla Jana żony którzy zapomniawszy\n"
            "Boiazni Pana Boga y Blizniego y miłosci\n"
            "Blizniego do tego o rygorze Prawa zapom-\n"
            "niawszy"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 46,
        "pagina": "fol. 22r",
        "data_rok": "1757 (20–21 VII)",
        "osoby_i_podmioty": "Franciszka Czukrowskiego żona; Franciszek Czukrowski [Cukrowski?] (Uczciwy magister płóciennicki); Wawrzyniec Wróbel [Wrubel] (Pozwany); Jan Wróbel [Wrubel] (Pozwany); Żona Jana Wróbla (Pozwana)",
        "kategoria": "Manifestacja / Obdukcja ran",
        "opis_sprawy": "Dokończenie manifestacji i obdukcji ran Franciszka Czukrowskiego [Cukrowskiego?] pobitego kijem przez Wawrzyńca Wróbla i Jana Wróbla (podczas gdy żona Jana Wróbla trzymała go za włosy — rozbita skroń, nos, ucho i zakrwawiony żupan) oraz nagłówek sesji z 21 VII 1757 r. (czwartek w wigilię św. Marii Magdaleny).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "21 [przekreślone]  22\n"
            "niawszy które wielkiemi Jest zaostrzone karami\n"
            "Przyszedłszy manifestant do byca żony swoiey po\n"
            "rolę swoią własną mówiąc żonie swoiey ażeby\n"
            "poszła do domu y upraszał byca ażeby przy-\n"
            "harał curce swoiey a żonie manifestanta ażeby\n"
            "pilnowała gospodarstwa w czym Wawrzyniec\n"
            "wrubel kijem miawszy w ręku wetknoł w garło ma-\n"
            "nifestanta tak że ięzyczek około zraniony\n"
            "grzytka [?] na jednym boku naderwana y cały\n"
            "języczek Jest skrwawiony na głowie ra-\n"
            "na krwawa na członek długosc na członek\n"
            "jeden na put członka wszyrza na put członka\n"
            "w tym żona Jana wrubla trzymała manifes-\n"
            "tanta za włosy [kudłami] a manifestant ledwo na znak\n"
            "że się ledwie z tey okazyi wyrwał y do tego\n"
            "Jana wrubla kij pękała w garło manifes-\n"
            "tanta o co manifestant maiąc tak wielką\n"
            "krzywdę oraz y obdukcyią Iterum atque Iterum\n"
            "manifestat et protestat. na skroni lewey\n"
            "około ucha znak zakrwawiony pod nosem\n"
            "na lewey stronie znak krwią zaszły y odarty\n"
            "ucho lewe zranione y skłute y krwią zbro-\n"
            "czone żupan na lewey stronie skrwawiony\n"
            "winę Daie tego pobicia uciwemu Waw-\n"
            "rzyncowi wrublowi y żonie Jana wrubla.\n\n"
            "Actum Coram Officio Composito\n"
            "Jurato Cras: Feria 5ta In\n"
            "Vigilia S. Mariae Magdalenae anno\n"
            "1757."
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 47,
        "pagina": "fol. 22v",
        "data_rok": "1757 (21 VII)",
        "osoby_i_podmioty": "Józef Gąska [Gonska] (Uczciwy przedmieszczanin kraśnicki, nabywca placu); Andrzej Surowiak (Opatrzny sługa miejski, mierniczy); Ordynat Zamoyski (Jaśnie Wielmożny opiekun całej Ordynacji Zamoyskiej)",
        "kategoria": "Nadanie gruntu / Transakcja miejska",
        "opis_sprawy": "Nadanie przez urząd miejski (za zgodą opiekuna Ordynacji Zamoyskiej) kawałka pustego placu („pod Pasieką między dołami alias pustką, bliżej cegielni”) uczciwemu Józefowi Gąsce, przedmieszczaninowi kraśnickiemu, w dzierżawę wieczystą lub czasową dla niego i sukcesorów, po wymierzeniu przez sługę miejskiego Andrzeja Surowiaka.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "22v\n"
            "Do urzędu y aktow ninieyszych P. K:\n"
            "stanąwszy Personaliter uciwy Jozef\n"
            "Gonska Przed: kras: który widząc krzyw-\n"
            "dę swoią osobliwie strony Pasieki odg-\n"
            "de małe w robakach [?] y do tego że wiel-\n"
            "ka szczupłosc mieysca tudzież zausta-\n"
            "wiczne prawo z sąsiadami maiąc u ni-\n"
            "knąc jakiego nieszczęscia o wyży\n"
            "wyrażony Jozef Gonska Przed: kras:\n"
            "uprosił sobie u urzędu naszego cru-\n"
            "pek [alias pustkę?] między dołami kawałek pod\n"
            "Pasieką mieyskim Ten grunt niko-\n"
            "mu nie zawiedziony ani sukcessora\n"
            "niema lecz każdemu wolny do na-\n"
            "dania w ręce urząd uciwego Jo-\n"
            "zefa Gonski słuszną racyią wysłed-\n"
            "szy na ten grunt rozmierzywszy y\n"
            "pale [kołkami zasądzonemi po łokci 40?]\n"
            "przez opatrzonego Andrzeia Su-\n"
            "rowiaka sługę mieys: zabiwszy od-\n"
            "dał temuż Jozefowi Gonsce in suc-\n"
            "cessionem Temporalem et eius\n"
            "successoribus ponieważ Jasnie wiel:\n"
            "Jgomość Pan Sędzia nasz cały\n"
            "ordynacyi zamoyskiey opiekun dał\n"
            "urzędowi naszemu wolnosc do nada-\n"
            "nia gruntow ażeby miasto łas-\n"
            "ki nieupadało a gdy się ktokolwiek\n"
            "na tym\n"
            "[Dopisek na marginesie lewym:] bliżey cegielni tak ten grunt Jest ograniczony na łany cały"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 48,
        "pagina": "fol. 23r",
        "data_rok": "1757 (21–23 VII)",
        "osoby_i_podmioty": "Michał Krzywicki (Sławetny wójt i pisarz przysięgły kraśnicki); Szymon Frankiewicz (Sławetny rezydent kraśnicki); Łukasz Krzeszowski (Sławetny burmistrz kraśnicki); Grzegorz Pilaszkiewicz (Sławetny burmistrz kraśnicki); Jan Szubertowski (Sławetny ławnik kraśnicki); Adam Radła (Sławetny ławnik kraśnicki); Józef Gąska [Gonska] (Uczciwy); Antoni Tokarczyk (Sławetny rajca stary); Jan Ćwicha (Sąsiad); Bartłomiej Zdybł [Bartosz Zdybł] (Sąsiad, przedmieszczanin kraśnicki); Adam Posuniak (Uczciwy mieszczanin kraśnicki); Andrzej Kosecki (Jegomość Pan)",
        "kategoria": "Nadanie gruntu / Depozyt sądowy",
        "opis_sprawy": "Dokończenie nadania gruntu Józefowi Gąsce z pełnym składem magistratu i sąsiadów oraz wpis z 23 VII 1757 r. (sobota przed św. Jakubem Apostołem): wójt Michał Krzywicki składa należne mu jeszcze 34 złt dla JP Andrzeja Koseckiego wobec przyjaciół Grzegorza Pilaszkiewicza i Adama Radły, których jednak Kosecki nie chciał odebrać.",
        "kwoty_i_podatki": "34 złt",
        "transkrypcja": (
            "22 [przekreślone]  23\n"
            "na tym Rozporządzeniu był urząd zobopólny\n"
            "obecnie sławet: michał krzywicki Woyt\n"
            "y Pisarz Przysięgły kras: sław: szymon\n"
            "Frankiewicz Rezydent kras: na ten czas\n"
            "sławet: Łukasz krzeszowski Bur: kras:\n"
            "sławet: Grzegorz Pilaszkiewicz Bur: kras:\n"
            "sławet: Jan szubertowski Ław: kras:\n"
            "sławet: adam Radła Ław: kras: którzy\n"
            "według porządku swego oddali uciwe-\n"
            "mu Jozefowi Gonsce Przytym będący\n"
            "sąsiedzi sławet: anto: Tokarczyk Ray-\n"
            "ca stary, Jan cwicha, Bartosz zdybł\n"
            "Przed: kras: uciwy adam Posuniak\n"
            "mieszczanin kras:\n\n"
            "Actum Coram Officio Composito\n"
            "Jurato Cras: Ipso die Sabathi ante\n"
            "Festum S. Jacobi Apostoli proxima anno\n"
            "Domini 1757.\n\n"
            "Przed urzędem y aktami ninieyszemi sta-\n"
            "nąwszy Personaliter sław: michał krzy-\n"
            "wicki W. K: który wydając do siebie co winien\n"
            "reszty pieniędzy to Jest złot 34\n"
            "Jp: P. andrzeiowi koseckiemu który zaciągnoł\n"
            "na dobra swoie y do tego uprosił sobie przyjacioł\n"
            "sławet mężow Grzegorza Pilaszkiewicza y ada-\n"
            "ma radła Ław: kras: w poselstwie ażeby odebrał\n"
            "pieniądze w czym P. kosecki nie chciał odebrać y\n"
            "powtornie"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 49,
        "pagina": "fol. 23v",
        "data_rok": "1757 (23–27 VII)",
        "osoby_i_podmioty": "Michał Krzywicki (Sławetny wójt); Jan Szubertowski (Sławetny); Andrzej Kosecki (Pan); Szymon Frankiewicz (Sławetny); Grzegorz Pilaszkiewicz (Sławetny); Antoni Tokarczyk (Sławetny rajca stary); Antoni Pilaszkiewicz (Sławetny ławnik); Adam Radła (Sławetny ławnik); Józef Koza (Uczciwy przedmieszczanin kraśnicki, pobity); Mateusz Surowiec [Matusz Suroca?] (Pracowity poddany z Blinowa); Stanisław Jędrzejczak [Jędrzejczak?] (Pracowity poddany z Blinowa); Sebastian Cieśla [Sobestyan Cieślak?] (Pracowity poddany z Blinowa)",
        "kategoria": "Oświadczenie / Obdukcja ran",
        "opis_sprawy": "Dokończenie oświadczenia wójta Michała Krzywickiego wobec rady i ławników o odmowie przyjęcia 34 złt przez JP Andrzeja Koseckiego oraz obdukcja z 27 VII 1757 r. (środa po św. Annie) ciężko pobitego Józefa Kozy przez trzech poddanych z Blinowa (Mateusza Surowca, Stanisława Jędrzejczaka i Sebastiana Cieślę).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "23v\n"
            "obstał ten że sław: W. K: sławet Janem\n"
            "szubertowskim na co P. kosecki odpowiedział\n"
            "że Ja nie odbierę pieniądze y dlatego dla\n"
            "lepszey wiary uprosił sobie urzędu całego\n"
            "sławet: szymona Frankiewicza R. K.\n"
            "Grzegorza Pilaszkiewicza B. K.\n"
            "antoniego Tokarczyka starego R.\n"
            "antoniego Pilaszkiewicza Ł. K.\n"
            "adama radła Ł. K.\n\n"
            "Actum Coram Officio Advocatiali\n"
            "et Scabinali Jurato Cras: Feria 4ta\n"
            "post Festum S. Annae Matris B. V. M.\n"
            "anno Domini 1757.\n\n"
            "Obdukcyia uciwego Jozefa kozy Przed:\n"
            "kras: który przyszedłszy do urzędu naszego\n"
            "prezentował Rany swoie Bardzo głem-\n"
            "bokią na prawey stronie na głowie Rana\n"
            "na cali trzy wszyrz do kości przebita\n"
            "na lewey stronie tak samo na łopatce pra-\n"
            "wey skóra zbita y bardzo zapuchła\n"
            "niby łopatki Siniak na cali cztery, na\n"
            "lewey stronie łopatki Siniak y krwawa na\n"
            "cali trzy y do tego bardzo zbity winę da-\n"
            "ie tego pobicia pracowitym matusz suroca [surowiec?]\n"
            "z blinowa stanisław Jędrzeyczak sobestyan\n"
            "cieślak [ciesla?] poddani z blinowa."
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 50,
        "pagina": "fol. 24r",
        "data_rok": "1757 (1 VIII)",
        "osoby_i_podmioty": "Nawtyl Leyzorowicz [Nawsyt Leyzurowicz?] (Niewierny); Frejda [Freydza?] (Niewierna żydówka wdowa? z synami); Michał Krzywicki (Sławetny wójt kraśnicki); Szymon Frankiewicz (Sławetny pisarz przysięgły kraśnicki); Łukasz Krzeszowski (Sławetny); Jan Szubertowski (Sławetny ławnik kraśnicki); Szymon Koszowski [Kroszowski?] (Sławetny ławnik kraśnicki); Andrzej Mazurkiewicz [Marczewicz? / Marcowicz?] (Uczciwy magister kunsztu bednarskiego)",
        "kategoria": "Banicja / Nadanie placu",
        "opis_sprawy": "Wpisy z 1 VIII 1757 r. (poniedziałek przed NMP Śnieżną): obwołanie banicji na mocy dekretu zamku zamoyskiego w sprawie niewiernego Nawtyla Leyzorowicza przeciw niewiernej Frejdzie z synami (w obecności wójta Michała Krzywickiego, pisarza Szymona Frankiewicza i ławników) oraz nadanie placu na chałupkę za winiarnią Witkoławskiego majstrowi bednarskiemu Andrzejowi Mazurkiewiczowi [Marczewiczowi?].",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "23 [przekreślone]  24\n"
            "Actum Coram Officio Composito Jurato\n"
            "Cras: Feria Secunda ante Festum\n"
            "B. V. Mariae ad Nives anno 1757.\n\n"
            "Według Dekretu Zamku Zamoyskiego\n"
            "między niewiernym nawsytem [nawtylem?] Leyzuro-\n"
            "wiczem y żydówką Freydzą z synami\n"
            "Jey stanęła Banicyia przez urząd krasnic:\n"
            "y Jest obwołany na którey Banicyi obwoła-\n"
            "niu byli sławet: M. J. [Michał] krzywicki Woyt\n"
            "kras: y do tego Pis: przys: kras: sławet szy-\n"
            "mon Frankiewicz R. K: sław: Łukasz krze-\n"
            "szowski B. K: sławet: Jan szubertowski\n"
            "Ław kras: sławet: szymon koszowski [kroszowski?]\n"
            "Ław: kras:\n\n"
            "Sub eodem actu.\n"
            "Do urzędu y aktow ninieyszych P. K:\n"
            "stanąwszy Personaliter uciwy andrzey\n"
            "mazurkiewicz [marczewicz? / marcowicz?] konsztu Bednarskiego ma-\n"
            "gister upraszał sobie o grunt alias plac\n"
            "na chałupkę za winiarnią wytkoław-\n"
            "skiego y wziowszy dukt od stodoły tey\n"
            "winiarni kuł zabity od okapu stodoły\n"
            "łokci 12 potym od węgła w gurę\n"
            "łokci 22 Długosci od pałacu [płotu?] po smu-\n"
            "gę alias rzekę który grunt\n"
            "nadany Jest wyżej wyrażonemu od urzędu\n"
            "naszego od szpitalnego płotu alias pałacu."
        ),
        "link_swa": SWA_LINK,
    },
]

out_path = "/home/ubuntu/workspace/Gen/main_data_j37_part2.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(records)} rekordów do {out_path}")
