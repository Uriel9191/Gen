import json
import os

OUTPUT_PATH = "/home/ubuntu/workspace/Gen/main_data_j37_part14.json"
LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990317"

records = [
    {
        "nr_skanu": 326,
        "pagina": "fol. 160r",
        "data_rok": "1760 (21 VII)",
        "osoby_i_podmioty": "Wojciech Pałka (Sąsiad miedzy); Wojciech Drąś [Wojciech Droś] (Uczciwy przedmieszczanin kraśnicki, manifestant); Łukasz Pałka (Uczciwy przedmieszczanin kraśnicki, pozwany)",
        "kategoria": "Kondescensja (koniec) / Manifestacja",
        "opis_sprawy": "Dokończenie kondescensji Wojciecha Drąsia (granica z Wojciechem Pałką). Poniżej manifestacja Wojciecha Drąsia przeciw Łukaszowi Pałce, który po odjeździe Drąsia do Zamościa powyrzucał i poobcinał znaki urzędowej wizji oraz bezpodstawnie pomówił go o kradzież siana z kop.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 160r]\n"
            "...Woyciech Pałka co rzetelnie przysiekali dla tey racyi dla lepszey zgody koty zas bite.\n"
            "Sub eodem actu\n"
            "Przed Urzędem y aktami ninieyszemi stanąwszy personaliter uczciwy Woyciech Droś P[rzedmieszczanin] K[raśnicki] solenie y jak naysole[mniey] manifestował się y protestował się przeciw uczciwego Łukasza Pałki P[rzedmieszczanina] K[raśnickiego] oto jako sam odiezdżaiąc do Zamościa pozwolił wizyi na grunt wyży wyrażonego Woyciecha Dronsia, y tenże wyprowadził wizyą urzędną y według Prawa znaki kotow zabite, ale uczciwy Łukasz Pałka przyiechawszy z drogi znaki powyrzucał y poopcinał co przeciwko Prawu Maydeb[urskiemu] uczynił, y do tego Manifestantowi złodzieystwo zadał jakoby w kopach siana miał uczynić mówiąc te słowa: przeciwnie mam szkodę w kopach siana, w czym Manifestant inkwizycyami dowodzić będzie, o co iterum atque iterum manifestat et protestat."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 327,
        "pagina": "fol. 160v",
        "data_rok": "1760 (28 VII)",
        "osoby_i_podmioty": "Łucja Bielecka (Uczciwa bardzo stara wdowa, poszkodowana); Jakub Bielecki (Syn Łucji, obwiniony); Żona Jakuba Bieleckiego (Obwiniona)",
        "kategoria": "Obdukcja pobicia matki",
        "opis_sprawy": "Wpis z poniedziałku po św. Jakubie Apostole (28 VII 1760 r.): obdukcja bardzo starej wdowy Łucji Bieleckiej pobitej i wyrzuconej boso i nago z chałupy na dwór przez własnego syna Jakuba Bieleckiego i jego żonę (siniaki i rany na obu rękach i nogach; ciąg dalszy na fol. 161r).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 160v]\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn[icense] Feria Secunda post Festum Sancti Jacobi Apostoli proxima 1760 anno.\n"
            "Obdukcyia wyprowadzona przez uczciwą Łucyą Bielecką wdowę będąc bardzo starą, przyszedłszy do Urzędu naszego prezentowała rany swoie sinie krwią zaszłe, naprzod na lewey ręce raz sini krwią zaszły długością na calow 4 wielkich szerokością na cali dwa małych, na ręce prawey raz jeden sini drugi krwią zaszły długością na cal jeden szerokością na pułtora cala, na teyże ręce zdrap jeden krwawy y nabrzmiały, y potym niży opisany z żoną swoją wziąwszy za ręce y nogi wywlekli z chałupy na dwor czyli z izdebki, winę daie uczciwemu Jakubowi Bieleckiemu Synowi..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 328,
        "pagina": "fol. 161r",
        "data_rok": "1760 (28 VII)",
        "osoby_i_podmioty": "Jakub Bielecki (Syn, obwiniony); Żona Jakuba Bieleckiego (Obwiniona); Wojciech Kwiatkowski [Wojciech Kwiatkoski] (Młodzian, aktor); Jan Szubertowski (Sławetny ławnik kraśnicki, pozwany); Antoni Panek (Uczciwy przedmieszczanin kraśnicki, pozwany)",
        "kategoria": "Obdukcja (koniec) / Sprawa o kwaterę",
        "opis_sprawy": "Dokończenie obdukcji Łucji Bieleckiej (obwinieni złamali przykazanie Boże i prawo magdeburskie). Poniżej sprawa młodziana Wojciecha Kwiatkowskiego przeciw ławnikowi Janowi Szubertowskiemu i Antoniemu Pankowi o kwaterę zwaną Łachiną/Chabotską, na której miał 11 zł (odroczona do jutra na próbę ugody przez przyjaciół; ciąg dalszy na fol. 161v).",
        "kwoty_i_podatki": "11 złt (na kwaterze)",
        "transkrypcja": (
            "[fol. 161r]\n"
            "...kiemu y żonie jego jako oycze sami przeciwko Prawu Bożemu uczynili y Prawu Maydeburs[kiemu] co gwałt pokuią raz uczynili.\n"
            "Sub eodem actu.\n"
            "W sprawie przez Woyciecha Kwiatkoskiego młodzianka aktora sprawy z iedney, a pozwanych Sław[etnego] Jana Szubertowskiego Ł[awnika] K[raśnickiego] y uczciwego Antoniego Panka P[rzedmieszczanina] K[raśnickiego] a to racyione Łachiny zwaney Chabotskiey ktoren sznur wyży ma w iedenaście złot jako karta świadczy pozwany Antoni Panek. Więc Sąd nasz uważywszy między stronami kontrowersyą daią dylacyą do dnia iutrzeyszego żeby z lepsze mi strony stawali Dokumentami, y pod ktorą dylacyą ażeby obie strony wziąwszy sobie po przyiacielu między temiż wieczną uczynili zgodę, a in kwantum by ich przyiaciele zgodzili, aktorowi co przypadnie z tego sznuru pieniędzy ażeby zaraz były dane na reparacyą Domostwa, a in kwantum by ich przyiaciele nie zgodzili, dopiero obie strony..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 329,
        "pagina": "fol. 161v",
        "data_rok": "1760 (28 VII)",
        "osoby_i_podmioty": "Wojciech Kwiatkowski [Wojciech Kwiatkoski] (Aktor); Józef Strzygocki (Kramarz, aktor); Wojciech Witek (Uczciwy mieszczanin kraśnicki, pozwany); Syn Wojciecha Witka (Pozwany); Żona Józefa Strzygockiego (Uczestniczka zajścia)",
        "kategoria": "Dylacja / Dekret o pobicie syna",
        "opis_sprawy": "Dokończenie dylacji w sprawie Kwiatkowskiego (konsens pański i karta nie zostają skasowane). Poniżej sprawa kramarza Józefa Strzygockiego przeciw Wojciechowi Witkowi i jego synowi o pobicie syna aktora (sąd karze pozwanego 1 grzywną sądowi per medium za uderzenie cudzego dziecka, a jego syna uwalnia; żona aktora ma przeprosić za wyzwiska; ciąg dalszy na fol. 162r).",
        "kwoty_i_podatki": "1 grzywna (Witek Sądowi per medium)",
        "transkrypcja": (
            "[fol. 161v]\n"
            "...do Sądu bez pozwu stawać powinni, a dopiero surowa nastąpi exekucyia, konsensu Pańskiego ani karty Sąd nasz nie kasuie.\n"
            "Sub eodem actu.\n"
            "W sprawie przez Jozefa Strzygockiego kramarza aktora sprawy z iedney, a pozwanego uczciwego Woyciecha Witka M[ieszczanina] K[raśnickiego] osobiście z drugiey, a to racyione aktora syna pobicia, jako obdukcyia świadczy uskarżył się przed Sądem naszym, pozwany stawaiąc w obronie swoiey, a osobliwie syn pozwanego że idąc przez drogę aktora syn dyffamował niegodziwemi słowy y złodzieystwo zadał, także y żona aktora dyffamowała y biła jako inkwizycye świadczą. Sąd nasz skłoniwszy się do sprawiedliwości nakazuie ażeby pozwany za syna że uderzył wolny powinien dać grzywnę jednę Sądowi per medium y syn pozwanego od prawa powinien odprawić więzienie y na potym lepszy powinien mieć rozum ponieważ jest wielkich lat, aktor zaś za pobicie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 330,
        "pagina": "fol. 162r",
        "data_rok": "1760 (28 VII)",
        "osoby_i_podmioty": "Józef Strzygocki (Aktor); Żona Józefa Strzygockiego (Skazana na przeprosiny); Wojciech Witek (Pozwany); Jakub Bielecki (Uczciwy młynarz grzebienny, contumax); Łucja Bielecka (Wdowa, matka Jakuba, aktorka)",
        "kategoria": "Dekret (koniec) / Dekret zaoczny",
        "opis_sprawy": "Dokończenie dekretu w sprawie Józefa Strzygockiego (żona aktora ma przeprosić w domu pozwanego za bezpodstawne posądzenie o kradzież; zakaz wzajemnego zniesławiania pod karą grzywien, więzienia i wygnania z miasta). Poniżej początek dekretu zaocznego (contumax) przeciw Jakubowi Bieleckiemu młynarzowi grzebiennemu za niestawiennictwo w sprawie własnej matki Łucji Bieleckiej (ciąg dalszy na fol. 162v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 162r]\n"
            "...miałby więcey grzywien tylko że żona aktora sama sobie sprawiedliwość uczyniła y złodzieystwo pozwanego synowi zadała y tego inkwizycyami nie dowodziła. Więc Sąd nasz naznacza tę winę ażeby aktor wziąwszy sobie dwoch ludzi godnych w domu pozwanego solenną uczynić deprekacyią, po przeczytanym Dekrecie pozwanego syn powinien puść na więzienie y puty siedzieć będzie pokiey stronę y Sąd nie uspokoi, na potym zaś Sąd nasz przykazuie aktorowi y żonie ażeby w mierliwości mieli syna swego y nie dyffamowali pod wielkiemi grzywnami, więzieniem y expulsią z miasta.\n"
            "Sub eodem actu.\n"
            "Poniewasz uczciwy Jakub Bielecki P[rzedmieszczanin] K[raśnicki] y Młynarz Grzebienny na instancyą Łucyi Bielecki wdowy a Matki swoiey za pozwem nie stanął y nie był posłuszny Prawu. Więc za taką rzecz y złamanie Przykazania Boskiego że własną Matkę pobił Contumax zostaie y za tę winę Sąd nasz..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 331,
        "pagina": "fol. 162v",
        "data_rok": "1760 (28 VII)",
        "osoby_i_podmioty": "Jakub Bielecki (Contumax); Łucja Bielecka (Wdowa dawna młynarka, aktorka); Antoni Suliczyński (Sławetny ławnik); Adam Radła (Sławetny ławnik); Raina Trujczakowa [Regina Truyczakowa?] (Obwiniona)",
        "kategoria": "Dekret zaoczny / Sprawa rodzinna",
        "opis_sprawy": "Dokończenie dekretu zaocznego przeciw Jakubowi Bieleckiemu (7 grzywien sądowi per medium i więzienie); następnie drugi dekret zaoczny (kolejne 7 grzywien i dzień więzienia) po bezskutecznym wysłaniu po niego ławników Antoniego Suliczyńskiego i Adama Radły. Poniżej początek sprawy wdowy Łucji Bieleckiej przeciw obwinionej Rainie Trujczakowej (ciąg dalszy na fol. 163r).",
        "kwoty_i_podatki": "7 grzywien + 7 grzywien (Sądowi per medium)",
        "transkrypcja": (
            "[fol. 162v]\n"
            "...nasz naznacza Aktorce grzywien 7 Sądowi per medium y więży siedzieć będzie puty pokiey stronę y Sąd nie uspokoi y do tego kondemnaty z siebie nie zniesie.\n"
            "Sub eodem actu.\n"
            "Poniewasz uczciwa Łucya Bielecka dawna Młynarka maiąc tak wielką krzywdę swoią strony przykazania Boskiego nie był posłuszny syn jej własny, dla tey racyi Sąd nasz uważywszy posłał Ławnikow dwoch Sławet[nych] Mężow Antoniego Suliczyńskiego y Adama Radłę Ł[awnika] K[raśnickiego] y młodszych Urząd nasz posłał ażeby tegoż do Sądu naszego sprowadzili. Lecz tenże sam na to nie uważaiąc uszedł, w czym powtornie Contumax zostaie y Sąd nasz naznacza grzywien 7 stronie Sądowi per medium y więży siedzieć będzie dzień jeden, puty pokiey z siebie kondemnaty nie zniesie y za nieposłuszeństwo Prawa nie odprawi.\n"
            "Sub eodem actu.\n"
            "W sprawie przez uczciwą Łucyą Bielecką wdowę młynarkę aktorkę sprawy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 332,
        "pagina": "fol. 163r",
        "data_rok": "1760 (28 VII)",
        "osoby_i_podmioty": "Łucja Bielecka (Wdowa, aktorka); Raina Trujczakowa [Regina Truyczakowa?] (Córka Arona Bieleckiego?, obwiniona); Aron Bielecki? (Ojciec obwinionej?); Bartłomiej Zdybł (Uczciwy przedmieszczanin kraśnicki, poszkodowany)",
        "kategoria": "Dekret za nieposzanowanie matki / Obdukcja",
        "opis_sprawy": "Dokończenie sprawy Łucji Bieleckiej przeciw obwinionej Rainie Trujczakowej (obwiniona była przyczyną zwady i nie szanowała matki jako dziedziczki; sąd skazuje ją na 3 grzywny sądowi per medium pod wadium 14 grzywien). Poniżej początek obdukcji przedmieszczanina Bartłomieja Zdybła (ciąg dalszy na fol. 163v).",
        "kwoty_i_podatki": "3 grzywny (Sądowi per medium); 14 grzywien (wadium)",
        "transkrypcja": (
            "[fol. 163r]\n"
            "...wy z iedney, a obwinioney Rainy Truyczakowy osobiście z drugiey, a to racyione zwadki ktora się wszczęła między stronami, a osobliwie obwiniona Truyczakowa była motorką do złego y złamania Przykazania Boskiego, jako się aktorka skarżyła nieraz y osobliwie obwiniona Córka Arona [?] Bieleckiego siedzi y mięsa jej matki swoiey nie obserwuiąc jako Dziedziczki własney. Więc Sąd nasz obopulny aby na potym obwiniona ostrożna była y córkę swoią napominała na miłość Pana Boga żeby złego nie czyniła y nie wyginała się ma dać aktorce grzywien 3 Sądowi per medium y na potym Sąd nasz obwaruie sub vadio grzywien 14 Sądowi per medium jeżeli kiedy na obwinioną skarga zaydzie do Sądu naszego.\n"
            "Sub eodem actu.\n"
            "Przed Urzędem y aktami ninieyszemi stanąwszy personaliter uczciwy Bartłomiey Zdyb P[rzedmieszczanin] K[raśnicki] maiąc tak wielką krzywdę w Urzędzie naszym..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 333,
        "pagina": "fol. 163v",
        "data_rok": "1760 (1 VIII)",
        "osoby_i_podmioty": "Bartłomiej Zdybł [Bartłomiej Zdyb] (Poszkodowany); Żona Bartłomieja Zdybła (Poszkodowana); Córka Bartłomieja Zdybła (Poszkodowana); Benedykt Kawka (Uczciwy przedmieszczanin kraśnicki, obwiniony); Sebastian Piaskowski (Uczciwy przedmieszczanin kraśnicki, wnioskodawca wizji); Antoni Pilaszkiewicz (Sławetny ławnik); Szymon Knieszowski (Sławetny ławnik); Sebastian Zdybł (Obwiniony o szkodę); Grzegorz Zdybł (Obwiniony o szkodę)",
        "kategoria": "Obdukcja pobicia / Wizja w tatarce",
        "opis_sprawy": "Dokończenie obdukcji Bartłomieja Zdybła (krwawa rana na głowie na 2 cale długości, zbity syn, żona i córka; wina na przedmieszczanina Benedykta Kawkę). Poniżej wpis z piątku przed Przemienieniem Pańskim (1 VIII 1760 r.): wizja szkody w tatarce (16 snopków) wyprowadzona przez Sebastiana Piaskowskiego z ławnikami Antonim Pilaszkiewiczem i Szymonem Knieszowskim (wina na Sebastiana i Grzegorza Zdybłów).",
        "kwoty_i_podatki": "16 snopków tatarki (szkoda)",
        "transkrypcja": (
            "[fol. 163v]\n"
            "...naszym prezentował raz swoy krwawy zbity y zapuchły, naprzod na głowie raz krwawy przecięty na lewey stronie w długość na dwa cale, wszerz na cal jeden y ten raz duzo zapuchły y zasiniały ten dzień syna swego rany na prawey nodze zbite y zasiniałe teraz z odwar weczki bite, także żonę Bartosza Zdybła y córkę bił jak mu się podobało, winę daie uczciwemu Benedyktowi Kawce P[rzedmieszczaninowi] K[raśnickiemu].\n"
            "Actu[m] Coram Officio Advocatiali et Scabinali Jurato Crasnic[ense] Feria 6ta ante Festum Transfigur[ationis] Domini 1760 anno.\n"
            "Wizyia wyprowadzona do szkody uczciwego Sobestyana Piaskowskiego P[rzedmieszczanina] K[raśnickiego] to iest do Tatarki, ktory uprosiwszy sobie w Urzędzie naszym Sław[etnych] Mężow Antoniego Pilaszkiewicza y Szymona Knieszowskiego Ł[awników] K[raśnickich] ktorzy to Mężowie uznali szkody w tatarce snopow 16, winę daie tey szkody uczciwym Sobestyanowi y Grzegorzowi Zdybłom."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 334,
        "pagina": "fol. 164r",
        "data_rok": "1760 (1 VIII)",
        "osoby_i_podmioty": "Bartłomiej Zdybł (Przedmieszczanin kraśnicki, aktor); Benedykt Kawka (Uczciwy przedmieszczanin kraśnicki, pozwany)",
        "kategoria": "Dekret o pobicie rodziny",
        "opis_sprawy": "Sprawa Bartłomieja Zdybła przeciw Benedyktowi Kawce o pobicie aktora, jego żony, córki i syna, zadanie córce nierządu oraz gwałt na gruncie mimo braku dowodów na szkodę po stronie ojca (sąd nakazuje pozwanemu zapłacić 4 grzywny sądowi per medium i dzień więzienia; ciąg dalszy na fol. 164v).",
        "kwoty_i_podatki": "4 grzywny (Sądowi per medium) + 1 dzień więzienia",
        "transkrypcja": (
            "[fol. 164r]\n"
            "Sub eodem actu.\n"
            "W sprawie przez uczciwego Bartłomieia Zdybła P[rzedmieszczanina] K[raśnickiego] aktora sprawy z iedney, a pozwanego uczciwego Benedykta Kawki P[rzedmieszczanina] K[raśnickiego] osobiście z drugiey, a to racyione pobicia aktora samego także żony córki y syna jako obdukcyia świadczy, y do tego aktor skarżył się przed Sądem naszym że nie tylko był porwany obbiciem, ale y córce jegoż zadał kurestwo, ktorey nie dowodził. Lubo pozwany powinien by według Prawa czynić, ale nie czynił y sam sobie satysfakcyią uczynił nie oświadczywszy się w Urzędzie ani sąsiadami co przeciw Prawu Maydeburskiemu uczynił y zgrzeszył że się na takiego starego porwał jakoby na oyca swego y szkody żadney nie pokazał. Sąd nasz uważywszy pretensyą aktora skłoniwszy się do sprawiedliwości nakazuie ażeby pozwany za pobicie aktora y ranienie syna, żony, córki dyffamacyi y violencyą gruntu aktora ma dać grzywien 4 Sądowi per medium więży dzień jeden y potym aktorowi uczynić..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 335,
        "pagina": "fol. 164v",
        "data_rok": "1760 (2 VIII)",
        "osoby_i_podmioty": "Benedykt Kawka (Pozwany); Jan Bieganowski (Urodzony obywatel tutejszy); Ks. Roman Lednicki (Kustosz kościoła parafialnego kraśnickiego); Mikołaj Bieganowski (Uczciwy ojciec Jana); Marianna Bieganowska (Uczciwa matka Jana)",
        "kategoria": "Dekret (koniec) / Roboracja metryki chrztu",
        "opis_sprawy": "Dokończenie dekretu przeciw Benedyktowi Kawce (przeprosiny aktora i więzienie za kłódką). Poniżej wpis z soboty przed Przemienieniem Pańskim (2 VIII 1760 r.): łacińska roboracja metryki chrztu urodzonego Jana Bieganowskiego (ochrzczonego przez ks. Romana Lednickiego kustosza kościoła parafialnego w Kraśniku, syna uczciwych Mikołaja i Marianny Bieganowskich z przedmieścia kraśnickiego; ciąg dalszy na fol. 165r).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 164v]\n"
            "...czynić powinien Deprekacyią, y na potym pozwanego napomina Sąd ażeby sobie sprawiedliwości nie czynił ani nikomu honoru nie brał pod wielkiemi grzywnami y więzieniem, po przeczytanym Dekrecie pozwany ma puść na więzienie za kłudkę y puty siedzieć będzie pokiey według Dekretu satysfakcyi nie uczyni.\n"
            "Actum Coram Officio Advocatiali et Scabinali Consulari Jurato Crasn[icense] die Sabatho Ante Festum Transfigurationis Domini 1760 anno.\n"
            "Roboracya Metriki Urodzonego Jana Bieganowskiego Tuteyszego Rodzica.\n"
            "Laudetur Jesus Christus.\n"
            "Universis et singulis quorum Interest, aut Interesse poterit, Certum facio hunc Joannem esse Baptisatum a R[everen]do D[omino] Romano Lednicki pro tunc Custode Ecclesiae Parochialis Crasnicensis CC. AA. LL. Filium Honestorum Nicolai et Mariannae Bieganowski CC. LL. de Suburbio Crasnicensi, Cuius Patrini..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 336,
        "pagina": "fol. 165r",
        "data_rok": "1760 (4 VIII)",
        "osoby_i_podmioty": "Szymon Tokarski (Ojciec chrzestny); Agnieszka Zyskowa (Matka chrzestna); Maciej Fruziński (Świadek metryki); Grzegorz Pilaszkiewicz (Mieszczanin kraśnicki, świadek metryki); Matyasz Piotroszczyk (Uczciwy przedmieszczanin kraśnicki, pogorzelec)",
        "kategoria": "Metryka chrztu (koniec) / Libertacja pogorzelca",
        "opis_sprawy": "Zakończenie roboracji metryki chrztu Jana Bieganowskiego (rodzice chrzestni Szymon Tokarski i Agnieszka Zyskowa, chrzest w Boże Ciało 1734 r., potwierdzony przysięgą świadków Macieja Fruzińskiego i Grzegorza Pilaszkiewicza wobec spalenia księgi metrykalnej, dat. 2 VIII 1760 r. w Kanonii Kraśnickiej). Poniżej sesja z poniedziałku przed Przemienieniem Pańskim (4 VIII 1760 r.): prośba pogorzelca Matyasza Piotroszczyka o libertację (ciąg dalszy na fol. 165v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 165r]\n"
            "...Patrini fuere Simon Tokarski, et Agnes Zyskowa Cives Crasni[censes] Anno hoc nempe Millesimo Septingentesimo, Trigesimo 4to, in Festo Solennitatis Corporis Christi ut patet ex Testibus fide dignis et juramento Comprobatis nempe Mathia Fruziński et Gregorio Pilaszkiewicz Civibus Crasn[icensibus] quoniam Liber Metrices Baptisatorum Combustus est in quo reperiebatur nomina eorundem, ad quo Fidem facio Sigilloq[ue] Praefatae Ecclesiae munio. Datum in Canonia Crasni[censi] CC. RR. LL. Anno Domini 1760 die 2da Augusti.\n"
            "Actum Coram Officio Advocatiali et Scabinali et Consulari Jurato Crasni[cense] Feria Secunda ante Festum Transfigurationis Domini 1760 anno.\n"
            "Przed Urzędem y aktami ninieyszemi stanąwszy personaliter uczciwy Matyasz Piotroszczyk P[rzedmieszczanin] K[raśnicki] będąc w upadku swoim to iest na wszystko pogorzały..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 337,
        "pagina": "fol. 165v",
        "data_rok": "1760 (4 VIII)",
        "osoby_i_podmioty": "Matyasz Piotroszczyk (Pogorzelec, uzyskujący libertację); Antoni Tokarz (Sławetny rajca); Antoni Tokarz (Sławetny); Mikołaj Nowak (Uczciwy); Marcin Rymarczyk (Dziesiętnik); Józef Knieszowski [Józef Pniewowski?] (Uczciwy obywatel urzędowski, poszkodowany)",
        "kategoria": "Libertacja pogorzelca / Obdukcja pobicia",
        "opis_sprawy": "Udzielenie rocznej i 6-niedzielnej libertacji (od składek, narzutów dworskich, fur i szarwarków, z wyjątkiem pogłównego, czynszu i osepów) dla pogorzelca Matyasza Piotroszczyka, przy rajcy Antonim Tokarzu, Mikołaju Nowaku i dziesiętniku Marcinie Rymarczyku. Poniżej początek obdukcji obywatela urzędowskiego Józefa Knieszowskiego (ciąg dalszy na fol. 166r).",
        "kwoty_i_podatki": "libertacja na 1 rok i 6 niedziel",
        "transkrypcja": (
            "[fol. 165v]\n"
            "...y dlatego będąc w ubustwie wielkim uprosił sobie Libertacyią u Urzędu obopulnego, jako z dawna jest w prawach dawnych że kto podupadnie powinien być powinien, więc Urząd nasz widząc jego dezyderyium uwalnia tegoż od składek narzutow dworskich, furman, szarwarku na rok cały y niedziel sześć, ale od pogłownego czynszu warby osep nie uwalniamy ponieważ tego nie mamy w Prawie y mocy, przy tey Libertacyi byli Sławet[ni] Antoni Tokarz Rayca, Sławet[ny] Antoni Tokarz, uczciwy Mikołay Nowak, Marcin Rymarczyk Dziesiętnik ktorzy Mężowie uznali jako jest podupadły.\n"
            "Sub eodem actu.\n"
            "Obdukcyia wyprowadzona przez uczciwego Jozefa Knieszowskiego ktory przyszedłszy do Urzędu naszego prezentował rany swoie krwawe..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 338,
        "pagina": "fol. 166r",
        "data_rok": "1760 (4 VIII)",
        "osoby_i_podmioty": "Józef Knieszowski [Józef Pniewowski?] (Obywatel urzędowski, poszkodowany); Andrzej Jordacki (Uczciwy posiadacz kwatery); Szymon Moszkowicz (Niewierny obywatel kraśnicki, obwiniony); Antoni Okoń (Sławetny mieszczanin kraśnicki, poszkodowany)",
        "kategoria": "Obdukcja pobicia (wzajemna)",
        "opis_sprawy": "Dokończenie obdukcji obywatela urzędowskiego Józefa Knieszowskiego (zakrwawiona i podrapana cała twarz, uderzenia pięściami i odebrana czapka u Andrzeja Jordackiego; wina na Żyda Szymona Moszkowicza). Poniżej początek obdukcji sławetnego Antoniego Okonia mieszczanina kraśnickiego (rany pod lewym okiem; ciąg dalszy na fol. 166v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 166r]\n"
            "...krwawe, naprzod cała twarz krwią zbroczona y zdrapana, ponieważ uderzony y bity pięściami y poniewierany bez dania racyi, czapkę uczciwemu Andrzejowi Jordackiemu wzięto przez kwaterę lubo by powinien się skarżyć a sobie sprawiedliwości czynić, tegoż wyży wyrażonego Jozefa Knieszowskiego obywatela urzędowskiego konfuzyą nakarmiono y pobito pod ławą, winę daie niewiernemu Szymonowi Moszkowiczowi obywatelowi Kraśnickiemu.\n"
            "Sub eodem actu.\n"
            "Obdukcyia Sławet[nego] Antoniego Okonia M[ieszczanina] K[raśnickiego] ktory przyszedłszy do Urzędu naszego prezentował rany swoie krwawe zbite sinie y zapuchłe y krwią zbroczone, naprzod pod lewym okiem raz zdarty y zapuchły krwią zbroczony, raz drugi mały krwawy długością na członku małym, od tych razow raz zdrapany krwawy długością..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 339,
        "pagina": "fol. 166v",
        "data_rok": "1760 (4 VIII)",
        "osoby_i_podmioty": "Antoni Okoń (Poszkodowany)",
        "kategoria": "Obdukcja pobicia (ciąg dalszy)",
        "opis_sprawy": "Szczegółowy opis dalszych obrażeń sławetnego Antoniego Okonia: zdrapy na skroni, wielki guz na głowie, naderwane lewe ucho, 8 ran za uchem, rany na karku i pod brodą, posiniaczone usta oraz ugryzienie do samej kości dużego palca lewej ręki (ciąg dalszy na fol. 167r).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 166v]\n"
            "...długością na członku małym, na teyże stronie brew krwią zbroczona, nie daleko brwi zdrap krwawy, niży skroni razow krwawych dwa a trzeci podłuż długością na członku dużym, razow krwawych małych 6, na głowie raz krwawy sini długością na członku wielkim y zapuchły, ucho lewe całe oderwane do krwi zbroczone, za uchem razow krwawych 8, pod brodem raz krwawy długością na członku dużym, na brodzie pod wąsami zdrapow małych krwawych 4, na garle razow krwawych małych a drugi jeden na członku jednym, na prawey stronie na skroni y za uchem razow 6 długością na członku małym, na prawey stronie na garle razow 8 krwawych, na prawey stronie brew krwią zaszła, na teyże stronie pod nosem raz krwawy długością na członku dużym, także na tey stronie razow krwawych 5, usta spodnie krwią zaszłe y zapuchłe y przecięte, na lewey ręce palec od wielkiego palca od zębow ukąszenia zraniony do krwi y do samey kości rana..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 340,
        "pagina": "fol. 167r",
        "data_rok": "1760 (4 VIII)",
        "osoby_i_podmioty": "Antoni Okoń (Poszkodowany); Kazimierz Młynarski (Sławetny cechmistrz kunsztu szewskiego, obwiniony); Łukasz Knieszowski (Sławetny prezydent); Jan Szubertowski (Ławnik); Adam Radła (Ławnik); Łukasz Pałka (Uczciwy poszkodowany); Jakub Strata (Pracowity ze wsi Zakrzówka, poddany ks. Opata Koprzywnickiego, sprawca)",
        "kategoria": "Obdukcje / Ugoda za poranienie Żyda",
        "opis_sprawy": "Dokończenie obdukcji Antoniego Okonia (zakrwawiony żupan i koszula, zginiona czapka; wina na cechmistrza szewskiego Kazimierza Młynarskiego, przy prezydencie Łukaszu Knieszowskim oraz ławnikach Janie Szubertowskim i Adamie Radle). Poniżej obdukcja Łukasza Pałki pobitego na drodze publicznej przez murarzy urzędowskich. Następnie początek wpisu pracowitego Jakuba Straty ze wsi Zakrzówka (poddanego ks. Opata Koprzywnickiego), który poranił Żyda grabiami (ciąg dalszy na fol. 167v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 167r]\n"
            "...żupan y koszula krwią zbroczona, winę daie Sław[etnemu] Kazimierzowi Młynarskiemu Cechmistrzowi kunsztu szewskiego, przy tey obdukcyi byli Sław[etni] Mężowie Łukasz Knieszowski Prezyd[ent], Jan Szubertowski, Adam Radła Ł[awnicy], w tey okazyi bicia czapka zginęła wyży wyrażonemu Antoniemu Okoniowi.\n"
            "Sub eodem actu.\n"
            "Obdukcyia uczciwego Łukasza Pałki ktory przyszedłszy do Urzędu naszego prezentował raz swoy zbity zapuchły y zasiniały, na prawey stronie nad uchem długością na członku wielkim, szerokością na członku małym ramię zbite, na dłoń cała, winę daie mularzom ktorzy robią w Urzędowie y te bicie było na drodze publiczney.\n"
            "Sub eodem actu\n"
            "Przed Urzędem y aktami ninieyszemi stanąwszy personaliter Pracowity Jakub Strata ze wsi Zakrzowka poddany Jas[nie] Wiel[możnego] Jegomości X[iędza] Opata Koprzywnickiego, zrobiwszy historyą wielką tuteyszego Żyda zranił całego grabiami do samey..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 341,
        "pagina": "fol. 167v",
        "data_rok": "1760 (4 VIII)",
        "osoby_i_podmioty": "Jakub Strata (Podpis krzyżykiem); Herszko Eliaszowicz [Herszko Eliaszowicz?] (Niewierny złotnik/obywatel, poszkodowany); Kazimierz Młynarski (Sławetny mieszczanin kraśnicki, manifestant); Antoni Okoń (Sławetny mieszczanin kraśnicki, pozwany)",
        "kategoria": "Ugoda za poranienie / Kontrmanifestacja",
        "opis_sprawy": "Dokończenie ugody Jakuba Straty (+) z poranionym Żydem Herszkiem Eliaszowiczem (24 talary odszkodowania płatne na Święto Narodzenia NMP pod rygorem grabieży we wsi Zakrzówku). Poniżej początek kontrmanifestacji Kazimierza Młynarskiego przeciw Antoniemu Okoniowi (ciąg dalszy na fol. 168r).",
        "kwoty_i_podatki": "24 talary (odszkodowanie za rany)",
        "transkrypcja": (
            "[fol. 167v]\n"
            "...mey kości zęboma samemi bił y kaliczył jako obdukcyia świadczy bydła swego, w ktorey racyi pobicia tak wielkiego sam niży opisany osądził się że złe zrobił ze rąk Herszka Eliaszowicza zgodził się od tych ran, złotych 24 talarkow na iutro oddał temuż poranionemu y obliguie się bez żadney kłutni na Święto Wniebowzięcia Matki Nayświętszey na jarmark oddać rzetelnie wypłacić a in kwantum by na ten dzień nie oddał wolno mnie zagrabić lub innego z tey wsi sąsiada, na co dla lepszey wiary y uwagi jako nie umieiący pisać znakiem krzyża świętego utwierdzam:\n"
            "Jakub Strata (+)\n"
            "Sub eodem actu\n"
            "Przed Urzędem y aktami ninieyszemi Urzęd[u] stanąwszy personaliter Sław[etny] Kazimierz Młynarski M[ieszczanin] K[raśnicki] solenie y jak naysolemniey manifestował się y protestował przeciw Sław[etnego] Antoniego Okonia M[ieszczanina] K[raśnickiego] oto jako Manifestanta..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 342,
        "pagina": "fol. 168r",
        "data_rok": "1760 (4 VIII)",
        "osoby_i_podmioty": "Kazimierz Młynarski (Manifestant/pozwany); Antoni Okoń (Pozwany/aktor)",
        "kategoria": "Kontrmanifestacja / Dylacja",
        "opis_sprawy": "Dokończenie kontrmanifestacji Kazimierza Młynarskiego przeciw Antoniemu Okoniowi (Okoń uderzył go pierwszy przy robocie i żądał pieniędzy). Poniżej sprawa Antoniego Okonia przeciw Kazimierzowi Młynarskiemu o pobicie (sąd wyznacza dylację na jutro na godz. 10 na złożenie inkwizycji przez pozwanego).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 168r]\n"
            "...oto jako Manifestanta wziąwszy za kołtun uderzył w łeb, y przy tym zawołał o partycypacyie pieniędzy Manifestant uważywszy rożne cyrkumstancye swoiey krzywdy inkwizycyami dowodzić będzie, o co iterum atque iterum manifestat et protestat, w ktorey materyi Manifestantowi mówił nie dychay mi nie dał pies.\n"
            "Sub eodem actu.\n"
            "W sprawie przez Sław[etnego] Antoniego Okonia M[ieszczanina] K[raśnickiego] aktora sprawy z iedney, a pozwanego Sław[etnego] Kazimierza Młynarskiego M[ieszczanina] K[raśnickiego] osobiście z drugiey, a to racyione pokaliczenia y pobicia jako obdukcyia świadczy. Sąd nasz uważywszy między stronami kontrowersyą nakazuie Dylacyą do dnia iutrzeyszego na godzinę 10 ażeby pozwana strona jako odwołał się na inkwizycye Sądowi naszemu produkowała, y obie strony bez pozwu stawać powinni bez odwłoki, a dopiero Sądu naszego po terminie surowa nastąpi exekucyia y Generalny Sąd sprawiedliwości."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 343,
        "pagina": "fol. 168v",
        "data_rok": "1760 (6 VIII)",
        "osoby_i_podmioty": "Teresa Słomkowska (Uczciwa wdowa, poszkodowana); Pan Podstarości z Dobech? (Obwiniony); Pan Leśniczy (Świadek); Antoni Okoń (Sławetny mieszczanin kraśnicki, aktor); Kazimierz Młynarski (Sławetny cechmistrz kunsztu szewskiego, pozwany)",
        "kategoria": "Obdukcja pobicia / Powtórna dylacja",
        "opis_sprawy": "Obdukcja wdowy Teresy Słomkowskiej pobitej na niwie wraz z parobkiem przez Pana Podstarościego [z Dobech?] w obecności Pana Leśniczego. Poniżej wpis ze środy przed św. Wawrzyńcem (6 VIII 1760 r.): sprawa Antoniego Okonia przeciw cechmistrzowi Kazimierzowi Młynarskiemu (powtórna dylacja na świadków z rygorem dekretu zaocznego; ciąg dalszy na fol. 169r).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 168v]\n"
            "Sub eodem actu.\n"
            "Przed Urzędem y aktami ninieyszemi stanąwszy personaliter uczciwa Teressa Słomkowska wdowa prezentowała raz swoy sini krwią zaszły długością y szerokością na dłoni wielki od bicia kanczugiem na niwie y parobka obił na niwie bez dania racyi Pan Podstarości z Dobech [?] y widząc krzywdę tych ludzi Pan Leśniczy odezwał się w też słowa: nie biy ludzi bez potrzeby.\n"
            "Actu[m] Coram Officio Advocatiali et Scabinali Consulari Jurato Crasn[icense] Feria 4ta ante Festu[m] Sancti Laurenty 1760 anno.\n"
            "W sprawie Sław[etnego] Antoniego Okonia M[ieszczanina] K[raśnickiego] aktora sprawy z iedney, a pozwanego Sław[etnego] Kazimierza Młynarskiego Cechmistrza kunsztu szewskiego osobiście z drugiey, a to racyione pobicia aktora jako obdukcyia świadczy. Sąd nasz obopulny daie powtórną Dylacyią na świadkow ażeby do Sądu naszego stawali, ponieważ pozwany..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 344,
        "pagina": "fol. 169r",
        "data_rok": "1760 (6 VIII)",
        "osoby_i_podmioty": "Kazimierz Młynarski (Pozwany); Antoni Okoń (Aktor); Szymon Knieszowski [Szymon Pniewowski] (Sławetny ławnik kraśnicki, manifestant); Antoni Zdybł [Antoni Zdyb] (Uczciwy mieszczanin kraśnicki, pozwany)",
        "kategoria": "Dylacja (koniec) / Manifestacja",
        "opis_sprawy": "Dokończenie dylacji w sprawie Okonia z Młynarskim. Poniżej początek manifestacji ławnika Szymona Knieszowskiego przeciw mieszczaninowi Antoniemu Zdybłowi, który bez powodu wyzywał go w gospodzie i u sąsiadów oraz zakłócał mu spokój mimo próśb i perswazji (ciąg dalszy na fol. 169v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 169r]\n"
            "...pozwany odwołał się na świadkow powtórnie y obie strony bez pozwu stawać powinni a in kwantum na termin naznaczony pozwany nie stawi świadkow Sąd nasz według Prawa daie się sądu swego Dekretem przyciśnie surowym y sprawiedliwym.\n"
            "Sub eodem actu.\n"
            "Przed Urzędem y aktami ninieyszemi stanąwszy personaliter Sław[etny] Szymon Knieszowski Ł[awnik] K[raśnicki] solenie y jak naysolemniey manifestował się y protestował przeciw uczciwego Antoniego Zdyba M[ieszczanina] K[raśnickiego] oto jako zapomniawszy Boiaźni Pana Boga y miłości bliźniego tudziesz o Prawie Maydeb[urskim] co na tey przestrogi jest wielkiemi karami ważył się Manifestanta lżyć słowy nieuczciwemi bo darmo ziadł s to jabłek y złych duchow sto na ramie, a Manifestant prosił się wyży wyrażonego Antoniego Zdybła mówiąc te słowa: dayże mi pokoy nie napastuy mnie jeżeli do mnie masz interes to z tobą zgodę uczynię według słowa swoiego ktorem wyrzekł przy godnych osobach y tenże Zdyb na perswazyą Manifestanta..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 345,
        "pagina": "fol. 169v",
        "data_rok": "1760 (6 VIII)",
        "osoby_i_podmioty": "Szymon Knieszowski [Szymon Pniewowski] (Ławnik, manifestant); Antoni Zdybł [Antoni Zdyb] (Pozwany); Antoni Latosiewicz (Uczciwy mieszczanin kraśnicki, manifestant); Stanisław Pilaszkiewicz (Uczciwy pozwany)",
        "kategoria": "Manifestacje",
        "opis_sprawy": "Dokończenie manifestacji Szymona Knieszowskiego przeciw Antoniemu Zdybłowi (Zdybł nachodził gospodę sąsiadów i tam go lżył). Poniżej manifestacja Antoniego Latosiewicza przeciw Stanisławowi Pilaszkiewiczowi o naruszenie granic placu nadanego za konsensem całego urzędu.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 169v]\n"
            "...Manifestanta nie uważaiąc ani na inne osoby ktore mu perswadowały mówiąc day pokoy Antoni nie czyń tego nie lży słowami masz co do niego pozwi a nie dyffamoy a jeżeli sam czujesz się do tego y do tego dyffamuiesz odpowisz za to, a Zdyb nie uważaiąc na perswazyą ludzi godnych y sąsiadow naszedszy na inszą gospodę także dyffamował temiż słowy w czym Manifestant inkwizycyami dowodzić będzie o co iterum atque iterum manifestat et protestat.\n"
            "Sub eodem actu.\n"
            "Przed Urzędem y aktami ninieyszemi stanąwszy personaliter uczciwy Antoni Latosiewicz M[ieszczanin] K[raśnicki] solenie y jak naysole[mniey] manifestował przeciw uczciwego Stanisława Pilaszkiewicza M[ieszczanina] K[raśnickiego] oto jako Manifestant maiąc possessyą nadaną za konsensem Urzędu całego obopulnego, ktoren plac jest wymierzony według opisu karty, dla tey racyi Manifestant maiąc krzywdę w swoim gruncie iterum atque iterum manifestat et protestat."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 346,
        "pagina": "fol. 170r",
        "data_rok": "1760 (8 VIII)",
        "osoby_i_podmioty": "Matyasz Żucheń [Matyasz Kuchnia?] (Uczciwy mieszczanin kraśnicki); Żona Matyasza Żuchnia [Magdalena Żuchniowa] (Poszkodowana); Krystyna Rachuniowa (Uczciwa żona Tomasza Rachunia, obwiniona); Tomasz Rachoń [Tomasz Rachuń] (Mąż Krystyny); Antoni Okoń (Sławetny mistrz kunsztu szewskiego, aktor); Kazimierz Młynarski (Sławetny pozwany)",
        "kategoria": "Obdukcja pobicia / Sprawa o pobicie",
        "opis_sprawy": "Wpis z piątku przed św. Wawrzyńcem Męczennikiem (8 VIII 1760 r.): obdukcja żony mieszczanina Matyasza Żuchnia (krwawa rana koło skroni na cal długości; wina na Krystynę żonę Tomasza Rachunia). Poniżej początek sprawy Antoniego Okonia przeciw Kazimierzowi Młynarskiemu o pobicie (ciąg dalszy na fol. 170v).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "[fol. 170r]\n"
            "Actum Coram Officio Advocatiali Scabinali Consulari Jurato Crasn[icense] Feria Sexta ante Festum Sancti Laurenty Martiris proxima Anno Domini 1760.\n"
            "Obdukcyia uczciwego Matyasza Żuchnia [Kuchnia?] M[ieszczanina] K[raśnickiego] żony ktory przyszedłszy do Urzędu naszego prezentował żony swoiey rany krwawe sinie y zapuchłe, naprzod na lewey stronie blisko skroni krwawy do kości ucha oka przecięty długością na cal jeden, na czole raz krwawy y spuchnięty na członku małym, te uderzenie od miski a dertenia winę daie uczciwey Krystynie Tomaszowi Rachuniowy.\n"
            "Sub eodem actu.\n"
            "W sprawie przez Sław[etnego] Antoniego Okonia M[ieszczanina] K[raśnickiego] kunsztu szewskiego Magistra z iedney strony osobiście, a pozwanego Sław[etnego] Kazimierza Młynarskiego z drugiey strony osobiście a to racyione pobicia aktora jako obdukcyia opisana rzetelnie świadczy, y do tego strony tego pobicia inkwizycye..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 347,
        "pagina": "fol. 170v",
        "data_rok": "1760 (8 VIII)",
        "osoby_i_podmioty": "Antoni Okoń (Mistrz szewski, aktor); Kazimierz Młynarski (Cechmistrz, pozwany)",
        "kategoria": "Dekret o pobicie i zniesławienie",
        "opis_sprawy": "Dekret w sprawie Antoniego Okonia przeciw Kazimierzowi Młynarskiemu: za pobicie aktora pozwany ma zapłacić 5 grzywien sądowi per medium, a za bezpodstawne pomówienie o partycypację pieniędzy (od którego aktor oczyścił się przysięgą) dalsze 3 grzywny sądowi per medium i 1 dzień więzienia (ciąg dalszy na fol. 171r).",
        "kwoty_i_podatki": "5 grzywien + 3 grzywny (Sądowi per medium) + 1 dzień więzienia",
        "transkrypcja": (
            "[fol. 170v]\n"
            "...wyprowadzone świadczą, oraz zadania partycypnych pieniędzy jako się pozwany skarżył przed naszym, ale aktor exkurował się że mu nie zadawał, y do tego pozwani byli na iedney gospodzie, y potym pozwany aktora na drugą gospodę naszedł jako inkwizycye poprzysiężone świadczą y do tego aktor wołowany do Sądu naszego pytany czyli gotow juramentem poprawić jako tych słow nie mówił lecz uderzywszy się w piersi mówił żem gotow nie tylko raz ale y dziesięć. Sąd nasz obopulny skłoniwszy się do sprawiedliwości tak deciduie ażeby pozwany za pobicie aktora ma dać grzywien 5 Sądowi per medium, za niesłuszne zaś gadanie aktorowi strony partycypnych pieniędzy poniewasz pozwany aktorowi nie dowiódł świadectwem y do tego świadek strony pozwanego sumieniem poprawił ma dać za to grzywien 3 Sądowi per medium, wieży dzień jeden..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 348,
        "pagina": "fol. 171r",
        "data_rok": "1760 (8 VIII)",
        "osoby_i_podmioty": "Kazimierz Młynarski (Pozwany); Antoni Okoń (Aktor); Szymon Knieszowski [Szymon Pniewowski] (Sławetny ławnik kraśnicki, aktor); Andrzej Łypa (Uczciwy pozwany)",
        "kategoria": "Dekret (koniec) / Dekret o potraw",
        "opis_sprawy": "Zakończenie dekretu w sprawie Okonia z Młynarskim (uroczysta deprekacja, więzienie do zadośćuczynienia, umorzenie roszczeń o podarty żupan i czapkę; strony zaspokoiły się). Poniżej sprawa ławnika Szymona Knieszowskiego przeciw Andrzejowi Łypie o dawny potraw (sąd nakazuje pozwanemu zapłacić 1 grzywnę pod rygorem więzienia; ciąg dalszy na fol. 171v).",
        "kwoty_i_podatki": "1 grzywna (Andrzej Łypa)",
        "transkrypcja": (
            "[fol. 171r]\n"
            "...y solenną aktorowi uczynić Deprekacyią, y na potym pozwanego Sąd nasz upomina ażeby się sam nie karał ani dyffamował, po przeczytanym Dekrecie pozwany ma puść na więzienie y puty siedzieć będzie pokiey według Dekretu satysfakcyi nie uczyni mocą zwierzchności naszey przykazuiemy, strony zaś żupana podartego pozwanego y czapki ktora zginęła aktorowi Sąd nasz umarza. Tym Dekretem obie strony kontentowali się y według Dekretu pozwany satysfakcyą uczynił aktorowi y Sądowi.\n"
            "Sub eodem actu.\n"
            "W sprawie przez Sław[etnego] Szymona Knieszowskiego Ł[awnika] K[raśnickiego] aktora sprawy z iedney, a pozwanego uczciwego Andrzeia Łypy z drugiey osobiście, a to racyione potrawiu dawnego jako pierwszy świadczy że temu już rok cały y dlatego aktor pozwanego nie pozywał. Sąd nasz uważywszy między stronami kontrowersyie nakazuie ażeby pozwany za wypasienie grzywnę jednę instantaneo mocą zwierzchności naszey przy-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 349,
        "pagina": "fol. 171v",
        "data_rok": "1760 (8 VIII)",
        "osoby_i_podmioty": "Andrzej Łypa (Pozwany); Sebastian Piaskowski [Sobestyan Piaskowski] (Uczciwy przedmieszczanin kraśnicki, aktor); Sebastian Zdybł [Sobestyan Zdybł] (Uczciwy pozwany); Grzegorz Zdybł (Uczciwy pozwany)",
        "kategoria": "Dekret o szkodę w tatarce",
        "opis_sprawy": "Dokończenie dekretu w sprawie Łypy. Poniżej sprawa przedmieszczanina Sebastiana Piaskowskiego przeciw Sebastianowi i Grzegorzowi Zdybłom o szkodę w tatarce (16 snopków wg wizji): pozwani mają oddać tatarkę po św. Michale i siedzieć 3 godziny w więzieniu za nieposzanowanie prawa i zwierzchności.",
        "kwoty_i_podatki": "16 snopków tatarki (zwrot po św. Michale); 3 godziny więzienia",
        "transkrypcja": (
            "[fol. 171v]\n"
            "...kazuiemy a in kwantum nie odda na wieżę puść powinien.\n"
            "Sub eodem actu.\n"
            "W sprawie przez uczciwego Sobestyana Piaskowskiego P[rzedmieszczanina] K[raśnickiego] aktora sprawy z iedney, a pozwanych uczciwych Sobestyana y Grzegorza Zdybłow, a to racyione szkody w tatarce jako wizya urzędna świadczy że snopkow 16 wypasionych jest. Sąd nasz obopulny nakazuie ażeby pozwani tatarkę oddali jako sama jest aktora po Świętym Michale, innych zaś pozwani w krzywdzie swoiey pozywać powinni jeżeli maią, po przeczytanym Dekrecie pozwani maią puść na dobrowolne więzienie y siedzieć będą godzin trzy za nie obserwę prawa zwierzchności y dla tey racyi na potym Sąd nasz upomina pozwanych ażeby posłusznemi byli a jeżeli nie będą surowo grzywnami y wieżą karani będą mocą zwierzchności naszey przykazuiemy."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": 350,
        "pagina": "fol. 172r",
        "data_rok": "1760 (8 VIII)",
        "osoby_i_podmioty": "Matyasz Żucheń [Matyasz Kuchnia?] (Aktor); Magdalena Żuchniowa [Magdalena Kuchniowa?] (Żona Matyasza, aktorka); Krystyna wdowa [Matka Matyasza] (Pozwana)",
        "kategoria": "Sprawa rodzinna o pobicie synowej",
        "opis_sprawy": "Początek sprawy Matyasza Żuchnia i jego żony Magdaleny przeciw matce Krystynie wdowie o pobicie żony aktora (matka tłumaczyła, że synowa przeszkadzała w gospodarstwie; sąd napomina matkę, aby nie wtrącała się w gospodarstwo pod wadium 14 grzywien i więzienia, a za pobicie niewinnej synowej nakazuje 1 grzywnę sądowi per medium; ciąg dalszy na fol. 172v).",
        "kwoty_i_podatki": "1 grzywna (Sądowi per medium); 14 grzywien (wadium)",
        "transkrypcja": (
            "[fol. 172r]\n"
            "Sub eodem actu\n"
            "W sprawie Matyasza Żuchnia y żony jego Magdaleny aktorow sprawy osobiście z iedney, a pozwaney Krystynie wdowy matki aktorowey osobiście z drugiey, a to racyione pobicia aktora żony jako obdukcyia świadczy, y do tego aktorowa żona skarżyła się przed Sądem jako z przyczyny męża mego matki nie mieszka tak że mi zawody w gospodarstwie przeszkadzała y do tego mąż moy z tey racyi od męża mego byłam karana, co się działo przeciwko Prawu Boskiemu y naturalnemu. Więc z tey racyi Sąd nasz na potym daie napomnienie ażeby się do Gospodarstwa Dzieci swojich nie interessowała ani w żadney racyi przeszkadzała pod wadium grzywien 14 y wieży siedzenia sub inney kary y z tego Domostwa expulsyi, za pobicie zaś nie winne aktora żony nie winney pozwana ma dać grzywnę iednę Sądowi per medium po przeczytanym Dekrecie..."
        ),
        "link_swa": LINK_SWA,
    },
]

os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(records)} rekordów Partii 14 do {OUTPUT_PATH}")
