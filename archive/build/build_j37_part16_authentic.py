import json

SWA_URL = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990317"

records = [
    {
        "nr_skanu": 376,
        "pagina": "fol. 185r (przekr. 184)",
        "data_rok": "1760 (3 IX)",
        "osoby_i_podmioty": (
            "Stanisław Grzędzik (pracowity z Wilkołaza, kowal); "
            "Matyasz Banasik [Matyasz Banaszek] (ręczyciel, znak krzyża); "
            "Samuel Adam [Adame Samuel] (ręczyciel, znak krzyża); "
            "Marcin Grzanczyk (ręczyciel, znak krzyża); "
            "Stanisław Wójcik [Stanisław Woycik] (przedmieszczanin kraśnicki, manifestant); "
            "Wawrzyniec Biegaj (przedmieszczanin kraśnicki, pozwany)"
        ),
        "kategoria": "Poręka i manifestacja",
        "opis_sprawy": (
            "Dokończenie poręki Matyasza Banaszka (+), Adama Samuela (+) i Marcina Grzanczyka (+) za kowala "
            "Stanisława Grzędzika pod wadium czterech 14 grzywien do skarbu i zamku kraśnickiego. 'Sub eodem actu': "
            "manifestacja Stanisława Wójcika P.K. przeciwko Wawrzyńcowi Biegajowi P.K. o pobicie (cd. na skanie #377)."
        ),
        "kwoty_i_podatki": "56 grzywien (czwory czternaście wadium)",
        "transkrypcja": (
            "uczynili y dla lepszey wiary y uwagi znakiem krzyża świętego utwierdzami, że gdy wyżey wyrażonego "
            "Stanisława Grzędzika kowala powinniśmy na każdy rozkaz skarbowy stawić, pod grzywnami czwory "
            "czternaście grzywien do skarbu także y do zamku krasnickiego.\n"
            "Matyasz Banaszek (+), Adame Samuel (+), Marcin Grzanczyk (+).\n"
            "Sub eodem actu.\n"
            "Przed Urzędem y aktami Ninieyszemy stanowszy personaliter uczciwy Stanisław Woycik P.K. solennie y iak "
            "naysolenniey manifestował się przeciw uczciwego Wawrzyńca Biegaja PK. ktory zapomniawszy Boiaźni Pana "
            "Boga y Miłości Bliźniego, nie respektuiąc na Prawa Mayd: ktore wielkiemi iest zaostrzone karaniami, "
            "oraz manifestant uskarżał się na pobicie..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 377,
        "pagina": "fol. 185v",
        "data_rok": "1760 (3 IX)",
        "osoby_i_podmioty": (
            "Stanisław Wójcik [Stanisław Woycik] (PK, obdukowany i prowadzący wizję); "
            "Wawrzyniec Biegaj (sprawca pobicia); "
            "Antoni Pilaszkiewicz (ławnik kraśnicki, świadek obdukcji); "
            "Adam Radło [Adam Radeł] (ławnik kraśnicki, świadek obdukcji)"
        ),
        "kategoria": "Obdukcja i wizja",
        "opis_sprawy": (
            "Dokończenie manifestacji i obdukcja ran Stanisława Wójcika P.K. (rana nad uchem zbita kijem na 2 cale, "
            "opuchlizna głowy, rana pod skronią, dwa uderzenia kijem po plecach na własnym gruncie, zakrwawiona "
            "suknia i koszula), w obecności ławników Antoniego Pilaszkiewicza i Adama Radła. 'Sub eodem actu': "
            "początek wizji wyprowadzonej przez Stanisława Wójcika P.K. (cd. na skanie #378)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...y krwawy rany swoie, ktore prezentował przed urzędem naszym, naprzód na lewey stronie nad uchem "
            "rana na głowie zbita kijem w dłuż na dwa cale, w szerz cala, koło tey rany prawa część głowy zapuchła, "
            "na teyże stronie pod skronią raz zbity do krwi y zapuchły w dłuż na członek, w szerz na pół cala, y koło "
            "tey rany ucho całe, nad skronią y za uchem krwią zbroczone, także manifestanta na własnym gruncie uderzył "
            "dwa razy kijem po plecach, suknia skrwawiona także y koszula, także na całe ciało nieprzystoynie, o ktory "
            "krzywdzie swoiey jnkwizycyami dowodzić będzie, o co qter[que] atq[ue] qter[que] Manifestat[ur] et protestat[ur]. "
            "Przy tey obdukcyi y manifeście byli sławetni Mężowie Antoni Pilaszkiewicz, Adam Radeł Ław: krasnicy.\n"
            "Sub eodem actu.\n"
            "Wyzia wyprowadzona przez uczciwego Stanisława Woycika PK..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 378,
        "pagina": "fol. 186r (przekr. 185)",
        "data_rok": "1760 (3 IX)",
        "osoby_i_podmioty": (
            "Stanisław Wójcik [Stanisław Woycik] (prowadzący wizję); "
            "Antoni Pilaszkiewicz (ławnik kraśnicki, deputowany); "
            "Adam Radło [Adam Radeł] (ławnik kraśnicki, deputowany); "
            "Wawrzyniec Biegaj (sąsiad i prowadzący drugą wizję); "
            "Grzegorz Pilaszkiewicz (prezydent kraśnicki); "
            "Łukasz Knieszowski (burmistrz kraśnicki); "
            "Franciszek Barankiewicz (ławnik kraśnicki)"
        ),
        "kategoria": "Wizje sąsiedzkie",
        "opis_sprawy": (
            "Dokończenie wizji Stanisława Wójcika przy ławnikach Antonim Pilaszkiewiczu i Adamie Radle: sporna gruszka "
            "stoi u Wójcika za płotem, wdała się nieznacznie w ulicę Wawrzyńca Biegaja, ma zcięte gałęzie i zdeptane "
            "gruszki. 'Sub eodem actu': kontrwizja Wawrzyńca Biegaja w obecności prezydenta Grzegorza Pilaszkiewicza, "
            "burmistrza Łukasza Knieszowskiego i ławnika Franciszka Barankiewicza (cd. na skanie #379)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...ktory wyprowadził kondescensią na grunt swoy własny strony gruszki w gruncie tegoż samego Stanisława "
            "Woycika y byli Deputowani na tę kondescensią sławet: Mężowie To iest Antoni Pilaszkiewicz, Adam Radeł Ł.K. "
            "ktorzy zeznali jako gruszka stoi wyżey wyrażonego Stanisława Woycika za płotem, tylko ta gruszka sama "
            "sobą wdała się w ulicę uczciwego Biegaja niewiele, czyli zcięte gałęzie młode leżą y gruszki zdeptane.\n"
            "Sub eodem actu.\n"
            "Wizya wyprowadzona przez uczciwego Wawr: Biegaja ktory uprosiwszy sobie sławet: Mężów Grzegorza Pilaszkiewicza "
            "Prezyd: Łukasza Knieszowskiego BK: y do tego Franciszka Barankiewicza ŁK: ktorzy to Mężowie uznali "
            "iako gruszka..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 379,
        "pagina": "fol. 186v",
        "data_rok": "1760 (3 IX i 5 IX)",
        "osoby_i_podmioty": (
            "Wawrzyniec Biegaj (strona wizji); "
            "Agnieszka Biegajowa [Agnieszka] (żona Wawrzyńca Biegaja); "
            "Stanisław Wójcik [Stanisław Woycik] (oskarżony o pobicie Agnieszki); "
            "Icek Eliaszowicz [Icek Eliasiowicz] (starozakonny, aktor); "
            "Paweł Zieliński (PK, pozwany)"
        ),
        "kategoria": "Wizja i sprawa o kontrakt",
        "opis_sprawy": (
            "Dokończenie wizji Wawrzyńca Biegaja: gruszka nachylona jest w połowie na jego drogę, a żona jego Agnieszka "
            "została na własnym gruncie potargana i duszona przez Stanisława Wójcika. Nowa sesja: Feria 6ta ante Festum "
            "Nativitatis B.V. Mariae (5 IX 1760 r.) — sprawa starozakonnego Ićka Eliaszowicza przeciwko Pawłowi Zielińskiemu "
            "P.K. o niedotrzymanie kontraktu na 11 kop siana za 20 złt (cd. na skanie #380)."
        ),
        "kwoty_i_podatki": "20 złt (cena za 11 kop siana)",
        "transkrypcja": (
            "...gruszka iest od samego korzenia nachylona na drogę wyżey wyrażonego Wawrzyńca Biegaja, y w chrosty "
            "płotowe zastąpiła, y na drogę iegoż iest wielką połową od żerdzi na dół z tey racyi częst: wyżey wyrażeni "
            "Mężowie toż samo uznali, y do tego Wawrzyńca żonę na imię Agnieszkę przyszedłszy na grunt swój Stanisław "
            "Woycik za gardło targał y dusił, y bił na gruncie tegoż, o co w tey materyi qtem atq[ue] Manifest[atur] et protest[atur].\n"
            "Actum Coram Officyo Advocatiali et Scabinali et Consulari Jurato Crasnic: Ferya 6ta ante Festum "
            "Nativitatis B. V. Mariae proxima 1760 anno.\n"
            "W sprawie przez Starozakonnego Icka Eliasiowicza aktora sprawy iedney, a pozwanego uczciwego Pawła "
            "Zielinskiego PK z drugiey, osobiście z drugiey, a to ratione stargowanych kopach siana za ktory wziął "
            "pozwany złot: 20. kopic jedenaście z ktorych..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 380,
        "pagina": "fol. 187r (przekr. 186)",
        "data_rok": "1760 (5 IX)",
        "osoby_i_podmioty": (
            "Icek Eliaszowicz (starozakonny, aktor); "
            "Paweł Zieliński (pozwany)"
        ),
        "kategoria": "Dekret",
        "opis_sprawy": (
            "Dokończenie sprawy Ićka Eliaszowicza z Pawłem Zielińskim: inkwizycja wykazała, że aktor otrzymał tylko "
            "9 kop siana, a 2 kopy zatrzymał pozwany. Sąd nakazuje pozwanemu zapłacić 2 grzywny aktorowi, sądowi per "
            "medium, oddać 2 kopy siana oraz udać się do więzienia za kładką do czasu zaspokojenia stron (cd. na skanie #381)."
        ),
        "kwoty_i_podatki": "20 złt; 2 grzywny (kara dla aktora i sądu)",
        "transkrypcja": (
            "...kopic aktor nie wziął tylko 9. reszta kopic zostało przy pozwanym ktory wziął do siebie, y do tego kopic "
            "kilka pozwany po odbirał, po takich słowach, aktor skarży się przed sądem naszym, że mam wielką krzywdę, "
            "mówiąc przed sądem naszym że ja według kontraktu nie wziąłem siana, y do tego pozwany sam przyznał się, "
            "że się zgodził za złot: 20 za jedenaście kopic, y do tego mowił że wziął dwie kopie do siebie do domu, "
            "Lecz aktor wyprowadził jnkwizycye, ktore jnkwizycye zeznały, że tylko kopiczek wziął 9. y z tych kopiczek "
            "są poobierane, y do tego z jnkwizycyi pokazało się że pozwany obirał. Sąd nasz ninieyszy obopulny schiliwszy "
            "się do sprawiedliwości nakazuie ażeby pozwany za niedotrzymanie kontraktu aktorowi ma dać grzywien dwie, "
            "sądowi per medium, y resztę siana dwie kopie pozwany oddać powinien, po przeczytanym Dekrecie pozwany ma "
            "puść na więzienie za kładkę y puty siedzieć będzie..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 381,
        "pagina": "fol. 187v",
        "data_rok": "1760 (5 IX)",
        "osoby_i_podmioty": (
            "Icek Eliaszowicz (aktor); "
            "Paweł Zieliński (pozwany); "
            "Stanisław Wójcik [Stanisław Woycik] (PK, aktor); "
            "Wawrzyniec Biegaj (PK, pozwany); "
            "Agnieszka Biegajowa [żona Wawrzyńca Biegaja] (poszkodowana)"
        ),
        "kategoria": "Dekret",
        "opis_sprawy": (
            "Dokończenie dekretu w sprawie Zielińskiego (obie strony zadowolone). 'Sub eodem actu': sprawa Stanisława "
            "Wójcika P.K. przeciwko Wawrzyńcowi Biegajowi P.K. o gruszkę i pobicie (Biegaj bronił się, że Wójcik "
            "szarpał i dusił jego żonę). Sąd skazuje Biegaja na 3 grzywny stronie i sądowi per medium oraz przeprosiny, "
            "a Wójcika za najście gruntu i szarpanie żony na 1 grzywnę sądowi (cd. na skanie #382)."
        ),
        "kwoty_i_podatki": "3 grzywny (kara Biegaja); 1 grzywna (kara Wójcika)",
        "transkrypcja": (
            "...pukiey stronie y sąd nie uspokoy mocą zwierzchności naszey przykazuiemy, obie strony tym Dekretem kontentowały się.\n"
            "Sub eodem actu.\n"
            "W sprawie przez uczciwego Stanisława Woycika PK aktora sprawy iedney a pozwanego uczciwego Wawrzyńca "
            "Biegaja PK osobiście z drugiey, a to ratione Gruszki ktora iest za aktora płotem, y do tego aktor skarży "
            "się że pozwany uderzył kijem y zranił aktora jako obdukcya zaświadczy, y wyzya wyprowadzona od aktora. "
            "Pozwany stawaiąc w obronie swoiey, relacyował się że kijem uderzył ale widząc że aktor trzymał pozwanego "
            "za barki, lub za gardło żonę y o płot bił y dusił. Sąd nasz ninieyszy obopulny schiliwszy się do "
            "sprawiedliwości nakazuie, ażeby pozwany za pobicie aktorowi ma dać stronie grzywien 3. sądowi per medium "
            "y przeprosić powinien, aktor zaś za wniście cudzego gruntu pozwanego a do tego że sam był motorem do bitwy "
            "y żonę szarpał ma dać grzywnę iednę sądowi..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 382,
        "pagina": "fol. 188r (przekr. 187)",
        "data_rok": "1760 (5 IX)",
        "osoby_i_podmioty": (
            "Stanisław Wójcik [Stanisław Woycik] (aktor); "
            "Wawrzyniec Biegaj (pozwany); "
            "Mateusz Szkoracz (uczciwy, strona dylacji); "
            "Bractwo Tutejsze [Bractwo Różańca Świętego Konwentu Kraśnickiego] (strona sporu); "
            "Wawrzyniec Pokarski (PK, pozwany)"
        ),
        "kategoria": "Dekret i dylacja",
        "opis_sprawy": (
            "Dokończenie dekretu Wójcika i Biegaja: pozwany idzie do więzienia do zaspokojenia, obie strony mają ściąć "
            "gruszkę ze swojej strony pod wadium dwie 14 grzywien i 3 dni wieży oraz grzywną sądowi per medium. "
            "'Sub eodem actu': dylacja dla Mateusza Szkoracza w sprawie z Bractwem tutejszym. Następnie sprawa "
            "zaoczna przeciwko Wawrzyńcowi Pokarskiemu P.K., który nie stawił się na drugim terminie (cd. na skanie #383)."
        ),
        "kwoty_i_podatki": "28 grzywien (dwie czternaście wadium); 1 grzywna (sądowi)",
        "transkrypcja": (
            "...sądowi per medium. Po przeczytanym Dekrecie pozwany ma puść na więzienie y puty siedzieć będzie puki "
            "stronie y sądowi nie uspokoy, y to Sąd nasz między temiż stronami nakazuie strony teyże gruszki iak będą "
            "rznęli, ażeby według Prawa iak będą rznęli każdy z swoiey strony zcinać powinni sub vadio grzywien dwie "
            "czternaście wieży dni trzy, także y sądowi per medium grzywna. Mocą zwierzchności naszey przykazuiemy, "
            "obie strony kontentowały się.\n"
            "Sub eodem actu.\n"
            "Daie sąd nasz Dylacyą uczciwemu Mateuszowi Szkoraczowi z Bractwem Tuteyszym putey pukiey się nie rozsądzi, "
            "y Dekretu finalnego suerendować wyżey wyrażony Mateusz Szkoracz nie będzie.\n"
            "Sub eodem actu.\n"
            "Ponieważ uczciwy Wawrzyniec Pokarski PK za drugiem Terminem nie..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 383,
        "pagina": "fol. 188v",
        "data_rok": "1760 (5 IX i 10 IX)",
        "osoby_i_podmioty": (
            "Wawrzyniec Pokarski (contumax); "
            "Franciszek Barankiewicz (ławnik kraśnicki, poszkodowany); "
            "Szymon Knieszowski (ławnik, wyznaczony do wizji); "
            "Adam Radło (ławnik, wyznaczony do wizji); "
            "Bartłomiej Celej [Bartł: Celey] (obwiniony o szkodę); "
            "Kazimierz Celej [Kazie: Celey] (obwiniony o szkodę)"
        ),
        "kategoria": "Dekret zaoczny i wizja",
        "opis_sprawy": (
            "Dokończenie dekretu zaocznego ('contumax') przeciwko Wawrzyńcowi Pokarskiemu: 5 grzywien sądowi per medium "
            "i więzienie do zaspokojenia kondemnaty. Nowa sesja: Feria 4ta ante Festum Exaltationis S. Crucis "
            "(10 IX 1760 r.) — wizja ławnika Franciszka Barankiewicza przy ławnikach Szymonie Knieszowskim i Adamie "
            "Radle w sprawie szkody w tatarce (30 snopów i wypasienie dwóch kawałków do gościńca); winą obarcza "
            "Bartłomieja i Kazimierza Celejów."
        ),
        "kwoty_i_podatki": "5 grzywien (kara zaoczna)",
        "transkrypcja": (
            "...nie stanął, więc wedle Prawa Maydeburskiego Contumax zostaie, naprzód za nieposłuszeństwo Prawa "
            "pozwany ma dać grzywien 5. sądowi per medium y wieży puty siedzieć będzie puki stronie kondemnaty nie "
            "zaspokoi, a dopiero po uczynioney satysfakcyi do sądu przypuszczony będzie pozwany.\n"
            "Actum Coram Officyo advocatiali et Scabinali Jurato Crasni: Ferya 4ta Ante Festum Exaltationis "
            "Sancti Crucis proxima 1760 anno.\n"
            "Wizya wyprowadzona przez Sławet: Franciszka Barankiewicza ŁK: ktory uprosiwszy sobie Urzędu ktoren Urząd "
            "Destynował Sławet: Mężów Szymona Knieszowskiego y Adama Radła ŁK: ktorzy to mężowie uznali szkody w "
            "tatarce wyżey wyrażonego Pana Barankiewicza Snop 30. Teyże tatarce z pięć... dwóch kawałków zostało "
            "od miedzy... do gościńca wypasioney, winę daie uczciwym Bartł: y Kazie: Celeyom."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 384,
        "pagina": "fol. 189r (przekr. 188)",
        "data_rok": "1760 (11 IX)",
        "osoby_i_podmioty": (
            "Łukasz Knieszowski (burmistrz kraśnicki, poszkodowany i prowadzący wizję); "
            "Matyasz Fruga (świadek wizji); "
            "Kazimierz Młynarski (świadek wizji); "
            "Andrzej Rzatkowski (świadek wizji); "
            "Adam Posuniak (obwiniony o okaleczenie wieprzka i grodzenie płotu); "
            "Jakub Grzymek (dawny sąsiad płotu); "
            "Wojciech Pieniążkowski (sąsiad)"
        ),
        "kategoria": "Wizje (szkoda i granica)",
        "opis_sprawy": (
            "Sesja z 11 IX 1760 r. (Feria 5ta ante Festum Exaltationis S. Crucis). Wizja szkody wieprzka roczniaka "
            "burmistrza Łukasza Knieszowskiego przez sąsiadów Matyasza Frugę, Kazimierza Młynarskiego i Andrzeja "
            "Rzatkowskiego (oszacowana na 3 złt 24 gr, wina na Adama Posuniaka). 'Sub eodem actu': wizja gruntu i sadu "
            "Adama Posuniaka, który wgrodził płot w drogę (dawny dukt od Jakuba Grzymka i Wojciecha Pieniążkowskiego; "
            "cd. na skanie #385)."
        ),
        "kwoty_i_podatki": "3 złt 24 gr (szacunek szkody wieprzka)",
        "transkrypcja": (
            "Actum Coram Officyo Advocatiali et Scabinali Jurato Crasnicensi Ferya 5ta Ante Festum Exaltationis "
            "Sacti Crucis proxima 1760 anno.\n"
            "Wizya szkody wieprzka roczniaka Sławet: Łukasza Knieszowskiego Burm: Krasni: ktory sobie uprosił sąsiadów "
            "uczciwych mężów Matyasza Frugę, Kazimierza Młynarski, Andrzey Rzatkowski ktorzy to mężowie uznali tego "
            "wieprzka okaleczonego, y taxowali złot 3 gr 24. winę daie uczciwemu Adamowi Posuniakowi.\n"
            "Sub eodem actu.\n"
            "Wizya tegoż sławet: Łukasza Knieszowskiego gruntu y sadu uczciwego Adama Posuniaka ktory to płot wgrodził "
            "w drogę, a przedtym płot był od uczciwego Jakuba Grzymka y tendy szedł dukt dawnemi czasy, z drugiey "
            "strony uczciwego Woyciecha Pieniażkowskiego także płot nie zagrodzony od Domostwa wyżey wyrażonego Łukasza "
            "Knieszowskiego..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 385,
        "pagina": "fol. 189v",
        "data_rok": "1760 (11 IX)",
        "osoby_i_podmioty": (
            "Matyasz Fruga (świadek wizji); "
            "Jakub Grzymek (wspomniany); "
            "Wawrzyniec Pilaszkiewicz (MK, aktor); "
            "Andrzej Łędzina (PK, pozwany); "
            "Łędzinowa [żona Andrzeja Łędziny] (pozwana); "
            "XX Franciszkanie [Kanonicy / Franciszkanie] (zwierzchność gruntu)"
        ),
        "kategoria": "Wizja i dylacja",
        "opis_sprawy": (
            "Dokończenie wizji Łukasza Knieszowskiego (zeznanie Matyasza Frugi o dawnym dukcie przy płocie Jakuba Grzymka). "
            "'Sub eodem actu': sprawa Wawrzyńca Pilaszkiewicza M.K. przeciwko Andrzejowi Łędzinie P.K. i jego żonie o "
            "kupno domku na gruncie XX Franciszkanów za 3 złt — sąd wyznacza dylację do dnia jutrzejszego. Na dole "
            "początek manifestacji (cd. na skanie #386)."
        ),
        "kwoty_i_podatki": "3 złt (zadatek/zapłata za domek)",
        "transkrypcja": (
            "...Knieszowskiego, jako uczciwy Matyasz Fruga zeznał rzetelnie y tego gruntu wiadomość że dukt był od "
            "płotu Jakuba Grzymka koło gruszki wedle płotu stał, y tey gruszki kiedy nie były na drogę padały.\n"
            "Sub eodem actu.\n"
            "W sprawie przez uczciwego Wawrzyńca Pilaszkiewicza MK: aktora sprawy osobiście z iedney, a pozwanego "
            "uczciwego Andrzeia Łędziny PK o żony jego osobiscie z drugiey, a to ratione kupienia Domku na gruncie "
            "Wieleb: Jchmościów XX Franciszkanów, o ktory Domek aktor zapłaciwszy rzetelnie dawszy pieniędzy 3 złt. "
            "Sąd nasz obopulny daie Dylacyą do dnia jutrzeyszego, ponieważ pozwany nie stanął do sądu, więc obie "
            "strony bez pozwu stawać powinni, a dopiero sądu naszego surowa nastąpi Egzekucya.\n"
            "Sub eodem actu.\n"
            "Przed Urzędem y aktami Ninieyszemi..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 386,
        "pagina": "fol. 190r (przekr. 189)",
        "data_rok": "1760 (11 IX)",
        "osoby_i_podmioty": (
            "Franciszek Barankiewicz (ławnik kraśnicki, manifestant); "
            "Jan Łopata (PK, pozwany); "
            "Walenty Zalewski [Walenty Zaluski] (szlachetnie urodzony dzierżawca folwarku XX Franciszkanów Zawichojskich)"
        ),
        "kategoria": "Manifestacja i wizja",
        "opis_sprawy": (
            "Dokończenie manifestacji ławnika Franciszka Barankiewicza przeciwko Janowi Łopacie P.K. o zniesławienie przy "
            "kupnie domku (obelgi wobec manifestanta i jego córki oraz zarzut wyzyskiwania przedmieszczan). 'Sub eodem actu': "
            "początek wizji szlachetnie urodzonego Walentego Zalewskiego [Zaluski], dzierżawcy folwarku XX Franciszkanów "
            "Zawichojskich (cd. na skanie #387)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...stanowszy personaliter Sławet: Franciszek Barankiewicz Ł.K: solennie y iak naysolenniey manifestował się "
            "y protestował przeciw uczciwego Jana Łopaty PK. ktory zapomniawszy Boiaźni Pana Boga y Miłości Bliźniego, "
            "tudzież o Prawie ktory wielkiemy zaostrzone karaniami manifestantowi gnietuka żydicy mówił te słowa żeś "
            "nie godzien wiary, też y do tego w tey materyi kupienia Domku mówił wyzywaiąc pan Łypa, córko ty kurwo, "
            "y ty zły sąsiedzie w ktorey materyi manifestant maiąc tak wielką krzywdę qtem atq[ue] qtem Manifestat[ur] "
            "et protestat[ur]. W czymże także manifestantowi zadał że nie winie przedmieszczanów poniewirasz y bierzesz "
            "od nich Bri...\n"
            "Sub eodem actu.\n"
            "Wyzia wyprowadzona przez slachetnie urodzonego Jgomości Pana Walentego Zaluskiego dzierżawcy folwarku Ichmościów..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 387,
        "pagina": "fol. 190v",
        "data_rok": "1760 (11 IX i 12 IX)",
        "osoby_i_podmioty": (
            "Walenty Zalewski [Walenty Zaluski] (dzierżawca folwarku XX Franciszkanów Zawichojskich); "
            "XX Franciszkanie Zawichojscy [Franciszkanie Zawichojscy] (właściciele folwarku); "
            "Łukasz Knieszowski (burmistrz kraśnicki); "
            "Grzegorz Pilaszkiewicz (prezydent); "
            "Antoni Suliczyński (ławnik); "
            "Józef Gąska (obwiniony o szkodę); "
            "Walenty Biegaj (obwiniony o szkodę); "
            "Zięć Słomkowskiego (obwiniony o szkodę)"
        ),
        "kategoria": "Wizja i sprawa zaoczna",
        "opis_sprawy": (
            "Dokończenie wizji szkody w owsie na półłanku folwarku XX Franciszkanów Zawichojskich (1 kopa i 10 snopów), "
            "odbytej przez burmistrza Łukasza Knieszowskiego, prezydenta Grzegorza Pilaszkiewicza i ławnika Antoniego "
            "Suliczyńskiego; winą obarczono Józefa Gąskę, Walentego Biegaja i zięcia Słomkowskiego. Nowa sesja: Feria 6ta "
            "ante Festum Exaltationis S. Crucis (12 IX 1760 r.) — sprawa z powództwa Walentego Zaluskiego przeciwko "
            "Józefowi Gąsce i Walentemu Biegajowi (cd. na skanie #388)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...Ichmościów X. Franciszkanów Zawichoyskich, ktory maiąc szkodę wielką w owsie na półłanku swoim, na ktorą "
            "szkodę uprosił sobie urzędu całego ażeby destynowani na tę wyzyą byli więc urząd wyszedłszy obopulny "
            "naprzód sławet: Mężowie Łukasz Knieszowski Burm: Grzegorz Pilaszkiewicz Prezyd: Antoni Suliczyński Ł.K: "
            "uznali szkody kopę iednę snopów 10, winę daie tey szkody uczciwym Jozefowi Gąsce, Walentemu Biegayowi, "
            "zięciowi Słomkowskiego.\n"
            "Actum Coram Officyo Advocatiali et Scabinali Jurato Crasnic: Ferya 6ta ante Festum Exaltationis "
            "Sanct. Crucis proxima 1760 anno.\n"
            "Ponieważ uczciwi Jozef Gąska y Walenty Biegay PK: nie stanęli za pozwem Slachetnie urodzonego Jgomości "
            "Pana Walentego Zaluskiego Dzierżawcy Wielebnych Jchmościów X. Franciszkanów Zawichoyskich z folwarku..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 388,
        "pagina": "fol. 191r (przekr. 190)",
        "data_rok": "1760 (12 IX)",
        "osoby_i_podmioty": (
            "Walenty Zalewski [Walenty Zaluski] (powód); "
            "Józef Gąska (contumax); "
            "Walenty Biegaj (contumax); "
            "Grzegorz Widomski (pracowity ze wsi Sulowa); "
            "Aron rzeźnik [Aruś rzeźnik] (niewierny obywatel kraśnicki)"
        ),
        "kategoria": "Dekret zaoczny i areszt",
        "opis_sprawy": (
            "Dokończenie dekretu zaocznego ('Contumaces') na Józefa Gąskę i Walentego Biegaja: 6 grzywien sądowi per "
            "medium i więzienie do zaspokojenia kondemnaty. 'Sub eodem actu': zapisanie aresztu pracowitego Grzegorza "
            "Widomskiego ze wsi Sulowa, który sprzedał wołaka niewiernemu Arusiowi rzeźnikowi kraśnickiemu."
        ),
        "kwoty_i_podatki": "6 grzywien (kara zaoczna)",
        "transkrypcja": (
            "...z folwarku Leżącym w Krasniku, ktoren to wyżey wyrażony Jgomość wyprowadził wyzyą urzędną y satysfakcyą "
            "urzędowi uczynił, strony szkody w owsie na półłanku znaczney, więc sąd nasz za nieposłuszeństwo Prawa "
            "naznaczył Contumaces, według Prawa Maydeburskiego, ażeby Parti actora Dali pozwani grzywien 6. Judicyo "
            "per medium, y w więży siedzieć będą puki stronie kondemnaty nie zniosą y satysfakcyi nie uczynią, a "
            "dopiero po uczynioney satysfakcyi sądu naszego surowa nastąpi Egzekucya y Dekret.\n"
            "Sub eodem actu.\n"
            "Areszt zapisany w urzędzie naszym jako Pracowitego Grzegorza Widomskiego ze wsi Sulowa ktory przedał "
            "wołaka niewiernemu Arusiowi rzeźnikowi obywatel: krasni: ktoren areszt przyięty jest.\n"
            "Sub eodem actu."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 389,
        "pagina": "fol. 191v",
        "data_rok": "1760 (12 IX)",
        "osoby_i_podmioty": (
            "Lewek Szymonowicz (starozakonny obywatel kraśnicki, obdukowany i aktor); "
            "Matyasz Radwan (pracowity poddany ze wsi Polichny, pozwany)"
        ),
        "kategoria": "Obdukcja i sprawa o pobicie",
        "opis_sprawy": (
            "Obdukcja starozakonnego Lewka Szymonowicza obywatela kraśnickiego (rana na lewej ręce od uderzenia żelazem, "
            "rana krwawa na lewej skroni na 3 członki długa i 2 szeroka od pchnięcia żelazem); winą obarcza chłopa ze "
            "wsi Polichny. 'Sub eodem actu': sprawa Lewka Szymonowicza przeciwko poddanemu Matyaszowi Radwanowi ze wsi "
            "Polichny o pobicie (cd. na skanie #390)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "Obdukcya Starozakonnego Lewka Szymonowicza obywat: Krasnick:, ktory przyszedłszy do Urzędu naszego "
            "prezentował rany swoie, naprzód na lewey ręce rana od uderzenia żelaza do krwi zbita na członku jednym "
            "wszerz w dłuż, na lewey skroni od żelaza kończemi pchnięty do raz krwawy, zapuchły y krwią zality na "
            "członków trzy długością, szerokością na członków dwa długością winę Pracowitemu ze wsi Polichny y tego "
            "chłopa zna z Imienia.\n"
            "Sub eodem actu.\n"
            "W sprawie przez Starozakonnego Lewka Szymonowicza obywat: krasni: aktora sprawy iedney a obwinionego "
            "Matyasza Radwana ze wsi Polichny poddanego, a to ratione pobicia..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 390,
        "pagina": "fol. 192r (przekr. 191)",
        "data_rok": "1760 (12 IX)",
        "osoby_i_podmioty": (
            "Lewek Szymonowicz (aktor i taksator); "
            "Matyasz Radwan (pozwany); "
            "Radwanowa [żona Matyasza Radwana] (zeznająca przed sądem); "
            "Herszko Lewkowicz [Herszek Lewkowicz] (starozakonny krawiec, taksator); "
            "Franciszek Frankiewicz (oddający fanty po śmierci ojca)"
        ),
        "kategoria": "Dekret i taksacja fantów",
        "opis_sprawy": (
            "Dokończenie sprawy Lewka Szymonowicza z Matyaszem Radwanem: pozwany za pobicie i rany krwawe ma zapłacić "
            "aktorowi 4 grzywny, sądowi per medium oraz ponieść karę 20 plag ('grzywien cielesnych') za publikę w urzędzie. "
            "'Sub eodem actu': taksacja starego zielonego kontusza i niebieskiego żupana na 20 złt przez krawców "
            "Lewka Szymonowicza i Herszka Lewkowicza — fanty przyniósł do urzędu Franciszek Frankiewicz po śmierci ojca."
        ),
        "kwoty_i_podatki": "4 grzywny (kara); 20 złt (taksacja kontusza i żupana)",
        "transkrypcja": (
            "...cia aktora, jako się aktor skarżył y obdukcyą uczynił, y pozwanego żona sama wyszedłszy przed sądem "
            "naszym że Lewka zasponował y do kamienia się porwał, Sąd nasz uważywszy między stronami kontrowersyą "
            "nakazuie, ażeby pozwany za pobicie y rany krwawe ma dać aktorowi grzywien 4 sądowi per połowę, za publikę "
            "zaś urzędu pozwany ma odebrać grzywien cielesnych 20.\n"
            "Sub eodem actu.\n"
            "Taxa kontusza starego zielonego y żupana niebieskiego dobrze przechodzonego, ktorych to fantów taxa "
            "złot 20. Taxowali starozakonni Lewek Szymonowicz y Herszek Lewkowicz krawcy y obyw: krasni: te fanty "
            "przyniosł do Urzędu naszego Franciszek Frankiewicz po śmierci oyca swego.\n"
            "Sub eodem actu."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 391,
        "pagina": "fol. 192v",
        "data_rok": "1760 (12 IX)",
        "osoby_i_podmioty": (
            "Grzegorz Widomski (pracowity z Sulowa, znak krzyża); "
            "Aron rzeźnik [Aron] (niewierny rzeźnik, dłużnik); "
            "Ksiądz Opat [Jaśnie Wiel. JMć X. Opat] (pan Sulowa); "
            "Pan Ekonom (ekonom); "
            "Andrzej Siemiątkowski (szlachetnie urodzony, kwitujący urząd)"
        ),
        "kategoria": "Ugoda i kwitacja",
        "opis_sprawy": (
            "Sprawa pracowitego Grzegorza Widomskiego ze wsi Sulowa (poddanego Jaśnie Wiel. X. Opata) o 20 złt długu "
            "od niewiernego rzeźnika Arona: zgodnie z ugodą u rabina i w urzędzie Aron ma oddać 5 złt 4 gr za tydzień "
            "pod groźbą więzienia (z krótką glosą hebrajską poniżej). 'Sub eodem actu': szlachetnie urodzony Andrzej "
            "Siemiątkowski kwituje cały urząd miejski po otrzymaniu pełnej satysfakcji."
        ),
        "kwoty_i_podatki": "20 złt (pretensja); 5 złt 4 gr (ugoda)",
        "transkrypcja": (
            "Ponieważ pracowity Grzegorz Widomski ze wsi Sulowa Jasnie Wiel: Jgomości X. Opata maiąc pretensyą do "
            "Żyda rzeźnika Arona, ktory rzeźnik miał być winien złot 20. Lecz Wiel: Jgomość Pan Ekonom rozsądził ażeby "
            "na te 20 złotych przysiągł, w ktory materyi zgoda stała u Rabina y w urzędzie naszym ażeby niewierny Aron "
            "ma oddać od dnia jutrzeyszego za tydzień złot 5 gro 4., a jeżeli by nie oddał na termin naznaczony o "
            "przedium ma iść w więzy pod takową sumą.\n"
            "Grzegorz Widomski (+).\n"
            "Sub eodem actu.\n"
            "Przed Urzędem y aktami ninieyszemi stanowszy personaliter Slachetnie urodzony Andrzey Siemiątkowski "
            "odebrawszy od urzędu satysfakcyą Urząd cały wieczenemi czasy kwituie y wolnemi czyni na co dla lepszey "
            "wiary podpisuie się. Andrzey Siemiątkowski."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 392,
        "pagina": "fol. 193r (przekr. 192)",
        "data_rok": "1760 (12 IX)",
        "osoby_i_podmioty": (
            "Antoni Sulik (magister cechu szewskiego, ławnik, manifestant); "
            "Kazimierz Młynarski (pierwszy cechmistrz, pozwany); "
            "Wojciech Stachowicz (świadek, brat cechowy); "
            "Szymon Nowacki (świadek, brat cechowy)"
        ),
        "kategoria": "Manifestacja cechowa",
        "opis_sprawy": (
            "Manifestacja sławetnego Antoniego Sulika, magistra cechu szewskiego i ławnika kraśnickiego, przeciwko "
            "pierwszemu cechmistrzowi Kazimierzowi Młynarskiemu o zniewagę i zarzut zdrady cechu ('tyś nas zaprzedał "
            "udałeś nas do Dworu y nie powinieneś między nami rządzić'); na świadków powołani Wojciech Stachowicz i "
            "Szymon Nowacki."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi stanowszy personaliter Sław: Antoni Sulik Cechu Szewskiego magister "
            "y do tego ŁK: solennie y iak naysolenniey manifestował się y protestował przeciwko uczciwego Kazimierza "
            "Młynarskiego Pierwszego Cechmistrza, ktory zapomniawszy miłości Pana Boga y bliźniego, śmiał manifestanta "
            "posponować temi słowy tyś nas zaprzedał udałeś nas do Dworu y nie powinieneś między nami rządzić bo ja "
            "Cechmistrzem, toż samo zaoknem w obu na manifestanta testował, o co manifestant jnkwizycyami dowodzić "
            "będzie, Woyciechem Stachowiczem y Szymonem Nowackim tegoż kunsztu Braci, w ktory materyi qtem atq[ue] "
            "qtem Manifest[atur] et protest[atur]."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 393,
        "pagina": "fol. 193v",
        "data_rok": "1760 (17 IX)",
        "osoby_i_podmioty": (
            "Jakub Pawłoski (mieszczanin kraśnicki, strona ugody); "
            "Marcin Kwiatkowski (szwagier Jakuba Pawłoskiego, strona ugody); "
            "Wojciech Potokowicz [Antoni / Wojciech Potokowicz] (komplanator); "
            "Kazimierz Młynarski (mieszczanin kraśnicki, komplanator); "
            "Agnieszka Pawłoska (żona Jakuba Pawłoskiego)"
        ),
        "kategoria": "Komplanacja (ugoda rodzinna)",
        "opis_sprawy": (
            "Sesja z 17 IX 1760 r. (Feria 4ta ante Festum S. Mathei). Ugoda między Jakubem Pawłoskim a jego szwagrem "
            "Marcinem Kwiatkowskim o domostwo i ogródek, zawarta za pośrednictwem Wojciecha Potokowicza i Kazimierza "
            "Młynarskiego: Kwiatkowski ustępuje 20 złt Jakubowi Pawłoskiemu i żonie jego Agnieszce dożywocie "
            "(cd. na skanie #394)."
        ),
        "kwoty_i_podatki": "20 złt (ustąpienie Kwiatkowskiego)",
        "transkrypcja": (
            "Actum Coram Officyo Advocatiali et Scabinali Consulari Jurato Crasnic: Ferya 4ta Ante Festum Sancti "
            "Mathei proxima 1760 anno.\n"
            "Ponieważ uczciwy Jakub Pawłoski M.K. maiąc sprawę z uczciwym Marcinem Kwiatkowskim szwagrem swoim "
            "ratione rożney kłutni a osobliwie Domostwa y ogródka, niechcąc się w dalsze terminy Prawa wdawać, y w "
            "niwecz obracać, więc uprosiwszy sobie komplanatorów godnych ludzi sławet: Mężów Woyciecha Potokowicza, "
            "Kazimierza Młynarskiego M.K., ktorzy Mężowie wyżey wyrażoną stronę ugodzili, naprzód złot: 20. ustąpił "
            "jako to dwadzieścia złotych darował wiecznemi czasy Jakubowi Pawłoskiemu y żonie jego Agnieszce do "
            "żywotnie, z tey racyi że chatkę trzymać będzie na siebie y do tey chatki Jakub Pawłoski interesować się..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 394,
        "pagina": "fol. 194r (przekr. 193)",
        "data_rok": "1760 (17 IX)",
        "osoby_i_podmioty": (
            "Marcin Kwiatkowski (strona ugody, znak krzyża); "
            "Jakub Pawłoski (strona ugody, znak krzyża); "
            "Walenty Jorgiel [Walenty Jargiel] (mieszczanin kraśnicki, aktor); "
            "Szymon Knieszowski (ławnik kraśnicki, pozwany)"
        ),
        "kategoria": "Komplanacja i sprawa gruntowo-leśna",
        "opis_sprawy": (
            "Dokończenie komplanacji Marcina Kwiatkowskiego (+) i Jakuba Pawłoskiego (+) pod wadium cztery 14 grzywien "
            "i 4 niedziele wieży. 'Sub eodem actu': sprawa Walentego Jargiela M.K. przeciwko ławnikowi Szymonowi "
            "Knieszowskiemu o zabranie słupów z lasu przez synów pozwanego oraz wypasienie szkody (cd. na skanie #395)."
        ),
        "kwoty_i_podatki": "56 grzywien (czwory czternaście wadium)",
        "transkrypcja": (
            "...interesować się nie powinien, stypy także Jakubowi Pawłoskiemu darował y komin ktory sprawił za "
            "swoie pieniądze, także darował szyna zaś wolna jest Marcinowi do Dębu, puty pukiey swoiey mieć nie "
            "będzie, a jeżeliby kiedy strony między sobą jako kołwiek uczynili zwadkę y jeden drugiemu w kołwiek "
            "zadał wadium zapisuie się grzywien czwory czternaście y wieży niedziel 4. Na co dla lepszey wiary y "
            "uwagi jako nie umieiący pisać znakiem krzyża świętego utwierdzaią.\n"
            "Marcin Kwiatkowski (+), Jakub Pawłoski (+).\n"
            "Sub eodem actu.\n"
            "W sprawie przez uczciwego Walentego Jargiela Mies: Krasni: aktora sprawy iedney osobiscie a pozwanego "
            "Sławet: Szymona Knieszowskiego ŁK: z drugiey osobiscie, a to ratione słupów z lasu wziętych przez "
            "pozwanego synów jako się aktor skarżył y do tego aktor skarżył się że za potrąceniem wypasiony była "
            "szkoda, jako się pozwany..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 395,
        "pagina": "fol. 194v",
        "data_rok": "1760 (17 IX)",
        "osoby_i_podmioty": (
            "Walenty Jorgiel [Walenty Jargiel] (aktor); "
            "Szymon Knieszowski (ławnik, pozwany i manifestant); "
            "Antoni Łacheń (parobek u Łukasza Łatki, aresztowany); "
            "Łukasz Łatka (gospodarz parobka); "
            "Szachna wdowa [Szachona wdowa] (starozakonna, aresztująca)"
        ),
        "kategoria": "Dekret, areszt i manifestacja",
        "opis_sprawy": (
            "Dokończenie dekretu w sprawie Walentego Jargiela i Szymona Knieszowskiego (strony mają się ugodzić przez "
            "przyjaciół pod groźbą surowego osądzenia przez sąd). 'Sub eodem actu': areszt na parobka Antoniego Łachnia "
            "służącego u Łukasza Łatki, położony przez starozakonną wdowę Szachonę za dług za trunek. Poniżej początek "
            "manifestacji Szymona Knieszowskiego (cd. na skanie #396)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...przyznał się, w ktorey materyi obie strony zgodzili się między sobą nie odświadczywszy się ludźmi, "
            "Sąd nasz obopulny schiliwszy się do sprawiedliwości nakazuie, ażeby sobie obie strony wziąwszy po "
            "przyiacielu jednym a osobliwie obie strony sądowi naszemu nie stawili świadectwa, między sobą uczynili "
            "zgodę tak strony słupków jako uderzenia także y złodzieystwa, a co się stało z tey racyi słupków, a "
            "jeżeli przyiaciele w tey materyi nie zgodzą strony, sąd nasz swego czasu Egzekucyą surową osądzi, aktor "
            "kontentował się Dekretem.\n"
            "Sub eodem actu.\n"
            "Areszt położony na parobka Łachnia Antoniego ktory służy u uczciwego Łukasza Łatki y ten areszt z tey "
            "strony trunku ktoren parobek winien, areszt zaś zaszedł od Starozakonney Szachony wdowy obywat: krasni:\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi stanowszy personaliter sław: Szymon Knieszowski ŁK: solennie..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 396,
        "pagina": "fol. 195r (przekr. 194)",
        "data_rok": "1760 (17 IX)",
        "osoby_i_podmioty": (
            "Szymon Knieszowski (ławnik, manifestant); "
            "Walenty Jorgiel [Walenty Jargiel] (MK, pozwany)"
        ),
        "kategoria": "Manifestacje",
        "opis_sprawy": (
            "Dokończenie manifestacji Szymona Knieszowskiego przeciwko Walentemu Jargielowi M.K. o nazwanie go zbójcą "
            "i rozgłaszanie w mieście. 'Sub eodem actu': druga manifestacja Szymona Knieszowskiego przeciwko Walentemu "
            "Jargielowi o niestawienie się na terminie mimo dylacji (cd. na skanie #397)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...y iak naysolenniey Manifestował się y protestował przeciw uczciwego Walentego Jargiela MK: ktory "
            "zapomniawszy Boiaźni Pana Boga y Miłości Bliźniego, tudzież rygoru Prawa, ktore wielkiemi iest zaostrzone "
            "karaniami, Manifestantowi mówił te słowa żeś ty zbóyca, w ktorey materyi manifestant inkwizycyami dowodzić "
            "będzie y do tego ża publika na mieście rozgłasza, w czym manifestant maiąc krzywdę qtem atq[ue] qtem "
            "Manifest[atur] et protest[atur].\n"
            "Sub eodem actu.\n"
            "Przed Urzędem y aktami Ninieyszemi stanowszy personaliter Sław: Szymon Knieszowski, solennie y iak naysolen: "
            "Manifestował się y protestował przeciwko uczciwego Walentego Jargiela MK: o to jako Rzecz dobrze z dylacyi "
            "była na termin naznaczony y urząd cały siedział chcąc uczynić sprawiedliwość, Manifestant stanął y czekał "
            "Decyzyi, ale Walenty..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 397,
        "pagina": "fol. 195v",
        "data_rok": "1760 (17 IX)",
        "osoby_i_podmioty": (
            "Szymon Knieszowski (ławnik, manifestant i pozwany); "
            "Walenty Jorgiel [Walenty Jargiel] (MK, remanifestant)"
        ),
        "kategoria": "Manifestacja i remanifestacja",
        "opis_sprawy": (
            "Dokończenie manifestacji Szymona Knieszowskiego przeciwko Walentemu Jargielowi (narażenie na koszty i "
            "mitręgę przez nieobecność). 'Sub eodem actu': remanifestacja Walentego Jargiela M.K. przeciwko Szymonowi "
            "Knieszowskiemu Ł.K., że to Knieszowski pierwszy nazwał go zbójcą i woli kłótnie niż zgodę (cd. na skanie #398)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...Jargiel miasto stanąć do sądu, z kanipsa [?] siedział y łajał y posłuszny nie był prawu, manifestanta "
            "przyprowadzaiąc do kosztów y mitręgi, w ktorey materyi maiąc zgodę z manifestantem nie winie manifestanta "
            "poniewirał, o co qtem atq[ue] qtem Manifestat[ur] et protestat[ur].\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi stanowszy personaliter uczciwy Walenty Jargiel MK: solennie y iak "
            "naysolenniey Manifestował się y reprotestował, przeciw Sław: Szymona Knieszowskiego ŁK: ktory nie "
            "uważaiąc na Prawo Maydeburskie, naprzód pierwszy manifest uczynił, iako uczciwy Walenty Jargiel miał "
            "zadać y mówić te słowa żeś ty zbóyca, y w tey materyi manifestant nie czuie się do tego y chce zgodę "
            "uczynić, ale Szymon Knieszowski bardzi dla kłutni niżeli zgody do większego Prawa manifestanta przyprowadza, "
            "więc nie..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 398,
        "pagina": "fol. 196r (przekr. 195)",
        "data_rok": "1760 (17 IX i 22 IX)",
        "osoby_i_podmioty": (
            "Walenty Jorgiel [Walenty Jargiel] (remanifestant); "
            "Szymon Knieszowski (pozwany); "
            "Antoni Tokarz (młodzianek PK, obdukowany)"
        ),
        "kategoria": "Remanifestacja i obdukcja",
        "opis_sprawy": (
            "Dokończenie remanifestacji Walentego Jargiela przeciwko Szymonowi Knieszowskiemu. Nowa sesja: Feria 2da "
            "post Festum S. Mathei (22 IX 1760 r.) — obdukcja ran Antoniego Tokarza młodzianka P.K. (rana w tyle "
            "głowy przecięta do kości, rany pod lewym okiem i podbródkiem; cd. na skanie #399)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...nie tylko w tey materyi ale do zguby fortuny y kawałka przyprowadza, w ktorey materyi manifestant jako "
            "naysolenniey qtem atq[ue] qtem Manifestat[ur] et remanifestat[ur].\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasni: Ferya Secunda post Festum Sacti Mathei "
            "Appostoli proxima 1760 anno.\n"
            "Obdukcya uczciwego Antoniego Tokarza Młodzianka PK: ktory przyszedłszy do urzędu naszego prezentował rany "
            "swoie ranne zbite krwawe zapuchłe, naprzód w tył głowy raz przecięty do kości w dłuż na cal jeden w szerz "
            "na pół cala, y koło tey rany pół głowy zapuchło, pod lewym okiem pod spodnicą brwią raz siny, w końcu "
            "oka siniak siniak krwią zasty na ćwierć cala, pod okiem tymże raz siny krwią zasty na dwa cale w dłuż, "
            "w szerz na cal jeden pod tymże okiem cała twarz..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 399,
        "pagina": "fol. 196v",
        "data_rok": "1760 (22 IX i 24 IX)",
        "osoby_i_podmioty": (
            "Antoni Tokarz (młodzianek PK, obdukowany); "
            "Szymon Kobiałka [Szymon Kobiałka alias Wujak] (sprawca pobicia Tokarza); "
            "Antoni Pilaszkiewicz (ławnik kraśnicki, świadek obdukcji); "
            "Franciszek Barankiewicz (ławnik kraśnicki, świadek obdukcji); "
            "Mateusz Zdybł (PK, obdukowany); "
            "Maciej [Maciej syn Adamowej wdowy] (sprawca pobicia Zdybła); "
            "Adamowa wdowa (matka Macieja)"
        ),
        "kategoria": "Obdukcje",
        "opis_sprawy": (
            "Dokończenie obdukcji Antoniego Tokarza (zdarta sukmana i koszula; winą obarcza Szymona Kobiałkę alias "
            "Wujaka; obecni ławnicy Antoni Pilaszkiewicz i Franciszek Barankiewicz). Nowa sesja: Feria 4ta ante Festum "
            "S. Michaelis Archangeli (24 IX 1760 r.) — obdukcja Mateusza Zdybła P.K. (rana nad jagodą, zbita warga, "
            "rozcięcie w gębie; winą obarcza Macieja, syna Adamowej wdowy)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...połowa zapuchła y zasiniata, nos krwią do gęby zbroczony, koszula podarta, na serak sukmana zdarta y "
            "skrwawiona, winę daie... Szymonowi Kobiałce alias Wuyakowi na tey obdukcyi byli sław: Mężowie Antoni "
            "Pilaszkiewicz, Franciszek Barankiewicz ŁK.\n"
            "Actum Coram Officyo Advocatiali et Scabinali Jurato Crasni: Ferya 4ta ante Festum Sancti Michaelis "
            "Archaneli proxima 1760 anno.\n"
            "Obdukcya uczciwego Mateusza Zdybła PK: ktory przyszedłszy do Urzędu naszego prezentował rany swoie krwawe "
            "zbite sine y zapuchłe naprzód na prawey stronie wyżey jagody raz siny na członku jednym krwią zaszły y "
            "zapuchły, na teyże stronie wyższa warga cała zbita, zdrapana y zapuchła, na teyże stronie w samey gębie "
            "raz przecięty na pół członka, y do tego o ziemię był uderzony winę daie Adamowy wdowy synowi na imię Maciey."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 400,
        "pagina": "fol. 196v (dublet mikrofilmu skanu #399)",
        "data_rok": "1760 (22 IX i 24 IX)",
        "osoby_i_podmioty": (
            "Antoni Tokarz (młodzianek PK, obdukowany); "
            "Szymon Kobiałka [Szymon Kobiałka alias Wujak] (sprawca pobicia Tokarza); "
            "Antoni Pilaszkiewicz (ławnik kraśnicki, świadek obdukcji); "
            "Franciszek Barankiewicz (ławnik kraśnicki, świadek obdukcji); "
            "Mateusz Zdybł (PK, obdukowany); "
            "Maciej [Maciej syn Adamowej wdowy] (sprawca pobicia Zdybła); "
            "Adamowa wdowa (matka Macieja)"
        ),
        "kategoria": "Obdukcje (dublet mikrofilmu)",
        "opis_sprawy": (
            "Powtórzona klatka mikrofilmu (dublet skanu #399, fol. 196v): dokończenie obdukcji Antoniego Tokarza "
            "przeciwko Szymonowi Kobiałce alias Wujakowi oraz obdukcja Mateusza Zdybła przeciwko Maciejowi, synowi "
            "Adamowej wdowy."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "[Dublet mikrofilmu strony fol. 196v — por. skan #399]\n"
            "...połowa zapuchła y zasiniata, nos krwią do gęby zbroczony, koszula podarta, na serak sukmana zdarta y "
            "skrwawiona, winę daie... Szymonowi Kobiałce alias Wuyakowi na tey obdukcyi byli sław: Mężowie Antoni "
            "Pilaszkiewicz, Franciszek Barankiewicz ŁK.\n"
            "Actum Coram Officyo Advocatiali et Scabinali Jurato Crasni: Ferya 4ta ante Festum Sancti Michaelis "
            "Archaneli proxima 1760 anno.\n"
            "Obdukcya uczciwego Mateusza Zdybła PK: ktory przyszedłszy do Urzędu naszego prezentował rany swoie krwawe "
            "zbite sine y zapuchłe naprzód na prawey stronie wyżey jagody raz siny na członku jednym krwią zaszły y "
            "zapuchły, na teyże stronie wyższa warga cała zbita, zdrapana y zapuchła, na teyże stronie w samey gębie "
            "raz przecięty na pół członka, y do tego o ziemię był uderzony winę daie Adamowy wdowy synowi na imię Maciey."
        ),
        "link_swa": SWA_URL,
    },
]

out_path = "/home/ubuntu/workspace/Gen/main_data_j37_part16.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)
print(f"Zapisano {len(records)} rekordów do {out_path}")
