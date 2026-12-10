#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 4 Jednostki 29 (skany 76-100 z 318, fol. 36r-48r, lata 1719-1722).
Łączy rekordy Partii 1-3 (#1-#75) z Partią 4 (#76-#100) i zapisuje 100 rekordów do main_data_j29_part4.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990239"

with open("main_data_j29_part3.json", "r", encoding="utf-8") as f:
    prev_records = json.load(f)

assert len(prev_records) == 75, f"Oczekiwano 75 rekordow z Partii 1-3, jest {len(prev_records)}"

part4_records = [
    {
        "nr_skanu": "76",
        "pagina": "fol. 36r",
        "data_rok": "1719",
        "osoby_i_podmioty": (
            "Marianna Moszkowiczowa (niewierna, aktorka); "
            "Andrzej Dziubał (uczciwy, winiarz, pozwany); "
            "Józef Wilk (młynarz podmiejski, rozjemca); "
            "Tomasz Tokarz (rozjemca); "
            "Kazimierz Barankowicz (strona komplanacji); "
            "Jan Piecha (strona komplanacji); "
            "Stanisław Zielianek (rozjemca); "
            "Łukasz Wójcik (rozjemca); "
            "Matyjasz Piasecki (syn Wojciecha Piaseckiego); "
            "Jan Żmiendza (sławetny, opiekun)"
        ),
        "kategoria": "Komplanacja / Oblata zapisu działki",
        "opis_sprawy": "Dokończenie sprawy Marianny Moszkowiczowej przeciwko Andrzejowi Dziubałowi o sprzedaż żyta (kara 7 grzywien); komplanacja zawarta przez rozjemców (Józef Wilk, Tomasz Tokarz, Stanisław Zielianek, Łukasz Wójcik) między Kazimierzem Barankowiczem a Janem Piechą o krowę zajętą z tatarki (26 zł dla Barankowicza); na dole oblata zapisu z 1713 r.: Matyjasz Piasecki przy opiekunie Janie Żmiendzy zeznaje sprzedaż działki na Podlesiu (dokończenie na fol. 36v).",
        "kwoty_i_podatki": "7 grzywien (kara A. Dziubała); 36 zł / 26 zł (komplanacja o krowę); 20 grzywien (vadium)",
        "transkrypcja": (
            "aby pozwany ratę długu wziął z drugiej winiarni y z innym\n"
            "zbożem zabierać one przedawne a nie oznajmiwszy tego Aktora aby\n"
            "dał Grzywien 7 parti et Judicio per medium więzienie zasiąść\n"
            "na dni trzy z którego nie ma aż Głównej uspokoi. Zaś\n"
            "o żyto korcy 4 wolno pozwać aktorka zbigowego u sędziego\n"
            "Starszych Synagogi Kraśnickiej.\n"
            "Przed Urzędem Sądem personaliter stanąwszy Uczciwi mężowie niżej\n"
            "opisani zeznali Józef Wilk Młynarz Podmiejski Tomasz Tokarz\n"
            "z strony Kazimierza Barankowicza, zaś z strony Jana Piechy Stanisław\n"
            "Zielianek Łukasz Wójcik, iż oni będąc uproszonymi od nich na\n"
            "Komplanacyą ratione Krowy którą Jan Piecha zajął z Tatarki która-\n"
            "ra uciekła od Jana Piechy z oparcia w drogi tę krowę wilcy zepso-\n"
            "wali którą sobie rachuje Barankowicz zł. 36. Pomienieni rozjemcy\n"
            "Mężowie zważywszy rzecz między stronami uznali aby Jan Piecha\n"
            "oddał Kazimierzowi Barankowiczowi in instanti zł. 26. za tę krowę\n"
            "Koszta które mieli między sobą umorzyli między niemi we czym sobie\n"
            "strony dziękują przy mężach stąd pomienionych czym się kon-\n"
            "tentowały y pieniądze zł. 26 zaraz wyliczył y oddał Barankowiczo-\n"
            "wi, jednak dałby zaś którakolwiek strona drugiej okazyą dać\n"
            "miała ma dać Grzywien 20 y więzienia niedziel dwie.\n"
            "Oblata zapisu Uczciwego Bartłomieja Piaseckiego y Agnieszki\n"
            "Tokarzówny Małżonków po św. Wojciechu Roku 1713.\n"
            "Przed Urzędem y Aktami niniejszymi U.S.A. personaliter staną-\n"
            "wszy Uczciwy Matyasz Piasecki Syn Nieboszczyka Wojciecha\n"
            "Piaseckiego z przytomnością Pana Jana Żmiendzy opiekuna o-\n"
            "branego od Nieboszczyka Piaseckiego zdrowy będąc na ciele y umy-\n"
            "śle nie przymuszony ani żadnym błędem uwiedziony ale iawnie iasnie\n"
            "dobrowolnie Matyasz Piasecki z przytomnością St. Pana Jana\n"
            "Żmiendzy iako opiekuna swego zeznali y wyrzekliwemi słowy wy-\n"
            "znali..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "77",
        "pagina": "fol. 36v",
        "data_rok": "1719",
        "osoby_i_podmioty": (
            "Matyjasz Piasecki (sprzedający); "
            "Adam Potokowicz (burmistrz, sąsiad); "
            "Bartłomiej Piasecki (nabywca); "
            "Agnieszka Tokarzówna (żona Bartłomieja Piaseckiego); "
            "Bartłomiej Kłopot (pracowity, z Sulowa, protestujący); "
            "Stanisław Zielianek (uczciwy, aktor); "
            "Kazimierz Zysko (uczciwy, pozwany); "
            "Marianna Zyskowa (żona Kazimierza); "
            "Bartłomiej Zielianek (nieboszczyk, brat)"
        ),
        "kategoria": "Oblata sprzedaży / Protestacja / Spłata braterska",
        "opis_sprawy": "Dokończenie oblaty sprzedaży działki na Podlesiu przez Matyjasza Piaseckiego dla Bartłomieja i Agnieszki z Tokarzów Piaseckich za 23 zł (koło miedzy burmistrza Adama Potokowicza); protestacja pracowitego Bartłomieja Kłopota z Sulowa przeciwko Tomaszowi? o 1,5 korca tatarki z 1718 r.; oraz wyrok w sprawie Stanisława Zielianka przeciwko Kazimierzowi i Mariannie Zyskom o spłatę 23 zł po nieboszczyku bracie Bartłomieju Zielianku (nakaz zapłaty 23 zł i wyprowadzenia z chałupy).",
        "kwoty_i_podatki": "23 zł (cena działki Piaseckich); 1,5 korca tatarki (protestacja Kłopota); 23 zł (spłata dla St. Zielianka)",
        "transkrypcja": (
            "iż oni dwie działki leżącej na Przedmieściu Podlesiu wedle\n"
            "miedze St. Pana Adama Potokowicza Burmistrza Kraśnickie-\n"
            "go, z drugiej miedzą przedawnej ciągnącej się od Gościńca San-\n"
            "domierskiego skłaniając się poprzek leżącą między temi\n"
            "działkami starszej granicy do wzdłuż stajów dwoje, Oni przeda-\n"
            "li dali darowali Uczciwemu Bartłomiejowi Piaseckiemu y Agniesz-\n"
            "ce Tokarzównie Małżonkom y ich Sukcessorom za Summę złto: Pol-\n"
            "skich 23. monety y liczby w Koronie idącej w każdy złoty rachując\n"
            "po gr 30. której to sumy wyż opisanej pomienieni Kupcowie ręką\n"
            "Creditorom iak iest przyciągach do zapisów należytych.\n"
            "Actum Feria 6ta ante Dnicam Laetare proxima 1719.\n"
            "Videnda protestationis Laboriosi Bartholomaei Kłopot de villa\n"
            "Sulow contra [...] ratione potracenia zboża z komory w Roku\n"
            "1718 Tatarki półtora korca więcej\n"
            "iako będzie na terminie proponowano szerzej.\n"
            "Sub Eodem Actu\n"
            "W sprawie między Uczciwym Stanisławem Zieliankiem Aktorem\n"
            "a pozwanymi Uczciwym Kazimierzem Zyskiem y Marianną Małżonka-\n"
            "mi ratione Spłacenia do żywocia po Nieboszczyku Bartło-\n"
            "mieju Zielianku Bracie Aktorowym a Mężu pierwszym Mari-\n"
            "anny teraźniejszej Zyskowej Sąd niniejszy sprawę między\n"
            "stronami personaliter stawającemi przesłuchawszy ponieważ\n"
            "już dawno byli na Komplanacyą wysadzeni której Sąd przy-\n"
            "stawiwszy którą komplanacyą strony kontentowały się iako ci sami\n"
            "ludzie zeznali personaliter przy teyże nakazuje aby Aktor\n"
            "pieniądze złto: 23 iako iest naznaczono w komplanacyi oddał przy\n"
            "Sądzie in Instanti które to pieniądze maią być schowane u\n"
            "St. Pana Wójta, a pozwani maią się zupełnie mężami wiary go-\n"
            "dnemi iako tu maią na Przedmieściu mieszkanie w miej wywieść\n"
            "od Aktu dzisiejszego za tydzień y pieniądze zł. 23 przy zakończe-\n"
            "niu odebrać y maią się przez ten tydzień wyrugować z chałupy Aktoro-\n"
            "wej..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "78",
        "pagina": "fol. 37r",
        "data_rok": "1719",
        "osoby_i_podmioty": (
            "Stanisław Biegaj (uczciwy, poręczyciel); "
            "Augustyn Piotrowczyk (uczciwy, poręczyciel); "
            "Kazimierz Zysko (poręczony); "
            "Szymon Frankiewicz (sławetny, burmistrz); "
            "Marianna Piasecka (żona Szymona Frankiewicza); "
            "Wojciech Piasecki (nieboszczyk); "
            "Jan Żmiendza (nieboszczyk); "
            "Jan Orzekiewicz (nieboszczyk, sąsiad); "
            "Jan Kempa (sąsiad); "
            "Michał Żmiendza (sławetny, nabywca); "
            "Helena Bielińska (żona Michała Żmiendzy)"
        ),
        "kategoria": "Poręczenie / Cennik zbóż 1719 / Sprzedaż działki",
        "opis_sprawy": "Poręczenie Stanisława Biegaja i Augustyna Piotrowczyka za Kazimierza Zyskę (złożenie znaków krzyża); cennik targowy zbóż z niedzieli Laetare 1719 r. (żyto 6 zł 15 gr, pszenica ozima 9 zł 15 gr, pszenica jara 8 zł, jęczmień 4 zł 20 gr, tatarka 4 zł, owies 2 zł 20 gr, groch 11 zł); oraz akt z piątku po Laetare 1719 r.: sławetny Szymon Frankiewicz burmistrz kraśnicki i Marianna Piasecka sprzedają działkę po Wojciechu Piaseckim (między miedzami nieboszczyka Jana Orzekiewicza a Jana Kempy) sławetnemu Michałowi Żmiendzy i Helenie Bielińskiej (cena 124 zł na fol. 37v).",
        "kwoty_i_podatki": "ceny zbóż 1719: żyto 6 zł 15 gr, pszenica ozima 9 zł 15 gr, jara 8 zł, jęczmień 4 zł 20 gr, tatarka 4 zł, owies 2 zł 20 gr, groch 11 zł; 124 zł (działka dla M. Żmiendzy)",
        "transkrypcja": (
            "pod Grzywnami dwiema nieodpuszczonemi y siedzeniem w krasne dni dwa.\n"
            "Actum Coram Offo. Composito Crasnicensi Feria 2da post Dnicam Laetare.\n"
            "Przed tymże Sądem niniejszym personaliter stanąwszy Uczciwi Mę-\n"
            "żowie Stanisław Biegaj Augustyn Piotrowczyk P.K. Zarzecza ręczy-\n"
            "li za Uczciwym Kazimierzem Zyskiem iako będzie osiadał na Ry-\n"
            "nkowym Zarzeczu y będzie wiernym y posłusznym J.W. Panów teraz y na\n"
            "potym będącymi y pospólstwu na co się rękami własnemi podpisu-\n"
            "ją iako nieumiejący pisać kładą znaki krzyża świętego Stanisław\n"
            "Biegaj X Augustyn Piotrowczyk X.\n"
            "Actum Dominicam Laetare proxima 1719.\n"
            "Targ Zboża różnego rodzaju w Niedzielę Śródpostną Żyta Ozi-\n"
            "miego miary Lubelskiej Korzec zł. 6 gr 15. Pszenica Ozimiej pię-\n"
            "knej korzec zł. 9 gr 15. Pszenica obmiskiej y Jara piękna zł. 8. Jęcz-\n"
            "mienia Korzec zł. 4 gr 20. Tatarka zł. 4. Owies zł. 2 gr 20. Groch\n"
            "piękny zł. 11.\n"
            "Actum Coram Offo. Advocatiali Feria 6 post Dnicam Laetare.\n"
            "Przed Sądem y Aktami niniejszymi U.S.A. personaliter staną-\n"
            "wszy St. Szymon Frankiewicz Burmistrz Kraśnicki y Marianna Pia-\n"
            "secka Małżonkowie zdrowi będąc na ciele y umyśle nie przymuszeni ani\n"
            "żadnym błędem uwiedzeni ale iawnie iasnie dobrowolnie małżo-\n"
            "nek sam przez się małżonka zaś z przytomnością Małżonka swego ia-\n"
            "ko opiekuna dożywotniego obadwa zeznali jednostajnemi głosy wy-\n"
            "znali iż oni część działki po Nieboszczyku Wojciechu Piaseckim pozo-\n"
            "stałej która była zastawiona u Nieboszczyka Jana Żmiendzy w zło-\n"
            "tych go. Polskich tę część działki leżącą między miedzami z jednej\n"
            "miedzą Nieboszczyka Jana Orzekiewicza z drugiej miedzą Uczciwego\n"
            "Jana Kempy podgraniczającą się od Gościńca Sandomierskiego a\n"
            "kończącą się do ścieżki poprzecznej leżącej między niwkami tę działkę\n"
            "pomienieni Małżonkowie przedali dali darowali St. Michałowi\n"
            "Żmiendzy y Helenie Bielińskiej Małżonkom y ich Sukcessorom"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "79",
        "pagina": "fol. 37v",
        "data_rok": "1719",
        "osoby_i_podmioty": (
            "Kazimierz Potokowicz (sławetny, wójt/ławnik); "
            "Jan Barankowicz (sławetny, burmistrz); "
            "Kacper Frankiewicz (sławetny, pisarz); "
            "Szymon Dąbek (wójt podleski); "
            "Wojciech Potrosowski (ławnik); "
            "Szymon Mogielak (sługa miejski); "
            "Katarzyna Lisowa (uczciwa, wdowa po Jakubie Lisie); "
            "Jakub Lis (nieboszczyk); "
            "Katarzyna Lisówna (córka Jakuba i Katarzyny); "
            "Kasper Matwiejek (zięć Katarzyny Lisowej); "
            "Jan Zbałkowski (nieboszczyk, sąsiad); "
            "Jan Turowski (sąsiad); "
            "Jakub Twojczak (sąsiad); "
            "Katarzyna Giżyńska (uczciwa, nabywczyni)"
        ),
        "kategoria": "Intromisja działki / Sprzedaż stajki roli na Górach",
        "opis_sprawy": "Dokończenie sprzedaży działki przez Szymona Frankiewicza Michałowi Żmiendzy za 124 zł (obecni Kazimierz Potokowicz, Jan Barankowicz burmistrz, Kacper Frankiewicz pisarz, Szymon Dąbek wójt podleski, Wojciech Potrosowski i sługa miejski Szymon Mogielak); poniżej akt z środy po św. Wojciechu 1719 r.: uczciwa Katarzyna Lisowa wdowa po Jakubie Lisie wraz z córką Katarzyną i zięciem Kasprem Matwiejkiem sprzedają pustą stajkę roli na Przedmieściu Górach (między miedzami Jana Zbałkowskiego i Jana Turowskiego a Jakuba Twojczaka) uczciwej Katarzynie Giżyńskiej za 40 zł polskich (dokończenie na fol. 38r).",
        "kwoty_i_podatki": "124 zł polskich po 30 gr (działka Żmiendzy); 40 zł polskich po 30 gr (rola K. Giżyńskiej)",
        "transkrypcja": (
            "Za Summę złto: Polskich 124. monety y liczby w koronie idącej\n"
            "w każdy złoty rachując po gr 30. rzetelnie odliczonych pieniędzy\n"
            "nic sobie prawa ani własności y Sukcessorom swoim nie zostawu-\n"
            "jąc ale napomienionych Kupców swoich y ich Sukcessorów wle-\n"
            "wają dopuszczając onym realnej ex nunc tej danej Intromissyi\n"
            "y spokojnej possessyi na którą to Intromissyą deputowani by-\n"
            "li Sławetni Mężowie Kazimierz Potokowicz Jan Barankowicz\n"
            "Burmistrz Kraśnicki Kacper Frankiewicz Pisarz Szy-\n"
            "mon Dąbek Wójt Podleski, Wojciech Potrosowski Ł.K. którzy poszedłszy\n"
            "do pomienionej działki według Prawa Maydeburskiego po tej\n"
            "niwie przez Szymona Mogielaka Sługę miejskiego obwoławszy\n"
            "pod zieloną rózgą oddali co iest do Akt przyjęto y zapisano.\n"
            "Actum Coram Offo. Advocatiali Cras. Feria 4ta post Festum S. Adal-\n"
            "berti Episcopi et Martyris 1719.\n"
            "Przed Sądem y Aktami niniejszymi U.S.A. personaliter stanąwszy\n"
            "Uczciwa Katarzyna Lisowa wdowa pozostała po Nieboszczyku Jakubie\n"
            "Lisie J.K. Małżonka z przytomnością Katarzyny Córki swej z Nieboszczy-\n"
            "kiem Jakubem Lisem spłodzonej y Zięciem Kasprem Matwiejkiem\n"
            "Katarzyną Lisówną zdrowi będąc na ciele y umyśle nie przymuszeni ani ża-\n"
            "dnym błędem uwiedzeni ale iawnie iasnie dobrowolnie Katarzyna Lisowa\n"
            "sama przez się Córka zaś z przytomnością Kaspra Matwiejka Małżonka\n"
            "swoiego obydwie zeznali y wyrzekliwemi słowy wyznali iż oni stajkę roli\n"
            "pustą podług zarosły leżącą na Przedmieściu Górach między miedza-\n"
            "mi z jednej miedzą Jana Zbałkowskiego albo Jana Turowskiego\n"
            "z drugiej miedzą Uczciwego Jakuba Twojczaka podgraniczającą się od Skały\n"
            "y Opłotków a kończącą się do Granic Trzcińskich y drogi krzyżowej\n"
            "tej Granicy tej stajki roli przedali dali darowali y wiecznemi cza-\n"
            "sy resignowali za Summę złto: Polskich Sto czterdzieści [40] w każdy\n"
            "złoty rachując po gr 30. monety y liczby w Koronie idącej Uczciwej Katarzynie\n"
            "Giżyńskiej y iej Sukcessorom z których odebranych y rzetelnie od-"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "80",
        "pagina": "fol. 38r",
        "data_rok": "1719",
        "osoby_i_podmioty": (
            "Katarzyna Giżyńska (nabywczyni); "
            "Jan Barankowicz (sławetny, podwójci); "
            "Matyjasz Zagojski (ławnik); "
            "Szymon Frankiewicz (ławnik); "
            "Kacper Frankiewicz (pisarz); "
            "Wojciech Kłopotek (uczciwy, aktor); "
            "Adam Głowacki (uczciwy, pozwany); "
            "Wawrzyniec Wiatrak (nieboszczyk); "
            "Wawrzyniecowa Wiatrakowa (obecna Głowacka)"
        ),
        "kategoria": "Intromisja roli / Spór o sukcesję po Wiatraku",
        "opis_sprawy": "Dokończenie sprzedaży stajki roli na Górach Katarzynie Giżyńskiej (obecni Jan Barankowicz podwójci, Matyjasz Zagojski i Szymon Frankiewicz ławnicy, Kacper Frankiewicz pisarz); oraz dekret z środy przed Wniebowstąpieniem Pańskim 1719 r. w sporze Wojciecha Kłopotka z żoną przeciwko Adamowi Głowackiemu i żonie jego (wdowie po Wawrzyńcu Wiatraku) o sukcesję po Wawrzyńcu Wiatraku (spłata połowy długów i taksa stodoły pod vadium 14 grzywien na zamek).",
        "kwoty_i_podatki": "14 grzywien na zamek i 14 grzywien sądowi (vadium)",
        "transkrypcja": (
            "liczonych pieniędzy pomienieni przedawcy kupczynią swoię y iej Suk-\n"
            "cessorów wiecznemi czasy kwitują y wolnych czynią nic sobie prawa\n"
            "ani własności y Sukcessorom swoim nie zostawują ale napomienioną\n"
            "kupczynią y jej Sukcessorów wlewają dopuszczając iej zaraz realnej Urzę-\n"
            "dowej Intromissyi y spokojnej possessyi na którą to Intromissyą deputo-\n"
            "wani byli z Urzędu Wójtowskiego St. Mężowie Jan Barankowicz Pod-\n"
            "wójci K. Matyasz Zagojski, Szymon Frankiewicz Ławnicy Kraś. Kacper\n"
            "Frankiewicz Pisarz którzy przyszedłszy na pomienioną stajkę roli według\n"
            "Prawa Maydeburskiego przez Szymona Mogielaka sługę miejskiego\n"
            "po stajce obwoławszy pod zieloną rózgą oddali co iest zapisano.\n"
            "Actum Coram Offo. Advocatiali Feria 4ta ante Festum Ascen-\n"
            "sionis Dni Jesu Christi proxima 1719 Anno.\n"
            "W sprawie y Akcyi między Uczciwym Wojciechem Kłopotkiem\n"
            "y Małżonką iego Wiatrakówną Aktorami, a pozwanemi Uczciwym\n"
            "Adamem Głowackim y Małżonką iego Jagna z domu ratione dzia-\n"
            "łów y Sukcessyi pozostałej po Nieboszczyku Wawrzyńcu Wiatraku\n"
            "Małżonku teraz Głowackiej, Sąd niniejszy sprawę między stro-\n"
            "nami personaliter stawającemi przesłuchawszy ponieważ się\n"
            "pokazało z Inquisicyi że nie oddał Nieboszczyk Wawrzyniec Wia-\n"
            "trak tylko połowę a na ten czas pozwana żona Nieboszczyka Wiatraka\n"
            "teraz Głowacka nie oddała tego połowica y dotychczas nie ma odda-\n"
            "nego, Sąd nakazuje aby tę połowę sumy którą Nieboszczyk był winien od-\n"
            "dała małżonce Aktorowej a przyszłego dnia od Aktu we wtorek przy-\n"
            "stojny, zaś połowę roli y chałupy ieżeli się powróci Aktor na Przedmie-\n"
            "ście to ma być przystawna zaś stodołę otaksowawszy powinien\n"
            "Aktor spłacić pozwanej połowę stodoły, ratione zaś wykradania ko-\n"
            "mory na co był Dekret ażeby między niemi zamiał Aktor z Małżonką\n"
            "Jurament wykonać a teraz nie uczynili tedy mają uczynić przysięgę w\n"
            "Księgach Kraśnickich y przeprosić się z sobą Vadium między strona-\n"
            "mi któraby strona okazyą do dalszych kłótni dała to strona popa-\n"
            "da Grzywien czternaście na Zamek drugie czternaście Sądowi którym\n"
            "to Dekretem strony kontentowały się."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "81",
        "pagina": "fol. 38v",
        "data_rok": "1719",
        "osoby_i_podmioty": (
            "Jędrzej Boguta (uczciwy, aktor); "
            "Jakub Barankowicz (uczciwy, pozwany); "
            "Dziubałowa (nieboszczka)"
        ),
        "kategoria": "Spór o ogród i dług / Cennik zbóż świąteczny",
        "opis_sprawy": "Sprawa uczciwego Jędrzeja Boguty z żoną przeciwko Jakubowi Barankowiczowi o ogród i łąkę na Przedmieściu Podlesiu pozostałe po nieboszczce Dziubałowej (nakaz podzielenia lub spłacenia, zwrot 10 zł za zasiane żyto, 6 zł za rodzeńkę i 16 zł długu); u dołu strony cennik zbóż na niedzielę świąteczną 1719 r. (żyto ozime 5 zł 10 gr, pszenica ozima 9 zł 15 gr, jara 8 zł, jęczmień 4 zł, tatarka 4 zł, owies 2 zł 20 gr).",
        "kwoty_i_podatki": "10 zł (za żyto); 6 zł (rodzeńka); 16 zł (dług); ceny zbóż 1719: żyto 5 zł 10 gr, pszenica ozima 9 zł 15 gr, jara 8 zł, jęczmień 4 zł, tatarka 4 zł, owies 2 zł 20 gr",
        "transkrypcja": (
            "Sub Eodem Actu\n"
            "W sprawie między Uczciwym Jędrzejem Bogutą y Małżonką\n"
            "iego Działkówną Aktorami, a pozwanym Uczciwym Jakubem Ba-\n"
            "rankowiczem ratione Ogroda y Łąki leżącej na Przedmieściu Podlesiu po\n"
            "Nieboszczce Dziubałowej pozostałej, Sąd między stronami persona-\n"
            "liter stawającemi sprawę przesłuchawszy ponieważ Jakub Ba-\n"
            "rankowicz bezprawia Aktorowej małżonki zażywał tego ogroda y łą-\n"
            "ki bez tak wiele lat a małżonka Aktorowa tego nie partycypo-\n"
            "wała tedy Sąd nakazuje aby małżonka Aktorowa trzymała ten\n"
            "Ogród y Łąkę do żywota swego pozwanego tedy natenczas\n"
            "powinni się będą lub podzielić albo sobie spłacić ieden drugiemu\n"
            "otaksowawszy. Zaraz pozwany zapiął bez opowiedzi Urzędu a jest\n"
            "z Przedmieścia na to a miasto ma bardzo krzywdę iak podatek\n"
            "ciach y wszystkich posłuszeństwach tedy mu oranią przepada z ka-\n"
            "żaniem które zaś było się od tego nie powinien Interesować\n"
            "gdyż na Małżonki Aktorowej brat służby Rzeczypospolitej całej się\n"
            "ora nie powinna Interesować do żyta ratione zaś której pozwa-\n"
            "ny grodził ten ogród powinien zapłacić co ludzie uznają za\n"
            "złto: 10 które dała długu małżonka aktorowa małżonce pozwanego\n"
            "y rodzeńkę valoris zł. 6 pozwany nie przyznaje iak przysięgać\n"
            "tudzież y podupadły przy spłaceniu lub przy podziale powinna na\n"
            "pieniądze y podupadły Jurament wykonać a pozwany lub żyjego\n"
            "dług zł. 16 oddać który Dekret strony przyjęły.\n"
            "Targ zboża w Niedzielę Świąteczną 1719.\n"
            "Żyta Korzec Ozimiego pięknego po złto: pięć groszy dziesięć,\n"
            "pośledniejszego po złto: pięć Pszenicy Ozimiej korzec po złto: dzie-\n"
            "więć groszy piętnaście, Pszenice Jarej po złto: ośm, Jęczmienia\n"
            "Korzec po złto: cztery, Tatarki Korzec po złto: cztery, Owsa Korzec\n"
            "po złto: dwa groszy dwadzieścia."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "82",
        "pagina": "fol. 39r",
        "data_rok": "1719",
        "osoby_i_podmioty": (
            "Szymon Lewkowic (niewierny, syn Józefa); "
            "Józef Lewkowic (niewierny, ojciec); "
            "Ruchama Michalowa (żona Szymona Lewkowica); "
            "Berek Falikowic (niewierny, szwagier); "
            "Moszek Jakubowicz (niewierny, nabywca); "
            "Raiza Moszkowiczowa (żona Moszka Jakubowicza); "
            "Jan Barankowicz (podwójci); "
            "Jan Grymuza (ławnik); "
            "Szymon Frankiewicz (ławnik); "
            "Kacper Frankiewicz (pisarz); "
            "Szymon Mogielak (sługa miejski); "
            "Andrzej Boguta (uczciwy, sprzedający); "
            "Jadwiga Działkówna (żona Andrzeja Boguty)"
        ),
        "kategoria": "Sprzedaż domu żydowskiego w Rynku / Zbycie chałupy",
        "opis_sprawy": "Dwa akty z 1719 r.: (1) w piątek po Wniebowstąpieniu 1719 r. niewierny Szymon Lewkowic (syn Józefa) i Ruchama Michalowa sprzedają dom murowany ze sklepem, komorą, piwnicą i placem w Rynku (po spłaceniu szwagra Berka Falikowica z 80 zł) niewiernemu Moszkowi Jakubowiczowi i Raizie małżonkom za sumę 700 zł polskich (obecni Jan Barankowicz podwójci, Jan Grymuza i Szymon Frankiewicz ławnicy, Kacper Frankiewicz pisarz oraz sługa miejski Szymon Mogielak); (2) w poniedziałek przed św. Katarzyną 1719 r. Andrzej Boguta i Jadwiga Działkówna sprzedają chałupę z ogrodem (dokończenie na fol. 39v).",
        "kwoty_i_podatki": "80 zł (spłata Berka Falikowica); 700 zł polskich po 30 gr (cena domu żydowskiego w Rynku)",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali et Scabinali Cras.\n"
            "Feria 6ta post Festum Ascensionis D.I.C. prox. 1719.\n"
            "Przed Sądem y Aktami niniejszymi U.S.A. personaliter sta-\n"
            "nąwszy Niewierny Szymon Lewkowic Syna Józefowego małżonko-\n"
            "wie Ruchamą Michalową zięć ich y Ruchamą Szymonową małżonko-\n"
            "wie obydwa zdrowi będąc na ciele y umyśle nie przymuszeni ani żadnym\n"
            "błędem uwiedzeni ale iawnie iasnie dobrowolnie Małżonek sam\n"
            "przez się małżonka zaś z przytomnością małżonka swoiego iako opie-\n"
            "kuna dożywotniego zeznali wszyscy jednostajnemi głosy wyznali\n"
            "iż oni Izbę Rynkową z Sklepem dolnej ściany murowanej z sklepem y komorą\n"
            "do komorki należącej z Izdebką do spania wyższą y z kuchnią z piwnicą z drugiej\n"
            "części z dachem spłaconą którą się zgodzili a z osobna Niewiernego Berka Fa-\n"
            "likowica żeby na potym żadnej pretensyi nie miał z 80 zł. Falikowica y\n"
            "więc nieupominalna z Izdebką z komorą Sklep y z komorką y ze wszystkiem iako z\n"
            "góry i wyżej opisało, Góra y Małżonki z Zięciem Małżonki przedali dali daro-\n"
            "wali y resignowali Niewiernemu Moszkowi Jakubowicowi y Raizie małżon-\n"
            "kom y ich Sukcessorom za Summę złotych Polskich 700. monety y liczby\n"
            "w koronie idącej w każdy złoty rachując po gr 30. których odebrania\n"
            "Kupców swoich y ich Sukcessorów kwitują y wolnych czynią nic sobie pra-\n"
            "wa ani własności nie zostawując ani Sukcessorom swoim ale napomienio-\n"
            "nych Kupców swoich y ich Sukcessorów wlewają dopuszczając onym\n"
            "ex nunc realnej Urzędowej Intromissyi y spokojnej possessyi na którą\n"
            "Intromissyą deputowani byli z Urzędu Wójtowskiego St. Mężowie\n"
            "Jan Barankowicz Podwójci, Jan Grymuza Stanisław Szymański Szy-\n"
            "mon Frankiewicz Ławnicy Kraśniccy Kacper Frankiewicz Pisarz\n"
            "którzy poszedłszy do pomienionego domu z Izbą y ze wszystkiem do niej\n"
            "należącymi ścianami iako iest opisano według Prawa Maydeburskiego\n"
            "poszedłszy bez Szymona Mogielaka Sługę miejskiego obwoławszy\n"
            "pod zieloną rózgą oddali co iest do Akt niniejszych przyjęto y zapisano.\n"
            "Actum Coram Offo. Composito Cras. Feria 2da ante Festum S.\n"
            "Catharinae Virginis et Martyris proxima Anno 1719no.\n"
            "Przed tymże Urzędem obojgiem Kraśnickim personaliter stanąwszy\n"
            "Uczciwy Andrzej Boguta y Jadwiga Działkówna Małżonkowie oboje zdro-\n"
            "wi będąc na ciele y umyśle nie przymuszeni ani żadnym błędem uwie-\n"
            "dzeni ale iawnie iasnie dobrowolnie małżonek sam przez się małżonka zaś"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "83",
        "pagina": "fol. 39v",
        "data_rok": "1719",
        "osoby_i_podmioty": (
            "Andrzej Boguta (sprzedający); "
            "Jadwiga Działkówna (sprzedająca); "
            "Ruchla Solecka (niewierna, nabywczyni); "
            "Jan Barankowicz (podwójci); "
            "Wawrzyniec Roszkowski (ławnik); "
            "Kacper Frankiewicz (pisarz); "
            "Michał Żmiendza (sławetny, burmistrz); "
            "Helena Świńska (żona Michała Żmiendzy); "
            "Wojciech Zięba (sąsiad); "
            "Tomasz Kempa (sąsiad); "
            "Wojciech Potrosowski (sąsiad); "
            "Józef Wilk (młynarz podmiejski, nabywca); "
            "Marianna Wilkowa (żona Józefa Wilka); "
            "Bractwo Różańcowe (wierzyciel 30 zł wyderkafu)"
        ),
        "kategoria": "Sprzedaż chałupy i ogrodu na Podlesiu",
        "opis_sprawy": "Dokończenie sprzedaży chałupy z ogrodem przez Andrzeja Bogutę i Jadwigę Działkównę (między ulicą idącą od Bramy Lubelskiej a ogrodem Zamoyściego i Tokarskiego ku mogiłom żydowskim) za 55 zł polskich niewiernej Ruchli/Reginie Soleckiej; oraz akt w wigilię św. Katarzyny 1719 r.: sławetny Michał Żmiendza burmistrz kraśnicki z żoną Heleną z Świńskich sprzedają ogród swój ze stodołką na drodze ku Podlesiu (między ogrodami Piotrowskiego, Wojciecha Zięby, Tomasza Kempy i Wojciecha Potrosowskiego) Józefowi Wilkowi młynarzowi podmiejskiemu i Mariannie żonie jego za 165 zł (w tym 135 zł gotówką i 30 zł na wyderkaf do Bractwa Różańcowego po 2 zł 15 gr rocznie; dokończenie na fol. 40r).",
        "kwoty_i_podatki": "55 zł polskich (chałupa Bogutów); 165 zł polskich (ogród ze stodołką: 135 zł gotówką + 30 zł wyderkaf Bractwu Różańcowemu po 2 zł 15 gr)",
        "transkrypcja": (
            "Małżonka zaś z przytomnością Małżonka swego iako opiekuna\n"
            "dożywotniego oboje zeznali y wyrzekliwemi słowy wyznali iż oni\n"
            "chałupę z Ogródkiem leżącą wedle ulicy idącej od Bramy Lubelskiej\n"
            "na Podlesie z drugiej strony Ogrodu dwóch Zamoyściego y Tokarskiego\n"
            "z drugiej strony od Ogroda Sokołowskiego a kończy się do mogiłek Żydow-\n"
            "skich oni przedali dali darowali wiecznemi czasy resignowali\n"
            "Niewiernej Ruchli [lub Reginie] Soleckiej y iej Sukcessorom za Summę zł-\n"
            "tych Polskich 55. monety y liczby w Koronie idącej w każdy złoty ra-\n"
            "chując po gr 30. gotowych y rzetelnie odliczonych pieniędzy których o-\n"
            "debrania Kupców swoich kwitują y wolnych czynią dopuszczając ex\n"
            "nunc realnej Urzędowej Intromissyi y spokojnej possessyi na którą Intro-\n"
            "missyą deputowani byli z Urzędu Wójtowskiego Jan Barankowicz Pod-\n"
            "wójci, Wawrzyniec Roszkowski Ł.K. którzy poszedłszy do pomienionej chałupy\n"
            "y Ogródka położonej bez Szymona Mogielaka Sługę miejskiego obwoławszy\n"
            "według Prawa Maydeburskiego pod zieloną rózgą oddali co iest zapisano.\n"
            "Actum Coram Officio Composito Crasnicensi in Vigilia S. Cathari-\n"
            "nae Virginis et Martyris proxima Anno Dni 1719.\n"
            "Przed Sądem obojgiem Kraśnickim personaliter stanąwszy Sławet-\n"
            "ny Michał Żmiendza Burmistrz K. y Helena de gente Świńska zdrowi\n"
            "będąc na ciele y umyśle nie przymuszeni ani żadnym błędem uwiedzeni\n"
            "ale iawnie iasnie dobrowolnie małżonek sam przez się małżonka zaś z przy-\n"
            "tomnością Małżonka swego iako opiekuna dożywotniego oboje zeznali\n"
            "y wyrzekliwemi słowy wyznali iż oni Ogród swój własny po Smie-\n"
            "lach onym naturalnym sposobem należący y stodołką na tymże Ogrodzie\n"
            "leżący między ulicami od miasta na Podlesie idącej y wedle Ogroda\n"
            "Ina Nowackiego z jednej ulicy leżącej między Ogrodami Zielińskimi\n"
            "cowemi y Wojciecha Zięby z drugiej ulicy leżącej wedle Ogrodów\n"
            "Piotrowskich y Tomasza Kempy skłaniając się ten Ogród od Ogroda\n"
            "Wojciecha Potrosowskiego a kończąc do drogi idącej na Podlesie\n"
            "Oni przedali dali darowali y resignowali Uczciwemu Józefowi Wilkowi\n"
            "Młynarzowi podmiejskiemu y Mariannie żonie Małżonkom y ich Suk-\n"
            "cessorom za Summę Złotych Polskich Sto sześćdziesiąt gotowych pie-\n"
            "niędzy złotych sto, a trzydzieści na wyderkaf do Bractwa R. P. Ró-\n"
            "żańcowej przy Kościele Farnym Kraśnickim od których powinien corocz-\n"
            "nie płacić po złotych dwa groszy piętnaście których odebranych y\n"
            "rzetelnie odliczonych złto: sta, przedawcy Kupców swoich y ich Sukcessorów"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "84",
        "pagina": "fol. 40r",
        "data_rok": "1719",
        "osoby_i_podmioty": (
            "Kazimierz Solecki (sławetny, burmistrz); "
            "Jan Barankowicz (sławetny, burmistrz); "
            "Matyjasz Zagojski (ławnik); "
            "Szymon Frankiewicz (ławnik); "
            "Kacper Frankiewicz (pisarz); "
            "Michał Żmiendza (sławetny, burmistrz, sprzedający); "
            "Jan Żmiendza (nieboszczyk, ojciec); "
            "Agnieszka Żmiendzina (nieboszczka, matka); "
            "Erka Moszkowicz (niewierny, sąsiad); "
            "Lejbuś Zięć (niewierny, sąsiad); "
            "Eliasz Cymbaliński (niewierny, sąsiad); "
            "Lejba Ickowic (niewierny, nabywca); "
            "Stanisław Olecki (wójt)"
        ),
        "kategoria": "Intromisja ogrodu / Sprzedaż placu ze sklepami w Rynku",
        "opis_sprawy": "Dokończenie intromisji ogrodu Józefa Wilka (obecni burmistrzowie Kazimierz Solecki i Jan Barankowicz, ławnicy Matyjasz Zagojski i Szymon Frankiewicz, pisarz Kacper Frankiewicz); oraz akt z wtorku przed św. Katarzyną 1719 r.: sławetny Michał Żmiendza burmistrz kraśnicki sprzedaje plac ze sklepami dwiema po rodzicach swoich nieboszczykach Janie i Agnieszce Żmiendzach, leżący od Bramy Lubelskiej (między placem Erki Moszkowica a placem Lejbusia Zięcia / Eliasza Cymbalińskiego), niewiernemu Lejbie Ickowicowi za sumę 90 zł polskich (obecni wójt Stanisław Olecki, burmistrz Jan Barankowicz, ławnicy Matyjasz Zagojski i Jan Grymuza, pisarz Kacper Frankiewicz).",
        "kwoty_i_podatki": "90 zł polskich po 30 gr (cena placu ze sklepami dwiema)",
        "transkrypcja": (
            "kwitują nic sobie prawa ani własności y Sukcessorom swoim nie\n"
            "zostawiając ale napomienionych Kupców swoich y ich Sukcessorów wle-\n"
            "wają dopuszczając im ex nunc realnej Urzędowej Intromissyi y spo-\n"
            "kojnej possessyi na którą to Intromissyą deputowani byli z Urzędu oboj-\n"
            "go Sławetni Mężowie Kazimierz Solecki Jan Barankowicz Bur-\n"
            "mistrz Matyasz Zagojski Szymon Frankiewicz Ławnicy Kacper Fran-\n"
            "kiewicz Pisarz którzy poszedłszy do pomienionego Ogroda y Stodołki z o-\n"
            "bwołaniem według Prawa Maydeburskiego pokłon bez Szymona Mo-\n"
            "gielaka Sługę miejskiego obwoławszy pod zieloną rózgą oddali co iest\n"
            "do Akt niniejszych przyjęto y zapisano.\n"
            "Actum Feria 3tia ante Festum S. Catharinae V. et Martyris 1719no.\n"
            "Przed Sądem y Aktami niniejszymi U.S.A. personaliter stanąwszy\n"
            "Sławetny P. Michał Żmiendza Burmistrz natenczas Kraśnicki zdrowy\n"
            "będąc na ciele y umyśle nie przymuszony ani żadnym błędem uwiedziony\n"
            "ale iawnie iasnie dobrowolnie sam przez się zeznał y słowy wyrzekliwemi\n"
            "wyznał, iż on plac za Bramą Lubelską, y z Nieboszczyka Jana Żmiendzy y Nieboszczki Agnieszki Gulianej mał-\n"
            "żonków dług żydowski swego Plac z Sklepami dwiema swój własny nikomu\n"
            "nie zawiedziony onym naturalnym sposobem po Nieboszczykach Rodzicach\n"
            "należący leżący u Bramy Lubelskiej między miedzami z jednej Niewierne-\n"
            "go Erka Moszkowica starca kraśnickiego z drugiej miedzą Niewiernego\n"
            "Lejbusia Zięcia Kraśnickiego a teraz Eliasza Cymbalikowskiego podgraniczając od uli-\n"
            "cy między temi placami leżącej a kończąc do ulicy tylnej iako zdawna iest\n"
            "plac wymierzony ten Plac y Sklepami pomieniony Michał Żmiendza Syn\n"
            "Nieboszczyków Jana y Agnieszki Żmiendzów Małżonków przedał dał darował\n"
            "Niewiernemu Lejbie Ickowicowi y Sukcessorom iego za Summę złto: Polskich Dziewięć-\n"
            "dziesiąt monety y liczby w koronie idącej w każdy złoty rachując po gr 30. gotowych y rze-\n"
            "telnie odliczonych pieniędzy których odebrania Kupca swego y iego Suk-\n"
            "cessorów kwituje y wolnym czyni Teraz Sławetny P. Michał Żmiendza Syn\n"
            "Nieboszczyków Jana y Agnieszki Żmiendzów Małżonków dopuszcza z tejże\n"
            "całej Maiętności swej realnej Urzędowej Intromissyi y spokojnej possessyi po-\n"
            "mienionemu Lejbie Ickowicowi y iego Sukcessorom na którą to Intromissyą\n"
            "deputowani byli z Urzędu obojga Kraśnickiego Sławetni Mężowie Stanisław\n"
            "Olecki Resident, Jan Barankowicz Burmistrz Jan Grymuza St. Ławnik\n"
            "y St. Matyasz Zagojski Jan Grymuza Ł.K. Kacper Frankiewicz Pisarz którzy\n"
            "do pomienionego Placu poszedłszy według Prawa Maydeburskiego bez Sługę miejskiego ob-\n"
            "woławszy pod zieloną rózgą oddali co iest do Akt niniejszych przyjęto y zapisano."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "85",
        "pagina": "fol. 40v",
        "data_rok": "1720",
        "osoby_i_podmioty": (
            "Jakub Wojcikiewicz (uczciwy, sprzedający); "
            "Regina Kucówna (żona Jakuba Wojcikiewicza); "
            "Michał Żmiendza (sąsiad); "
            "Tomasz Śmigielski (sąsiad); "
            "Szymon Frankiewicz (sławetny, nabywca); "
            "Marianna Piasecka (żona Szymona Frankiewicza); "
            "Kazimierz Solecki (burmistrz); "
            "Kacper Frankiewicz (pisarz); "
            "Anna Opatowska (nieboszczka, żona Wojciecha Potocznego); "
            "Wojciech Potoczny (uczciwy, mąż Anny); "
            "Wawrzyniec Pilaszkiewicz (burmistrz)"
        ),
        "kategoria": "Sprzedaż placu / Testament Anny Potocznej",
        "opis_sprawy": "Dwa akty z 1720 r.: (1) w piątek po Nawróceniu św. Pawła 1720 r. uczciwy Jakub Wojcikiewicz i Regina Kucówna sprzedają plac swój (między miedzami Michała Żmiendzy i Tomasza Śmigielskiego) sławetnemu Szymonowi Frankiewiczowi i Mariannie Piaseckiej za 20 zł polskich (obecni burmistrz Kazimierz Solecki i pisarz Kacper Frankiewicz); (2) w piątek przed św. Stanisławem 1720 r. delegacja urzędowa (burmistrz Wawrzyniec Pilaszkiewicz i pisarz Kacper Frankiewicz) do domu Wojciecha Potocznego w celu spisania testamentu chorej żony Anny z Opatowskich (ciąg dalszy na fol. 41r).",
        "kwoty_i_podatki": "20 zł polskich po 30 gr (cena placu Wojcikiewicza)",
        "transkrypcja": (
            "Actum Coram Offo. Advoc. Cras. Feria 6ta post Festum Conver-\n"
            "sio S. Pauli proxima Anno Dni 1720.\n"
            "Przed Sądem y Aktami niniejszymi U.S.A. personaliter staną-\n"
            "wszy Uczciwy Jakub Wojcikiewicz y Regina Kucówna Małżonkowie zdro-\n"
            "wi będąc na ciele y umyśle nie przymuszeni ani żadnym błędem uwiedzie-\n"
            "ni ale iawnie iasnie dobrowolnie małżonek sam przez się małżonka zaś\n"
            "z przytomnością małżonka swego iako opiekuna dożywotniego zeznali y\n"
            "wyrzekliwemi słowy wyznali iż oni Plac swój własny kupiony żadnym długiem\n"
            "nie zawiedziony leżący między miedzami z jednej Sławetnego Michała Żmien-\n"
            "dzy z drugiej Uczciwego Tomasza Śmigielskiego to iest tak szeroko y długo iako\n"
            "iest plac z dawna wymierzony Oni przedali dali darowali y resignowali\n"
            "St. Szymonowi Frankiewiczowi y Mariannie Piaseckiej Małżonkom y ich Suk-\n"
            "cessorom za Summę złto: Polskich Dwadzieścia monety y liczby w Koronie idą-\n"
            "cej w każdy złoty rachując po gr 30. gotowych y rzetelnie odliczonych pieniędzy\n"
            "z których odebrania pomienieni przedawcy Kupców swoich y ich Sukcesso-\n"
            "rów kwitują y wolnych czynią nic sobie prawa ani własności ani Sukcesso-\n"
            "rom swoim nie zostawiając ale na pomienionych Kupców swoich y ich Suk-\n"
            "cessorów wlewają dopuszczając im ex nunc realnej Urzędowej Intromissyi\n"
            "y spokojnej possessyi. Którego Placu mocni będą zażywać przedać dać daro-\n"
            "wać y na swój pożytek iaki będą chcieli obrócić na którą to In-\n"
            "tromissyą deputowani byli St. Kazimierz Solecki Burmistrz Kacper\n"
            "Frankiewicz Pisarz którzy według Prawa Maydeburskiego poszedłszy bez\n"
            "Szymona Mogielaka Sługę miejskiego obwoławszy pod zieloną rózgą od-\n"
            "dali co iest do Akt niniejszych zapisano.\n"
            "Actum Coram Offo. Advocatiali Cras. Feria 6ta ante Festum San-\n"
            "cti Stanislai Episcopi et Martyris proxima Anno 1720.\n"
            "Testament Uczciwej Nieboszczki Anny Małżonki Wojciecha\n"
            "Potocznego.\n"
            "Na affectacyą pomienionej Anny Opatowskiej Małżonki Potocz-\n"
            "nego Urząd niniejszy Wójtowski deputował Sławetnych Mężów\n"
            "Wawrzyńca Pilaszkiewicza Burmistrza y Kacpra Frankiewicza P.\n"
            "Sądu którzy poszedłszy w Dom Uczciwego Wojciecha Potocznego widzieli\n"
            "Małżonkę iego na ciele chorą ale na umyśle zdrową która takowe roz-\n"
            "porządzenie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "86",
        "pagina": "fol. 41r",
        "data_rok": "1720",
        "osoby_i_podmioty": (
            "Anna Opatowska (testatorka); "
            "Wojciech Potoczny (mąż Anny); "
            "Kazimierz (brat rodzony Anny); "
            "Adam Potokowicz (sławetny, wójt kraśnicki, opiekun); "
            "Jan Piecerz Kowal (nieboszczyk); "
            "Łukasz Piwowar (niewierny/uczciwy, nabywca); "
            "Marianna Piwowarowa (żona Łukasza); "
            "Bractwo Różańcowe (beneficjent 22 zł); "
            "Michał Żmiendza (burmistrz); "
            "Jan Barankowicz (podwójci); "
            "Szymon Frankiewicz (ławnik); "
            "Kacper Frankiewicz (pisarz)"
        ),
        "kategoria": "Testament / Sprzedaż pustej chałupki",
        "opis_sprawy": "Dokończenie testamentu Anny z Opatowskich Potocznej (legat 29 zł na mszę św. i dla męża Wojciecha Potocznego oraz sukmana i odzież dla brata Kazimierza); poniżej akt z wtorku przed Narodzeniem NMP 1720 r.: wójt Adam Potokowicz jako opiekun sprzedaje opuszczoną bez spadkobierców chałupkę przy murze klasztornym od Bramy Krakowskiej po zmarłym Janie Piecerzu Kowalu za 22 zł polskich Łukaszowi Piwowarowi i Mariannie małżonkom, z przekazaniem całej kwoty Bractwu Różańca Świętego przy Kościele Farnym (obecni burmistrz Michał Żmiendza, podwójci Jan Barankowicz, ławnik Szymon Frankiewicz, pisarz Kacper Frankiewicz).",
        "kwoty_i_podatki": "29 zł (legat Anny Potocznej); 22 zł polskich (cena chałupy po Janie Kowalu przekazana Bractwu Różańcowemu)",
        "transkrypcja": (
            "nie uczyniła dobr swoich własnych pieniędzy złto: Dwadzieścia\n"
            "dziewięć które ma na dwie legowane Nieboszczyka Wojciecha Pa-\n"
            "śnickiego i wybagowane połowę Wojciechowi Potocznemu Małżonko-\n"
            "wi swemu po żywocie a po śmierci iego aby się obróciły na Mszę\n"
            "Świętą za dusze ich y krewnych, Drugą połowę Kazimierzowi Bra-\n"
            "cianku Bratu iey rodzonemu, Krowę jedną na pogrzeb y spódnicę,\n"
            "Drugą Krowę Małżonkowi swemu.\n"
            "Actum Coram Offo. Advocatiali Crasnicensi Feria\n"
            "3tia ante Festum Nativitatis B.V. Mariae Anno 1720.\n"
            "Przed Sądem y Aktami niniejszymi U.S.A. personaliter\n"
            "stanąwszy Sławetny Adam Potokowicz Wójt Kraśnicki Opiekun po-\n"
            "zostałej chałupki leżącej wedle muru klasztornego od Bramy Kra-\n"
            "kowskiej Nieboszczyka Jana Piecerza Kowala zbudowanej na gron-\n"
            "cie Brackim po którym nie zostało żadnego Sukcessora tę chałupkę\n"
            "Sławetny Adam Potokowicz iako opiekun przedał Uczciwemu Łuka-\n"
            "szowi Piwowarowi y Mariannie Małżonkom y ich Sukcessorom za Sum-\n"
            "mę złto: Polskich Dwadzieścia dwa gotowych y rzetelnie odliczonych\n"
            "pieniędzy które to pieniądze oddane są do Bractwa R. P. Różańcowej\n"
            "przy Kościele Farnym Kraśnickim z których odebranych pieniędzy\n"
            "Bractwo pomienionego Łukasza Piwowara y Małżonkę z Sukcessorami\n"
            "kwituje a pomieniony przedawca Kupcom swoim ex nunc realnej\n"
            "Urzędowej Intromissyi y spokojnej possessyi na którą Intromissyą\n"
            "deputowani byli z Urzędu obojgo Kraśnickiego Sławetni Mężowie\n"
            "Michał Żmiendza Burmistrz, Jan Barankowicz Podwójci, Szymon\n"
            "Frankiewicz Ł.K. Kacper Frankiewicz Pisarz którzy poszedłszy do po-\n"
            "mienionej chałupki według Prawa Maydeburskiego pod zieloną rózgą\n"
            "obwoławszy oddali."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "87",
        "pagina": "fol. 41v",
        "data_rok": "1720",
        "osoby_i_podmioty": (
            "Paweł Zarzecki (pracowity, z Wyżnicy, opiekun); "
            "Marianna Opatowska (małoletnia córka Stanisława); "
            "Stanisław Opatowski (nieboszczyk); "
            "Benedykt Strzałkowski (sławetny, nabywca); "
            "Marianna Janczarkówna (żona Benedykta Strzałkowskiego); "
            "Michał Żmiendza (burmistrz); "
            "Jan Barankowicz (podwójci); "
            "Szymon Frankiewicz (ławnik); "
            "Kacper Frankiewicz (pisarz)"
        ),
        "kategoria": "Sprzedaż chałupy przy Bramie Krakowskiej",
        "opis_sprawy": "Akt z poniedziałku przed św. Michałem Archaniołem 1720 r.: pracowity Paweł Zarzecki z Wyżnicy, jako krewny i opiekun małoletniej Marianny Opatowskiej (córki nieboszczyka Stanisława Opatowskiego), w obecności tejże Marianny sprzedaje chałupę w mieście Kraśniku wedle bramy zwanej Krakowska sławetnemu Benedyktowi Strzałkowskiemu i Mariannie Janczarkównie małżonkom za 70 zł polskich (obecni burmistrz Michał Żmiendza, podwójci Jan Barankowicz, ławnik Szymon Frankiewicz, pisarz Kacper Frankiewicz oraz sługa miejski Szymon Mogielak).",
        "kwoty_i_podatki": "70 zł polskich po 30 gr (cena chałupy przy Bramie Krakowskiej)",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali et Scabinali Cras.\n"
            "Feria 2da ante Festum S. Michaelis Archangeli 1720.\n"
            "Przed tymże Urzędem y Aktami niniejszymi U.S.A. personaliter\n"
            "stanąwszy Pracowity Paweł Zarzecki Poddany z Wyżnicy Krewny\n"
            "bliski y Opiekun małoletniej Marianny Opatowskiej Córki pozostałej\n"
            "niegdy Nieboszczyka Stanisława Opatowskiego z Roli stanąwszy po-\n"
            "mieniony Paweł Zarzecki z przytomnością tejże Marianny Opatowskiej\n"
            "zdrowi będąc na ciele y umyśle nie przymuszeni ani żadnym błędem\n"
            "uwiedzeni ale iawnie iasnie dobrowolnie oboje jednostajnemi słowy\n"
            "zeznali y wyznali iż oni chałupę swoię własną nikomu nie zawie-\n"
            "dzioną ani żadnym długiem onerowaną pozostałą po Nieboszczyku\n"
            "Stanisławie Opatowskim pomienionej Mariannie po Rodzicach ich na-\n"
            "leżącą naturalnym sposobem leżącą w Mieście Kraśniku wedle Bramy na-\n"
            "zwanej Krakowska oni przedali dali darowali y resignowali P. Bene-\n"
            "dyktowi Strzałkowskiemu y Mariannie Janczarkównie Małżonkom y ich\n"
            "Sukcessorom za Summę Złotych Polskich Siedmdziesiąt monety y liczby\n"
            "w Koronie idącej w każdy złoty rachując po gr 30. gotowych y rzetelnie\n"
            "odliczonych pieniędzy z kosztami, oprócz Reparacyi w tej chałupie P.\n"
            "Baniej Różańcowej której reparacyi ieżeli będzie potrzeba aby Pan\n"
            "Strzałkowski odmieniej z bardziej zapłacił iako się sam dobrowolnie obli-\n"
            "gował za odebranych pieniędzy pomienieni przedawcy Kupców swo-\n"
            "ich y ich Sukcessorów kwitują y wolnych czynią dopuszczając onym\n"
            "realnej ex nunc Urzędowej Intromissyi na którą to Intromissyą de-\n"
            "putowani byli z Urzędu obojgo Kraśnickiego Sławetni Mężowie\n"
            "Michał Żmiendza Burmistrz, Jan Barankowicz Podwójci, Szymon Fran-\n"
            "kiewicz Ławnik K. Kacper Frankiewicz Pisarz, którzy poszedłszy do\n"
            "pomienionej chałupy według Prawa Maydeburskiego bez Szymona Mogie-\n"
            "laka Sługę miejskiego poszedłszy obwoławszy pod zieloną rózgą od-\n"
            "dali co iest do Akt niniejszych przyjęto y zapisano."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "88",
        "pagina": "fol. 42r",
        "data_rok": "1720 / 1722",
        "osoby_i_podmioty": (
            "Wójt i Wojciech Szukowski (w Ratuszu w 1722 r.)"
        ),
        "kategoria": "Dyspartyment podatkowy 1720 / Waga kotłów 1722",
        "opis_sprawy": "Dwa wpisy skarbowe z 1720 i 1722 r.: (1) dnia 28 października 1720 r. dyspartyment na ordynans Wielmożnego Dobrodzieja na Podkową do Zamościa (Miasto z Przedmieściami 130 przęseł = 260 zł, Stróża z Stołową 110 przęseł = 220 zł, Sulinów 85 przęseł = 170 zł, Ponikwy 31,5 przęseł = 63 zł, Wyżnica Budzyń i Suchynia 63,5 przęseł = 127 zł; suma klucza 420 przęseł = 840 zł oraz Wilkołaz 160 przęseł = 320 zł); (2) dnia 13 sierpnia 1722 r. ważenie kotłów gorzałczanych i z sumienia do Wilkołaza w Ratuszu Kraśnickim przy wójcie i Wojciechu Szukowskim z Sulinowa (kocioł piwny 138 f. - 9 f. brudu = 130 f., dwa kotły dobre 68 - 7 = 61 f., czapki 11 + 124 f., dwa kotły stare 56 - 5 f., rury z pokrywami 25 - 5 f.).",
        "kwoty_i_podatki": "260 zł (Kraśnik); 220 zł (Stróża); 170 zł (Sulinów); 63 zł (Ponikwy); 127 zł (Wyżnica/Budzyń/Suchynia); 840 zł (klucz); 320 zł (Wilkołaz); waga kotłów 1722: 138 f. kocioł piwny, 68 f. kotły dobre, 124 f. czapki, 56 f. kotły stare",
        "transkrypcja": (
            "Anno 1720 die 28. 8bris Dyspartyment Ordynansa\n"
            "Wielmożnego Imci Dobrodzieja na Podkową do Za-\n"
            "mościa Miasto z Przedmieściami Przęseł 130 złto: 260.\n"
            "Stróża y Stołowa Przęseł 110. złto: 220.\n"
            "Sulinów Przęseł 85. złto: 170.\n"
            "Ponikwy Przęseł 31 1/2 złto: 63.\n"
            "Wyżnica Budzyń y Suchynia Przęseł 63 1/2 złto: 127.\n"
            "[Summa] Klucza Przęseł 420. złto: 840.\n"
            "Wilkołaz Przęseł 160. złto: 320.\n"
            "Roku 1722. Dnia 13. Sierpnia Waga Kotłów Gorzałczanych y z Sumienia\n"
            "do Wilkołaza z arendy w Ratuszu Kraśnickim przy Wójcie y Wojciechu Szukow-\n"
            "skim z Sulinowa.\n"
            "Naprzód Kocioł Piwny ważył miedzi funtów 139 y pół funta na brud wytrącono\n"
            "funtów 9. Zostaje Kocioł Piwny [...] funtów 130 z obręczą żelazną.\n"
            "Kotłów dwa Gorzałczanych dobrych ważyły miedzi funtów 68. na brud wy-\n"
            "trącono z tych kotłów funtów 7. Czapek do tych kotłów dwie rur sześć\n"
            "ważyły miedzi funtów 91. na brud y cynę wytrącono funtów 124.\n"
            "Item Kotłów dwa starych ważyły miedzi funtów 56. te były opalone z brudu\n"
            "jednak nie ze wszystkiem za to wytrąciło się na brud funtów 5. Czapki y z Ru-\n"
            "rami ważyły miedzi funtów 25. na brud wytrącono y cynę funtów 5."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "89",
        "pagina": "fol. 42v",
        "data_rok": "1720",
        "osoby_i_podmioty": (
            "Józef Latoskowic (uczciwy, sprzedający); "
            "Matyjasz Małczyński (nieboszczyk, sąsiad); "
            "Mordko Moszkowic (niewierny, nabywca); "
            "Bracha Mordkowa (żona Mordka); "
            "Jan Barankowicz (burmistrz); "
            "Jan Grymuza (ławnik); "
            "Maciej Zagojski (ławnik); "
            "Kacper Frankiewicz (pisarz); "
            "Marianna Petrykowska (uczciwa, wdowa po Andrzeju Petrykowskim); "
            "Józef Gołdowski (opiekun)"
        ),
        "kategoria": "Sprzedaż chałupy za Bramą Lubelską / Zbycie chałupki",
        "opis_sprawy": "Dwa akty przed św. Katarzyną 1720 r.: (1) uczciwy Józef Latoskowic sprzedaje chałupę z ogródkiem na Podwalu za Bramą Lubelską (obok nieboszczyka Matyjasza Małczyńskiego) niewiernemu Mordkowi Moszkowicowi i żonie Brachy za 40 zł polskich (obecni burmistrz Jan Barankowicz, ławnicy Jan Grymuza i Maciej Zagojski, pisarz Kacper Frankiewicz); (2) uczciwa Marianna z Grymuziaków wdowa po Andrzeju Petrykowskim, z opiekunami Janem Grymuzą i Józefem Gołdowskim, sprzedaje opustoszałą chałupkę bez powały po mężu (dokończenie na fol. 43r).",
        "kwoty_i_podatki": "40 zł polskich po 30 gr (chałupa Józefa Latoskowica)",
        "transkrypcja": (
            "Actum Coram Offo. Advocatiali et Scabinali Crasnicen-\n"
            "si Feria 2da ante Festum S. Catharinae Virginis et Martyris 1720.\n"
            "Przed tymże Sądem y Aktami niniejszymi U.S.A. personali-\n"
            "ter stanąwszy Uczciwy Józef Latoskowic zdrowy będąc na ciele y\n"
            "umyśle nie przymuszony ani żadnym błędem uwiedziony ale ia-\n"
            "wnie iasnie dobrowolnie sam przez się zeznał y wyrzekliwe-\n"
            "mi słowy wyznał iż on chałupkę swoię własną y z ogródkiem ni-\n"
            "komu nie zawiedzioną ani żadnym długiem onerowaną za śmia-\n"
            "tkową pamięcią leżącą na Podwalu za Bramą Lu-\n"
            "belską między miedzami z jednej Nieboszczyka Czuty z drugiej St.\n"
            "Matyasza Małczyńskiego a szerzą y wzdłuż iako iest sobie dawno\n"
            "wymierzono On przedał dał darował y resignował Niewierne-\n"
            "mu Mordkowi y Brachy de gente Ołomieniej Małżonkom y ich\n"
            "Sukcessorom za Summę złto: Polskich 40 y szelągami rzetelnie od-\n"
            "liczonych pieniędzy których odebrania przedawca Kupców swoich\n"
            "y ich Sukcessorów kwituje y wolnych czyni nic sobie prawa ani wła-\n"
            "sności nie zostawując ale napomienionych Kupców swoich y ich Sukces-\n"
            "sorów wlewa dopuszczając onym ex nunc realnej Urzędowej Intromis-\n"
            "syi y spokojnej possessyi na którą to Intromissyą deputowani byli z Urzędu\n"
            "obojgo Kraśnickiego St. Mężowie Jan Barankowicz Burmistrz,\n"
            "Jan Grymuza Maciej Zagojski Ławnicy Kacper Frankiewicz Pisarz\n"
            "którzy poszedłszy do pomienionej chałupki według Prawa Maydeburskiego\n"
            "przez Szymona Mogielaka pod zieloną rózgą obwoławszy oddali.\n"
            "Sub Eodem Actu\n"
            "Przed Sądem niniejszym U.S.A. personaliter stanąwszy Uczci-\n"
            "wa Marianna de gente Grymuziaka niegdy Nieboszczyka Jędrze-\n"
            "ja Petrykowskiego pozostała Małżonka Wdowa z przytomnością\n"
            "St. Jana Grymuzy Ł.K. Józefa Gołdowskiego opiekunami do\n"
            "tego aktu uproszonemi którzy zdrowi będąc na ciele y umyśle nie\n"
            "przymuszeni ani żadnym błędem uwiedzeni ale iawnie iasnie do-\n"
            "browolnie wszyscy jednostajnemi głosy zeznali y wyznali iż oni\n"
            "chałupkę opustoszałą ścian samej bez powały y wierzchu z placem do tej"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "90",
        "pagina": "fol. 43r",
        "data_rok": "1720 / 1721",
        "osoby_i_podmioty": (
            "Andrzej Petrykowski (nieboszczyk); "
            "Dawid Laszkowic (niewierny, nabywca); "
            "Estera Laszkowicowa (żona Dawida); "
            "Michał Żmiendza (wójt/burmistrz); "
            "Jan Barankowicz (burmistrz); "
            "Jan Grymuza (ławnik); "
            "Maciej Zagojski (ławnik); "
            "Kacper Frankiewicz (pisarz); "
            "Lejba Herszkowic (niewierny, sprzedający); "
            "Hana Izraelówna (żona Lejby Herszkowica); "
            "Icko Cymbalik (niewierny, sąsiad); "
            "Samuel Kopłowic (niewierny, nabywca); "
            "Chaia Szlomówna (żona Samuela Kopłowica)"
        ),
        "kategoria": "Sprzedaż chałupy i placu w Rynku",
        "opis_sprawy": "Dokończenie sprzedaży opustoszałej chałupki po Andrzeju Petrykowskim niewiernemu Dawidowi Laszkowicowi i żonie Esterze za 20 zł polskich (obecni Michał Żmiendza, Jan Barankowicz burmistrz, Jan Grymuza i Maciej Zagojski ławnicy, Kacper Frankiewicz pisarz); poniżej akt z piątku po niedzieli Reminiscere 1721 r.: niewierny Lejba Herszkowic i Hana Izraelówna sprzedają plac leżący od Bramy Lubelskiej (między placem tegoż Lejby a placem Icka Cymbalińskiego, od ulicy do ulicy tylnej ze sklepem i kramnicą pod budynkiem) niewiernemu Samuelowi Kopłowicowi i Chai Szlomównie za 260 zł polskich (dokończenie na fol. 43v).",
        "kwoty_i_podatki": "20 zł polskich (chałupa po A. Petrykowskim); 260 zł polskich po 30 gr (plac i sklep w Rynku)",
        "transkrypcja": (
            "chałupki należącej pozostałą po Nieboszczyku Andrzeju Petry-\n"
            "kowskim oni przedali dali darowali y resignowali Niewier-\n"
            "nemu Dawidowi Laszkowicowi y Esterze Małżonkom y ich Sukcesso-\n"
            "rom za Summę Złto: Polskich 20. y szelągami gotowych y rzetel-\n"
            "nie odliczonych pieniędzy z których odebrania przedawca y o-\n"
            "sobnemi ich Sukcessorów kwitują y wolnych czynią nic sobie\n"
            "prawa ani własności nie zostawiając ale napomienionych Kup-\n"
            "ców swoich y ich Sukcessorów wlewają dopuszczając onym ex nunc\n"
            "realnej Urzędowej Intromissyi y spokojnej possessyi na którą to In-\n"
            "tromissyą deputowani byli Sławetni Mężowie Michał Żmiendza Jan Ba-\n"
            "rankowicz Burmistrz, Jan Grymuza Maciej Zagojski Ławni-\n"
            "cy Kacper Frankiewicz Pisarz którzy poszedłszy do pomienionej\n"
            "chałupki według Prawa Maydeburskiego pod zieloną rózgą przed\n"
            "Sługę miejskiego obwoławszy oddali co iest do Akt przyjęto y zapisano.\n"
            "Actum Coram Offo. Composito Cras. Feria 6ta post Dnicam Remini-\n"
            "scere proxima Anno 1721mo.\n"
            "Przed Urzędem y Aktami niniejszymi Wójtowskiemi y Radzie-\n"
            "ckiemi Kraśnickiemi personaliter stanąwszy Niewierni\n"
            "Lejba Herszkowic y Hana Izraelówna Małżonkowie Obywatele\n"
            "Kraśniccy zdrowi będąc na ciele y umyśle nie przymuszeni ani\n"
            "żadnym błędem uwiedzeni ale iawnie iasnie dobrowolnie\n"
            "Małżonek sam przez się Małżonka z przytomnością Małżonka\n"
            "swego iako opiekuna dożywotniego oboje zeznali y wyrzekliwe-\n"
            "mi słowy wyznali iż oni Plac leżący w Mieście Kraśniku od Bramy\n"
            "Lubelskiej między miedzami z jednej tegoż Lejby Herszkowica\n"
            "z drugiej Niewiernego Icka Cymbalińskiego podgraniczający się od Ulicy\n"
            "a kończący się do Ulicy tylnej tak iako zdawna iest wymierzony\n"
            "z Janem y sklepami dolnemi leżącemi pod budynkiem prze-\n"
            "dali tenże Lejba Herszkowic z Małżonką swoją Nie-\n"
            "wiernemu Samuelowi Kopłowicowi y Chai Szlomównie Małżon-\n"
            "kom y ich Sukcessorom za Summę złto: Polskich Dwieście Sześćdzie-\n"
            "siąt monety y liczby w Koronie idącej w każdy złoty rachując\n"
            "po gr 30. gotowych y rzetelnie odliczonych pieniędzy z których"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "91",
        "pagina": "fol. 43v",
        "data_rok": "1721",
        "osoby_i_podmioty": (
            "Wawrzyniec Pilaszkiewicz (burmistrz); "
            "Jan Barankowicz (podwójci); "
            "Kacper Frankiewicz (pisarz); "
            "Tomasz Żyrawski (uczciwy, szwagier); "
            "Andrzej Sadowski (szwagier); "
            "Icko Jarosławski (sąsiad, Żyd); "
            "Lejbuś Jakobowic (niewierny, nabywca); "
            "Hestera (żona Lejbusia); "
            "Matyjasz Zagojski (ławnik)"
        ),
        "kategoria": "Intromisja placu w Rynku / Sprzedaż placu narożnego",
        "opis_sprawy": "Dokończenie sprzedaży placu Samuelowi Kopłowicowi (obecni burmistrz Wawrzyniec Pilaszkiewicz, podwójci Jan Barankowicz, pisarz Kacper Frankiewicz); oraz akt z poniedziałku po niedzieli Laetare 1721 r.: Tomasz Żyrawski i Andrzej Sadowski szwagrowie sprzedają plac narożny w Rynku (między miedzami Żyda Icka Jarosławskiego a uliczką naprzeciw Ratusza) niewiernemu Lejbusiowi Jakobowicowi i żonie Hesterze za 85 zł polskich (obecni Jan Barankowicz podwójci, Matyjasz Zagojski ławnik, Kacper Frankiewicz pisarz).",
        "kwoty_i_podatki": "85 zł polskich po 30 gr (cena placu narożnego w Rynku)",
        "transkrypcja": (
            "odebranych y rzetelnie odliczonych pieniędzy pomieniony prze-\n"
            "dawca Kupców swoich kwituje y wolnych czyni nic sobie pra-\n"
            "wa ani własności do pomienionego Placu y Sklepami ani Suk-\n"
            "cessorom swoim nie zostawuje ale napomienionych Samuela y\n"
            "Chaię Małżonków y ich Sukcessorów wlewa dopuszczając onym\n"
            "ex nunc realnej Urzędowej Intromissyi y spokojnej possessyi\n"
            "na którą to Intromissyą deputowani byli z Urzędu obojgo\n"
            "Sławetni Mężowie Wawrzyniec Pilaszkiewicz Burmistrz,\n"
            "Jan Barankowicz Podwójci K. Kacper Frankiewicz Pisarz K.\n"
            "którzy poszedłszy do pomienionego Placu y Sklepami przez Szy-\n"
            "mona Mogielaka sługę miejskiego według Prawa May-\n"
            "deburskiego pod zieloną rózgą oddali. Submittując się też po-\n"
            "mienieni przedawcy Kupców swoich y ich Sukcessorów od wszel-\n"
            "kiej impetycyi różnych osób ieżeliby tego była potrzeba oswoba-\n"
            "dzać y uwalniać co iest do Akt niniejszych przyjęto y zapisano.\n"
            "Actum Coram Offo. Advocatiali Cras. Feria 2da post Dominicam\n"
            "Laetare proxima 1721.\n"
            "Przed Urzędem y Aktami niniejszymi U.S.A. personaliter\n"
            "stanąwszy Tomasz Żyrawski Andrzej Sadowski Szwagrowie\n"
            "zdrowi będąc na ciele y umyśle nie przymuszeni ani żadnym błędem\n"
            "uwiedzeni ale iawnie iasnie dobrowolnie oba jednostajnemi głosy\n"
            "zeznali y wyznali iż oni Plac leżący w Mieście Kraśniku w Rynku\n"
            "na rogu wedle miedze z jednej Icka Jarosławskiego z drugiej wedle\n"
            "ulicy leżącej między tym Placem y Ratuszem Miejskim z szerszą y\n"
            "wzdłuż iako iest Plac ten wymierzony ten Plac przedali Nie-\n"
            "wiernemu Lejbusiowi Jakobowicowi y Hesterze Małżonkom\n"
            "y ich Sukcessorom za Summę Złotych Polskich 85. w każdy złoty\n"
            "rachując po gr 30. gotowych y rzetelnie odliczonych pieniędzy z których\n"
            "odebrania pomienieni przedawcy Kupców swoich y ich Sukcesso-\n"
            "rów kwitują y wolnych czynią dopuszczając onym pomienionego Placu\n"
            "in instanti Urzędowej Intromissyi y spokojnej possessyi na którą to\n"
            "Intromissyą deputowani byli z Urzędu Wójtowskiego Sławetni Mężowie\n"
            "Jan Barankowicz Podwójci K. Matyasz Zagojski Ławnik K."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "92",
        "pagina": "fol. 44r",
        "data_rok": "1721",
        "osoby_i_podmioty": (
            "Tomasz Józef Zamoyski (ordynat); "
            "Bogusław Płazowski (pisarz prowentowy ordynacji); "
            "Andrzej Borysowski (stolnik parnawski, dzierżawca); "
            "Ludwika Zamoyska (pani ordynatowa, spłacająca długi); "
            "Tomasz Kopeć (uczciwy); "
            "Andrzej Petrykowski (uczciwy); "
            "Bartłomiej Wilkowski (właściciel Sulanka); "
            "Jan Onofrowicz (właściciel kamienicy Gołowej)"
        ),
        "kategoria": "Rejestr gruntów wykupionych przez Ordynację (cz. 1)",
        "opis_sprawy": "Dokończenie intromisji placu Lejbusia Jakobowica; poniżej wpis z 4 czerwca 1721 r. z woli ordynata Tomasza Józefa Zamoyskiego przed pisarzem prowentowym Bogusławem Płazowskim i dzierżawcą Andrzejem Borysowskim stolnikiem parnawskim: rejestr nieruchomości i długów miejskich wykupionych przez Jaśnie Wielmożną Panią Ludwikę Zamoyską (poz. 1: folwarek Tomasza Kopca za 1200 zł; poz. 2: ćwierć roli pustej Andrzeja Petrykowskiego za 60 zł; poz. 3: Sulanek Wilkowski z budynkami za 400 zł; poz. 4: kamienica Gołowa po Janie Onofrowiczu za 500 zł; ciąg dalszy na fol. 44v).",
        "kwoty_i_podatki": "1200 zł (folwarek Kopca); 60 zł (rola Petrykowskiego); 400 zł (Sulanek Wilkowski); 500 zł (kamienica Gołowa)",
        "transkrypcja": (
            "Kacper Frankiewicz Pisarz K. na ten czas Ławnik którzy do\n"
            "pomienionego Placu według Prawa Maydeburskiego poszedłszy\n"
            "przez Szymona Mogielaka Sługę miejskiego obwoławszy pomie-\n"
            "nionym Kupcom oddali co iest do Akt niniejszych przyjęto y zapisano.\n"
            "Działo się w Kraśniku Dnia Czwartego Czerwca Roku 1721.\n"
            "Z woli Jaśnie Wielmożnego Imci Pana Tomasza Zamoyskiego\n"
            "na Zamościu Ordynata Pana y Dobrodzieja Naszego przez Do-\n"
            "miesionego Imci Pana Bogusława Płazowskiego Pisarza Prowento-\n"
            "wego Ordynacyi Zamoyskiej przy przytomności Wielmożnego Imci\n"
            "Pana Andrzeja Borysowskiego Stolnika Parnawskiego Dzierżaw-\n"
            "cę ad praesens klucza Kraśnickiego Inwestygował Magistrat\n"
            "Kraśnicki z Księgach miejskich długu tych mieszczan y przed-\n"
            "mieszczan zaciągnionego S.P. u Jaśnie Wielmożnej Imci Paniey Lu-\n"
            "dwiki Zamoyskiej Pani Zakonu z której utracają S. Andrze-\n"
            "ia, który dług takowy pokazał się:\n"
            "1. Naprzód Folwareczek Uczciwego Tomasza Kopca na Przedmieściu Za-\n"
            "rzeczu leżący opadł w dług, iż Imość Panna Zamoyska kaza-\n"
            "ła przysiąc w Instancyi aby [...] z nich wydzierżała iż się\n"
            "dostała do dawnej possessyi Skupowała Grunta więc utargowawszy\n"
            "pomienionego Tomasza Kopca kupiła Sulanek z roli obrony nośnej\n"
            "z budynkami y z bronami za Summę złto: 1200.\n"
            "2. Uczciwy Andrzej Petrykowski tejże J.W. Paniey Zamoyskiej prze-\n"
            "dał ćwierć roli pustej niezacienionej bez budynków także w długu\n"
            "tegoż Sulanka leżący na tymże Przedmieściu za złto: 60.\n"
            "3. Sulanek Wilkowski kupiła J.W. Panna Zamoyska u Bartłomie-\n"
            "ja kilka stajów z Grabowną z budynkami y płotami żyjąca\n"
            "nami poznanemi z chałupą y stodołą nową teraz stodoły y płotów\n"
            "niemasz tylko chałupa sama pusta za sum. złto: 400.\n"
            "4. Kamienica Gołowa w Janie Onofrowiczu z długu pozostała\n"
            "Nieboszczyka od Arysty S.P. Michała Jarmielikowskiej Jmci Do-\n"
            "brodziejki złto: 500 ta Imość Dobrodziejka przedała Imci Paniej\n"
            "Zamoyskiej na ochronę kamienicy, ta kamienica potrzebuje wielkiej\n"
            "Reparacyi Supra dług z zaciągnionym sposobem od Ludzi ni-\n"
            "żej wyrażonych."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "93",
        "pagina": "fol. 44v",
        "data_rok": "1721",
        "osoby_i_podmioty": (
            "Wojciech Grzymałowski (nieboszczyk); "
            "Adam Potokowicz (wójt); "
            "Jan Maronczyk (nieboszczyk); "
            "Jan Barankowicz (mieszczanin); "
            "Kazimierz Młynarczyk (nieboszczyk); "
            "Sobek Gieło (nieboszczyk); "
            "Andrzej Tokarz (mieszczanin); "
            "Andrzej Kudzik (mieszczanin); "
            "Matyjasz Kudzik (mieszczanin); "
            "Jan Kudzik (mieszczanin); "
            "Szymon Madejczyk (nieboszczyk); "
            "Matyjasz Piszczoła (nieboszczyk)"
        ),
        "kategoria": "Rejestr gruntów wykupionych przez Ordynację (cz. 2)",
        "opis_sprawy": "Dokończenie rejestru długów i gruntów wykupionych przez Panią Ludwikę Zamoyską (poz. 5–15): Wojciech Grzymałowski 250 zł, Adam Potokowicz 250 zł, Jan Maronczyk 250 zł, Jan Barankowicz 250 zł, Kazimierz Młynarczyk 100 zł, Sobek Gieło 100 zł (z dodatkowymi 50 + 10 zł), Andrzej Tokarz 120 zł, Andrzej Kudzik 50 zł, Matyjasz Kudzik 50 zł, Jan Kudzik 50 zł, Szymon Madejczyk 50 zł, Matyjasz Piszczoła 200 zł (razem opisane na skanie #92–#93).",
        "kwoty_i_podatki": "250 zł (Grzymałowski); 250 zł (Potokowicz); 250 zł (Maronczyk); 250 zł (Barankowicz); 100 zł (Młynarczyk); 100 zł (Gieło); 120 zł (A. Tokarz); 50 zł (A. Kudzik); 50 zł (M. Kudzik); 50 zł (J. Kudzik); 50 zł (Sz. Madejczyk); 200 zł (M. Piszczoła)",
        "transkrypcja": (
            "4. Nieboszczyk Wojciech Grzymałowski zaciągnął podzastawnym sposobem\n"
            "u J.W. Paniej Zamoyskiej długu złto: 250. w tym długu puścił\n"
            "Nieboszczyk ćwierć roli pustej bez budynków na Przedmieściu Górach.\n"
            "5. Adam Potokowicz zaciągnął długu podzastawnym sposobem złto: 250.\n"
            "w tym puścił chałupę z Ogrodem na Przedmieściu Podlesiu.\n"
            "6. Nieboszczyk Jan Maronczyk zaciągnął długu złto: 250.\n"
            "w tym puścił chałupę stodołę y Ogrodem tylko Ogród pusty leży\n"
            "chałupę y stodołę rozebrali.\n"
            "7. Jan Barankowicz tenże zaciągnął także długu złto: 250.\n"
            "ten winien ten dług.\n"
            "8. Nieboszczyk Kazimierz Młynarczyk zaciągnął długu złto: 100.\n"
            "Ten puścił ćwierć roli pustą bez budynków na Podlesiu.\n"
            "9. Nieboszczyk Sobek Gieło zaciągnął długu złto: 100.\n"
            "Ten dał na podług pierwszej gotowych zł. za krowę zł. 50.\n"
            "nie przymięty zł. 10. Niwkę roli z chałupą y stodołą tę chałupę\n"
            "y stodołę rozebrali tylko niwka pusta także ćwierć roli sami\n"
            "wzięli pusty na Przedmieściu Podlesiu.\n"
            "10. Andrzej Tokarz zaciągnął długu podzastawnym sposobem złto: 120.\n"
            "Ten płaci prowizyją.\n"
            "11. Andrzej Kudzik zaciągnął takim sposobem długu złto: 50.\n"
            "Ten płaci prowizyją.\n"
            "12. Matyjasz Kudzik zaciągnął długu złto: 50.\n"
            "13. Jan Kudzik zaciągnął długu złto: 50.\n"
            "14. Nieboszczyk Szymon Madejczyk zaciągnął długu złto: 50.\n"
            "Na Kierunek Gadia do Pana Podlesnej robił potym Dobrodzieja.\n"
            "15. Nieboszczyk Matyjasz Piszczoła do Panny Zamoyskiej stodołę y\n"
            "z plewami y Ogrodem ta spalono tylko Ogródek pusty złto: 200."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "94",
        "pagina": "fol. 45r",
        "data_rok": "1721",
        "osoby_i_podmioty": (
            "Adam Wilczyński (wójt kraśnicki); "
            "Michał Żmiendza (burmistrz); "
            "Matyjasz Zagojski (burmistrz); "
            "Wawrzyniec Pilaszkiewicz (burmistrz); "
            "Kazimierz Solecki (burmistrz); "
            "Jan Barankowicz (podwójci); "
            "Jan Grymuza (ławnik); "
            "Andrzej Zagojski (ławnik); "
            "Kacper Frankiewicz (pisarz); "
            "Szymon Piotrowczyk (uczciwy, mąż Zofii); "
            "Zofia Piotrowczykowa (żona Szymona); "
            "Matyjasz Równy (zięć Szymona Piotrowczyka); "
            "Eliasz Moszkowic (niewierny, arendarz stróski)"
        ),
        "kategoria": "Darowizna zięciowi / Konsens na plac pod synagogą",
        "opis_sprawy": "Dwa akty z czerwca 1721 r.: (1) dnia 10 czerwca 1721 r. przy wójcie Adamie Wilczyńskim i całym Magistracie (burmistrzowie Michał Żmiendza, Matyjasz Zagojski, Wawrzyniec Pilaszkiewicz, Kazimierz Solecki; podwójci Jan Barankowicz; ławnicy Jan Grymuza, Andrzej Zagojski; pisarz Kacper Frankiewicz) Szymon Piotrowczyk z żoną Zofią darują ogród z sadem zięciowi Matyjaszowi Równemu za dożywotnią opiekę; (2) przed Zielonymi Świątkami 1721 r. prezentacja konsensu ordynata Tomasza Józefa Zamoyskiego dla arendarza stróskiego Eliasza Moszkowica na plac Żmiendzowski przy Bramie Lubelskiej oraz plac Turowski pod warunkiem murowania (dokończenie na fol. 45v).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "Działo się dnia 10 Miesiąca Czerwca Roku 1721. przy przytomności St.\n"
            "Pana Adama Wilczyńskiego Wójta Kraś. Michała Żmiendzy, Matyasza Za-\n"
            "gojskiego, Wawrzyńca Pilaszkiewicza, Kazimierza Soleckiego Burmistrzów K. Ja-\n"
            "na Barankowicza Podwójciego Jana Grymuzy Andrzeja Zagojskiego Ławników\n"
            "Kacpra Frankiewicza Pisarza natenczas Kraśnickiego.\n"
            "Przed tymże Sądem obojgiem Kraśnickim personaliter stanąwszy Uczciwy Szymon Pio-\n"
            "trowczyk z przytomnością Zofiej Małżonki swoiej zdrowi będąc\n"
            "na ciele y umyśle nie przymuszeni ani żadnym błędem uwiedzeni ale iawnie\n"
            "zeznali iż oni Ogród swój własny w Rynku Podleskim leżący antiquitus nazwany\n"
            "Życiowy z sadem na tymże Ogrodzie będącym darowali zięciowi swemu Matyjaszowi\n"
            "Równemu y Dzieciom ich z Szymonową córką zrodzonym w opiekę\n"
            "dożywotnią ażeby ich na starość utrzymywał, także z ogrodem warzywnym leżącym\n"
            "na wygonie publicznym powyżej stodoły obojga małżonków, na którą to Intromis-\n"
            "syą deputowani byli z Urzędu Sławetni Mężowie Jan Grymuza Maciej Zagojski Ław-\n"
            "nicy, Jan Barankowicz Podwójci którzy według Prawa Maydeburskiego bez Szy-\n"
            "mona Mogielaka Sługę miejskiego pod zieloną rózgą oddali co iest zapisano.\n"
            "Actum Coram Officio Composito Crasnicensi Feria 2da ante Festum Sol-\n"
            "lennia Pentecostes proxima Anno Domini 1721.\n"
            "Przed tymże Sądem y Aktami niniejszymi personaliter stanąwszy Niewierny\n"
            "Eliasz Moszkowic Arendarz Stróski prezentował Consens Autentyczny od\n"
            "Jaśnie Wielmożnego Imci Pana Thomasza Józefa Zamoyskiego na Zamościu\n"
            "Ordynata Pana y Dobrodzieja naszego na Plac nazwany Żmiendzowski leżący\n"
            "w Mieście Kraśniku przy Bramie Lubelskiej z którego wyż opisanego Placu\n"
            "pierwej u Sukcessorów Żmiendzowskich tego Placu iest według łokci dwudziestu\n"
            "i trzech z długości, na który to Plac nierazony Domu należytego\n"
            "wybudować y postawić, więc za tym Consensem Sąd przytomnego\n"
            "Dobrodzieja naszego przychylił się aby przy przytomności Imci Pana Samuela\n"
            "Wierzbowskiego natenczas Ekonoma całej Ordynacyi Zamoyskiej y za\n"
            "rozkazaniem Wielmożnego Imci Pana Andrzeja Borysowskiego Stolnika Par-\n"
            "nawskiego Dzierżawcy Klucza Kraśnickiego Plac należyty zostawiony był\n"
            "do porządku. Który to Plac przychyliwszy się do dyspozycyi Wielmożnego\n"
            "Pana Dobrodzieja naszego zezwolił na wybudowanie Domu murowanego\n"
            "tak iż ten Plac Turowski leżący przy tym Placu..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "95",
        "pagina": "fol. 45v",
        "data_rok": "1721",
        "osoby_i_podmioty": (
            "Eliasz Moszkowic (nabywca placu); "
            "Borusz Gerszkowic (niewierny, nabywca); "
            "Szyfra Majerówna (żona Borusza); "
            "Tomasz Pilaszkiewicz (kowal, sąsiad); "
            "Samuel Wierzbowski (ekonom ordynacji); "
            "Adam Wilczyński (wójt kraśnicki); "
            "Kazimierz Solecki (burmistrz); "
            "Jan Barankowicz (podwójci); "
            "Jan Grymuza (ławnik); "
            "Kacper Frankiewicz (pisarz)"
        ),
        "kategoria": "Konsens ordynata na pusty plac pod murem",
        "opis_sprawy": "Dokończenie wpisu dla Eliasza Moszkowica; poniżej akt z piątku przed św. Małgorzatą 1721 r.: niewierny Borusz Gerszkowic z żoną Szyfrą Majerówną prezentuje konsens ordynata Tomasza Józefa Zamoyskiego i ekonoma Samuela Wierzbowskiego na pusty plac zwany Krawcowski w Rynku (między domem Tomasza Pilaszkiewicza kowala a ścieżką pod murem kościoła) i zostaje wprowadzony w posiadanie przez wójta Adama Wilczyńskiego, burmistrza Kazimierza Soleckiego, podwójciego Jana Barankowicza, ławnika Jana Grymuzę i pisarza Kacpra Frankiewicza.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "z drugiej strony ten Plac powinien zająć ten kto będzie należało do\n"
            "Sukcessorów z Łaski Wielmożnego Imci Pana Dobrodzieja naszego\n"
            "który Plac z Domem należytym mocen będzie tenże Eliasz Moszkowic\n"
            "z Sukcessorami swemi iako swego własnego zażywać przedać dać darować\n"
            "y na swój pożytek własny iaki będzie rozumiał najlepszy obrócić co iest\n"
            "do Akt niniejszych przyjęto y zapisano.\n"
            "Actum Coram Officio Composito Crasnicensi Feria Sexta ante\n"
            "Festum Sanctae Margarithae Virginis et Martyris Anno 1721.\n"
            "Przed tymże Sądem y Aktami niniejszymi Wójtowskiemi y Radzie-\n"
            "ckiemi Obojga Kraśnickiego personaliter stanąwszy Niewierny Borusz\n"
            "Gerszkowic z przytomnością swojej Szyfry Małżonki swojej prezentował\n"
            "Consens Autentyczny od Jaśnie Wielmożnego Imci Pana Thomasza\n"
            "Józefa Zamoyskiego na Zamościu Ordynata Pana y Dobrodzieja naszego\n"
            "na Plac pusty nazwany Krawcowski w Rynku leżący wedle miedzy z Domu\n"
            "Tomasza Pilaszkiewicza Kowala zaś z drugiej strony ścieżki idącej od Ratusza\n"
            "do Furtki leżący pod murem tak łokci w szerzą y wzdłuż iako y inny\n"
            "Plac iest wymierzony. Także drugi Consens pokazał pomieniony Borusz\n"
            "Gerszkowic na tenże Plac Krawcowski od Wielmożnego Imci Pana Sa-\n"
            "muela Wierzbowskiego Ekonoma Całej Ordynacyi Zamoyskiej które Urząd\n"
            "iako Wójtowski tudzież y Radziecki czyniąc zadosyć Konsensom tak\n"
            "Jaśnie Wielmożnego Imci Dobrodzieja Naszego iako y Wielmożnego\n"
            "Imci Pana Ekonoma poszedłszy do pomienionego Placu Sławetni Mę-\n"
            "żowie Adam Wilczyński Wójt Kraśnicki, Kazimierz Solecki Burmistrz\n"
            "K. Jan Barankowicz Podwójci, Jan Grymuza Ławnik Kacper Frankiewicz\n"
            "Pisarz którzy według Prawa Maydeburskiego temuż Niewiernemu Boru-\n"
            "szowi Gerszkowicowi y Szyfrze Małżonkom oddali którego to Placu mo-\n"
            "cni będą zażywać iako swego własnego y Sukcessorowie ich za pienią-\n"
            "dze za ten Plac powinny będą ciż Borusz y Szyfra Kościołowi Lubel-\n"
            "skiemu powinną ieżeli by temu będą należeć iednak za Konsensem\n"
            "J.W. Imci Dobrodzieja Naszego co iest do Akt zapisano."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "96",
        "pagina": "fol. 46r",
        "data_rok": "1722",
        "osoby_i_podmioty": (
            "Paweł Kudrel (uczciwy, sprzedający); "
            "Stanisław Szafranek (nieboszczyk, sąsiad); "
            "Józef Pazdzik (uczciwy, sąsiad i nabywca); "
            "Katarzyna Pazdzikowa (żona Józefa Pazdzika); "
            "Jakub Dałaj (niewierny, wierzyciel 26 zł); "
            "Jan Kudrelik (brat Pawła); "
            "Sebastian Kudrelik (brat Pawła); "
            "Kazimierz Solecki (burmistrz); "
            "Jan Grymuza (ławnik); "
            "Stanisław Biegaj (ławnik); "
            "Łukasz Wójcik (ławnik); "
            "Kacper Frankiewicz (pisarz)"
        ),
        "kategoria": "Sprzedaż ćwierci roli na Zarzeczu",
        "opis_sprawy": "Akt z środy przed św. Wojciechem 1722 r.: uczciwy Paweł Kudrel sprzedaje ćwierć roli po rodzicach na Przedmieściu Zarzeczu (między miedzami nieboszczyka Stanisława Szafranka a Józefa Pazdzika, od rzeki do granic Popkowskich) Józefowi Pazdzikowi i Katarzynie żonie jego za 60 zł polskich (z podziałem: 26 zł na dług Żyda Jakuba Dałaja, 24 zł dla braci Jana i Pawła po 12 zł, 10 zł dla brata Sebastiana Kudrelika); obecni burmistrz Kazimierz Solecki, ławnicy Jan Grymuza, Stanisław Biegaj, Łukasz Wójcik i pisarz Kacper Frankiewicz.",
        "kwoty_i_podatki": "60 zł polskich po 30 gr (cena ćwierci roli: 26 zł dla Dałaja, 24 zł dla Jana i Pawła, 10 zł dla Sebastiana)",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali et Scabinali Crasnicen-\n"
            "si Feria 4ta ante Festum S. Adalberti Episcopi et Martyris pro-\n"
            "xima Anno Domini 1722.\n"
            "Przed Urzędem y Aktami niniejszymi U.S.A. personaliter staną-\n"
            "wszy Uczciwy Paweł Kudrel zdrowy będąc na ciele y umyśle nie przymu-\n"
            "szony ani żadnym błędem uwiedziony ale iawnie iasnie dobrowolnie sam\n"
            "przez się zeznał y wyrzekliwemi słowy wyznał iż on ćwierć roli po-\n"
            "zostałej po Nieboszczykach Rodzicach swoich nikomu nie zawiedzionej le-\n"
            "żącej na Przedmieściu Zarzeczu między miedzami z jednej miedzą Nie-\n"
            "boszczyka Stanisława Szafranka z drugiej miedzą Uczciwego Józefa\n"
            "Pazdzika podgraniczającą się od rzeki y Gościńca wedle Przedmieścia na\n"
            "Zarzeczu a kończy się do Granic Popkowskich tak iako zdawna iest w so-\n"
            "bie wymierzona tę ćwierć roli przedał dał darował y wiecznemi czasy\n"
            "resignował Uczciwemu Józefowi Pazdzikowi y Katarzynie Małżonkom\n"
            "y ich Sukcessorom za Summę złto: Polskich Sześćdziesiąt monety y licz-\n"
            "by w Koronie idącej w każdy złoty rachując po gr 30. gotowych y rzetelnie\n"
            "odliczonych pieniędzy z których pieniędzy dał na dług Niewiernemu Ja-\n"
            "kubowi Dałajowi złto: 26. na Jana Kudrelika Brata rodzonego starszego\n"
            "Pawła Kudrelika zaś złto: 24 zostają przy Pawle Kudreliku złto: 12.\n"
            "onemu samemu drugie złto: 12 zostają przy Pawle Kudreliku na Se-\n"
            "bastiana Kudrelika któremu będzie powinien oddać iak się powróci na\n"
            "mieszkanie do Kraśnika złto: 10. z których rzetelnie odliczonych pie-\n"
            "niędzy pomienionego Józefa Pazdzika y Katarzynę Małżonków y ich\n"
            "Sukcessorów kwituje y wolnych czyni nic sobie prawa ani własności\n"
            "nie zostawując ale na Kupców swoich y ich Sukcessorów wlewa dopusz-\n"
            "czając im ex nunc realnej Urzędowej Intromissyi na którą to Intromissyą\n"
            "byli deputowani z Urzędu obojgo Kraśnickiego Sławetni Mężowie Kazi-\n"
            "mierz Solecki Burmistrz K. Jan Grymuza Ławnik z Przedmieścia Uczci-\n"
            "wi Stanisław Biegaj Łukasz Wójcik Kacper Frankiewicz Pisarz K. którzy po-\n"
            "szedłszy do pomienionej ćwierci roli przez Szymona Mogielaka pod zie-\n"
            "loną rózgą obwoławszy oddali co iest do Akt niniejszych zapisano."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "97",
        "pagina": "fol. 46v",
        "data_rok": "1722",
        "osoby_i_podmioty": (
            "Paweł Mazurek (uczciwy, mąż Zofii); "
            "Zofia Kłopotkówna (żona Pawła Mazurka); "
            "Jan Kozak (nieboszczyk, sąsiad); "
            "Augustyn Kłopotek (sąsiad); "
            "Adam Wilczyński (wójt kraśnicki, nabywca); "
            "Marianna Bęczkowska (żona Adama Wilczyńskiego); "
            "Wawrzyniec Pilaszkiewicz (burmistrz); "
            "Jan Grymuza (ławnik); "
            "Kacper Antoni Frankiewicz (pisarz); "
            "Katarzyna Tokarzówna (wdowa po Stanisławie Tokarzu); "
            "Ewa Tokarzówna (siostra Katarzyny); "
            "Stanisław Tokarz (nieboszczyk)"
        ),
        "kategoria": "Sprzedaż chałupy i roli na Podlesiu",
        "opis_sprawy": "Dwa akty z 1722 r.: (1) w poniedziałek po Wniebowstąpieniu 1722 r. Paweł Mazurek i Zofia z Kłopotków sprzedają chałupę z ćwiercią roli na Przedmieściu Podlesiu (między miedzami nieboszczyka Jana Kozaka i Augustyna Kłopotka, do granic Trzcińskich) wójtowi kraśnickiemu Adamowi Wilczyńskiemu i Mariannie żonie jego za 60 zł polskich (obecni burmistrz Wawrzyniec Pilaszkiewicz, ławnik Jan Grymuza, pisarz Kacper Antoni Frankiewicz); (2) w czwartek przed św. Trójcą 1722 r. Katarzyna i Ewa Tokarzówny (po ojcu Stanisławie Tokarzu) rozpoczynają akt sprzedaży ćwierci roli na Podlesiu wójtowi Adamowi Wilczyńskiemu (dokończenie na fol. 47r).",
        "kwoty_i_podatki": "60 zł polskich po 30 gr (chałupa i ćwierć roli Mazurków)",
        "transkrypcja": (
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria\n"
            "2da post Festum Ascensionis Dni Jesu Christi proxima Anno Dni 1722.\n"
            "Przed Sądem y Aktami niniejszymi U.S.A. personaliter stanąwszy Uczciwi\n"
            "Paweł Mazurek y Zofia Kłopotkówna Małżonkowie zdrowi będąc na ciele y umyśle\n"
            "nie przymuszeni ani żadnym błędem uwiedzeni ale iawnie iasnie dobrowolnie Mał-\n"
            "żonek sam przez się małżonka zaś z przytomnością małżonka swego iako opiekuna\n"
            "dożywotniego oboje zeznali y wyrzekliwemi słowy wyznali iż oni chałupę z ogrodem\n"
            "swą y ćwierć roli nikomu nie zawiedzionej leżącej na Przedmieściu Podlesiu między mie-\n"
            "dzami z jednej Nieboszczyka Jana Kozaka z drugiej strony Augustyna Kłopotka podgranicza-\n"
            "jąc się od wygonu z drogi leżącej y nazywającej Podlesiem a kończąc do Granic Trzcińskich\n"
            "tę chałupę y ćwierć roli przedali dali darowali y wiecznemi czasy resignowali\n"
            "Sławetnemu Adamowi Wilczyńskiemu natenczas Wójtowi Kraśnickiemu y Mariannie Żonie\n"
            "Małżonkom y ich Sukcessorom za Summę Złto: Polskich 60. monety y liczby\n"
            "w Koronie idącej w każdy złoty rachując po gr 30. gotowych y rzetelnie odliczonych pie-\n"
            "niędzy z których odebranych pieniędzy pomienieni przedawcy Paweł y Zofia Małżon-\n"
            "kowie pomienionych Matyasza y Marianny [Adama i Marianny] Kupców swoich y ich Sukcessorów wie-\n"
            "cznemi czasy kwitują y wolnych czynią nic sobie prawa ani własności y Suk-\n"
            "cessorom swoim nie zostawują ale na Kupców swoich y ich Sukcessorów wlewają\n"
            "dopuszczając onym realnej Urzędowej Intromissyi y spokojnej possessyi\n"
            "na którą to Intromissyą deputowani byli z Urzędu Sławetni Mężowie Wawrzyniec\n"
            "Pilaszkiewicz Burmistrz K. Jan Grymuza Ł.K. Kacper Antoni Frankiewicz\n"
            "Pisarz K. którzy poszedłszy do pomienionej chałupy y ćwierci roli przez Szy-\n"
            "mona Mogielaka Sługę miejskiego pod zieloną rózgą obwoławszy według\n"
            "Prawa Maydeburskiego pod zieloną rózgą oddali co iest do Akt niniejszych\n"
            "przyjęto y zapisano.\n"
            "Actum Coram Officio Composito Crasnicensi Feria Quinta\n"
            "ante Festum Sanctissimae Trinitatis proxima Anno 1722.\n"
            "Przed tymże Urzędem tak Wójtowskim tudzież y Radzieckim przy-\n"
            "szedłszy Kraśnickim personaliter stanąwszy Uczciwe Katarzyna y\n"
            "Ewa Tokarzówny po Córce niegdy Nieboszczyka Stanisława Tokar-\n"
            "skiego Córki zdrowe będąc na ciele y umyśle nie przymuszone ani\n"
            "żadnym błędem uwiedzione ale iawnie iasnie dobrowolnie\n"
            "zeznali y wyrzekliwemi słowy wyznali iż oni ćwierć roli swo-\n"
            "ję własną onym naturalnym sposobem po Rodzicach należącą"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "98",
        "pagina": "fol. 47r",
        "data_rok": "1722",
        "osoby_i_podmioty": (
            "Katarzyna Tokarzówna (sprzedająca); "
            "Ewa Tokarzówna (sprzedająca); "
            "Adam Wilczyński (sławetny, wójt kraśnicki, nabywca); "
            "Marianna Bęczkowska (żona Adama Wilczyńskiego); "
            "Jan Barankowicz (prezydent / podwójci); "
            "Wawrzyniec Pilaszkiewicz (burmistrz); "
            "Kazimierz Solecki (burmistrz); "
            "Szymon Frankiewicz (ławnik); "
            "Kacper Frankiewicz (pisarz)"
        ),
        "kategoria": "Sprzedaż ćwierci roli na Podlesiu",
        "opis_sprawy": "Dokończenie sprzedaży ćwierci roli na Przedmieściu Podlesiu przez Katarzynę i Ewę Tokarzówny (między miedzami Nowaka a ćwiercią Brzezińską, do granic Trzcińskich) wójtowi kraśnickiemu Adamowi Wilczyńskiemu i Mariannie Bęczkowskiej małżonkom za 60 zł polskich (obecni Jan Barankowicz prezydent, Wawrzyniec Pilaszkiewicz, Kazimierz Solecki burmistrzowie, Szymon Frankiewicz ławnik, Kacper Frankiewicz pisarz oraz sługa miejski Szymon Mogielak).",
        "kwoty_i_podatki": "60 zł polskich po 30 gr (ćwierć roli Tokarzówien)",
        "transkrypcja": (
            "leżącej na Przedmieściu Podlesiu między miedzami z jednej\n"
            "miedzą Nowego Nowaka z drugiej strony miedzą ćwierci Brze-\n"
            "zińskiej poczynającą się od Błonia a kończącą do Granic\n"
            "Trzcińskich wedle miedz z dawna y tak iaka iest ćwierć w sobie\n"
            "mierzoną tę ćwierć roli pomienione Tokarzówny Siostry rodzone\n"
            "przedały dały darowały y resignowały Sławetnemu Panu A-\n"
            "damowi Wilczyńskiemu Wójtowi na ten czas Kraśnickie-\n"
            "mu y Mariannie Bęczkowskiej Małżonkom y ich Sukces-\n"
            "sorom za Summę Złotych Polskich Sześćdziesiąt monety\n"
            "y liczby w Koronie idącej w każdy złoty rachując po gr 30.\n"
            "gotowych odebranych y rzetelnie odliczonych pieniędzy\n"
            "z których odebrania y rzetelnego odliczenia pomienione\n"
            "przedawczynie Katarzyna y Ewa Tokarzówny Siostry rodzo-\n"
            "ne stornę Pana Adama Wilczyńskiego y Mariannę Bęczkowską\n"
            "Małżonków y ich Sukcessorów kwitują y wolnych czynią\n"
            "nic sobie prawa ani własności y Sukcessorom swoim do\n"
            "pomienionej ćwierci roli nie zostawując ale na Kupców swo-\n"
            "ich y ich Sukcessorów wlewają dopuszczając onym realnej\n"
            "Urzędowej Intromissyi y spokojnej possessyi na którą to In-\n"
            "tromissyą condescendowali z Urzędu obojnego Sławetni Mężo-\n"
            "wie Jan Barankowicz Prezydent, Wawrzyniec Pilaszkie-\n"
            "wicz Kazimierz Solecki Burmistrzowie, Jan Barankowicz\n"
            "Podwójci, Szymon Frankiewicz Ławnik, Kacper Frankiewicz\n"
            "Pisarz którzy poszedłszy do pomienionej ćwierci roli według\n"
            "Prawa Maydeburskiego bez Szymona Mogielaka Sługę\n"
            "Miejskiego pod zieloną rózgą obwoławszy podzieloną rzecz Panu\n"
            "Adamowi Wilczyńskiemu oddali co iest do Akt niniejszych za-\n"
            "pisano."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "99",
        "pagina": "fol. 47v",
        "data_rok": "1722",
        "osoby_i_podmioty": (
            "Marcin Grzymała (nieboszczyk); "
            "Katarzyna Tokarzówna (małżonka Marcina Grzymały); "
            "Adam Wilczyński (wójt, nabywca); "
            "Marianna Wilczyńska (żona Adama); "
            "Jan Barankowicz (stary podwójci); "
            "Ubaldy Jaroszkovic (nieboszczyk, sąsiad); "
            "Hajzyk Szewc (niewierny, sąsiad); "
            "Pinkus Dawidowic (niewierny, nabywca domu); "
            "Kazimierz Solecki (burmistrz); "
            "Jan Grymuza (ławnik); "
            "Szymon Frankiewicz (ławnik); "
            "Kacper Frankiewicz (pisarz)"
        ),
        "kategoria": "Sprzedaż chałupy / Sprzedaż domu w Rynku",
        "opis_sprawy": "Dwa akty z 1722 r.: (1) zapis potwierdzający wcześniejszą sprzedaż chałupy przez nieboszczyka Marcina Grzymałę i Katarzynę Tokarzównę wójtowi Adamowi i Mariannie Wilczyńskim za 40 zł; (2) w piątek po św. Annie 1722 r. sławetny Jan Barankowicz stary podwójci kraśnicki sprzedaje opustoszały dom swój w Rynku (między domem nieboszczyka Ubaldego Jaroszkovica / Hajzyka Szewca a placem Pinkusa Dawidowica) niewiernemu Pinkusowi Dawidowicowi za sumę 460 zł polskich (obecni burmistrz Kazimierz Solecki, ławnicy Jan Grymuza i Szymon Frankiewicz, pisarz Kacper Frankiewicz).",
        "kwoty_i_podatki": "40 zł polskich (chałupa M. Grzymały); 460 zł polskich po 30 gr (dom J. Barankowicza w Rynku)",
        "transkrypcja": (
            "Item iest na tej ćwierci chałupa którą pobudował Niebosz-\n"
            "czyk Marcin Grzymała z Katarzyną Tokarzówną z Małżonką\n"
            "swoją te chałupę iako swoię własną Nieboszczyk Marcin\n"
            "Grzymała z Katarzyną Tokarzówną z Małżonką przed lat kilku\n"
            "przedali y resignowali Sławetnemu Panu Adamowi y Mari-\n"
            "annie Wilczyńskim Małżonkom y ich Sukcessorom za Summę\n"
            "złotych Polskich czterdzieści gotowych pieniędzy co iest zapisano.\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasni-\n"
            "censi Feria 6ta post Festum S. Annae prox. 1722 Ao.\n"
            "Przed tymże Urzędem y Aktami niniejszymi U.S.A. personaliter stanąwszy\n"
            "Sławetny Jan Barankowicz Stary Podwójci K. zdrowy będąc na ciele y umyśle\n"
            "nie przymuszony ani żadnym błędem uwiedziony ale iawnie iasnie dobrowolnie\n"
            "zeznał y wyrzekliwemi słowy wyznał, iż on Dom swój własny nikomu nie za-\n"
            "wiedziony opustoszały leżący w Rynku Kraśniku między miedzami z jednej mie-\n"
            "dzą Nieboszczyka Ubaldego Jaroszkowica a teraz Niewiernego Hajzy-\n"
            "ka Szewca z drugiej miedzą Placu Bełżyckiego a teraz Pinkusa Dawidowica\n"
            "ta szerza y wzdłuż zaś iako iest w sobie Plac wymierzony tenże Dom Sławetny\n"
            "Jan Barankowicz Niewiernemu Pinkusowi Dawidowicowi przedał dał darował\n"
            "za Summę Złto: Polskich Czterysta y sześćdziesiąt monety y liczby w Koronie idącej w\n"
            "każdy złoty rachując po gr 30. gotowych y rzetelnie odliczonych pieniędzy z któ-\n"
            "rych odebranych pieniędzy Sławetny Jan Barankowicz z Synami swoimi Janem\n"
            "y Kazimierzem Barankowiczami Niewiernego Pinkusa Dawidowica Kupca swe-\n"
            "go y Sukcessorów iego kwitują nic sobie prawa ani własności do pomienionego\n"
            "Domu y z placem nie zostawując ale na pomienionego Pinkusa Dawidowica y\n"
            "Sukcessorów iego prawo swoje wlewają dopuszczając onym ex nunc w tenże\n"
            "Dom y plac realnej Urzędowej Intromissyi y spokojnej possessyi na którą to In-\n"
            "tromissyą deputowani byli z Urzędu obojgo Sławetni Mężowie burmistrze Pi-\n"
            "laszkiewicz, Kazimierz Solecki Burmistrz natenczas Kraśnicki Jan Gry-\n"
            "muza Szymon Frankiewicz Ławnicy K. Kacper Frankiewicz Pisarz którzy poszedł-\n"
            "szy do pomienionego Domu z placem według Prawa Maydeburskiego bez\n"
            "Szymona Mogielaka Sługę Miejskiego pod zieloną rózgą obwoławszy oddali\n"
            "Pinkusowi Dawidowicowi y Sukcessorom iego co iest do Akt zapisano."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "100",
        "pagina": "fol. 48r",
        "data_rok": "1722",
        "osoby_i_podmioty": (
            "Antoni Mrozowski (uczciwy, mąż Marianny); "
            "Marianna Polakówna (żona Antoniego Mrozowskiego); "
            "Jan Mrozowski (nieboszczyk); "
            "Lejba (niewierny, sąsiad); "
            "Jan Chudzik (uczciwy, nabywca); "
            "Katarzyna Borowiecówna (żona Jana Chudzika); "
            "Jan Barankowicz (sławetny, podwójci); "
            "Kazimierz Solecki (burmistrz); "
            "Jan Grymuza (ławnik); "
            "Kacper Frankiewicz (pisarz); "
            "Matyjasz Nagórny (uczciwy, mąż Marianny); "
            "Marianna Gancarówna (żona Matyjasza Nagórnego)"
        ),
        "kategoria": "Sprzedaż sadu / Zapis małżeński",
        "opis_sprawy": "Dwa akty z 1722 r.: (1) uczciwy Antoni Mrozowski i Marianna z Polaków sprzedają sadek po nieboszczyku Janie Mrozowskim (przy drodze szpitalnej św. Ducha i ogrodach Żyda Lejby) uczciwemu Janowi Chudzikowi i Katarzynie Borowiecównie małżonkom za 36 zł polskich (obecni Jan Barankowicz, Kazimierz Solecki burmistrz, Jan Grymuza ławnik, Kacper Frankiewicz pisarz); (2) w środę po św. Mateuszu Apostole 1722 r. początek aktu uczciwych Matyjasza Nagórnego i Marianny Gancarówny (dokończenie na fol. 48v).",
        "kwoty_i_podatki": "36 zł polskich po 30 gr (cena sadku Mrozowskich)",
        "transkrypcja": (
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem y Aktami niniejszymi U.S.A. osobiście stanąwszy Uczci-\n"
            "wy Antoni Mrozowski y Marianna de gente Polakówna Małżonkowie zdrowi\n"
            "będąc na ciele y umyśle nie przymuszeni ani żadnym błędem uwiedzeni ale ia-\n"
            "wnie iasnie dobrowolnie Małżonek sam przez się Małżonka zaś z przytomno-\n"
            "ścią Małżonka swego iako opiekuna dożywotniego oboje zeznali y wyrzekli-\n"
            "wemi słowy wyznali iż oni Sadek swój własny pozostały po Nieboszczyku Ja-\n"
            "nie Mrozowskim Rodzicu Antoniego Mrozowskiego leżący wedle ulicy Szpital-\n"
            "nej Świętego Ducha ofiarą do niej idącej między temi Sadami y Ogrodkami\n"
            "według zaś od Placu pod ścianą Żyda Lejby na Zięcia Migielowego\n"
            "skłoniwszy do Placu także pod ścianą Żyda Zelka ten Sadek\n"
            "pomienieni Mrozowscy Małżonkowie przedali dali darowali Uczciwemu Jano-\n"
            "wi Chudzikowi y Katarzynie de gente Borowiecówniej Małżonkom y ich Sukcessorom\n"
            "za Summę Złto: Polskich Trzydzieści Sześć monety y liczby w Koronie idącej w ka-\n"
            "żdy złoty rachując po gr 30. gotowych y rzetelnie odliczonych pieniędzy z których\n"
            "odebrania przedawcy Kupców swoich y ich Sukcessorów kwitują nic sobie pra-\n"
            "wa ani własności do pomienionego Sadku ani Sukcessorom swoim nie zosta-\n"
            "wują ale napomienionych Kupców swoich y ich Sukcessorów prawo swoie wle-\n"
            "wają dopuszczając onym ex nunc w tenże Sadek realnej Urzędowej Intromissyi\n"
            "na którą to Intromissyą Condescendowali Sławetni Mężowie Jan Barankowicz\n"
            "Kazimierz Solecki Burmistrz, Jan Grymuza Ławnik Kacper Frankiewicz\n"
            "Pisarz którzy poszedłszy do pomienionego Sadku według Prawa Maydeburskie-\n"
            "go przez Szymona Mogielaka pod zieloną rózgą obwoławszy Janowi y Katarzynie Chu-\n"
            "dzikom Małżonkom pod zieloną rózgą oddali co iest do Akt niniejszych zapisano.\n"
            "Actum Coram Officio Composito Crasnicensi Feria Quarta post\n"
            "Festum S. Mathaei Apostoli proxima Anno Dni 1722.\n"
            "Przed tymże Urzędem y Aktami niniejszymi Kraśnickiemi personali-\n"
            "ter stanąwszy Uczciwy Matyasz Nagórny y Marianna de gente Ganca-\n"
            "równa Małżonkowie zdrowi będąc na ciele y umyśle nie przymuszeni\n"
            "ani żadnym błędem uwiedzeni ale iawnie iasnie dobrowolnie oboje zeznali"
        ),
        "link_swa": LINK_SWA,
    },
]

all_records = prev_records + part4_records
assert len(all_records) == 100, f"Oczekiwano 100 rekordow, jest {len(all_records)}"

with open("main_data_j29_part4.json", "w", encoding="utf-8") as f:
    json.dump(all_records, f, ensure_ascii=False, indent=2)

print("Zapisano main_data_j29_part4.json (100 rekordow, skany #1-#100).")
