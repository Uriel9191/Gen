#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 3 Jednostki 29 (skany 51-75 z 318, fol. 23v-35v, lata 1717-1719).
Łączy rekordy Partii 1-2 (#1-#50) z Partią 3 (#51-#75) i zapisuje 75 rekordów do main_data_j29_part3.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990239"

with open("main_data_j29_part2.json", "r", encoding="utf-8") as f:
    prev_records = json.load(f)

assert len(prev_records) == 50, f"Oczekiwano 50 rekordow z Partii 1-2, jest {len(prev_records)}"

part3_records = [
    {
        "nr_skanu": "51",
        "pagina": "fol. 23v",
        "data_rok": "1717",
        "osoby_i_podmioty": (
            "Wojciech Potrosowski (uczciwy, aktor); "
            "Maciej Kolęski (sławetny, burmistrz kraśnicki, pozwany); "
            "Szymon Młynarczyk (uczciwy, aktor); "
            "Józef Sędzik (uczciwy, aktor); "
            "Stanisław Dziadek (uczciwy, aktor); "
            "Łukasz Wójcik (pozwany); "
            "Szafrankowa (wdowa, aktorka); "
            "Stanisław Wiśniewski (aktor)"
        ),
        "kategoria": "Sprawy o składki i fanty przeciw burmistrzowi",
        "opis_sprawy": "Sześć krótkich dekretów sądowych z 1717 r. w sprawach przeciwko burmistrzowi Maciejowi Kolęskiemu o zwrot nadpłaconych składek i zabranych fantów (kożuszka, siekierki, sukman, fartucha i poduszki) dla Wojciecha Potrosowskiego, Szymona Młynarczyka, Józefa Sędzika, wdowy Szafrankowej i Stanisława Wiśniewskiego, a także ugoda Stanisława Dziadka z Łukaszem Wójcikiem pod vadium 5 grzywien.",
        "kwoty_i_podatki": "5 zł (wartość kożuszka); 1 zł (dopłata dla Sz. Młynarczyka); 1 zł 6 gr (za siekierkę); 5 grzywien (vadium); 6 zł (sukmana)",
        "transkrypcja": (
            "aby dał pozwany te złto: 2. [...] oddało podatek co\n"
            "pozostało a w tej części nie wyliczył co ma oddać od Dzisiejszego a-\n"
            "ż na za tydzień podziału drugiej sumy.\n"
            "Sub Eodem Actu\n"
            "W sprawie między Wojciechem Potrosowskim Aktorem a pozwanym\n"
            "Sław. Maciejem Kolęskim Burmistrzem ratione Kożuszka który\n"
            "wziął w składce Aktor nie przyznał tylko reszty gr 50. a kożuch\n"
            "był wartości złto: 5. a po łacnej pomierze reszty składki którą po-\n"
            "winien oddać Aktor pozwanemu Sąd zważywszy między strona-\n"
            "mi nakazuje aby pozwany do reszty składki dopłacił Aktorowi złto:\n"
            "trzy gr 10. za tydzień.\n"
            "Sub Eodem Actu\n"
            "W sprawie między Szymonem Młynarczykiem Aktorem a pozwanym St.\n"
            "Maciejem Kolęskim Burmistrzem ratione Kożucha zastawnego w skład-\n"
            "ce przez pozwanego który sobie rachuje gr 5. Sąd nakazuje aby po\n"
            "zdanej do reszty dopłacił Aktorowi złoty jeden.\n"
            "Sub Eodem Actu\n"
            "Między Józefem Sędzikiem Aktorem a pozwanym St. P. Burmistrzem\n"
            "Kolęskim ratione siekierki y przedpin 3 wziętych w składce gr 20.\n"
            "oddał Aktor gr 22. defekt winien gr 18. Sąd nakazuje aby pozwany\n"
            "oddał za siekierkę zł. 1 gr 6. zaś pozycyona na resztę składki potrącić.\n"
            "Sub Actu\n"
            "Między Stanisławem Dziadkiem Aktorem a Łukaszem Wójcikiem o ma-\n"
            "jątek gdzie się z sobą in faciem officii przeprosili Vadium między strona-\n"
            "mi do dalszych kłótni strony dać miały ma dać Grzywien 5. i więzienia dni 3.\n"
            "Sub Eodem Actu\n"
            "W sprawie między Szafrankową Wdową Aktorką a Sławetnym\n"
            "Maciejem Kolęskim o sukmanę wziętą w składce Valoris zł. 6.\n"
            "Aktorka składkę oddała tudzież fartuch okolisty Sąd niniej-\n"
            "szy nakazuje aby pozwany oddał za sukmanę zł. 6 y na fartuch\n"
            "płótna zgrzebnego łokci pięć co ma oddać za tydzień od dnia dzisiejszego.\n"
            "Sub Actu\n"
            "W sprawie z Stanisławem Wiśniewskim Aktorem a St. Kolęskim\n"
            "Burmistrzem ratione siekiery którą kupił Aktor u fitwina [?]\n"
            "za porozumieniem zł. 6. tudzież poduszki którą wziął w podatek y\n"
            "zastawił"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "52",
        "pagina": "fol. 24r",
        "data_rok": "1717",
        "osoby_i_podmioty": (
            "Stanisław Wiśniewski (aktor); "
            "Maciej Kolęski (burmistrz, pozwany); "
            "Wawrzyniec Wiatrak (nieboszczyk); "
            "Wawrzyniecowa Wiatrakowa (uczciwa, wdowa, aktorka); "
            "Wojciech Kłopotek (uczciwy, pozwany); "
            "Mateusz Tokarz (uczciwy, świadek 1); "
            "Sebastian Łapka (uczciwy, świadek 2); "
            "Marianna Moszkowiczowa (niewierna, aktorka); "
            "Jakub Zysko (uczciwy, pozwany); "
            "Stanisław Dziadek (uczciwy, pozwany)"
        ),
        "kategoria": "Śledztwo o pobicie / Sprawy o długi",
        "opis_sprawy": "Dokończenie dekretu dla Stanisława Wiśniewskiego; sprawa z piątku po św. Janie Chrzcicielu 1717 r. między wdową Wawrzyniecową Wiatrakową a Wojciechem Kłopotkiem o śmierć jej męża wraz z zeznaniami świadków (Mateusz Tokarz i Sebastian Łapka); oraz dwie sprawy niewiernej Marianny Moszkowiczowej o długi: przeciwko Jakubowi Zysce (27 zł, raty 14 zł i reszta na św. Bartłomieja) oraz przeciwko Stanisławowi Dziadkowi (12 zł).",
        "kwoty_i_podatki": "27 zł (dług Jakuba Zyski: 14 zł + reszta); 12 zł (dług Stanisława Dziadka)",
        "transkrypcja": (
            "zastawił w złotych dwóch Sąd nakazuje aby pozwany poduszkę\n"
            "wykupił w Niedzielę przyszłą y oddał Aktorowi a siekierę ma\n"
            "zostać przy pozwanym.\n"
            "Actum Coram Offo. Composito Crasnicensi Feria 6ta\n"
            "post Festum S. Joannis Baptistae proxima 1717 Ao.\n"
            "W sprawie między Uczciwą Wawrzyńcową Wiatrakową Aktorką\n"
            "a pozwanym Uczciwym Wojciechem Kłopotkiem y Małżonką\n"
            "iego daie się dylacyi do Poniedziałku blisko przyszłe-\n"
            "go aby Urząd zjechał y sąsiadów przybrawszy do tego a-\n"
            "by szkodę oszacowawszy sprawę skończył na terminie go-\n"
            "towym.\n"
            "Sub Eodem Actu\n"
            "Inquisitio Uczciwej Wawrzyńcowej Wiatrakowej Wdowy\n"
            "przeciwko Wojciechowi Kłopotkowi y Małżonce iego.\n"
            "1mus Testis: Uczciwy Matyasz Tokarz hoc formatu recognovit przy-\n"
            "szedłem do Nieboszczyka Wawrzyńca Wiatraka z Jakubem [...]\n"
            "iż prawie skonającego mało domniemania tylko [...] było\n"
            "zatem rzekł obiecał Wojciechowi Kłopotkowi dam\n"
            "ci Żabówkę iak się skowam więcej od niego nie słyszałem.\n"
            "2dus Testis: Uczciwy Sebastian Łapka Similia recognovit.\n"
            "Sub Eodem Actu\n"
            "W sprawie między Niewierną Marianną Moszkowiczową\n"
            "Aktorką a pozwanym Uczciwym Jakubem Zyskiem ratione\n"
            "długu złto: 27. y groszy 6. ten dług pozwany Aktorką\n"
            "przyznał, Sąd niniejszy nakazuje aby pozwany oddał na\n"
            "dzień warta dług przyznany zł. 14. za tydzień resztę\n"
            "zaś na S. Bartłomiej przyszły co ma oddać pod Egzekucyą\n"
            "nami y więzieniem szyderczym.\n"
            "Sub Eodem Actu\n"
            "Między tąże Marianką a Uczciwym Stanisławem Dziadkiem\n"
            "o dług zł. 12. Sąd nakazuje aby oddał dług przyznany\n"
            "do Niedzieli przyszłej."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "53",
        "pagina": "fol. 24v",
        "data_rok": "1718",
        "osoby_i_podmioty": (
            "Katarzyna Okoniowa (uczciwa, świadek); "
            "Jan Sędzik (wzmiankowany); "
            "Michał Banasek (pracowity, ze wsi Wyżnica, aktor); "
            "Jan Gardzik (pozwany)"
        ),
        "kategoria": "Repartycja szaflarska / Cennik zbóż / Sprawa o ubranie",
        "opis_sprawy": "Cztery wpisy z 1718 r.: (1) dyspartyment pieniędzy szaflarskich z klucza kraśnickiego na sumę 800 zł za wolą Dobrodzieja (Miasto Kraśnik 120 przęseł = 240 zł, Stróża 100 = 200 zł, Sulinów 80 = 160 zł, Wyżnica 60 = 120 zł, Ponikwy 30 = 60 zł, Wilkołaz 100 = 200 zł); (2) cennik zbóż w niedzielę Śródpostną 1718 r. (żyto 8 zł, pszenica ozima 10 zł 15 gr, jęczmień 5–6 zł, tatarka 6 zł, owies 3 zł, groch 12 zł); (3) zeznanie Katarzyny Okoniowej o pobiciu w domu Żyda Rubinka (wzmianka o Janie Sędziku i 100 zł w zastawie); (4) wyrok w sprawie pracowitego Michała Banaska ze wsi Wyżnica przeciwko Janowi Gardzikowi o zabranie żupana, pasa, czapki i butów.",
        "kwoty_i_podatki": "240 zł (Kraśnik); 200 zł (Stróża); 160 zł (Sulinów); 120 zł (Wyżnica); 60 zł (Ponikwy); 200 zł (Wilkołaz); ceny zbóż 1718: żyto 8 zł, pszenica 10 zł 15 gr, jęczmień 6 zł, owies 3 zł; 100 zł (w zeznaniu Okoniowej); 20 gr + 7 zł (sprawa Banaska)",
        "transkrypcja": (
            "Dispartyment Pieniędzy Szaflarskich z klucza Kraśnic-\n"
            "kiego Należących za wolą J.W. Imci Dobrodzieja 1718 Anno.\n"
            "Miasto Kraśnik przęseł 120 Złotych 240.\n"
            "Stróża przęseł 100. Złotych 200.\n"
            "Sulinów przęseł 80. Złotych 160.\n"
            "Wyżnica przęseł 60. Złotych 120.\n"
            "Ponikwy przęseł 30. Złotych 60.\n"
            "Wilkołaz przęseł 100. Złotych 200.\n"
            "Ao Dni 1718 W Niedzielę Śródpostną Targ zboża różnego\n"
            "Żyto Ozimie Korzec Lubelskiej miary zł. 8. Pszenica Ozima\n"
            "piękna po zł. 10. gr 15. Jara Pszenica po zł. 9. Jęczmień pię-\n"
            "kny po zł. 6. Tatarka zł. 6. Owies Kołcykory po zł. 3. Owies\n"
            "Słowian zł. 2 gr 20. Groch piękny zł. 12. pośledniejszy zł. 10 gr 20.\n"
            "Actum Coram Offo. Composito Die Sabbatho post Festum S. Stanislai\n"
            "Testimonium exparte Laboriosi Stanislai Krzysko 1718.\n"
            "Uczciwa Katarzyna Okoniowa Sub Juramento recognovit w domu\n"
            "u Niewiernego Rubinka w ten dzień wieczór kiedy Zyska pobito\n"
            "powróciwszy z tego pobicia Jan Sędzik u Rubinka chwalił się że mam\n"
            "pieniędzy złto: 100 zastaw w rękawie miał y obleciał się mnie y po-\n"
            "macałam go za nią y w chustkę kilkoraką upaplał y uciekał po stole\n"
            "po stołami więcej nie wiadomo.\n"
            "Sub Eodem Actu\n"
            "W sprawie między Pracowitym Michałem Banaskiem młodzieńcem\n"
            "ze wsi Wyżnica a Pozwanym Janem Gardzikiem młodzianem ratio-\n"
            "ne obrania z żupana pisanego y szytego, pas krepowy ogroński\n"
            "czerwony za który dał zł. 7. buty Nowe Czarne zł. 3 czapka gr 15\n"
            "chustka gr 3. Pozwany samo negują mówiąc żem ten pas kupił w Wo-\n"
            "liborzkach u przechodnia. Sąd niniejszy sprawę między stronami\n"
            "przesłuchawszy nakazuje aby Aktor przysiągł in hanc Juramenti\n"
            "Rotham iż to iego jest własne który był prezentowany przed Sądem\n"
            "także krzyżec buty pozwany poślubował a miasto iakiej zaś pożar\n"
            "niż powinien oddać zł. 20 in instanti y koszta prawne zł. 7."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "54",
        "pagina": "fol. 25r",
        "data_rok": "1717",
        "osoby_i_podmioty": (
            "Jan Kozak (sławetny, mieszczanin kraśnicki); "
            "Jadwiga Kozakowa (małżonka Jana Kozaka); "
            "Icko Moszkowic (niewierny, obywatel kraśnicki, wierzyciel); "
            "Bractwo Różańcowe (przy Kościele Farnym Kraśnickim); "
            "Jan Żmiendza (sławetny, sąsiad); "
            "Berek Joskowic (niewierny, sąsiad)"
        ),
        "kategoria": "Fundacja wyderkafowa / Zapis długu na domu",
        "opis_sprawy": "Akt z soboty przed św. Mikołajem 1717 r.: sławetny Jan Kozak mieszczanin kraśnicki z żoną Jadwigą zeznają dług 90 zł polskich pożyczony u niewiernego Icka Moszkowica na pilną potrzebę, oraz zapisują go (wraz z aktem Icka Moszkowica) na rzecz Bractwa Różańca Świętego przy Kościele Farnym Kraśnickim na wyderkaf od domu swego przy Rynku (między domem Berka Joskowica a domem Jana Żmiendzy), z obowiązkiem corocznego czynszu na św. Macieja począwszy od 1718 r. (u dołu podpis Icka Moszkowica w języku hebrajskim).",
        "kwoty_i_podatki": "90 zł polskich (kapitał wyderkafowy); wyderkaf roczny na św. Macieja; 20 zł (zaległość za 1717 r.)",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali Crasnicensi Feria\n"
            "6ta ante Festum S. Nicolai Episcopi proxima 1717 Ao.\n"
            "Do Urzędu y Akt niniejszych Wójtowskich Kraśnickich Sławetnych\n"
            "głównych Kraśnickich personaliter stanąwszy Uczciwy Jan Kozak\n"
            "Mieszczanin Kraśnicki z przytomnością Małżonki swojej Jadwigi\n"
            "zdrowi będą na ciele y umyśle nie przymuszeni ani żadnym\n"
            "błędem uwiedzeni ale iawnie iasnie dobrowolnie oba zeznali\n"
            "że oni dług swój własny u Niewiernego Icka Moszkowica Obywate-\n"
            "la Kraśnickiego którzy mu pożyczyli na iego potrzebę pilną Złotych\n"
            "Polskich Dziewięćdziesiąt w każdy złoty rachując po gr 30. Który dług\n"
            "pomieniony Icko Moszkowic przed Sądem niniejszym personali-\n"
            "ter stanąwszy zeznał iż to za tą zgodą spisaną w Księdze Biskupiej\n"
            "ten dług swoje własne złto: 90. pomienieni Kozakowie Małżon-\n"
            "kowie do Bractwa Różańca Ś.P. Kraśnickiego przy Kościele Far-\n"
            "nym Kraśnickim Fundowali dali darowali na wyderkaf wie-\n"
            "cznemi czasy od której Summy pomienionej zapisanej na swo-\n"
            "im własnym Domu nikomu nie zawiedzionym leżącym w Rynku\n"
            "Kraśnickim między miedzami z jednej Domu Berka Joskowica z drugiej\n"
            "strony miedza Pana Jana Żmiendzy powinien będzie pomienio-\n"
            "ny Icko Moszkowic lub Sukcessorowie iego albo kto kolwiek\n"
            "będzie ten Dom trzymał na płacenie Wyderkafu złto: [...] groszy\n"
            "w dzień Świętego Macieja punktualnie płacić co rocznie\n"
            "a teraz w Roku przypadającym 1718. także na Dzień Świętego\n"
            "Macieja appostola ma dać złto: [...] respectu tego\n"
            "za rok przeszły 1717. dał pomienionemu Kozakowi Wyderkafu\n"
            "złto: 20.\n"
            "[podpis w języku hebrajskim]"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "55",
        "pagina": "fol. 25v",
        "data_rok": "1718",
        "osoby_i_podmioty": (
            "Stanisław Żółtowski (pracowity, ze wsi Wyżnica, aktor); "
            "Jan Sędzik (pozwany); "
            "Jan Śmigielski (sławetny, wójt?); "
            "Jan Rodzonek (taksator); "
            "Józef Wilk (młynarz)"
        ),
        "kategoria": "Wyrok w sprawie rabunku / Taksa wołów",
        "opis_sprawy": "Dwa akty z soboty po św. Stanisławie 1718 r.: (1) sprawa pracowitego Stanisława Żółtowskiego ze wsi Wyżnica (poddany Jmci Pana Starosty Urzędowskiego) przeciwko Janowi Sędzikowi o napad i rabunek na drodze z lasu w maju 1717 r. oraz zabranie 96 zł 20 gr (wyrok nakazujący Janowi Sędzikowi zwrot 96 zł 20 gr, karę 6 grzywien dla Kościoła i Bractwa oraz 2 tygodnie więzienia); (2) taksa dwóch wołów Jana Sędzika przedmieszczanina kraśnickiego na 110 zł dokonana przez Józefa Wilka młynarza, Śmigielskiego i Jana Rodzonka.",
        "kwoty_i_podatki": "96 zł 20 gr (zrabowana gotówka do zwrotu); 6 grzywien (kara dla Kościoła i Bractwa); 110 zł (taksa wołów Jana Sędzika)",
        "transkrypcja": (
            "Actum Offo. Composito die Sabbatho post Festum S. Stanislai\n"
            "Episcopi et Martyris prox. 1718uo.\n"
            "W sprawie między Pracowitym Stanisławem Żółtowskim ze wsi Wyż-\n"
            "nicy poddanym Jm Pana Starosty Urzędowskiego na przeciwko Jmci Pana\n"
            "Podstarościego kraśnickiego Doszły z Jmcią Stanisławem Urzędowskim Jm Panem\n"
            "Podkanclerzem [...] Aktorem a pozwanym Janem Sędzikiem\n"
            "Mieszczaninem y Rzeźnikiem Kraśnickim iż napomienionego Aktorowi wio-\n"
            "zącego były w [...] Stanisławowi Żółtowskiemu zł. 96 gr 20 na ten czas kiedy\n"
            "się pobił w Roku 1717. w dzień Ś. P. w Dubienicach tego zbyta niepodły\n"
            "dał na Sądzie miodu z [...] Sąd niniejszy sprawę\n"
            "między stronami przesłuchawszy z Inquisicyi przeciążonej ponieważ\n"
            "się pokazało na Jana Sędzika iż na ten czas kiedy szedł do gospody\n"
            "w [...] ich w lesie po drodze Stanisława Żółtowskiego przewróciwszy na ziemię\n"
            "kijem zbił y zeznał, tudzież powróciwszy nazad do Miasta po tym\n"
            "pobiciu przechwalał się że mam pieniądze iednemu się [...] nie-\n"
            "jakiemu pozwanemu y naprzykrzać się nakazuje aby Stanisławowi\n"
            "Żółtowskiemu przysięgli in hanc Juramenti Rotham iż te pieniądze\n"
            "w ten czas zrabowali y pobili i [...] zł. 96 gr 20. także za te pieniądze\n"
            "których [...] powinien oddać złotych 96 gr 20. A na ostatek\n"
            "który się dopuścił zł. 6 [...] powinien pozwany Summę zł. 96 gr 20.\n"
            "oddać in instanti do rąk Aktora. A że [...] luboby onym należało od pozwanego tej zło-\n"
            "ści nie mieć, jednak [...] za krzywdę pozwanego ma odsiedzieć dwie\n"
            "niedzieli więzienia in parti z którego dynie nie ma się ze sławą\n"
            "wyjść żadnej krzywdzie nie podlegając gdyż się odważył pobić albo\n"
            "zabić tudzież na dwie Grzywien 6. do kościoła per medium Różańcowego\n"
            "Bractwa S.P. Kraśnickiego dawać gr 15. y Sądowi za pracę dekretu\n"
            "swojej kontentacyi [...] co się zapisało.\n"
            "Sub Eodem Actu\n"
            "Taxa Wołów Jana Sędzika Przedmieszczanina Kraśnickiego któ-\n"
            "re oszacowane są za zł. 110. na której Taxie byli Józef Wilk\n"
            "Młynarz, Śmigielski y Jan Rodzonek co iest do Akt zapisano."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "56",
        "pagina": "fol. 26r",
        "data_rok": "1718 / 1717",
        "osoby_i_podmioty": (
            "Szymon Jankowic (uczciwy, wierzyciel); "
            "Kasia Eliaszowiczowa (niewierna, wdowa po Janie Kraśnickim?); "
            "Wojciech Krawiec (wzmiankowany); "
            "Jadwiga Kłopotkowa (uczciwa, wdowa po Mateuszu Piaseckim); "
            "Józef Piasecki (syn Mateusza); "
            "Wojciech Piasecki (nieboszczyk); "
            "Wawrzyniec Gardzik (uczciwy); "
            "Agnieszka Gardzikowa (żona Wawrzyńca); "
            "Tomasz Tokarz (uczciwy, opiekun)"
        ),
        "kategoria": "Zapis długu / Kwitacja spłaty spadkowej",
        "opis_sprawy": "Dwa akty z 1717/1718 r.: (1) na instancję Szymona Jankowica wpisanie karty długu 12 zł 15 gr zaciągniętego przez niewierną Kasię (wdowę) na zapłacenie chałupy kupionej u Wojciecha Krawca w 1717 r. (spłata w trzech ratach z zastrzeżeniem utraty chałupy); (2) Jadwiga Kłopotkowa, wdowa po Mateuszu Piaseckim, kwituje Wawrzyńca i Agnieszkę Gardzików oraz Tomasza Tokarza (opiekuna) z odbioru 33 zł 10 gr należnych dla jej małoletniego syna Józefa Piaseckiego ze spłaty ogrodu po Wojciechu Piaseckim.",
        "kwoty_i_podatki": "12 zł 15 gr (dług u Sz. Jankowica); 33 zł 10 gr (kwitacja spłaty dla Józefa Piaseckiego)",
        "transkrypcja": (
            "Na Instancyą Uczciwego Szymona Jankowica Urząd niniejszy\n"
            "Kraśnicki przyjął Kartę według danej Niewiernej Kasi tak-\n"
            "mianowanej od Uczciwego Jana Kraśnickiego na którego długu pomie-\n"
            "niony Szymon Jankowic dał Kasi zł. 12 gr 15. której karty iest\n"
            "takowy tenor niżej podpisany: Inquantum panienkom miałam\n"
            "żem zaciągnęła u Niewiernej Kasi złto: Dwanaście y groszy\n"
            "15. który to dług iest na potrzebę moię własną na zapłacenie\n"
            "chałupy którąm kupiła u Wojciecha Krawca w Roku\n"
            "1717. Na tę Summę dat jej Kasi złotych Jedenaście gr 15. gotowiz-\n"
            "ną zostawię jej złto: Dwanaście gr 15. Które to Sumę od-\n"
            "dać jej obiecuję na Kwiaty w Roku niniejszym a ieżelibym\n"
            "nie mogła wypłacić na ten czas naznaczony na skazę przy obligu-\n"
            "ję to wolno tejże Kasi tego innego wprowadzić a sukmę\n"
            "pierwszą iako zdawna iest oddana ma być pod przepadkiem\n"
            "y na co się podpisuję Jan Krawiec iż nie umiem czytać pisać\n"
            "kto pisze [...] kładę krzyża +. Działo się przy Matyaszu ... d. 8. jun.\n"
            "Sub Eodem Actu\n"
            "Przed Sądem niniejszym U.S.A. personaliter stanąwszy Uczciwa\n"
            "Jadwiga Kłopotkowa niegdy Uczciwego Nieboszczyka Maty-\n"
            "asza Piaseckiego pozostała Małżonka zeznała słowy wyra-\n"
            "źliwemi iż jej zadosyć stało spłaceniu z chałupy y z o-\n"
            "grodu Nieboszczyka Wojciecha Piaseckiego iak iest w dru-\n"
            "giej własności zapisana na Józefa Piaseckiego Syna\n"
            "Nieboszczyka Matyasza Piaseckiego z nią spłodzonego te-\n"
            "muż Józefowi należącej spłacenia złto: 33 gr 10. Odebra-\n"
            "ła pomieniona Matyaszowa Piasecka na Syna swego Józe-\n"
            "fa Piaseckiego złto: 33 gr 10. od Uczciwych Wawrzyń-\n"
            "ca y Agnieszki Gardzików Małżonków, tudzież od Uczciwe-\n"
            "go Tomasza Tokarza iako opiekuna tychże Małżonków z któ-\n"
            "rych odebranych pieniędzy złto: 33. w niniejszym Urzędzie\n"
            "kwituje y wolnych czyni co iest do Akt przyjęto y zapisano."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "57",
        "pagina": "fol. 26v",
        "data_rok": "1717 / 1718",
        "osoby_i_podmioty": (
            "Antoni Potokowicz (uczciwy, mąż Heleny); "
            "Helena Zyszkówna (żona Antoniego Potokowicza); "
            "Tomasz Janeczko (nieboszczyk); "
            "Wojciech Tokarz (uczciwy, nabywca); "
            "Marianna Tokarzowa (żona Wojciecha); "
            "Wawrzyniec Barankowicz (sławetny, podwójci); "
            "Kacper Frankiewicz (sławetny, pisarz); "
            "Tomasz Tokarz (ławnik); "
            "Andrzej Petka (uczciwy, wnioskodawca); "
            "Jakub Szyszka (wójt na Piasku); "
            "Wojciech Tokarz (przedmieszczanin); "
            "Matyjasz Tokarz (przedmieszczanin)"
        ),
        "kategoria": "Sprzedaż gruntu / Atestacja na wieś",
        "opis_sprawy": "Dwa akty z 1717 i 1718 r.: (1) w piątek po św. Franciszku 1717 r. Antoni Potokowicz i Helena Zyszkówna małżonkowie sprzedają działkę na Przedmieściu Podlesiu za 16 zł (lub 16 gr?) po nieboszczyku Tomaszu Janeczku Wojciechowi i Mariannie Tokarzom małżonkom (obecni Wawrzyniec Barankowicz podwójci, Kacper Frankiewicz pisarz, Tomasz Tokarz ławnik); (2) dnia 12 kwietnia 1718 r. na instancję Andrzeja Petki atestacja sądowa przedmieszczan z Piasku (Jakuba Szyszki wójta, Wojciecha Tokarza, Matyjasza Tokarza, Tomasza Tokarza) o uczciwym pochodzeniu Andrzeja Petki (dokończenie na fol. 27r).",
        "kwoty_i_podatki": "16 zł (cena działki na Podlesiu)",
        "transkrypcja": (
            "Actum Coram Offo. Advocatiali Crasnicensi Feria 6ta\n"
            "post Festum S. Francisci Confessoris proxima 1717.\n"
            "Przed Sądem y Aktami niniejszymi U.S.A. personaliter sta-\n"
            "nąwszy Uczciwy Antoni Potokowicz y Helena de gente Zyszkówna\n"
            "Małżonkowie zdrowi będą na ciele y umyśle nie przymuszeni a-\n"
            "ni żadnym błędem uwiedzeni ale iawnie iasnie dobrowolnie\n"
            "Małżonka przez się Małżonka za przytomnością Małżonka\n"
            "swego iako opiekuna dożywotniego zeznali y wyrzekliwemi\n"
            "słowy iż oni działkę swoię własną kupią sposobem nabytą leżącą na Przedmie-\n"
            "ściu Podlesiu między miedzami nieboszczyka Tomasza Janeczka z dru-\n"
            "giej wyżej opisanego kupca ciągnąca się od drogi podlaskiej alias licy-\n"
            "na a kończy się do Piasecki leżącej między miedzami Oni przedali dali\n"
            "darowali Uczciwemu Wojciechowi Tokarzowi y Mariannie Tokarzów-\n"
            "nie Małżonkom y ich Sukcessorom za Summę złto: Polskich 16. pie-\n"
            "niędzy odliczonych y dobranych pieniędzy z których odebrania pomie-\n"
            "nieni przedawcy Kupców swoich y ich Sukcessorów kwitują y wolnych\n"
            "czynią nic sobie prawa ani własności nie zostawując ale na pomienio-\n"
            "nych Kupców swoich y ich Sukcessorów wlewają dopuszczając im ex\n"
            "nunc realnej w tej danej Intromissyi y spokojnej possessyi na\n"
            "którą Intromissyą deputowani byli z Urzędu Sławetni Wawrzyniec\n"
            "Barankowicz Podwójci Kraśnicki Kacper Frankiewicz Pisarz Mie-\n"
            "jski Tomasz Tokarz Ł.K. którzy spełniwszy pomienionej działki według\n"
            "Prawa Maydeburskiego podług pracowitych miejskiego obwoławszy\n"
            "pod równą rózgą oddali co iest do Akt niniejszych przyjęto y zapisano.\n"
            "Actum Coram Offo. Composito Cras. Die 12 Aprilis Anno 1718uo.\n"
            "Przed tymże Sądem na Instancyą Uczciwego Andrzeja Petki oso-\n"
            "biście stanąwszy Uczciwi Mężowie Jakub Szyszka Wójt z Przedmie-\n"
            "ścia Piasku, Wojciech Tokarz, Matyasz Tokarz, Tomasz Tokarz\n"
            "Przedmieszczanie Kraśniccy zeznali y atestowali się za pomienionym"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "58",
        "pagina": "fol. 27r",
        "data_rok": "1718",
        "osoby_i_podmioty": (
            "Andrzej Petka (uczciwy, poświadczony); "
            "Szymon Abramowicz (niewierny, poszkodowany); "
            "Michał Żmiendza (uczciwy, sprzedający winiarnię); "
            "Agnieszka Żmiendzina (nieboszczka, matka); "
            "Icko Dawidowic (niewierny, nabywca winiarni); "
            "Antoni Mrozowski (sąsiad)"
        ),
        "kategoria": "Atestacja / Zbycie winiarni / Obrażenia Żyda",
        "opis_sprawy": "Dokończenie atestacji dla Andrzeja Petki (podpisanej na rzecz wójta i poddanych); akt z wtorku po św. Annie 1718 r. (obdukcja ran niewiernego Szymona Abramowica pobitego pałką); oraz akt z 1718 r.: Michał Żmiendza sprzedaje winiarnię po matce nieboszczce Agnieszce Żmiendzinie (obok ogrodu Antoniego Mrozowskiego) niewiernemu Ickowi Dawidowicowi za 130 zł polskich (dokończenie na fol. 27v).",
        "kwoty_i_podatki": "130 zł polskich (cena winiarni Michała Żmiendzy)",
        "transkrypcja": (
            "Andrzejem Petką iako mało letnim wiernym [...] prawdziwej\n"
            "Poddany Jaśnie Wielmożnego Imci Dobrodzieja naszego na wieś Dla\n"
            "lepszej wiary y wagi pomienionemu rękami własnemi podpi-\n"
            "sujemy znakami krzyża świętego co iest do Akt zapisano.\n"
            "Actum Feria 3tia post Festum S. Annae prox. 1718uo Anno.\n"
            "Obductio Vulnerum Infidelis Szymon Abramowic\n"
            "Naprzód rana pierwsza od pięści w [...] stłuczona słabo z nieznanie\n"
            "sinią ręka lewa także stłuczona, plecy pięściami stłuczone, głowa\n"
            "ta także stłuczona barkiem nie wiele, Krew z gęby y nosa,\n"
            "czoło z [...] zbite na wszystkie członki ciężko linią y w pysk\n"
            "w [...] pieniędzy zginęło temuż pobitemu złto: 87 [...] y\n"
            "itd. do [...] Gorączki [...] na [...] temu pobiciu daią\n"
            "Panowie świadectwo.\n"
            "Uczciwy Michał Żmiendza Niewiernemu Ickowi Dawidowi-\n"
            "cowi Winiarnię przedał y resignował Anno 1718.\n"
            "Przed Sądem y Aktami U.S.A. personaliter stanąwszy Uczciwy Mi-\n"
            "chał Żmiendza zdrowy będąc na ciele y umyśle nie przymuszony\n"
            "ani żadnym błędem uwiedziony ale iawnie iasnie dobrowolnie\n"
            "sam przez się zeznał y wyrzekliwemi słowy wyznał iż on winiarnię\n"
            "swoię własną nikomu nie zawiedzioną onemu naturalnym sposo-\n"
            "bem po Rodzicach należącą y Testamentem Nieboszczki Agniesz-\n"
            "ki Żmiendzinej Rodzicielki iego na długi legowaną leżącą od\n"
            "rzeki z jednej strony a z drugiej miedzy Ogrodu Uczciwego Antoni-\n"
            "ego Mrozowskiego Oni przedał dał darował y resignował Nie-\n"
            "wiernemu Ickowi Dawidowicowi y Sukcessorom iego za Summę\n"
            "złto: Polskich 130 gotowych y odliczonych pieniędzy monety y\n"
            "liczby w Koronie idącej w każdy złoty rachując po gr 30. Których\n"
            "odebrania pomienionego Kupca swego y iego Sukcessorów\n"
            "przedawca kwituje y wolnym czyni nic sobie prawa ani wła-\n"
            "sności nie zostawując ale na pomienionego Kupca swego y iego\n"
            "Sukcessorów"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "59",
        "pagina": "fol. 27v",
        "data_rok": "1718",
        "osoby_i_podmioty": (
            "Icko Dawidowic (nabywca winiarni); "
            "Jan Barankowicz (sławetny, podwójci); "
            "Wawrzyniec Brzostowski (sławetny, ławnik); "
            "Kacper Frankiewicz (sławetny, pisarz); "
            "Adam Potokowicz (wójt kraśnicki); "
            "Kazimierz Barankowicz (ławnik)"
        ),
        "kategoria": "Sprzedaż winiarni / Rejestr wagi kotłów gorzałczanych",
        "opis_sprawy": "Dokończenie sprzedaży winiarni przez Michała Żmiendzę dla Icka Dawidowica (obecni Jan Barankowicz podwójci, Wawrzyniec Brzostowski ławnik, Kacper Frankiewicz pisarz). Poniżej wpis z 24 sierpnia 1718 r. w Ratuszu Kraśnickim przy wójcie Adamie Potokowiczu, Kazimierzu Barankowiczu i pisarzu Kacprze Frankiewiczu: urzędowe ważenie czterech kotłów gorzałczanych z pokrywami i rurami oraz kotła piwnego ze skarbca arendy wilkołaskiej (początek zestawienia funtów miedzi, ołowiu i brudu; dokończenie na fol. 28r).",
        "kwoty_i_podatki": "44 funty (kocioł 1 i 2: 42 funty miedzi + 2 funty brudu); 19 funtów (pokrywa: 13 f. miedzi + 6 f. ołowiu); 9 funtów (rur kawałki)",
        "transkrypcja": (
            "wlewa dopuszczając onemu ex nunc realnej Urzędowej\n"
            "Intromissyi y spokojnej possessyi na którą Intromissyą deputo-\n"
            "wani byli z Urzędu Miejskiego Sławetni Panowie Jan\n"
            "Barankowicz Podwójci Wawrzyniec Brzostowski Ławnik\n"
            "Kacper Frankiewicz Pisarz którzy przyszedłszy do pomienio-\n"
            "nej winiarni według Prawa Maydeburskiego pomie-\n"
            "nioną winiarnię z płatkami z ranami które tam by-\n"
            "ły lubo niedobre pogniłe to jest do zalania ale dru-\n"
            "ga wójta dziś zastała y inne statki co należało do wi-\n"
            "niarni oddali, submittuje się pomieniony przedawca kup-\n"
            "ca swego od dyspozycyi różnych osób ile będzie tego potrze-\n"
            "ba oswobadzać y uwalniać co iest do Akt przyjęto y zapisano.\n"
            "Działo się w Ratuszu Kraśnickim przy prezencyi\n"
            "Sławetnych Mężach Adamie Potokowiczu Wójcie\n"
            "Kraśnickim Kazimierzu Barankowiczu Ł.K. Kacprze\n"
            "Frankiewiczu Pisarzu dnia 24 Sierpnia Roku 1718.\n"
            "Waga Kotłów Gorzałczanych Czterech z Pokrywa-\n"
            "mi y Rurami y Piwny ieden Skarbowych należą-\n"
            "cych do Arendy Wilkołaskiej. Naprzód Kotłów dwa\n"
            "Gorzałczanych które były w Dworze Wilkołaskim na\n"
            "których Arendarz nie robił te ważyły funtów 44.\n"
            "Wytrącając brudu funtów 2. Zostaje miedzi funtów 42.\n"
            "Pokrywy do tych kotłów ważyły f. 19 z rurami na Ołowiu zły-\n"
            "ch mocne funt. 6. Zostaje miedzi funt. 13 z rur y ołowiu\n"
            "złego funt. 6. Rur kawałków 5 ważyły funt. 9 wytrącając na"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "60",
        "pagina": "fol. 28r",
        "data_rok": "1718",
        "osoby_i_podmioty": (
            "Marcin Stolarz (uczciwy, współwnioskodawca); "
            "Marcin Błaszczyk (uczciwy, poszkodowany); "
            "Mikołaj Błaszczyk (wzmiankowany)"
        ),
        "kategoria": "Rejestr wagi kotłów / Oględziny ran",
        "opis_sprawy": "Dokończenie wagi kotłów gorzałczanych i kotła piwnego arendy wilkołaskiej w Ratuszu Kraśnickim (razem czystej miedzi 236 funtów, ołowiu złego 19 funtów). Poniżej z piątku przed Wniebowzięciem NMP 1718 r. na żądanie pracowitych z Stróży Marcina i Macieja? Błaszczyków oględziny ran Marcina Błaszczyka (rany na lewej stronie głowy, oczy zapuchłe, bark i łopatka stłuczone; dokończenie na fol. 28v).",
        "kwoty_i_podatki": "236 funtów czystej miedzi i 19 funtów złego ołowiu (suma wag kotłów wilkołaskich)",
        "transkrypcja": (
            "Ołów złego funt. 3. Zostaje się miedzi funt. 6. Ołowiu złego\n"
            "funt. 3. nie doszłych rur kawałków półtrzecia o której\n"
            "Skarb upomina się we Dworze Wilkołaskim, Item drugie\n"
            "Kotły dwa na których Arendarz robił te ważyły fun-\n"
            "tów 73. Wytrąciło się na brud funtów 7. Zostaje miedzi\n"
            "funtów 66. Pokrywy ważyły funt. 17 z rurami z tym pię-\n"
            "tnaście na Ołow złego f. 5. Zostaje miedzi funt. 12. Ołowiu\n"
            "złego fun. 5. Rury ważyły funtów 22. Wytrąciło się na\n"
            "ołów złego fun. 5. Zostaje się miedzi fun. 17. Ołowiu\n"
            "złego fun. 5. Kocioł Piwny ważył funtów 140. Wytrąci-\n"
            "ło się na obręcz żelazną y ucha to obręcz kowal z mia-\n"
            "szek zły do tego kotła należyło się f. 12 to grzech\n"
            "dziesiąty ważyło funtów 8 z uchem żelaza fun. 36. na brud\n"
            "wytrąciło się fun. 2. Zostaje się miedzi funtów 102.\n"
            "Wszystkiej miedzi iest fun. 296 [lub 236]. Ołowiu złego fun. 19.\n"
            "Actum Coram Offo. Advoc. Crasn. Feria 6ta ante Fe-\n"
            "stum Assumptionis B.V. Mariae proxima an. 1718.\n"
            "Na affektacyą Pracowitych Poddanych z Stróży Marcina y\n"
            "Macieja Błaszczyków Urząd W.K. Condescendował na oglę-\n"
            "danie ran do Marcina Błaszczyka. Który pod Krzyżem\n"
            "na Targu takowe rany widzieli w głowie na lewej stronie\n"
            "na skroni ranów dwa przeciętych aż do kości, z drugiej\n"
            "ta dziurawa opuchła a z drugiej strony oczy obie zapuch-\n"
            "łe sine z krwią zeszłe lewa ręka stłuczona stłuczona na\n"
            "grzbiecie, bark lewy stłuczony, lewy napuchły, łopatka\n"
            "lewa..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "61",
        "pagina": "fol. 28v",
        "data_rok": "1718",
        "osoby_i_podmioty": (
            "Mikołaj Błaszczyk (poszkodowany); "
            "Jan Chmiel (karbownik); "
            "Józef Gołdowski (sławetny, manifestujący); "
            "Marianna Moszkowiczowa (niewierna); "
            "Matyjaszowa Kolakowa (uczciwa, wdowa); "
            "Wawrzyniec Kruk (taksator); "
            "Łukasz Wójcik (taksator); "
            "Adam Głowacki (taksator); "
            "Jan Piecha (uczciwy, wierzyciel); "
            "Icko Herszkowic (niewierny); "
            "Jan Pietka (uczciwy); "
            "Marcin Biały (uczciwy)"
        ),
        "kategoria": "Oględziny ran / Taksa wieprzów / Komplanacja",
        "opis_sprawy": "Dokończenie obdukcji ran Mikołaja Błaszczyka (świadkowie z Podgórza m.in. Jan Chmiel karbownik); manifestacja Józefa Gołdowskiego z piątku przed św. Łukaszem 1718 r. przeciwko niewiernej Mariannie Moszkowiczowej o zadośćuczynienie 36 zł; taksa trzech wieprzów wdowy Matyjaszowej Kolakowej (45 zł) oddanych Janowi Piechowi za dług, oszacowanych przez Wawrzyńca Kruka, Łukasza Wójcika i Adama Głowackiego; oraz początek komplanacji między niewiernym Ickiem Herszkowicem a Janem Pietką i Marcinem Białym (dokończenie na fol. 29r).",
        "kwoty_i_podatki": "36 zł (sprawa Gołdowskiego); 45 zł (taksa trzech wieprzów Kolakowej)",
        "transkrypcja": (
            "lewa także stłuczona sina dosyć ofiarą zbitą nie ma na\n"
            "życiu gdyż na łóżku ciężko leży żadnych nie ma zezna-\n"
            "Mikołaj Błaszczyk pokazał takie rany wybite na ramie-\n"
            "niu przecięte aż do kości na lewej ręce raz suchy\n"
            "na samym łokciu napuchły u tej ręki upał a po nodze zbyty\n"
            "raz mu zapadł a na tej ręce na wierzchu pięć razy krwa-\n"
            "wy zdarty y innych takich bitych z temi pobiciami doj-\n"
            "rzanych Pracowitym Poddanym z Stróży Marcina y Jano-\n"
            "wi Janowi Chmielowi Karbownikowi y Podupadłym.\n"
            "Actum Feria 6ta ante Festum S. Lucae Apostoli et Evange-\n"
            "listae proxima Anno 1718.\n"
            "Do Urzędu y Akt niniejszych U.S.A. personaliter stanąwszy Uc-\n"
            "zciwy Józef Gołdowski Solennie manifestował się przeciw Nie-\n"
            "wiernej Mariannie Moszkowiczowej iż on według Dekretu go-\n"
            "tów był tejże Mariannie Moszkowiczowej zadosyć czynić a ona\n"
            "nie stawała do przysięgi o złto: 36. według Dekretu.\n"
            "Actum Feria 2da ante Festum S. Andreae Apostoli pro. 1718uo.\n"
            "Taxa Wieprzów trzech Uczciwej Kolakowej Matyaszowej Wdo-\n"
            "wy które taxowali Uczciwi Mężowie Wawrzyniec Kruk, Łu-\n"
            "kasz Wójcik, Adam Głowacki; które według sumienia swego\n"
            "taxowali złto: Polskich Czterdzieści pięć, te wieprze oddała\n"
            "pomieniona Matyaszowa Kolakowa na długu Uczciwemu Janowi\n"
            "Piechowi, Item drugą ratę wziął pomieniony Jan Piecha\n"
            "pieniędzmi złto: Czterdzieści pięć od pomienionej Kolakowej\n"
            "co iest do Akt niniejszych zapisano.\n"
            "Sub Eodem Actu\n"
            "Stała się Komplanacya Między Niewiernym Ickiem Herszkowicem\n"
            "z jednej, a drugą zaś Uczciwemi Janem Pietką, Marcinem Białym"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "62",
        "pagina": "fol. 29r",
        "data_rok": "1718 / 1716",
        "osoby_i_podmioty": (
            "Mateusz Zielonka (współstrona); "
            "Icko Herszkowic (niewierny); "
            "Wawrzyniec Tokarz (uczciwy, rozjemca); "
            "Jakub Szyszka (uczciwy, rozjemca); "
            "Łukasz Wójcik (rozjemca); "
            "Adam Głowacki (rozjemca); "
            "Kazimierz Zysko (uczciwy, protestujący); "
            "Zofia Kempinowa (pozwana); "
            "Tomasz Józef Zamoyski (ordynat)"
        ),
        "kategoria": "Komplanacja / Protestacja / Kopia uniwersału 1716",
        "opis_sprawy": "Dokończenie komplanacji z Ickiem Herszkowicem (udział Mateusza Zielonki, rozjemcy Wawrzyniec Tokarz, Jakub Szyszka, Łukasz Wójcik, Adam Głowacki; obniżenie pretensji z 28 zł na 16 zł); protestacja Kazimierza Zyski z poniedziałku po św. Andrzeju 1718 r. przeciwko Zofii Kempinowej o zabranie kur i podrapanie; na dole ponowna kopia uniwersału Tomasza Józefa Zamoyskiego z 16 II 1716 r. (ciąg dalszy na fol. 29v).",
        "kwoty_i_podatki": "28 zł pretensji zredukowane do 16 zł (komplanacja z Ickiem Herszkowicem)",
        "transkrypcja": (
            "Szymonem Białym, Matyaszem Zielonką na której Komplanacyi\n"
            "uprosili sobie Ludzi Uczciwych Mężów z strony Niewiernego\n"
            "Icka Herszkowica byli Uczciwi Wawrzyniec Tokarz, Jakub Szyszka,\n"
            "z strony zaś Katolików Łukasz Wójcik, Adam Głowacki; Któ-\n"
            "rzy między stronami sprawę wysłuchawszy uznali aby na dług\n"
            "który sobie Icko pretendował złto: 28. oprócz kosztów nakazali\n"
            "złto: Szesnaście z kosztami, czym się Niewierny Icko Herszkowic\n"
            "kontentował y żadnej pretensyi do pomienionych dłużników\n"
            "swoich nie ma y na potym mieć nie będzie co iest zapisano.\n"
            "Actum Coram Offo. Adv. Cras. Feria 2da post Festum S. Andreae 1718.\n"
            "Videnda protestationis H. Casimiri Zysko contra H. Sophiam Kempi-\n"
            "na ratione wzięcia Kury którą postulawszy z pierza nagrzebać\n"
            "y grzebień rozdrapany pokazała gdzie protestant sąsiadów\n"
            "oświadczył jako przy sprawie mazane, jako kura była poślub-\n"
            "bana piora darte nieznośne były y u tej kury szyja zepsuta\n"
            "Ona protestanta poczęła łajać złą mową y złodziejem\n"
            "obiedzi kury y dalej co mogła czyniła jako będzie proponowa-\n"
            "no przy sprawie.\n"
            "Tomasz Józef na Zamościu Ordynat Zamoyski Płoski-\n"
            "rowski Grodecki Knyszyński etc. Starosta Pułkownik J.K.M. i Rzplitej.\n"
            "Ponieważ przy tak wielkiej ruinie płacenia kontrybucyi tak\n"
            "ciężkiej uniknąć niepodobna, przeto Stanowiskom Wójtom y Magi-\n"
            "stratom Miast Państwa mego Ordynacyi Zamoyskiej Sędziom y\n"
            "Starszym, Wójtom y Gromad Dóbr moich Generaliter wszystkim\n"
            "przykazuję, aby nikogo z między siebie nie ochraniali, ale\n"
            "proporcjonalnie według Fortun jako kto ma pomierkowawszy\n"
            "wszystkim płacić nakazali y wybiegać uchodząc Egzekucyi\n"
            "przez"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "63",
        "pagina": "fol. 29v",
        "data_rok": "1716 / 1718",
        "osoby_i_podmioty": (
            "Tomasz Józef Zamoyski (ordynat); "
            "Andrzej Brodowicz (jmć pan, dzierżawca kraśnicki); "
            "Kazimierz Barankowicz (mieszczanin kraśnicki); "
            "Adam Potokowicz (sławetny, wójt); "
            "Marcin Kolęski (burmistrz); "
            "Marcin Kempa (taksator); "
            "Szymon Młynarczyk (taksator); "
            "Szymon Jankowic (uczciwy); "
            "Józef Latoszkowic (uczciwy); "
            "Lachman (niewierny); "
            "Jan Krasnicki (niewierny); "
            "Stanisław Latosz (nieboszczyk)"
        ),
        "kategoria": "Uniwersał 1716 / Taksa wołu / Kwitacja",
        "opis_sprawy": "Dokończenie uniwersału Tomasza Józefa Zamoyskiego z 16 II 1716 r.; akt z piątku przed św. Elżbietą 1718 r.: z woli dzierżawcy kraśnickiego Andrzeja Brodowicza taksa wołu Kazimierza Barankowicza na 40 zł polskich (obecni wójt Adam Potokowicz, burmistrz Marcin Kolęski, przedmieszczanie Marcin Kempa i Szymon Młynarczyk); oraz akt z czwartku przed Niepokalanym Poczęciem NMP 1718 r.: Szymon Jankowic kwituje Józefa Latoszkowica z odbioru 13 zł na rzecz karty żydowskiej Lachmana za chałupę za Bramą Lubelską po Stanisławie Latoszu.",
        "kwoty_i_podatki": "40 zł polskich (taksa wołu K. Barankowicza); 13 zł (kwitacja dla Lachmana)",
        "transkrypcja": (
            "przez to większej ruiny nie mogli. Gdy zaś tak wielu znajdu-\n"
            "ie się za konwensami memi siedzących Gruntu z Gromad wszystkich\n"
            "mających y inne Partykularze, więc y tym surowie przykazuję\n"
            "aby w którym kolwiek Kluczu lub wsi, taki Domator lub do-\n"
            "prawnik znajdował się aby zarówno z Gromadą tak same po-\n"
            "datki płacić pod utratą Prawa co przykazuję. Datt w Zamościu 16 Ja-\n"
            "nuarii 1716 Anno. Ten Uniwersał ma być tak w Miastach iako\n"
            "y we wsiach publikowany y z miejsca na miejsce odsyłany.\n"
            "Tomasz Zamoyski [Locus Sigilli]\n"
            "Actum Coram Officio Advocatiali Crasnicensi Feria 6ta ante\n"
            "Festum S. Elisabeth Viduae proxima Anno 1718uo.\n"
            "Z woli Wielmożnego Imci Pana Andrzeja Brodowicza Dzier-\n"
            "żawcy Kraśnickiego iest otaksowany Wół Kazimierza Baranko-\n"
            "wicza Mieszczanina Kraśnickiego przy Sławetnych Dzierżawcy y Sła-\n"
            "wetnych Adamie Potokowiczu W.K. Marcinie Kolęskim B.K. y Uczciwych\n"
            "Mężach Marcinie Kempie, Szymonie Młynarczyku Przedmieszczanach\n"
            "Kraśnickich którzy tego wołu taxowali także Uczciwemu Muzyk-\n"
            "owi Góreckiemu Rzeźnikowi Kraśnickiemu którego taxowali złto: Polskich\n"
            "Czterdzieści co iest zapisano.\n"
            "Actum Coram Offo. Advocatiali Cras. Feria 4ta ante Festum\n"
            "Conceptionis B.V. Mariae proxime Anno Dni 1718uo.\n"
            "Przed Sądem y Aktami niniejszymi U.S.A. personaliter stanąwszy\n"
            "Uczciwy Szymon Jankowic zeznał że odebrał od Józefa Latoszkowi-\n"
            "ca złto: 13 które był dał Niewiernej Kasi Lachmanowej według\n"
            "Karty danej tejże Kasi Lachmanowej od Niewiernego Jana Krasnic-\n"
            "kiego na chałupę leżącą za Bramą Lubelską przed piątkiem która to chałupka\n"
            "iest własna Józefa Latoszkowica onemu naturalnym sposobem należąca\n"
            "po Nieboszczyku Stanisławie Latoszu Rodzicu iego to odkupują iako swo-\n"
            "ją własną co iest do Akt niniejszych przyjęto y zapisano.\n"
            "Sub Eodem Actu"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "64",
        "pagina": "fol. 30r",
        "data_rok": "1718 / 1719",
        "osoby_i_podmioty": (
            "Lachman Abramowic (niewierny, aktor); "
            "Stanisław Kotarski (dziad szpitalny); "
            "Marcin Śmigielski (uczciwy, aktor); "
            "Kazimierz Barankowicz (pozwany); "
            "Agnieszka Zarzecka (mężatka, oskarżona o dzieciobójstwo i ucieczkę); "
            "Felix Berek (mieszczanin, Żyd, współoskarżony); "
            "Adam Potokowicz (sławetny, wójt przeszły); "
            "Matyjasz Rożyński (sławetny, burmistrz)"
        ),
        "kategoria": "Sprawy o długi / Sprawa kryminalna Agnieszki Zarzeckiej",
        "opis_sprawy": "Dwa dekrety z grudnia 1718 r. (Lachmana Abramowica przeciwko dziadowi szpitalnemu Stanisławowi Kotarskiemu o dług oraz Marcina Śmigielskiego przeciwko Kazimierzowi Barankowiczowi o 2 funty wosku na Bractwo); poniżej z 13 stycznia 1719 r. (po elekcji nowego Magistratu) dramatyczne śledztwo kryminalne w sprawie mężatki Agnieszki Zarzeckiej, zaszłej w ciążę z Żydem Felixem Berkiem, która po porodzie i pochowaniu dziecka na mogiłkach żydowskich zbiegła z więzienia miejskiego; oskarżenie wójta Adama Potokowicza i burmistrza Matyjasza Rożyńskiego o niedbalstwo (wyrok na fol. 30v).",
        "kwoty_i_podatki": "7 zł (dług dla Lachmana); 2 funty wosku (kara dla Bractwa św. Anny)",
        "transkrypcja": (
            "W sprawie między Niewiernym Lachmanem Abramowicem Aktorem a pozwa-\n"
            "nym Uczciwym Stanisławem Kotarskim Dziadem szpitalnym S. Ducha ratione\n"
            "długu zł. 7. którego to długu pozwanego wspólnikiem Aktor nie mianował a-\n"
            "ktorzego chleba napłacił w ludzkich domach klepiąc pozwany wziął na swoję\n"
            "osobę y miał płacić dług Aktorowi, a dotychczas nie mały świat. Sąd ni-\n"
            "niejszy sprawę między stronami wysłuchawszy onego skontentowawszy nakazu-\n"
            "je aby pozwany oddał Aktorowi zł. 7. w niedzielę y resztę między nami na\n"
            "jeden termin z osobna raz tylko od Aktora niniejszego, dekretu nakazuję\n"
            "pod twardym więzieniem z którego nie wyjdzie...\n"
            "Sub Eodem Actu\n"
            "W sprawie między Uczciwym Marcinem Śmigielskim Aktorem a pozwa-\n"
            "nym Kazimierzem Barankowiczem ratione pobicia Aktora we środę lub\n"
            "bo Aktor upominał się pozwanemu za Gospodą za karczmą w [...] dzień\n"
            "ciepły musieli się upominać w dawnej Cechu pisarskiego w [...] dzień\n"
            "okazał iż tym czasie Sąd niniejszy sprawę między obiema wysłuchawszy naka-\n"
            "zuje aby pozwany dał Aktorowi Grzywien 3 y do Puszki Wosku funtów\n"
            "dwa do Ś. Anny dał y Bóg na przyszłe święto P.G. pomieniony zaś na\n"
            "tutejszej składce Aktor pretendował temu pozwanemu nie winien\n"
            "Sąd uznaje y godzi.\n"
            "Działo się w Kraśniku po Elekcyi nowego Magistratu Dnia Trzynastego\n"
            "Miesiąca Stycznia Anno Dni 1719no.\n"
            "Agitowała się Indagacya Sprawy Kryminalnej, że Agnieszka Zarzecka\n"
            "Białogłowa Mężatka zostawszy z Żydem Felixem Berkiem Mieszczaninem\n"
            "Kraśnickim impraegnata, et prolem którą nescit jeżeli żywo urodziła na\n"
            "mogiłkach Żydowskich pochowawszy, do Sądu Wójtowskiego oddana, blisko\n"
            "przeszłego Roku, z Więzienia Uciekła. W tym Urząd noviter obrany z jakiej\n"
            "by przyczyny, Białogłowy Obwinionej, miało być tego więzienia pofolgowanie, pytany.\n"
            "Z której Inwestygacyi pokazało się, że tę ucieczkę Sławetny Adam Potoko-\n"
            "wicz jako Wójt przeszły y Sławetny Matyasz Rożyński Burmistrz prze-\n"
            "siłymi per negligentiam et conniventiam Causavit. Na co odpowiedzieli że o tym\n"
            "nie wiedzieli. Sąd tedy kontrowersyi wysłuchawszy, Winnych być Potokowicza\n"
            "y Rożyńskiego in Administratione Justitiae, y nie przydania dobrej straży,\n"
            "ile in Causa Criminali, uznał, y nakazuje, aby Adam Potokowicz y Ma-"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "65",
        "pagina": "fol. 30v",
        "data_rok": "1719",
        "osoby_i_podmioty": (
            "Adam Potokowicz (wójt przeszły, skazany na 12 niedziel wieży); "
            "Matyjasz Rożyński (burmistrz, skazany na 12 niedziel wieży); "
            "Agnieszka Zarzecka (zbiegła oskarżona); "
            "Felix Berek (zbiegły Żyd, konfiskata majątku); "
            "Sługa Miejski (skazany na 50 plag); "
            "Kazimierz Jaśmiński (uczciwy, wuj); "
            "Kazimierz Pilaszkiewicz (małoletni); "
            "Mateusz Pilaszkiewicz (małoletni); "
            "Michał Pilaszkiewicz (nieboszczyk, ojciec); "
            "Maciej Rutkowski (szlachetny, pozwany)"
        ),
        "kategoria": "Dekret kryminalny / Sprawa o zabójstwo żony",
        "opis_sprawy": "Dokończenie wyroku w sprawie ucieczki Agnieszki Zarzeckiej i Felixa Berka: po przysiędze oczyszczającej wójta Adama Potokowicza i burmistrza Matyjasza Rożyńskiego, sąd skazuje ich na 12 niedziel wieży i grzywny (30 grzywien dla Kościoła, 15 dla Bractwa Różańcowego, 30 na bramy i wieżę, 14 dla dworu), zarządza konfiskatę dóbr zbiegłych (oraz zwrot 40 zł wziętych przez Potokowicza za krowę zbiegłej), a sługę miejskiego za niedbalstwo skazuje na 50 plag w Rynku. Poniżej początek procesu karnego z powództwa Kazimierza Jaśmińskiego (wuja małoletnich Kazimierza i Mateusza po Michale Pilaszkiewiczu) przeciwko Maciejowi Rutkowskiemu o pobicie ze skutkiem śmiertelnym żony Anny i cudzołóstwo z kucharką (dokończenie na fol. 31r).",
        "kwoty_i_podatki": "12 niedziel wieży; 30 grzywien (Kościół); 15 grzywien (Bractwo); 30 grzywien (bramy i wieża); 14 grzywien (dwór); 40 zł (za krowę); 50 plag (sługa miejski)",
        "transkrypcja": (
            "tyasz Rożyński przysięgę cielesną in Instanti w tę Rothę wykonali: Przysię-\n"
            "gamy Panu Bogu Wszechmogącemu w Trójcy Świętej Jedynemu że my w tey\n"
            "sprawie, ani od Agnieszki Zarzeckiej obwinionej, ani od Żyda Felixa nie brali\n"
            "pieniędzy, aniśmy jej sami z więzienia wypuszczali, ani wypuścić komu nie\n"
            "dopuszczali. Tak nam Panie Boże dopomóż. Że zaś na urzędzie swoim zo-\n"
            "stając, do sprawiedliwości świętej unikali do więzienia straży dobrej nie\n"
            "przydawali, sprawę przy Kościele Pańskim w dylacyą puszczali: Tenże Adam\n"
            "Potokowicz y Matyasz Rożyński, mają od Aktu niniejszego za tydzień wie-\n"
            "żę w Kraśniku zasięść, et Sessionem Turris sine intermissione przez\n"
            "dwanaście tygodni, za uczynieniem manifestacyi Ingresu y egresu\n"
            "przed Urzędem Kraśnickim odprawić. Przy wychodzeniu z wieży zapła-\n"
            "ci każdy z nich Kościołowi Kraśnickiemu Grzywien trzydzieści, Szpi-\n"
            "talowi Piętnaście Grzywien, do Najświętszej Panny Różańcowej Piętna-\n"
            "ście Grzywien, Miastu na Reparacyą Bram y Wieży Trzydzieści Grzy-\n"
            "wien, Dwowi in instanti dwoje Czternaście Grzywien każdy z osoby\n"
            "swojej zapłaci, co uczynić mają sub poena Infamiae. Na zbiegłą\n"
            "zaś Agnieszkę Zarzecką Białogłowę obwinioną, jako y na zbiegłego\n"
            "Felixa Berka decernitur libera Captivatio et poena Colli; Dekretu\n"
            "niniejszego mocą, Domostwo Jego y quae mobilia gdziekolwiek\n"
            "znajdujące się Confiscantur. A ponieważ iest probatum iż Adam Po-\n"
            "tokowicz od zbiegłej Białogłowy obwinionej, krowę przedał\n"
            "za złotych Czterdzieści y pieniądze wziął do siebie, Sąd naka-\n"
            "zuje aby ich Sądowi in instanti oddał. Sługa Miejski powi-\n"
            "nien być in defectu sługów mieć straż więźniów, który że był\n"
            "w tym niedbały y tę Białogłowę obwinioną upuścił, decernitur\n"
            "aby in foro Civitatis poenam Corporis in instanti Plag pięciu-\n"
            "dziesiąt otrzymał.\n"
            "Między Uczciwym Kazimierzem Jaśmińskim Wujem y Siestrzeńcami\n"
            "iego Kazimierzem y Mateuszem małoletniemi po Nieboszczyku\n"
            "Michale Pilaszkiewiczu pozostałemi Dziećmi Aktorami persona-\n"
            "liter stawającemi, a Maciejem Rutkowskim pozostałych Akto-\n"
            "rów Ojczymem pozwanym oto że On Roku blisko przeszłego w\n"
            "dzień Świętego Jana Chrzciciela Matkę Aktorów a Żonę swoię"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "66",
        "pagina": "fol. 31r",
        "data_rok": "1719",
        "osoby_i_podmioty": (
            "Maciej Rutkowski (szlachetny, pozwany); "
            "Anna Rutkowska (nieboszczka, żona Macieja); "
            "Kazimierz Jaśmiński (wuj aktorów)"
        ),
        "kategoria": "Wyrok w sprawie zabójstwa żony",
        "opis_sprawy": "Dokończenie procesu Macieja Rutkowskiego o nieumyślne śmiertelne postrzelenie żony Anny (gdy gotował fuzję przeciwko wilkom na zająca, spuszczony kurek postrzelił nadchodzącą żonę w nogę, po czym w tydzień zmarła) i romans z kucharką. Po przysiędze oczyszczającej sąd łagodzi karę gardła i skazuje Rutkowskiego na tydzień wieży, opłacenie dwóch trzydniówek i kapłana dla Bractwa Różańcowego (15 grzywien), 50 grzywien na naprawę murów miejskich oraz dwoje 14 grzywien dla dworu.",
        "kwoty_i_podatki": "15 grzywien (Bractwo Różańcowe); 50 grzywien (naprawa murów); 2 x 14 grzywien (dwór); 1 tydzień wieży",
        "transkrypcja": (
            "Fuzią zabił a nadto za żywota Żony swojej a matki Akto-\n"
            "rów z Kucharką się poznał y onę impraegnantem wyprawił. Na\n"
            "to pozwany odpowiedział: Żem za stodołą gotując sobie fuzynę\n"
            "na zająca y krzemień ostrzegać albo raczej prostując dziwnym\n"
            "sposobem zamek spuścił y nadchodzącą ku stodole Żonę swoię\n"
            "w nogę postrzelił od którego postrzału w tydzień umarła. Że\n"
            "też miał Czas z kucharką libere pozwany agnovit. Wywodził\n"
            "się że Żonę kochał y testamentem probował że wzajemnie ko-\n"
            "chanego Żona kochała y że mu winy za przypadek nieszczęśli-\n"
            "wy sobie przypisuje, oddawała y dzieci z pierwszego małżeństwa\n"
            "teraźniejszych Aktorów w opiekę oddała. Sąd tedy kontrower-\n"
            "syi stron obudwóch wysłuchawszy nakazuje aby Pozwany\n"
            "Maciej Rutkowski o którego urodzeniu szlacheckim Judicio\n"
            "non constat, evadat Juramento Corporali w tę Rothę: Ja przy-\n"
            "sięgam Panu Bogu Wszechmogącemu w Trójcy Świętej Jedynemu\n"
            "iż nieboszczkę Żonę moię Annę nie z żadnego Umysłu ale z nie-\n"
            "spodziewanego przypadku postrzeliłem Tak mi Panie Boże do-\n"
            "pomóż. Co in Instanti. Za nieostrożne zaś używanie ku lu-\n"
            "dziom strzelby y za występek Cudzołóstwa luboby Gardłem ka-\n"
            "rany Maciej Rutkowski być powinien, Jednak Sąd ad mitiores\n"
            "Sądowi Zwykłych poenas przystępując nakazuje aby Maciej\n"
            "Rutkowski redimendo Caput Wieżą w Kraśniku ab actu\n"
            "praesenti w tydzień zasiadł, y siedzenie wieży przez ty-\n"
            "dzień nieuchodząc za uczynieniem Manifestacyi zasiadania\n"
            "y wyjścia przed Urzędem Kraśnickim zupełnie kontynuował.\n"
            "Tenże Rutkowski za Duszę Żony swojej Anny ma dać do\n"
            "Kościoła Kraśnickiego na dwie Trycesymy y Kapłana do Bra-\n"
            "ctwa Różańca Grzywien piętnaście y kamień dać Łoju, Mia-\n"
            "stu na reparacyą Murów Grzywien pięćdziesiąt. Sądowi in\n"
            "Instanti Dwoje Czternaście Grzywien. Co ma uczynić sub\n"
            "poena Infamiae Decreti praesentis Vigore bez krzywdy\n"
            "y utracenia Fortuny pozostałych pasierbów."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "67",
        "pagina": "fol. 31v",
        "data_rok": "1719",
        "osoby_i_podmioty": (
            "Wawrzyniec Brzostowski (sławetny, aktor i pozwany); "
            "Antoni Mrozowski (pozwany); "
            "Izrael Eliaszowicz (niewierny, mieszczanin kraśnicki); "
            "Wojciech Gardzik (pozwany); "
            "Ks. Franciszek Rzegulski (kanonik regularny laterański, promotor bractwa); "
            "Józef Wilczyński (uczciwy, pozwany)"
        ),
        "kategoria": "Dekrety komisarskie / Sprawy o czynsz i długi",
        "opis_sprawy": "Pięć dekretów z 1719 r.: (1) odesłanie sprawy Wawrzyńca Brzostowskiego z Antonim Mrozowskim do Trybunału Zamoyskiego; (2) nałożenie milczenia w sprawie Izraela Eliaszowicza; (3) odesłanie sprawy Wojciecha Gardzika o szkody w zbożu do sądu wójtowskiego; (4) sprawa ks. Franciszka Rzegulskiego promotora Bractwa Różańcowego przeciwko Józefowi Wilczyńskiemu o 50 zł długu brackiego (odłożenie do konopiejki z prowizją, kara 7 grzywien); (5) wyrok przeciwko Wawrzyńcowi Brzostowskiemu i Antoniemu Mrozowskiemu o zaległy czynsz wyderkafowy na domu Mrozowskiego (35 zł i 14 zł).",
        "kwoty_i_podatki": "50 zł + prowizja i 7 grzywien kary (dług J. Wilczyńskiego); 35 zł + 14 zł (czynsz na domu Mrozowskiego)",
        "transkrypcja": (
            "Sprawę między Sławetnymi Wawrzyńcem Brzostowskim\n"
            "Aktorem a Pozwanym Antonim Mrozowskim ratione\n"
            "Cognitionis Jurium y żądania ab utraque parte zachodzących\n"
            "medyacyi między stronami, Cassata prostu do Trybunału\n"
            "Zamoyskiego odsyłamy Decreti praesentis Vigore.\n"
            "Tenże przeciwko Niewiernemu Izraelowi Eliaszowicowi Miesz-\n"
            "czaninowi Kraśnickiemu. Między stronami nienależytą akcyą\n"
            "wynajdujemy y milczenie w niej nakazujemy.\n"
            "Tenże przeciwko Wojciechowi Gardzikowi o szkody w zbożu\n"
            "poczynione. Tę Sprawę do Sądu Wójtowskiego Ławniczego\n"
            "Kraśnickiego odsyłamy.\n"
            "W sprawie Między Imcią Księdzem Franciszkiem Rzegul-\n"
            "skim Canonicum Regularem Lateranensem nomine Confraterni-\n"
            "tatis Rosariae Świętego Aktorem, a Uczciwym Józefem Wil-\n"
            "czyńskim pozwanym oto że on zaciągnąwszy Długu zło-\n"
            "tych Pięćdziesiąt Brackich pieniędzy do tego czasu nie od-\n"
            "daie y oddać nie chce. Nakazujemy aby pozwany Dług ten\n"
            "in Instanti oddał. Tandem de Consensu Partis Actorae przy-\n"
            "chylając się do submissyi pozwanego y dylacyi Czasu do ko-\n"
            "nopiejki przyszłej w Roku niniejszym proszącego. Concedi-\n"
            "tur Dilatio, nakazując aby pozwany na przyszłe Konopie\n"
            "sobie Złotych Pięćdziesiąt una cum provisione Imci Księdzu\n"
            "Aktorowi oddał sub Poena Grzywien Siedmiu stronie Akto-\n"
            "rowej dostać się mających.\n"
            "Tenże przeciwko Sławetnym Wawrzyńcowi Brzostowskiemu\n"
            "y Antoniemu Mrozowskiemu, pozwanymi że oni Czynszu od Summy\n"
            "wyderkafowej na Domie Mrozowskiego Kościołowi Kraśnickiemu\n"
            "Zapisanej wypłacać nie chcą. Nakazujemy pozwanym, a osobli-\n"
            "wie Antoniemu Mrozowskiemu aby zatrzymany Czynsz od lat\n"
            "kilku według porachowania Sądowego Złotych Trzydzieści\n"
            "y pięć in Instanti oddał. Złotych zaś Czternaście które się"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "68",
        "pagina": "fol. 32r",
        "data_rok": "1719",
        "osoby_i_podmioty": (
            "Antoni Mrozowski (pozwany); "
            "Wawrzyniec Brzostowski (współpozwany); "
            "Stanisław Kleczkowski (szlachetny); "
            "Wiktoryn Wilczyński (sławetny, wójt tarnowski?); "
            "Elżbieta Tyrawska (opiekunka); "
            "Samuel Wierzbowski (komisarz); "
            "Jan Żochowski (komisarz); "
            "Stanisław Kaczanowski (uczciwy, sprzedający); "
            "Jadwiga Kaczanowska (żona Stanisława); "
            "Anna Koczanowska (nieboszczka, matka); "
            "Jan Tarliński (nieboszczyk, burmistrz kraśnicki); "
            "Berek Hajski (niewierny, sąsiad)"
        ),
        "kategoria": "Dekret opiekuńczy / Sprzedaż chałupy za Bramą Lubelską",
        "opis_sprawy": "Dokończenie dekretów komisarzy Samuela Wierzbowskiego i Jana Żochowskiego (m.in. sprawa opiekuńcza Stanisława Kleczkowskiego i Wiktoryna Wilczyńskiego o małoletnią Elżbietę Tyrawską, własnoręczne podpisy obu komisarzy); następnie akt z soboty przed św. Agnieszką 1719 r.: uczciwy Stanisław Kaczanowski i Jadwiga małżonkowie sprzedają podupadłą chałupkę bez dachu z ogródkiem za Bramą Lubelską (po matce Annie Koczanowskiej, między miedzami nieboszczyka burmistrza Jana Tarlińskiego a Żyda Berka Hajskiego) Szymonowi Jankowicowi i Mariannie Grymuziance (cena podana na fol. 32v).",
        "kwoty_i_podatki": "35 zł (czynsz na rok); 70 zł (cena chałupy za Bramą Lubelską na fol. 32v)",
        "transkrypcja": (
            "rok złotych Trzydzieści y pięć znajduje. Gdy Antoni Mrozowski\n"
            "Za Brzostowskiego Ojczyma swego zapłaci ma ich sobie w Zaicho-\n"
            "wych między sobą pretensyach potrącić.\n"
            "Skarżył się Uczciwy Stanisław Kleczkowski na Sławetnego Wilczyń-\n"
            "skiego Wójta Tarnogrodzkiego y Rajców iż on mając u siebie w opie-\n"
            "ce Elżbietę Tyrawską której Tutella po śmierci matki jej oddana\n"
            "powietrza, Dekretem Sądowym nakazana w składkach ma krzy-\n"
            "wdę, y Sławetny Wilczyński do Gruntów się nie słusznie interesuje.\n"
            "Nakazujemy aby ex praemissa ratione opieki Dekretem nakazanej\n"
            "miał wzgląd na Kleczkowskiego Magistrat, y Spokojnie Domostwa\n"
            "y Gruntów, Uczciwej Elżbiety Tyrawskiej usque ad Elocationem in Ma-\n"
            "trimonium Kleczkowski zażywał.\n"
            "Samuel Wierzbowski mppa.   Jan Żochowski mppa.\n"
            "Actum Coram Officio Advocatiali Crasnicensi Feria\n"
            "6ta ante Festum S. Agnetis proxima 1719.\n"
            "Przed Sądem y Aktami niniejszymi U.S.A. personaliter\n"
            "stanąwszy Uczciwy Stanisław Kaczanowski y Małżonka\n"
            "iego Jadwiga de gente Szerlikówna zdrowi będąc na ciele\n"
            "y umyśle nie przymuszeni ani żadnym błędem uwiedzeni ale\n"
            "iawnie iasnie dobrowolnie Małżonek sam przez się Małżon-\n"
            "ka zaś z przytomnością Małżonka swego iako opiekuna\n"
            "dożywotniego jednostajnemi głosy oboje zeznali y wyra-\n"
            "źliwemi słowy wyznali; iż oni chałupkę bardzo zdesolo-\n"
            "waną bez dachu z Ogródkiem przy niej ozym natural-\n"
            "nym sposobem należącą po Nieboszczce Annie Koczanow-\n"
            "skiej Matce Stanisława Koczanowskiego leżącą za\n"
            "Bramą Lubelską między miedzami z jednej Sławetnego\n"
            "Nieboszczyka Jana Tarlińskiego Burmistrza Kraśnickie-\n"
            "go z drugiej miedzą Niewiernego Berka Hajskiego Żyda Kra-\n"
            "śnickiego"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "69",
        "pagina": "fol. 32v",
        "data_rok": "1719",
        "osoby_i_podmioty": (
            "Szymon Jankowic (uczciwy, nabywca); "
            "Marianna Grymuzianka (żona Szymona Jankowica); "
            "Jan Barankowicz (sławetny, burmistrz); "
            "Szymon Frankiewicz (sławetny, ławnik); "
            "Jan Grymuza (sławetny, ławnik); "
            "Kacper Frankiewicz (sławetny, pisarz); "
            "Wawrzyniec Brzostowski (sławetny, aktor); "
            "Wojciech Gardzik (uczciwy, pozwany); "
            "Stanisław Gałasa (obwiniony); "
            "Teresa Polakówna (poszkodowana)"
        ),
        "kategoria": "Sprzedaż chałupy / Sprawa o jęczmień / Sprawa obyczajowa",
        "opis_sprawy": "Dokończenie sprzedaży chałupy za Bramą Lubelską Szymonowi Jankowicowi i Mariannie Grymuziance za 70 zł polskich (obecni burmistrz Jan Barankowicz, ławnicy Szymon Frankiewicz i Jan Grymuza oraz pisarz Kacper Frankiewicz); wyrok w sprawie Wawrzyńca Brzostowskiego przeciwko Wojciechowi Gardzikowi o wypasienie 1 kopy jęczmienia (nakaz zwrotu 2 ćwierci jęczmienia i 2 grzywien kary); oraz początek sprawy przed sądem złożonym z środy przed Nawróceniem św. Pawła 1719 r. przeciwko Stanisławowi Gałasie o zgwałcenie Teresy Polakówny (dokończenie na fol. 33r).",
        "kwoty_i_podatki": "70 zł polskich po 30 gr (cena chałupy za Bramą Lubelską); 1 kopa / 2 ćwierci jęczmienia i 2 grzywny kary (sprawa Gardzika)",
        "transkrypcja": (
            "Oni przedali dali darowali y czasy wiecznemi resignowali\n"
            "Uczciwym Szymonowi Jankowicowi y Mariannie Grymuzian-\n"
            "ce Małżonkom y ich Sukcessorom za Summę złto: Polskich\n"
            "Siedmdziesiąt w każdy złoty rachując po gr 30. czemu nazad\n"
            "nie burzonych y odebranych pieniędzy z których odebra-\n"
            "nia pomienieni przedawcy Kupców swoich y ich Sukces-\n"
            "sorów wiecznemi czasy kwitują y wolnych czynią nic sobie\n"
            "prawa ani własności nie zostawując ani Sukcessorom swoim\n"
            "ale napomienionych Kupców swoich y ich Sukcessorów\n"
            "wlewają dopuszczając onym ex nunc realnej Intromissyi\n"
            "y spokojnej possessyi na którą to Intromissyą byli deputowani\n"
            "Sławetni Mężowie Jan Barankowicz Burmistrz y\n"
            "Ławnicy Szymon Frankiewicz Jan Grymuza Kacper Frankiewicz\n"
            "Pisarz którzy do pomienionej chałupki z Ogródkiem\n"
            "przyszli one ze wszystkim iako zdawna w sobie iest podług ob-\n"
            "sługi miejskiej według Prawa Maydeburskiego obwoławszy\n"
            "pod zieloną rózgą oddali co iest do Akt niniejszych zapisano.\n"
            "Actum Feria 2da ante Festum Conversio S. Pauli Apostoli prox. 1719.\n"
            "W sprawie między St. Wawrzyńcem Brzostowskim Aktorem a poz-\n"
            "wanym Uczciwym Wojciechem Gardzikiem ratione wypasienia\n"
            "Jęczmienia iako świadkowie zeznały którzy widzieli szkodę ko-\n"
            "py Jęczmienia, Sąd sprawę między stronami przesłuchawszy po-\n"
            "nieważ się pokazało szkody na kopę Jęczmienia a nie tylko przez\n"
            "samego bydła zjedzone szkodę jednak ratione pozwanego uznał Sąd\n"
            "y nakazuje aby pozwany dał Aktorowi Jęczmienia ćwierci dwie\n"
            "y koszta prawne za tydzień od Aktu niniejszego pod winami Grzywien\n"
            "dwóch y siedzenia w krasne dni 3 niniejszym Dekretem nakazuje.\n"
            "Actum Coram Officio Composito Feria 4ta ante Festum S. Pauli Apostoli.\n"
            "W sprawie z Obwinionym Stanisławem Gałasą tudzież o popełnienie"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "70",
        "pagina": "fol. 33r",
        "data_rok": "1719",
        "osoby_i_podmioty": (
            "Stanisław Gałasa (uczciwy, obwiniony); "
            "Teresa Polakówna (uczciwa, poszkodowana); "
            "Kazimierz Pikuła (pan); "
            "Adam Potokowicz (wójt); "
            "Maciej Kolęski (burmistrz); "
            "Kazimierz Barankowicz (ławnik); "
            "Maciej Rutkowski (skazany w wieży)"
        ),
        "kategoria": "Sprawa obyczajowa / Manifestacja odbycia kary wieży",
        "opis_sprawy": "Dokończenie dekretu w sprawie Stanisława Gałasy i Teresy Polakówny (nakaz zapłaty 30 zł? lub 30 grzywien dla Polakówny, 7 grzywien sądowi i 10 dni wieży); poniżej oblata zeznań Teresy Polakówny o napaści przez pijanego Stanisława Gałasę w nocy u Pana Kazimierza Pikuły; na dole wpis z piątku po św. Fabianie i Sebastianie 1719 r.: manifestacja wójta Adama Potokowicza, burmistrza Macieja Kolęskiego oraz Kazimierza Barankowicza i Macieja Rutkowskiego o rozpoczęciu odbywania kary wieży zgodnie z dekretem.",
        "kwoty_i_podatki": "30 grzywien (zadośćuczynienie dla T. Polakówny); 2 x 7 grzywien (sąd) i 10 dni wieży",
        "transkrypcja": (
            "grzechu z Teresą Polakówną którą zostawszy z nią impraegnata a\n"
            "żenie się z nią nie chciał, także iż jej obiecał Sąd niniejszy obojej strony\n"
            "krzywdę powyszłuchawszy, zeznał stan obojga personaliter sta-\n"
            "wających decyduje aby obwiniony Stanisław Gałasa luboby zasłużył\n"
            "gdzie skazany na gardło resignować z skarbu pomienioną Teresę\n"
            "Polakówną iako zeznał przed Sądem tylko że ona tym jest obwiniona\n"
            "zenie okazać się przed Gospodarzem w Domu albo przed Urzędem tam-\n"
            "tejszym Urzędowym. Z tym uważywszy że iest obwiniony tenże ale ubogi\n"
            "nie ma z czego na tym patrzeć jednak Sąd nakazuje aby Teresie Polaków-\n"
            "nie dał za wieniec Grzywien Trzydzieści, Sądowi Grzywien Czternaście\n"
            "na poprawę siedzenia Grzywien siedm, siedzenie Dziesięć dni y kosz-\n"
            "ta prawne teraźniejsze z tamtąd nie ma wyjść póki Dekretowi zado-\n"
            "syć nie uczyni zaś Teresa Polakówna nie ma mieszkać przy Kraśniku\n"
            "iż mu się na zad wróci do Urzędowa y stamtąd się wziąć z przed skazania\n"
            "mać ma dać Grzywien siedm y siedzenie dni dziesięć.\n"
            "Sub Eodem Actu Oblata Corporati Teresy Polak.\n"
            "Przed Urzędem obojgiem Kraśnickim personaliter stanąwszy z rę-\n"
            "ki pisarza a z osobnej strony że została impraegnata która tak zezna-\n"
            "ła: Służyłam u Pana Kazimierza Pikuły za Dziewkę a Stanisław\n"
            "Gałasa za winiarza przyszedł za mną na dał do domu wieczorem w szary\n"
            "zmrok y wlazł do mnie rzekł mi żebym za piwem szła zanim natenczas\n"
            "wyszłam z Domu on mnie złapawszy za ręce mówił mi żebym z nim\n"
            "była powolna obiecywał się ze mną żenić iam się broniła po tym\n"
            "zmordowawszy się dalej iść nie chciałam z nim dalej byłam sama po-\n"
            "wolna. Obwiniony Stanisław Gałasa personaliter przed Urzędem\n"
            "stanąwszy który był pytany tak się ekskuzował żem natenczas był\n"
            "pijany y nie wiem iako się to między nami stało.\n"
            "Actum Coram Offo. Advocatiali Cras. Feria 6ta post Festum SS. Fabiani et Seba.\n"
            "Manifestowali się St. Adam Potokowicz Wójt Maciej Kolęski Burmistrz\n"
            "iako zasiedli więzienie według Dekretu Siedzieli dni trzy [...] dzień [...]\n"
            "Także po tym Aktem zasiedli więzienie Kazimierz Barankowicz Maciej\n"
            "Rutkowski."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "71",
        "pagina": "fol. 33v",
        "data_rok": "1719",
        "osoby_i_podmioty": (
            "Katarzyna Karbowniczówna (uczciwa, poszkodowana); "
            "Kacper Nagórny (mularz, oskarżony); "
            "Tomasz Śmigielski (kowal, ręczący); "
            "Jan Dudzik (winiarz, ręczący); "
            "Stanisław Gałasa (poręczony); "
            "Lachman Szlomowic (niewierny, aktor); "
            "Stanisław Wiatrak (uczciwy, pozwany); "
            "Jan Dudzik (aktor); "
            "Stanisław Bałaga (aktor); "
            "Jan Grymuza (uczciwy, pozwany)"
        ),
        "kategoria": "Sprawa obyczajowa / Poręczenie / Sprawy o długi",
        "opis_sprawy": "Cztery wpisy ze stycznia 1719 r.: (1) zeznanie Katarzyny Karbowniczówny o zajściu z mularzem Kacprem Nagórnym; (2) poręczenie Tomasza Śmigielskiego kowala i Jana Dudzika winiarza za Stanisława Gałasę odsiadującego karę wieży (własnoręczne podpisy); (3) sprawa niewiernego Lachmana Szlomowica przeciwko Stanisławowi Wiatrakowi o dług za półgarcówkę piwa (12 gr), apelacja do sądu burmistrzowskiego; (4) sprawa Jana Dudzika i Stanisława Bałagi przeciwko Janowi Grymuzie o zaginione 14 zł z kościoła (odłożenie sprawy na fol. 34r).",
        "kwoty_i_podatki": "12 gr (za półgarcówkę piwa); 14 zł (zaginione pieniądze)",
        "transkrypcja": (
            "Actum Feria 4ta post Festum Conversionis S. Pauli Apostoli prox. 1719.\n"
            "Comparata Katarzyny Karbowniczówny\n"
            "Przed Urzędem U.S.A. personaliter stanąwszy która była pytana ia-\n"
            "kim sposobem y wiele została impraegnata nie chciała się dobrowolnie\n"
            "przyznać ale będąc zaprowadzona do roboty miejskiego poprawy\n"
            "pytana zeznała że z Kasprem Nagórnym mularzem z krzepotem była\n"
            "natenczas pijana przyszedł wieczór pościelił z nią z oknem była po-\n"
            "wolna tego nie wiem y nie pamiętam który dzień tego było między\n"
            "nami dwoma.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwi Tomasz Śmigielski\n"
            "Kowal y Jan Dudzik Winiarz ręczyli za Stanisławem Gałasą młodzia-\n"
            "nem który siedzi w więzieniu iako ma zadosyć uczynić według Dekretu\n"
            "Inquantum żeby nie uczynił tedy my powinni zadosyć we wszystkim uczy-\n"
            "nić według Dekretu y zupełnie na co się rękami własnemi podpisujemy.\n"
            "Tomasz Śmigielski swoią ręką\n"
            "Jan Dudzik +\n"
            "Actum Coram Offo. Advoc. Cras. Feria 6ta post Festum S. Joannis Chrisostomi\n"
            "W sprawie między Niewiernym Lachmanem Szlomowicem Aktorem a\n"
            "pozwanym Uczciwym Stanisławem Wiatrakiem ratione długu za wołem\n"
            "pozwany neguje tylko przyznał za półgarca piwa gr 12. Sąd niniej-\n"
            "szy sprawę między stronami wysłuchawszy ponieważ pozwany\n"
            "nie przyznaje długu Aktorowi ma pozwany przysiąc in hanc\n"
            "Juramenti Rotham iżem nie winien nic więcej tylko za piwa pół-\n"
            "garca co ma wykonać przysięgę in Instanti od którego Dekretu Aktor\n"
            "appelluje sobie do Sądów Burmistrzowskich czemu Sąd pozwolił.\n"
            "Die 20 Januarii Zasiadł więzienie.\n"
            "Actum Feria 4ta in Vigilia Purificationis B.V. Mariae prox. 1719.\n"
            "W sprawie między Uczciwym Janem Dudzikiem Stanisławem Ba-\n"
            "łagą młodzianem Aktorami a pozwanym St. Janem Grymuzą ra-\n"
            "tione pieniędzy zginionych złto: 14. które miały na ten czas doj-\n"
            "ść kiedy byli deputowani z winiarni Moszkowiczowej poszedł Stani-"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "72",
        "pagina": "fol. 34r",
        "data_rok": "1719",
        "osoby_i_podmioty": (
            "Stanisław Bałaga (aktor); "
            "Jan Grymuza (pozwany); "
            "Stanisław Biegaj (uczciwy, protestujący i aktor); "
            "Stanisław Wiatrak (uczciwy, pozwany); "
            "Marcin Kempa (uczciwy, świadek 1); "
            "Wawrzyniec Białgus (pracowity, z Wyżnicy?, świadek 2)"
        ),
        "kategoria": "Sprawa o zaginione pieniądze / Protestacja i zeznania",
        "opis_sprawy": "Dokończenie sprawy Jana Dudzika i Stanisława Bałagi z Janem Grymuzą (dylacja na 4 niedziele); protestacja Stanisława Biegaja przeciwko Stanisławowi Wiatrakowi o publiczne zniesławienie (okrzyczenie złodziejem soli); zeznania dwóch świadków w tej sprawie (uczciwy Marcin Kempa i pracowity Wawrzyniec Białgus zeznający o krzyku Wiatraka pod chałupą Biegaja); oraz początek sprawy Biegaja przeciw Wiatrakowi (kontumacja na fol. 34v).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "sława Bałagi które te pieniądze daie winę pozwanemu jednak\n"
            "żadnych nie mają pewnych dokumentów na pozwanego w tym da-\n"
            "ie się dylacyi stronom obiema do półtora roku blisko przyszłego gdzie\n"
            "może P. Bóg iakim kolwiek sposobem tę zgubę wyjawić pod i-\n"
            "lacyą mają stronę do samej y Dekretu niniejszego za\n"
            "Niedziel 4 pod temi terminami.\n"
            "Sub Eodem Actu\n"
            "Videnda protestationis H. Stanislai Biegaj Contra H. Sta-\n"
            "nislaum Wiatrak ratione publikowania protestanta przed ie-\n"
            "go chałupą idącego pijany idąc z Miasta wołał słowami pu-\n"
            "blicznie nieuczciwemi ty pobracia złodzieju kradniesz Sól Pań-\n"
            "ską, Sól kradzioną przedajesz iako będzie szerzej proponowano.\n"
            "Sub Eodem Actu\n"
            "Inquisitio H. Stanislai Biegaj Contra H. Stan. Wiatrak.\n"
            "1mus Testis: Uczciwy Marcin Kempa Sub Juramento recognovit szliśmy\n"
            "z Miasta z Wiatrakiem natenczas byłem Przedmieściem y z Dru-\n"
            "ganem pijani tam przyszedłszy do Stanisława Biegaja ogro-\n"
            "du aż [...] to był z okna do sieni aż które zaraz Stanisław Wiatrak Bie-\n"
            "gaia Draganowi bić ciężko, o czym mówił Stanisław iż nie\n"
            "dał do tego by go tego ratował teraz się równo widzi bo pi-\n"
            "jany.\n"
            "2dus Testis: Pracowity Wawrzyniec Białgus Poddany z Wyżnicy Sub Jura-\n"
            "mento recognovit byłem natenczas u Stanisława Biegaia\n"
            "przyjechaliśmy do Kłopitana z sąsiadem Tkaczem postrawą\n"
            "słyszałem kiedy Stanisław Wiatrak idąc z Miasta pijany sta-\n"
            "nąwszy przed chałupą Stanisława Biegaia wołał te słowa ty\n"
            "psie złodzieju kawałki Sola kradniesz Czynsz nie dajesz y\n"
            "Sol kradzioną przedajesz więcej nie wiadomo niczego.\n"
            "Sub Eodem Actu\n"
            "W sprawie między Uczciwym Stanisławem Biegaiem Aktorem\n"
            "a pozwanym"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "73",
        "pagina": "fol. 34v",
        "data_rok": "1719",
        "osoby_i_podmioty": (
            "Stanisław Biegaj (uczciwy, aktor); "
            "Stanisław Wiatrak (uczciwy, pozwany); "
            "Franciszek Potokowicz (uczciwy, protestujący); "
            "Andrzej Śmigóra (uczciwy, pozwany); "
            "Mikołaj Łatosz (pracowity, ze wsi Wilkołaz); "
            "Lejba Moszkowic (niewierny, Żyd kraśnicki)"
        ),
        "kategoria": "Komplanacja / Protestacje o pobicie i zniesławienie",
        "opis_sprawy": "Dokończenie kontumacji Stanisława Wiatraka; komplanacja z 2 lutego 1719 r. między Stanisławem Biegajem a Stanisławem Wiatrakiem w sprawie publicznej zniewagi i pobicia (przeprosiny z ludźmi słusznymi, zwrot kosztów 7 zł 15 gr, vadium 14 grzywien i więzienie); protestacja Franciszka Potokowicza przeciwko Andrzejowi Śmigórze o zniewagę żony w gospodzie; oraz protestacja pracowitego Mikołaja Łatosza poddanego z Wilkołaza przeciwko Żydowi Lejbie Moszkowicowi o pobicie za pożyczone dwa talary (dokończenie na fol. 35r).",
        "kwoty_i_podatki": "2 grzywny (kontumacja); 7 zł 15 gr (koszty Biegaja); 14 grzywien (vadium); 2 talary (w protestacji Łatosza)",
        "transkrypcja": (
            "a pozwanym Uczciwym Stanisławem Wiatrakiem który będąc pośledniej\n"
            "przywołany nie stawa Contumax In cuius Contumaciam decernitur poena\n"
            "duo Marcarum parti et Judicio y siedzenia dni dwa.\n"
            "Die 2da February Stała się pewna Komplanacya między Stanisławem\n"
            "Biegaiem z jednej, a Stanisławem Wiatrakiem z drugiej ratione zniewa-\n"
            "gi publicznej y pobicia publicznego w mieście iako protestacya y In-\n"
            "quisitio świadczą. W tym oba strony obiedwie uprosili Mężów\n"
            "dalszych rzeczy co oni między niemi uznają kontentować się powinni\n"
            "którzy to sprawę między niemi przesłuchawszy y zważywszy nakazują aby\n"
            "Stanisław Wiatrak za pobitą zniewagę tudzież y koszta złto: 7 gr 15.\n"
            "przeprosił z ludźmi słusznemi y na tym swarzę aby dali na dłuższą\n"
            "kłótnią zaś vadium między niemi któraby strona dała okazyą do dal-\n"
            "szych kłótni ma dać Grzywien 14. y siedzenia na dni tyleż wpisano. Te\n"
            "złto: 7 gr 15 ma oddać na przyszłą niedzielę zł. 4. na następną złto: 3 gr 15.\n"
            "Actum Feria 6ta ante Festum S. Mathiae Apostoli proxima 1719.\n"
            "Videnda protestationis H. Francisci Potokowic contra H. Andre-\n"
            "am Śmigóra ratione zniewagi Żony Aktorowej publice na Gospodzie\n"
            "między ludźmi w dzień targowy jako będzie szerzej na terminie propono.\n"
            "Actum Feria 2da ante Festum S. Mathiae Apostoli 1719.\n"
            "Do Urzędu y Akt niniejszych U.S.A. osobiście stanąwszy Praco-\n"
            "wity Mikołaj Łatosz Poddany ze wsi Wilkołaza Im Pana Ziffera\n"
            "Solennie Wielkim żalem protestował się na przeciw Niewiernemu\n"
            "Lejbie Moszkowicowi Żydowi Kraśnickiemu oto że on bez żadnej\n"
            "żadnej dania przyczyny napadł niewinnie protestanta o półgarcówkę\n"
            "za którą protestant nic nie winien y nie powinien a upominał się on\n"
            "o sumę upominalną y znieważał mówiąc mu słowa: dwa talaryś po-\n"
            "winien, iak temu iest niedziel ośm kiedy nie miał czym wyliczyć pro-\n"
            "testant się mu ofiarował y dozwolił wziąć na siebie iak że jeszcze\n"
            "przed gołą uciekłem nie postał a on nie dając wiary protestantowi"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "74",
        "pagina": "fol. 35r",
        "data_rok": "1719",
        "osoby_i_podmioty": (
            "Mikołaj Łatosz (protestujący); "
            "Jan Grymuza (sławetny, protestujący); "
            "Jan Chmielik (niewierny, pozwany); "
            "Jan Smok (nieboszczyk, teść Tomasza Tokarza); "
            "Tomasz Tokarz (zięć Jana Smoka); "
            "Kazimierz Solecki (sławetny, burmistrz, aktor); "
            "Jan Piecha (uczciwy, pozwany)"
        ),
        "kategoria": "Protestacje / Zapis długów pośmiertnych / Spór o zasiew",
        "opis_sprawy": "Dokończenie protestacji Mikołaja Łatosza (obdukcja ran na gębie i głowie); protestacja sławetnego Jana Grymuzy z żoną przeciwko niewiernemu Janowi Chmielikowi o zniewagi i pobicie (14 zł szkody); wpis kopii karty nieboszczyka Jana Smoka z Przedmieścia Zarzecza przekazującej zięciowi Tomaszowi Tokarzowi staję pola na kontrybucję saską (50 zł) oraz wykaz długów pośmiertnych spłaconych przez Tomasza Tokarza po śmierci pierwszej żony (35 zł 18 gr pogrzeb, 7 zł u Żyda, 11 zł 12 gr u Bartłomieja Mendali, 18 zł u Wawrzyńca Jajczyka); na dole początek sprawy burmistrza Kazimierza Soleckiego przeciwko Janowi Piechowi o zasiew pola (dokończenie na fol. 35v).",
        "kwoty_i_podatki": "14 zł (szkoda Jana Grymuzy); 50 zł (kontrybucja saska Jana Smoka); 35 zł 18 gr (pogrzeb); 7 zł + 3 zł 12 gr + 6 zł + 11 zł 12 gr + 18 zł (długi spłacone przez T. Tokarza)",
        "transkrypcja": (
            "onego uderzył kilka razy In cuius Verificationem pokazał razi krwa-\n"
            "we na lewej stronie na gębie z sinią gęba spuchła raz zdarta skóra y drugi\n"
            "raz na dwapanym skroni raz podbity na tej stronie pod okiem raz siny przez\n"
            "na tym miejscu gdzie zaszły członki co iest zapisano.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem U.S.A. personaliter stanąwszy St. Jan Grymuza\n"
            "z Małżonką swoją Solennie Wielkim żalem protestowali się naprzeciw\n"
            "Niewiernemu Janowi Chmielikowi Mieszczaninowi Kraśnickiemu o tejże mi-\n"
            "łości bliźniego protestanta z Małżonką iego słowami nieuczciwemi\n"
            "między ludźmi na gospodzie żalił y skrzywdził żonę protestanta zamo-\n"
            "ic pieniądze o czem protestuje złto: 14. w tymże [...] od Pana\n"
            "protestuje się ofiaruje się z niemi tak ciężkiej żałoby proponować.\n"
            "Kopia Karty danej od Nieboszczyka Jana Smoka Przedmieszczanina\n"
            "z Przedmieścia Zarzecza której karty iest tenor takowy:\n"
            "Daję naszą takową kartę zięciowi swemu Tomaszowi Tokarzo-\n"
            "wi iako swego biorę podzierżawnym sposobem na kontrybucyą sa-\n"
            "ską złto: Pięćdziesiąt na co mu od tego pozwalam Stają pola\n"
            "umówionej Dziesięć lat do oddania pieniędzy na co się ręką\n"
            "własną podpisuję Ja to nieumiejący pisać kładę znak Krzyża S.\n"
            "Jan Smok +\n"
            "Item tenże Tomasz Tokarz długi po śmierci Nieboszczki Żony\n"
            "Jana Smoka córki pierwszej małżonki które wypłacił. Naprzód\n"
            "na pogrzeb tegoż Jana Smoka wydał złto: 35 gr 18. Zaś długi\n"
            "impotakową Myślinej Żydówce złto: Siedm, Szulowi Żydowi złto:\n"
            "Trzy, Boruchowi Żydowi złto: trzy gr 12. Organiście złto: Sześć,\n"
            "Bartłomiejowi Mendali złto: Jedenaście gr 12. Wawrzyńcowi\n"
            "Jajczykowi złto: Ośmnaście co iest do Akt niniejszych przyjęto.\n"
            "Actum Coram Offo. Consulari Crasnicensi die Sabbatho an-\n"
            "te Dominicam Oculi Quadragesimalem proxima 1719.\n"
            "W sprawie między St. Kazimierzem Soleckim Burmistrzem\n"
            "Aktorem a pozwanym Uczciwym Janem Piechem ratione zasia-\n"
            "nia"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "75",
        "pagina": "fol. 35v",
        "data_rok": "1719",
        "osoby_i_podmioty": (
            "Kazimierz Solecki (burmistrz, aktor); "
            "Jan Piecha (uczciwy, pozwany); "
            "Marianna Moszkowiczowa (niewierna, aktorka); "
            "Andrzej Dziubał (uczciwy, winiarz, pozwany)"
        ),
        "kategoria": "Spór o zasiew pola / Sprawa o sprzedaż żyta",
        "opis_sprawy": "Dokończenie sprawy burmistrza Kazimierza Soleckiego przeciwko Janowi Piechowi przed sądem radzieckim w sobotę przed niedzielą Oculi 1719 r.: szczegółowe rozliczenie nakładów na oranie, siew pszenicy, tatarki i konopi (łącznie 85 zł nakładu vs 58 zł i 27 zł, nakaz zapłaty 10 zł od roli po jarmarku kwietnim); na dole początek sprawy niewiernej Marianny Moszkowiczowej przeciwko winiarzowi Andrzejowi Dziubałowi o sprzedaż żyta (dokończenie na fol. 36r).",
        "kwoty_i_podatki": "58 zł (wartość roli); 22 zł 15 gr (pszenica); 5 zł (tatarka); 20 zł (konopie); 85 zł (suma nakładów); 10 zł (do zapłaty przez Piechę)",
        "transkrypcja": (
            "nia pola Aktorowego bez opowiedzi Aktora y poratowania z tego\n"
            "tegoż pola nieprzestawny niemieszkani Sąd niniejszy Ra-\n"
            "dziecki Sprawę między stronami przesłuchawszy onę skalkulo-\n"
            "wawszy ponieważ się pozwany opowiedział się Matki Aktorowej\n"
            "tudzież y samemu Aktorowi nieprzeczył partycypować tego\n"
            "zboża którem siał na tym polu tylko żeby był Aktor iako należy\n"
            "do sprzątania zboża miał, Aktor też nie chciał dzielić się lekar-\n"
            "ważył a pozwany miał koszta iako się wynalazło Oraniem y pracą\n"
            "y zbożem na złto: 58. Na tym polu urodziło się Pszenicy Jarej\n"
            "kop 5 snopów 20 obróciło kopa z tego na omłot korcy 3 ćwierci 2\n"
            "rachując iako iest teraz Pszenicy Korzec po zł. 7. facit zł. 22 gr 15.\n"
            "Pasza alias trawa zł. 5. Tatarki Kop 10. bije 11. na omłot z kop\n"
            "korcy 4 korzec po zł. 5. facit zł. 20. trawa zł. 7 gr 15. facit summa\n"
            "wszystkiego złto: 85. Zostaje reszty zboża na uprawę roli y sprzą-\n"
            "tanie zboża zł. 27. upuść, jednakże Aktor zasiał Tatarkę y kono-\n"
            "pie z niem innym a nie pozwanym przeto pozwany u kró-\n"
            "lewskiej nakazuje aby pozwany dał Aktorowi zł. 10. od roli któ-\n"
            "re zł. 10 ma oddać po Jarmarku Kwietnim w Kraśniku w ma-\n"
            "rku niniejszym, zaś roli spólnej to iest Pszenicy z pola powinni\n"
            "wespół zboża zasiać y wespół zebrać czym się strony skontento-\n"
            "wały.\n"
            "Sub Eodem Actu\n"
            "W sprawie między Niewierną Marianką Moszkowiczową\n"
            "Aktorką a pozwanym Uczciwym Andrzejem Dziubałem wi-\n"
            "niarzem ratione przedawania żyta więcej w winiarni\n"
            "Aktorki zdaniem jej które żyto przedali iugilerowej\n"
            "Markowiczowej iako y o tym pozwany przyznał że przedali kor-\n"
            "cy dwa a dwóch nie przyznaje Sąd niniejszy sprawę mię-\n"
            "dzy stronami personaliter stawającemi wysłuchawszy na-\n"
            "[dokończenie na fol. 36r]"
        ),
        "link_swa": LINK_SWA,
    },
]

all_records = prev_records + part3_records
assert len(all_records) == 75, f"Oczekiwano 75 rekordow, jest {len(all_records)}"

with open("main_data_j29_part3.json", "w", encoding="utf-8") as f:
    json.dump(all_records, f, ensure_ascii=False, indent=2)

print("Zapisano main_data_j29_part3.json (75 rekordow, skany #1-#75).")
