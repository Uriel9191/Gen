import json

with open("main_data_j24_part5.json", "r", encoding="utf-8") as f:
    data = json.load(f)

SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990159"

new_scans = [
    {
        "nr_skanu": 126,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 60v",
        "data_rok": "1756",
        "data_szczegolowa": "1756",
        "kategoria": "Dokończenie sprawy Chmarowiczowej; inkwizycja Marcina Budzyńskiego przeciw Tomaszowi Kawce",
        "osoby_i_podmioty": "Jakub Rozmarynowski; Chmarowiczowa; Marcin Budzyński (pracowity); Tomasz Kawka (syn Mikołaja); Mikołaj Kawka (ojciec); Marcin Koza (świadek); Wawrzyniec Tokarczyk (świadek); Tomasz Forman (świadek)",
        "kwoty_podatki": "15 złp; 5 złp; pół garnca piwa",
        "opis_pozycji": "1) Dokończenie zeznania Jakuba Rozmarynowskiego o pogrzebie Chmarowiczowej i kupnie pół garnca piwa. 2) Inkwizycja z powództwa pracowitego Marcina Budzyńskiego przeciw Tomaszowi Kawce synowi Mikołaja: zeznają Marcin Koza (o 15 złp), Wawrzyniec Tokarczyk (o 5 złp na kupno) oraz Tomasz Forman (o lamencie Marcina Budzyńskiego przed izbą).",
        "transkrypcja": (
            "[Dokończenie z fol. 60r:] ...ogrodów do pochowania... że z zmarłą Chmarowiczową... poszedłszy do miasta za pół garnca piwa y z tym go odprawił.\n"
            "Inqwisitiones ex parte Laboriosi Martini Budzyński contra Thomam Kawka filium Nicolai.\n"
            "1mus Testis Honestus Marcin Koza sub consciencia recognovit jako był przy liczeniu złot. 15 y dał Marcinowi Budzyńskiemu... "
            "gdy poszedł z Tomaszem Kawką kupować... y nie było czyli nie zupełne zł 15.\n"
            "2dus Testis Laurentius Tokarczyk sub consciencia recognovit jako Marcin Budzyński odrachował złot. 5 na kupno... "
            "kiedy kupował Marcin Budzyński który rachował pieniądze Tomaszowi Kawce.\n"
            "3tius Testis Tomasz Forman sub consciencia recognovit jako słyszał lament czyli narzekanie Marcina Budzyńskiego tymi słowy: "
            "o dla Boga... ale tego nie widział czym go bił... przed izbą."
        ),
        "uwagi": "Zakończenie sprawy Chmarowiczowej i inkwizycja w sprawie kupna między Budzyńskim a Kawką.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 127,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 61r (pag. 61)",
        "data_rok": "1757",
        "data_szczegolowa": "7 VI 1757 (Feria 3tia ante S. Antonii)",
        "kategoria": "Manifestacja Teresy Słomkowskiej z opiekunem Antonim Pilaszkiewiczem przeciw Antoniemu Petrykowskiemu o spadek",
        "osoby_i_podmioty": "Teresa Słomkowska (wdowa po Kazimierzu); Antoni Pilaszkiewicz (ławnik, opiekun); Kazimierz Słomkowski (niegdyś zmarły mąż); Antoni Petrykowski (sławetny); Jędrzej Petrykowski (1. mąż); Marcin Skowroński [Skorowicz?] (2. mąż); Paweł Słomkowski (nieboszczyk)",
        "kwoty_podatki": "50 złp; 20 złp; 5 złp; 40 złp",
        "opis_pozycji": "Manifestacja z 7 VI 1757 r. (Feria 3tia ante Festum S. Antonii) wdowy Teresy Słomkowskiej w asyście opiekuna ławnika Antoniego Pilaszkiewicza (wyznaczonego w testamencie zmarłego Kazimierza Słomkowskiego) przeciw sławetnemu Antoniemu Petrykowskiemu o niesłuszne pretensje do niwki po zmarłej żonie (1° voto za Jędrzejem Petrykowskim, 2° voto za Marcinem Skowrońskim) i rozliczenia 50 złp, 20 złp i 5 złp.",
        "transkrypcja": (
            "Actum In Officio Advocatiali et Scabinali Jurato Cras. Feria 3tia ante Festum S. Antonii proxima 1757 Anno [7 VI 1757].\n"
            "Przed tymże Urzędem y Aktami personaliter stanąwszy uciwa Teresa Słomkowska cum Assistentia Sławetnego Antoniego Pilaszkiewicza Ławnika Kras. "
            "opiekuna w Testamencie naznaczonego przez Niegdy Zmarłego Kazimierza Słomkowskiego Męża Manifestantki... manifestowała się przeciw Sław. Antoniego "
            "Petrykowskiego oto który niesłuszne pretensye podnosi do niwki... sukcessorką do niwki... w którym Testamencie niegdy zmarły Paweł Słomkowski "
            "obligował syna swego Kazimierza Słomkowskiego... aby spłacił zł 50 siostrze swoiey z trzeciey części niwki, która była primo voto za Jędrzeiem "
            "Petrykowskim, Secundo voto za Marcinem Skowrońskim [lub Skorowiczem?]... spłacił y drugich... nieboszczykowi Marcinowi zł 20 po tym Antoniemu "
            "Petrykowskiemu na pogrzeb matki swoiey zł 5... wysłał do manifestantki aby te zł 8 zaraz wyłożyła... miał skutek zł 40... [ciąg dalszy na fol. 61v]."
        ),
        "uwagi": "Paginacja 61; złożony spór spadkowy po rodzinie Słomkowskich i Petrykowskich.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 128,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 61v",
        "data_rok": "1757",
        "data_szczegolowa": "7 VI 1757",
        "kategoria": "Dokończenie manifestacji Teresy Słomkowskiej; remanifestacja Antoniego Petrykowskiego i Jędrzeja Marowicza",
        "osoby_i_podmioty": "Teresa Słomkowska; Antoni Pilaszkiewicz; Kazimierz Słomkowski; Antoni Petrykowski; Jędrzej Marowicz (brat przyrodni); Paweł Słomkowski (niegdyś zmarły)",
        "kwoty_podatki": "40 złp; 50 złp; 18 gr",
        "opis_pozycji": "1) Dokończenie manifestacji Teresy Słomkowskiej i Antoniego Pilaszkiewicza o niesłuszne zatrzymanie kwitów na 40 złp i 18 gr przez Antoniego Petrykowskiego. 2) Remanifestacja sławetnego Antoniego Petrykowskiego i jego brata przyrodniego Jędrzeja Marowicza przeciw Teresie Słomkowskiej i ławnikowi Antoniemu Pilaszkiewiczowi z prezentacją oryginału testamentu Pawła Słomkowskiego.",
        "transkrypcja": (
            "[Dokończenie z fol. 61r:] ...na których się podpisał znakiem krzyża Antoni Petrykowski a teraz się swego podpisu wypiera y niesłusznie do prawnych "
            "terminow y ekspens pociąga manifestantkę... wybrane zaś zł 40 gr 18 Antoni Petrykowski... bez żadney prowizyi wypłacone być powinny... "
            "Manifestantka wraz z Antonim Pilaszkiewiczem jako opiekunem przeciw wyżej wspomnionego Antoniego Petrykowskiego jak naysolemniey iterum atque iterum manifestantur.\n"
            "Sub Eodem Actu. Przed tymże Urzędem y Aktami personaliter stanąwszy Sław. Antoni Petrykowski wraz z uciwym Jędrzeiem Marowiczem Bratem przyrodnim "
            "solennie się manifestowali przeciw uciwey Teresy Słomkowskiey niegdy zmarłego Kazimierza Słomkowskiego pozostałej małżonki y Sław. Antoniego Pilaszkiewicza "
            "Ław. Kras. oto którzy prezentowali wypis z Testamentu niegdy zmarłego Pawła Słomkowskiego... że uciwa Teresa Słomkowska podała pretensyą że jakoby "
            "remanifestant Antoni Petrykowski miał wziąć na swoią... [ciąg dalszy na fol. 62r]."
        ),
        "uwagi": "Kontynuacja sporu Słomkowska vs Petrykowski (ciag dalszy na skanie #129).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 129,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 62r (pag. 62)",
        "data_rok": "1757",
        "data_szczegolowa": "7 VI 1757",
        "kategoria": "Dokończenie remanifestacji Petrykowskiego; areszt Jana Szubartowskiego; manifestacja burmistrza Krzeszowskiego o sznur na pogrzeb",
        "osoby_i_podmioty": "Antoni Petrykowski; Marcin Marowicz; Teresa Słomkowska; Antoni Pilaszkiewicz; Jan Szubartowski (ławnik); Łukasz Krzeszowski (burmistrz); Szymon Marszałkowski (niegdyś wójt); Antoni Panek [Pączek?] (przedmieszczanin)",
        "kwoty_podatki": "5 złp; 20 złp; 20 złp 18 gr (pogrzeb matki)",
        "opis_pozycji": "1) Dokończenie remanifestacji Antoniego Petrykowskiego (rozliczenia 5 złp, 20 złp i 20 złp 18 gr na pogrzeb matki). 2) Krótki areszt Jana Szubartowskiego na intromisję w niwkę, którą chciał kupić burmistrz Łukasz Krzeszowski. 3) Manifestacja burmistrza Łukasza Krzeszowskiego przeciw ławnikowi Janowi Szubartowskiemu (opiekunowi po śp. wójcie Szymonie Marszałkowskim) o kupno sznura i pierwszy sznur na pogrzeb przez Antoniego Panka [Pączka?].",
        "transkrypcja": (
            "[Dokończenie z fol. 61v:] ...zł 5 z czego nie wie aby wziął... Marcin Marowicz zł 20 Antoni zaś Petrykowski wybrał rozmaite rzeczy na różne potrzeby "
            "y na pogrzeb Matki zł 20 gr 18, podpisał zaś swoim znakiem krzyża ręki... przeciw wspomnioney Teresy Słomkowskiey y Antoniego Pilaszkiewicza...\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszemi stanąwszy personaliter Sławet. Jan Szubartowski aresztował intromissyą na niwkę u Kałdowskiey [?] "
            "którą chciał kupić Sławet. Łukasz Krzeszowski Bur. Kras.\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszemi stanąwszy personaliter Sławet. Łukasz Krzeszowski Bur. Kras. solennie y jak naysolemniey manifestował się "
            "y protestował przeciw Sławet. Jana Szubartowskiego Ław. Kras. ktory będąc opiekunem po świętej pamięci... Sławet. Szymona Marszałkowskiego Woyta Kras. "
            "dawnego... maiąc wolę kupić sznur u Kałdowskiey na który dawał pieniądze... y do tego pierwszy sznur na pogrzeb jest przez uciwego [ciąg dalszy na fol. 62v]."
        ),
        "uwagi": "Paginacja 62; pośmiertne rozliczenia po wójcie Szymonie Marszałkowskim.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 130,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 62v",
        "data_rok": "1757",
        "data_szczegolowa": "7 VI 1757",
        "kategoria": "Dokończenie manifestacji Krzeszowskiego; manifestacja Jędrzeja Marowicza przeciw Antoniemu Pilaszkiewiczowi o testament",
        "osoby_i_podmioty": "Antoni Panek [Pączek?] (przedmieszczanin); Szymon Marszałkowski (niegdyś wójt); Antoni Tokarczyk; Jan Szubartowski; Łukasz Krzeszowski; Jędrzej Marowicz; Antoni Pilaszkiewicz (ławnik); Teresa Słomkowska; Paweł Słomkowski",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Dokończenie manifestacji burmistrza Łukasza Krzeszowskiego przeciw Janowi Szubartowskiemu w sprawie kupna sznura u Antoniego Panka [Pączka?] (za wiedzą Antoniego Tokarczyka). 2) Manifestacja uczciwego Jędrzeja Marowicza przeciw ławnikowi Antoniemu Pilaszkiewiczowi o rozbieżności w odpisie testamentu niegdyś Pawła Słomkowskiego i zarzut braku wiarygodności.",
        "transkrypcja": (
            "[Dokończenie z fol. 62r:] ...uciwego Antoniego Panka [lub Pączka?] Przed. Kras. y uważa manifestant nie wiedząc jakim sposobem urosił sobie pretensyą... "
            "gdy umarł Sław. Szymon Marszałkowski Woyt Kras. albo na Antoniego Panka aresztował żeby kupił sznur gdzie Sław. Antoni Tokarczyk negował kupna "
            "Sław. Jan Szubartowski chciał trzymać... o którą to krzywdę swoią manifestant iterum atque iterum manifestat et protestat.\n"
            "Sub Eodem Actu. Przed tymże Urzędem y Aktami personaliter stanąwszy uciwy Jędrzey Marowicz solennie się manifestował przeciw Sław. Antoniemu "
            "Pilaszkiewiczowi oto który śmiał zaprobować manifestantowi gdy chciał juramentem zaprobować że słowa nieuczciwe Teresa Słomkowska przypisała "
            "do Testamentu niegdy zmarłego Pawła Słomkowskiego którego przepisany z oryginału a samo oryginał będzie podany... na co odpowiedział Antoni Pilaszkiewicz "
            "manifestantowi słowa że Wasze jesteś młody do przysięgi nie dajecie wiary... przeciw wspomnianemu Antoniemu Pilaszkiewiczowi iterum atque iterum manifestatur."
        ),
        "uwagi": "Ostatnia część wielowątkowego sporu o testament Pawła Słomkowskiego i dobra po Marszałkowskim.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 131,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 63r (pag. 63)",
        "data_rok": "1757",
        "data_szczegolowa": "28 I 1757 (Feria 6ta post S. Agnetis)",
        "kategoria": "Inkwizycja Macieja Leśniowskiego przeciw Tomaszowi Mazurowi o zaginione pieniądze Katarzyny Leśniowskiej",
        "osoby_i_podmioty": "Maciej Leśniowski; Tomasz Mazur (pracowity); Jadwiga Bąkówna [Baciowna?] (świadek); Katarzyna Leśniowska (Leśniowszczanka); Marianna Frankiewiczówna (świadek)",
        "kwoty_podatki": "3 złp 15 gr (zaginione pieniądze)",
        "opis_pozycji": "Inkwizycja z 28 I 1757 r. z powództwa Macieja Leśniowskiego przeciw pracowitemu Tomaszowi Mazurowi o przywłaszczenie pieniędzy (3 złp 15 gr) z chustki należącej do Katarzyny Leśniowskiej. Zeznają Jadwiga Bąkówna [Baciowna?] i Marianna Frankiewiczówna.",
        "transkrypcja": (
            "Actum In Officio Cons. et Scab. Jurato Crasnicensi Feria 6ta post Festum Sanctae Agnetis Virginis et Martiris proxima 1757 Anno [28 I 1757].\n"
            "Inqwisitiones ex parte Mathiae Leśniowski Contra Laboriosum Thomam Mazur.\n"
            "Jadwiga Bąkówna [lub Baciowna?] zeznała jako widziała że się Tomasz Mazur schylił y trzymał coś w ręku... rzucił na ziemię powtornie się schylił... "
            "w tym punkcie odezwała się Katarzyna Leśniowszczanka że jey zginęło pieniędzy z chustki zł trzy y groszy piętnaście, co słysząc Tomasz Mazur "
            "na szukanie tey że Katarzynie Leśniowszczance wyszedł do sieni... deklarował dać szóstak bity należytego kto by znalazł y oddał... "
            "więcey nie widziała ani słyszała.\n"
            "Powtornie zaś zeznała Marianna Frankiewiczówna żona [?] jako widziała że Paweł... z Katarzyną Leśniowszczanką trącił nogą chustkę z pieniędzmi "
            "ktore schyliwszy się Tomasz [ciąg dalszy na fol. 63v]."
        ),
        "uwagi": "Paginacja 63; dokończenie zeznania Marianny Frankiewiczówny na skanie #132.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 132,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 63v",
        "data_rok": "1757",
        "data_szczegolowa": "28 I i 4 II 1757",
        "kategoria": "Dokończenie inkwizycji Leśniowskiego; sprawa Jana Lubartowskiego o wieprza; początek inkwizycji Kilianka",
        "osoby_i_podmioty": "Tomasz Mazur; Marianna Frankiewiczówna; Katarzyna Leśniowska; Jan Lubartowski; Mikołaj Kawka (świadek); Chrzanowska (wdowa); Bartłomiej Kilianek; Jędrzej Jasion [Jesion]; Wojciech Ćwiek; Bartłomiej Leś [Lesz?]",
        "kwoty_podatki": "10 złp 9 gr / 9 złp (za wieprza)",
        "opis_pozycji": "1) Dokończenie zeznania Marianny Frankiewiczówny o pieniądzach Katarzyny Leśniowskiej. 2) Inkwizycja z 4 II 1757 r. (Feria 6ta post Purificationis) z powództwa Jana Lubartowskiego: zeznaje Mikołaj Kawka o sprzedaży wieprza za 9–10 złp dla wdowy Chrzanowskiej. 3) Początek inkwizycji Bartłomieja Kilianka przeciw Jędrzejowi Jasionowi i Wojciechowi Ćwiekowi (zeznaje Bartłomiej Leś [Lesz?]).",
        "transkrypcja": (
            "[Dokończenie z fol. 63r:] ...Tomasz Mazur podniósł y wziąwszy w drugą rękę... po tym wyszedł do sieni, w tym Katarzyna Leśniowszczanka pytała się z kiem "
            "kto by znalazł pieniądze z chustki... Marianna Frankiewiczówna wymawiała temu Tomaszowi Mazurowi że zabrał te pieniądze z chustki Katarzyny "
            "Leśniowszczanki które deklarował oddać pożyczywszy sobie u Żyda.\n"
            "Feria Sexta post Festum Purificationis B. V. Mariae proxima 1757 Anno [4 II 1757]. Inqwisitio ex parte Famati Joannis Lubartowski.\n"
            "Testis Honestus Mikołay Kawka recognovit jako ja sprzedałem Sław. Janowi Lubartowskiemu wieprza... zchtyr [?] czyli 10 złp... zapłacił Sław. Chrzanowskiej wdowie...\n"
            "Inqwisitiones ex parte Bartholomaei Kilianek contra Andream Jesion et Adalbertum Ćwiek.\n"
            "Testis Bartłomiey Leś [lub Lesz?] sub Jur. recognovit jako przyszedł Bartłomiey Kilianek do gospody oparty na ramionach świadka... [ciąg dalszy na fol. 64r]."
        ),
        "uwagi": "Kontynuacja zeznań w sprawie pobicia Bartłomieja Kilianka na skanie #133.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 133,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 64r (pag. 64)",
        "data_rok": "1757",
        "data_szczegolowa": "4 II 1757",
        "kategoria": "Zeznania w sprawie pobicia Bartłomieja Kilianka przez Jędrzeja Jasiona i Wojciecha Ćwieka",
        "osoby_i_podmioty": "Bartłomiej Leś [Lesz?]; Bartłomiej Kilianek; Jędrzej Jasion [Jesion]; Wojciech Ćwiek; Mateusz Leż [Łeż?]; Rymarczyk; Piotr Kilianek (brat)",
        "kwoty_podatki": "brak",
        "opis_pozycji": "Dokończenie inkwizycji z powództwa Bartłomieja Kilianka przeciw Jędrzejowi Jasionowi [Jesionowi] i Wojciechowi Ćwiekowi: zeznania Bartłomieja Lesia [Lesza?], Mateusza Leża [Łeża?] (z wzmianką o Rymarczyku) oraz Piotra Kilianka (brata poszkodowanego) o nocnej bójce w gospodzie i na dworze.",
        "transkrypcja": (
            "[Dokończenie z fol. 63v:] ...gospodarza... nie widział tylko słyszał kiedy uderzył Kilianka... więcey nie widział ani słyszał.\n"
            "2dus Testis Honestus Mateusz Leż [lub Łeż?] recognovit jako będąc w gospodzie... przyszedł z Rymarczykiem y słyszał że Bartłomiey Kilianek "
            "bił się... wyrwawszy się Jasion bił Kilianka...\n"
            "3tius Testis Piotr Kilianek sub Juramento recognovit jako brat jego Bartłomiey... Jędrzey Jasion uderzył dwa razy... a gdy miał chcieć znowu "
            "uderzyć brat... więcey świadek nie widział ani słyszał."
        ),
        "uwagi": "Paginacja 64; uzupełnia wcześniejsze akta tej samej sprawy ze skanu #93.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 134,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 64v",
        "data_rok": "1757",
        "data_szczegolowa": "1757",
        "kategoria": "Inkwizycja Młynarskiego przeciw Adamowi Posuniakowi (zeznanie Zofii Boguciny)",
        "osoby_i_podmioty": "Kazimierz Młynarski; Adam Posuniak; Zofia Bogucina (świadek)",
        "kwoty_podatki": "brak",
        "opis_pozycji": "Krótka inkwizycja z powództwa sławetnego Młynarskiego przeciw Adamowi Posuniakowi: zeznaje trzeci świadek Zofia Bogucina o upadku Adama Posuniaka na saniach w środę po południu i wołaniu o ratunek.",
        "transkrypcja": (
            "Inqwisitiones ex Parte Famati [Casimiri?] Młynarski contra Adamum Posuniak.\n"
            "Testis 3tius Zofiya Bogucina Recognovit że gdy w środę we środę widziałam jako Adaś Posuniak upadł na saniach aż mu crumpka [?] spadła "
            "y wołał o ratunek... robił ze mną w drodze... stało się to we środę po południu y do domu zderając się, jako więcey nie widział świadek."
        ),
        "uwagi": "Krótki zapis u góry karty; reszta strony pusta.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 135,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 65r (pag. 65)",
        "data_rok": "1757",
        "data_szczegolowa": "13 XII 1757 (Ipso die S. Luciae)",
        "kategoria": "Świadectwo Jana Lubartowskiego o młynie miejskim; inkwizycja Macieja Frugi przeciw szlach. Samuelowi Kosteckiemu",
        "osoby_i_podmioty": "Jan Lubartowski; Maryna [Koza?]; Antoni Panek; Józef Wilk; Maciej Fruga; Samuel Kostecki (szlachetny); Grzegorz Boczkowski (świadek); Katarzyna Leśniowska (panna)",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Świadectwo sławetnego Jana Lubartowskiego z 1757 r. przeciw uczciwej Marynie i Antoniemu Pankowi o odstąpienie od koła młyna miejskiego i Józefa Wilka. 2) Inkwizycja z 13 XII 1757 r. (Ipso Die S. Luciae) uczciwego Macieja Frugi przeciw szlachetnemu Samuelowi Kosteckiemu: zeznaje Grzegorz Boczkowski o gorszącym zachowaniu Kosteckiego wobec panny Katarzyny Leśniowskiej w domu Frugi.",
        "transkrypcja": (
            "Świadectwo Sław. Jana Lubartowskiego 1757 przeciw Uciwej Marynie [Kozie?] y Antoniego Panka o to o koło Młyna Mieyskiego z którego młyna z jakiey "
            "przyczyny ustąpił... Józef Wilk y za czym rozkazem.\n"
            "Ipso Die S. Luciae Inqwisitiones Honesti Mathiae Fruga Contra Nobilem Samuelem Kostecki [13 XII 1757].\n"
            "1mus Testis Gregorius Boczkowski sub Juramento Corporali positis in cruce digitis recognovit jako będąc w domu Macieja Frugi gdzie była pewna panna "
            "Katarzyna Leśniowska w której często zachodził P. Samuel Kostecki... mowiła w ten czas... pisały... bezecne bałamuctwa y krzywdę robił... "
            "aż przyszedł z piątku... nago chodził po izbie nudus corpore pudenda prezentując... Panu Bogu y ludziom... dla tego zgorszenia przyszedł za Panny "
            "Katarzyny Leśniowszczanki... Maciej Fruga jako gospodarz tego domu... perswadował Mości Panu Kosteckiemu żeby w ten sposób zgorszenia nie czynił... "
            "P. Kostecki rzekł... z kurwą... któremu odpowiedział Maciej Fruga Panie tak to u mnie jest dobra... rzekł P. Kostecki... chłopie skurwysynu... "
            "a Maciej Fruga odpowiedział Mości Panie jestem chłop... [ciąg dalszy na fol. 65v]."
        ),
        "uwagi": "Paginacja 65; ostry konflikt obyczajowy szlachcica Samuela Kosteckiego z mieszczaninem Maciejem Frugą.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 136,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 65v",
        "data_rok": "1757",
        "data_szczegolowa": "28 I 1757 (Feria 6ta post Conversionis S. Pauli)",
        "kategoria": "Dokończenie inkwizycji przeciw Samuelowi Kosteckiemu; inkwizycja Macieja Frugi przeciw Jędrzejowi Rzadkowskiemu",
        "osoby_i_podmioty": "Grzegorz Boczkowski; Samuel Kostecki; Maciej Fruga; Jędrzej Rzadkowski; Wojciech Zdybł [Łyba?] (świadek); Sebastian Piotrowski (świadek)",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Dokończenie zeznania Grzegorza Boczkowskiego o wyproszeniu Kosteckiego z domu przez Macieja Frugę. 2) Inkwizycja z 28 I 1757 r. (Feria 6ta post Conversionis S. Pauli) uczciwego Macieja Frugi przeciw Jędrzejowi Rzadkowskiemu: zeznają Wojciech Zdybł [Łyba?] i Sebastian Piotrowski o kłótni i pogróżkach między Frugą a Rzadkowskim.",
        "transkrypcja": (
            "[Dokończenie z fol. 65r:] ...za tym Kostecki chciał ze wszystkim uderzyć w głowę Macieja Frugę... rzuciwszy Kosteckiemu... na stronę... "
            "rozsypał wszystko... Maciej Fruga do komory y przyniósł pieniądze... proszę oddaj co winien jestem... niechay trzyma w domu moim aby więcej tego nie było "
            "zgorszenia y wygnał go z swego domu... więcej świadek nie słyszał ani widział.\n"
            "Inqwisitiones ex Parte Honesti Mathiae Fruga Contra Andream Rzadkowski Fer. 6ta post Festum Conversionis Sancti Pauli Apostoli proxima 1757 Anno [28 I 1757].\n"
            "1mus Testis Honestus Adalbertus Zdybł [lub Łyba?] sub Juramento recognovit jako słyszał że Jędrzey Rzadkowski mowił... że się moja żona... "
            "przyszedł Maciej Fruga do domu... Rzadkowski mowił... niechcesz powiedzieć czego się gniewa... więcey nie widział ani słyszał.\n"
            "2dus Testis Sebastianus Piotrowski sub Juramento recognovit jako słyszał że Maciej Fruga przyszedłszy do domu Rzadkowskiego mowił... "
            "a Jędrzey Rzadkowski odpowiedział powiedz mi czego się gniewa..."
        ),
        "uwagi": "Skany #136 i #137 stanowią dublet mikrofilmowy karty fol. 65v.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 137,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 65v (dublet mikrofilmowy)",
        "data_rok": "1757",
        "data_szczegolowa": "28 I 1757",
        "kategoria": "Dublet mikrofilmowy karty fol. 65v (sprawy Macieja Frugi z Kosteckim i Rzadkowskim)",
        "osoby_i_podmioty": "Grzegorz Boczkowski; Samuel Kostecki; Maciej Fruga; Jędrzej Rzadkowski; Wojciech Zdybł [Łyba?]; Sebastian Piotrowski",
        "kwoty_podatki": "brak",
        "opis_pozycji": "Dublet mikrofilmowy karty fol. 65v (identyczny z klatką #136): dokończenie zeznania przeciw Samuelowi Kosteckiemu oraz inkwizycja Macieja Frugi przeciw Jędrzejowi Rzadkowskiemu.",
        "transkrypcja": (
            "[Dublet mikrofilmowy karty fol. 65v – zob. #136:] ...za tym Kostecki chciał ze wszystkim uderzyć w głowę Macieja Frugę... wygnał go z swego domu.\n"
            "Inqwisitiones ex Parte Honesti Mathiae Fruga Contra Andream Rzadkowski Fer. 6ta post Conversionis S. Pauli 1757 [28 I 1757]. "
            "1mus Testis Adalbertus Zdybł [Łyba?], 2dus Testis Sebastianus Piotrowski."
        ),
        "uwagi": "Powtórna ekspozycja mikrofilmowa karty fol. 65v (dublet skanu #136).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 138,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 66r (pag. 66)",
        "data_rok": "1757",
        "data_szczegolowa": "18 III i 1 VII 1757",
        "kategoria": "Inkwizycja Jana Piestawskiego przeciw Żydówce Wechnie Aronowiczowej; inkwizycja Szymona Marszałkowskiego przeciw Antoniemu Okoniowi",
        "osoby_i_podmioty": "Jan Piestawski; żona Jana Piestawskiego; Wechna Aronowiczowa (Żydówka); Jadwiga Potokowiczowa (świadek); Szymon Marszałkowski (sławetny); Antoni Okoń; Walenty Łafranowski [Łafranski?] (świadek); Stouska [Stróska?]; Wojciech Marszałkowski (brat); Teresa Nowacka (świadek)",
        "kwoty_podatki": "8 złp (dług u Wechny Aronowiczowej)",
        "opis_pozycji": "1) Inkwizycja z 18 III 1757 r. (Feria 6ta ante Dom. Laetare) Jana Piestawskiego przeciw Żydówce Wechnie Aronowiczowej: zeznaje Jadwiga Potokowiczowa o rozliczeniu długu 8 złp przy stole i sporze o rejestra. 2) Inkwizycja z 1 VII 1757 r. (in Vigilia Visitationis) Szymona Marszałkowskiego przeciw Antoniemu Okoniowi: zeznają Walenty Łafranowski [Łafranski?] (o bójce w gospodzie u Stouskiej [Stróskiej?] i pogoni Okonia za Wojciechem Marszałkowskim) oraz Teresa Nowacka.",
        "transkrypcja": (
            "Inqwisitio ex Parte Honorati Joannis Piestawski Contra Judaeam Wechnę Aronowiczową Feria 6ta ante Dom. Laetare proxima 1757 [18 III 1757].\n"
            "1ma Testis Honesta Jadwiga Potokowiczowa sub Consciencia recognovit Jako widziała że Żona Sław. Jana Piestawskiego dawała zł ośm Wechnie "
            "która rogniewawszy się rzuciła po stole te zł ośm y mówiła tejże Piestawskiey... po tym Wechna wzięła te zł ośm... poszli do domu...\n"
            "Inqwisitio ex parte Famati Simonis Marszałkowski contra Antonium Okoń in Vigilia Immaculatae B. Mariae Visitationis 1757 Anno [1 VII 1757].\n"
            "Testis Hon[estus] Walentinus Łafranowski [lub Łafranski?] sub Juramento recognovit Jako będąc w gospodzie u Stouskiey [lub Stróskiey?] "
            "gdzie posprzeczali się... między chłopem z Struży y młynarzem... tamże Antoni Okoń porwał go za rękaw od żupana... uciekał Wojciech Marszałkowski... "
            "2dus Testis Honesta Teresa Nowacka recognovit jako widziała że Antoni Okoń bił Wojciecha Marszałkowskiego [ciąg dalszy na fol. 66v]."
        ),
        "uwagi": "Paginacja 66; ciąg dalszy zeznań w sprawie Marszałkowskiego przeciw Okoniowi na skanie #139.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 139,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 66v",
        "data_rok": "1757",
        "data_szczegolowa": "1 VII 1757",
        "kategoria": "Dokończenie inkwizycji Marszałkowskiego; inkwizycja Stanisława Bryszkiewicza przeciw żonie Jana Szubartowskiego (zeznaje Mendel Turowicz)",
        "osoby_i_podmioty": "Teresa Nowacka; Walenty Łafranowski; Wojciech Marszałkowski; Antoni Okoń; Agnieszka Broniewska [Broniowska?] (świadek); Szymon Krzeszowski (świadek); Stanisław Bryszkiewicz; żona Stanisława Bryszkiewicza; Jan Szubartowski; żona Jana Szubartowskiego; Mendel Turowicz [Murowicz?] (Żyd, obywatel kraśnicki)",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Dokończenie inkwizycji Szymona Marszałkowskiego przeciw Antoniemu Okoniowi (zeznania Teresy Nowackiej, Agnieszki Broniewskiej [Broniowskiej?] i Szymona Krzeszowskiego). 2) Inkwizycja sławetnego Stanisława Bryszkiewicza przeciw żonie Jana Szubartowskiego: zeznaje starozakonny Mendel Turowicz [Murowicz?] obywatel kraśnicki o publicznych wyzwiskach żony Szubartowskiego wobec żony Bryszkiewicza.",
        "transkrypcja": (
            "[Dokończenie z fol. 66r:] ...Wojciecha Marszałkowskiego w chłopa... przybiegłszy Walenty Łafranowski bronił Wojciecha Marszałkowskiego...\n"
            "3tius Testis Agnieszka Broniewska [lub Broniowska?] recognovit jako początku nie widziała... tylko że chłop ze Struży... bił...\n"
            "4tus Testis Famatus Simon Krzeszowski recognovit sub Juramento officii sui zeznał jako widział że Antoni Okoń gonił... Wojciecha Marszałkowskiego... "
            "chwycił Okoń y w jego ręku bił Wojciecha Marszałkowskiego...\n"
            "Sub eodem actu. Inqwisitio ex Parte Famati Stanislai Bryszkiewicz Contra Famati Joannis Szubartowski uxorem.\n"
            "Testis Infidelis Mendel Turowicz [lub Murowicz?] starozakonny przytomny obywatel kras. recognovit jako słyszał że Sławet. Jana żona mówiła "
            "Sławet. Stanislai Bryszkiewicza żonie: ty kurwo... z resztą poszedłem niechcąc tego słuchać..."
        ),
        "uwagi": "Świadectwo Żyda kraśnickiego Mendla Turowicza w sporze żon urzędników miejskich.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 140,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 67r (pag. 67)",
        "data_rok": "1757",
        "data_szczegolowa": "21 VII i 18 X 1757",
        "kategoria": "Manifestacja braci Antoniego i Matyasza Wilczyńskich przeciw pisarzowi Stanisławowi Bryszkiewiczowi",
        "osoby_i_podmioty": "Józef Pyszka [Gyszka?]; Antoni Wilczyński; Matyasz Wilczyński (brat rodzony); Stanisław Bryszkiewicz (burmistrz i pisarz miejski)",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Krótki niedokończony wpis z 21 VII 1757 r. (In Vigilia S. Mariae Magdalenae) z udziałem Józefa Pyszki [Gyszki?]. 2) Manifestacja z 18 X 1757 r. (Feria 3tia S. Hedvigis Proxima) braci rodzonych Antoniego i Matyasza Wilczyńskich przeciw burmistrzowi i pisarzowi miejskiemu Stanisławowi Bryszkiewiczowi o celowe zwlekanie od rana do wieczora i odmowę przyjęcia do akt w sprawie z Józefem Pyszką [Gyszką?].",
        "transkrypcja": (
            "Actum Coram Officio Composito Jurato Cras: Feria Quinta In Vigilia S. Mariae Magdalenae anno Domini 1757 [21 VII 1757].\n"
            "Do Urzędu y aktów niniejszych P. K. stanąwszy personaliter uciwy Jozef Pyszka [Gyszka?] Przed. Kras. który widząc krzywdę swoją osobliwie...\n"
            "Actum Coram officio Advocatiali et Scabinali Jurato Cras: Feria 3tia S. Hedvigis Proxima Anno 1757 [18 X 1757].\n"
            "Przed urzędem y aktami niniejszemi P. K. stanąwszy personaliter uciwi Antoni Wilczyński y Matyasz Wilczyński bracia rodzeni którzy manifestowali się "
            "przeciw Sławet. Stanisława Bryszkiewicza Bur. y Pisarza Mieyskiego który trzymając urząd Pisarski nie chciał manifestantom przyjąć do aktów pilnych "
            "w sprawie z uciwym Jozefem Pyszką [Gyszką?] maiąc prawo y cały dzień manifestanci od rana stali do wieczora y po tym na ratuszu o tey samej sprawie "
            "czekali manifestanci y nie mogąc się doczekać solennie y jak naysolemniey iterum atque iterum manifestat et protestat."
        ),
        "uwagi": "Paginacja 67; skarga na opieszałość kancelarii miejskiej Stanisława Bryszkiewicza.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 141,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 67v",
        "data_rok": "1758",
        "data_szczegolowa": "1758",
        "kategoria": "Przysięga Antoniego Kottona o 15 złp; wykaz długów po Janie Cebei [Cebeju?]",
        "osoby_i_podmioty": "Antoni Kottong [Kotton?]; Wawrzyniec Pilaszkiewicz; Jan Cebej [Cebeja?]; Jan Cela; Patko [Pałka?]; Jan Mikołaj Nowak",
        "kwoty_podatki": "15 złp; 16 złp; 12 złp",
        "opis_pozycji": "1) Rota przysięgi Antoniego Kottona [Kottonga?] potwierdzającej, że nie przechowywał ani zboża, ani pieniędzy od Wawrzyńca Pilaszkiewicza ponad 15 złp (12 złp odebrane, 16 złp). 2) Zapis w imieniu Katarzyny dotyczący posesji po Janie Cebei [Cebeju?] i rozliczeń z Janem Celą, Patkiem [Pałką?] i Mikołajem Nowakiem.",
        "transkrypcja": (
            "Ja Antoni Kotton [Kottong?] przysięgam P. Bogu Wszechmogącemu w Trójcy S. Jedynemu jako ja żadney rzeczy ani zboża nie przechowywałem "
            "od Wawrzyńca Pilaszkiewicza prócz zł 15 które w skrzynce przyniósł do domu mego... które zł 16 odebrał tenże Wawrzyniec Pilaszkiewicz... "
            "tak mi P. Boże dopomóż.\n"
            "Ta possessya Jana Cebeja jest po bracie y powinna rodzonemu która bliska była z szczytem przekazaniem imieniem Katarzyny.\n"
            "M[iędzy] uciwym Janem Celą rzecz jako do Patka [Pałki?] zezna... Janek u Jana Mikołaja Nowaka y u wnuczka..."
        ),
        "uwagi": "Rota przysięgi sądowej z 1758 r. i notatka spadkowo-dłużna.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 142,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 68r (pag. 68)",
        "data_rok": "1758",
        "data_szczegolowa": "1758",
        "kategoria": "Sprawa Kozłowskiego i Morela przeciw sąsiadom o szkody w łąkach; sprawa Żyda Szymona Berusia przeciw wdowie Adamowej",
        "osoby_i_podmioty": "Andrzej Kozłowski; Marcin Morel (deputat); Piotr Rodzonek; Stanisław Rodzonek; Szymon Marzec; Matyasz Szczepani [Szczepan?]; Kazimierz Całka [Calik?]; Jan Wiatr; Bartłomiej Kilianek; Bartłomiej Cebej [Cebeja?]; Szymon Beruś (starozakonny ziemianin); Adamowa (wdowa)",
        "kwoty_podatki": "6 złp długu (spłata po 2 złp rocznie)",
        "opis_pozycji": "1) Sprawa Andrzeja Kozłowskiego i deputata Marcina Morela przeciw Piotrowi Rodzonkowi, Stanisławowi Rodzonkowi, Szymonowi Marcowi, Matyaszowi Szczepaniowi, Kazimierzowi Całce [Calikowi?], Janowi Wiatrowi, Bartłomiejowi Kiliankowi i Bartłomiejowi Cebejowi o szkody w łąkach spasłych (sąd daje dylację na trzeci dzień). 2) Sprawa starozakonnego Szymona Berusia ziemianina przeciw wdowie Adamowej o dług 6 złp: sąd rozkłada spłatę na 2 złp rocznie z gruntu z uwagi na sieroctwo pozwanej.",
        "transkrypcja": (
            "...Sławet. Andrzeja Kozłowskiego y aktora brata Sławet. Marcina Morela Deput. Kras. tudziesz y innych aktorow sprawy uciwych Piotra Rodzonka, "
            "Stanis. Rodzonka, Szymona Marca, Matyasza Szczepania, Kazimierza Całki [lub Calika?], Jana Wiatra, Bartłomieja Kilianka, Bartł. Cebeja z drugiey "
            "o poczynione szkody w łąkach wypasionych. Sąd nasz niniejszy obopólny uważywszy słuszne kontrowersye daie Dylacyą na dzień jutrzeyszy ażeby "
            "pozwani... urzędową wizyą wyprowadzili... y wszystkie strony bez pozwu na termin następujący stawać.\n"
            "Sub eodem actu. W sprawie przez Starozakonnego Szymona Berusia ziemianina aktora sprawy z jednej a pozwaney uciwey Adamowey wdowy z drugiey "
            "o zaciągniony dług... aktorowi ktoren winien złot. 6. Sąd nasz niniejszy obopólny zważywszy między stronami kontrowersye y pozwanej daie cały grunt "
            "ażeby trzymała y corocznie po dwa złote... aktorowi oddawała ponieważ teraz czas ciężki dlatego pozwaney jako sierocie folgę sąd czyni [ciąg dalszy na fol. 68v]."
        ),
        "uwagi": "Paginacja 68; zbiorowy proces o spasienie łąk oraz humanitarne rozłożenie długu wdowie 'jako sierocie'.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 143,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 68v",
        "data_rok": "1758",
        "data_szczegolowa": "1758",
        "kategoria": "Sprawa Jana Pyszki przeciw Marcinowej Ćwikowej o worek papierów; sprawa Wolaka i Ćwieka przeciw Antoniemu Pyszce",
        "osoby_i_podmioty": "Adamowa (wdowa); Jan Pyszka [Gyszka?]; Marcinowa Ćwikowa (wdowa); Wojciech Ćwiek (syn); Stanisław Wolak; Antoni Pyszka [Gyszka?]",
        "kwoty_podatki": "15 złp",
        "opis_pozycji": "1) Dokończenie sprawy wdowy Adamowej. 2) Sprawa Jana Pyszki [Gyszki?] przeciw wdowie Marcinowej Ćwikowej i jej synowi Wojciechowi Ćwiekowi o worek papierów ze stodoły i 15 złp: sąd nakazuje w poniedziałek zwrócić cały worek papierów bez odwłoki. 3) Początek sprawy Stanisława Wolaka i Wojciecha Ćwieka przeciw Antoniemu Pyszce [Gyszce?] o szkody wyrządzone sierpami w życie.",
        "transkrypcja": (
            "[Dokończenie z fol. 68r:] ...co żeby pozwana wypełniała mocą zwierzchności naszey przykładamy.\n"
            "Sub eodem actu. W sprawie przez uciwego Jana Pyszkę [Gyszkę?] aktora sprawy z jednej a pozwanych wdowy Ćwikowey Marcinowey y syna jey Woyciecha "
            "z drugiey o porwanie papierow ze stodoły z których papierów także złot. 15... Sąd nasz obopólny przysięgły kras. uważywszy między stronami "
            "kontrowersye nakazuie Dylacyą na poniedziałek następujący ażeby pozwani karty które zginęły aktorowi cały worek z temi papierami sądowi naszemu "
            "produkowali bez żadney odwłoki... ażeby pozwani aktorowi in instanti oddali do rąk jego własnych.\n"
            "Sub eodem actu. W sprawie przez uciwych Stanisława Wolaka y Woyciecha Ćwieka przed. kras. aktorow sprawy z jednej a pozwanego uciwego "
            "Antoniego Pyszki [Gyszki?] przed. kras. z drugiey a to o poczynione szkody sierpami w życie przez sługę pozwanego... [ciąg dalszy na fol. 69r]."
        ),
        "uwagi": "Ciekawy proces o kradzież całego worka dokumentów ('papierów ze stodoły').",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 144,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 69r (pag. 69)",
        "data_rok": "1758",
        "data_szczegolowa": "3 VII 1758 (Feria 2da post Visitationis)",
        "kategoria": "Wyrok przeciw Antoniemu Pyszce za żęcie owsa; wznowienie sprawy Jana Pyszki z Marcinową Ćwikową",
        "osoby_i_podmioty": "Antoni Pyszka [Gyszka?]; Wojciech Ćwiek; Stanisław Wolak; Jan Pyszka [Gyszka?]; Marcinowa Ćwikowa (wdowa)",
        "kwoty_podatki": "5 snopów owsa dla Wojciecha; 5 snopów owsa dla Stanisława; 1 grzywna powodowi; 1 grzywna sądowi; 15 złp",
        "opis_pozycji": "1) Dokończenie dekretu przeciw Antoniemu Pyszce za szkody wyrządzone przez sługę: ma oddać po 5 snopów owsa Wojciechowi Ćwiekowi i Stanisławowi Wolakowi oraz po 1 grzywnie powodowi i sądowi. 2) Wpis z 3 VII 1758 r. (Feria 2da post Festum B. V. Mariae Visitationis): sprawa Jana Pyszki przeciw wdowie Marcinowej Ćwikowej i jej synowi Wojciechowi Ćwiekowi o zgubienie kart i 15 złp (dylacja na środę).",
        "transkrypcja": (
            "[Dokończenie z fol. 68v:] ...sprawiedliwości nakazuie ażeby pozwany za niewierność sługi swoiey... ma dać aktorom Woyciechowi Ćwiekowi owsa snopow 5 "
            "y Stanisławowi Wolakowi owsa snopow 5 y to za wykop... Tenże pozwany za prawne koszta aktorowi ma dać grzywnę jednę, sądowi drugą... "
            "po przeczytanym Dekrecie pozwany ma pójść na więzienie dobre dwie nocy...\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Cras: Feria 2da post Festum B. V. Mariae Visitationis 1758 anno [3 VII 1758].\n"
            "W sprawie wniesioney przez uciwego Jana Pyszkę [Gyszkę?] przed. kras. aktora sprawy z jednej a pozwaney uciwey Marcinowey Ćwikowey wdowy "
            "y syna jey Woyciecha Ćwieka przed. kras. a to racyą zgubienia kart różnych tudzież złot. 15... Sąd nasz obopólny P. K. uważywszy że pan... "
            "daie się Dylacyą do środy następującey ażeby wszystkie strony bez pozwu stawały."
        ),
        "uwagi": "Paginacja 69; odpowiedzialność gospodarza za szkody wyrządzone przez czeladź.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 145,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 69v",
        "data_rok": "1758",
        "data_szczegolowa": "3 VII 1758",
        "kategoria": "Sprawy Mikołaja Nowaka przeciw Wojciechowi Wiatkowi (o 24 złp) oraz przeciw Wojciechowi Pałce [Petce?] o groźbę podpalenia",
        "osoby_i_podmioty": "Mikołaj Nowak (przedmieszczanin); Wojciech Wiatek [Wiatko?]; Wojciech Pałka [Petka? / Pełka?]",
        "kwoty_podatki": "24 złp i 2 złp pożyczki",
        "opis_pozycji": "1) Sprawa przedmieszczanina Mikołaja Nowaka przeciw Wojciechowi Wiatkowi o zwrot pożyczonych 24 złp i 2 złp (dylacja na środę z ugodą). 2) Sprawa Mikołaja Nowaka przeciw Wojciechowi Pałce [Petce?] o groźby podpalenia ('dymem nie zostanie tylko popiół'): odwołanie zarzutu na świadków i prezentacja kompromisu.",
        "transkrypcja": (
            "[Dokończenie z fol. 69r:] ...y widzi pana... sądowi naszemu y dlatego do skutku sąd nasz nie przyprowadza Dekretu.\n"
            "Sub eodem actu. W sprawie wniesioney przez uciwego Mikołaja Nowaka przed. kras. aktora sprawy z jednej a pozwanego uciwego Woyciecha Wiatka [Wiatko?] "
            "o zapłacenie pożyczenia złot. 24 y złot. dwa oddanych zaciągnionych do sammy. Sąd nasz obopólny uważywszy między stronami kontrowersye daie Dylacyą "
            "do środy następującey ażeby obie strony ludzie... stawały na termin następujący...\n"
            "Sub eodem actu. W sprawie wniesioney przez uciwego Mikołaja Nowaka przed. kras. aktora sprawy z jednej a pozwanego uciwego Woyciecha Pałki [Petki? / Pełki?] "
            "przed. kras. z drugiey a to o ujęcie zgody według Dekretu... tudziesz pozwanemu zadaniem od aktora jakoby miał mówić... że cię puszczę z dymem "
            "y nie zostanie tylko popiół. Sąd nasz niniejszy obopólny uważywszy wszelkie circumstancye że pozwany zadanie na świadków odwołuje... "
            "aby obie strony kompromis prezentowały sądowi naszemu daie Dylacyą do środy następującey."
        ),
        "uwagi": "Dwie sprawy z powództwa Mikołaja Nowaka z lipca 1758 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 146,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 70r (pag. 70)",
        "data_rok": "1758",
        "data_szczegolowa": "1758",
        "kategoria": "Kupno ćwierci roli Luszkowskiej przez Wawrzyńca Starobrata od rodziny Trypraków",
        "osoby_i_podmioty": "Wawrzyniec Starobrat; Antoni Tryprak [Truprak?]; Katarzyna Tryprakowa (siostra); Zofia Krasowska (siostra); Tomaszowa; Łukasz Krzeszowski (burmistrz); Szymon Krzeszowski (ławnik); Adam Zadet [Zadka?] (ławnik)",
        "kwoty_podatki": "20 złp (odebrane przez Tomaszową)",
        "opis_pozycji": "Zapis donacji i intromisji uczciwego Wawrzyńca Starobrata w ćwierć roli zwaną Luszkowską nabytą od uczciwego Antoniego Trypraka [Trupraka?], przy zgodzie jego sióstr rodzonych Katarzyny Tryprakowej i Zofii Krasowskiej (podpisy krzyżykami), oraz poświadczenie odbioru 20 złp przy obecności burmistrza Łukasza Krzeszowskiego i ławników Szymona Krzeszowskiego i Adama Zadeta [Zadki?].",
        "transkrypcja": (
            "Sub eodem actu. Jako kupiwszy uciwy Wawrzyniec Starobrat ćwierć nazwaną Luszkowską od uciwego Antoniego Trypraka [lub Trupraka?] rzetelnie zapłacił "
            "y na tę ćwierć intromissyą wnetże wyprowadził... przy obecności sióstr rodzonych uciwey Katarzyny Tryprakowey y Zofiy Krasowskiey maiąc po rodzicach "
            "swoich ujście... ćwierć przedali y darowali wiecznemi czasy nic sobie prawa ani sukcessorom nie zostawuiąc y dla lepszey wiary wieczney donacyi uczynili "
            "znakiem krzyża świętego stwierdzaią, a osobliwie uciwa Tomaszowa odebrała z tey części złot. 20.\n"
            "Katarzyna Tryprakowa (+), Zofiya Krasowska (+).\n"
            "Przy tey donacyi byli Sławet. P. P. Łukasz Krzeszowski B[urmistrz] Kraś., Szymon Krzeszowski, Adam Zadet [Zadka?] Ławnicy Kraś."
        ),
        "uwagi": "Paginacja 70; transakcja nieruchomościowa na ćwierci roli zwanej Luszkowską.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 147,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 70v",
        "data_rok": "1758",
        "data_szczegolowa": "1758",
        "kategoria": "Zapiska o Andrzeju Bomborze z Gałęzowa; prezentacja krowy; protest do Magistratu przeciw pisarzowi Bryszkiewiczowi",
        "osoby_i_podmioty": "Andrzej Bombor (ze wsi Gałęzów); Prokop [Proboszcz?] (z Dobrodzi); Stanisław Bryszkiewicz (pisarz); Szymon Szankiewicz (burmistrz)",
        "kwoty_podatki": "34 złp 15 gr (koń); 10 tynfów",
        "opis_pozycji": "1) Zapiska o Andrzeju Bomborze ze wsi Gałęzowa, który sprzedał konia za 34 złp 15 gr (odebrano w areszcie 10 tynfów). 2) Zapiska o krowie pstrokatej przyprowadzonej do urzędu przez Prokopa z Dobrodzi [?]. 3) Ostry list protestacyjny do Magistratu Radzieckiego przeciw pisarzowi Stanisławowi Bryszkiewiczowi o groźbę zabicia i złożenie aresztu przy burmistrzu Szymonie Szankiewiczu.",
        "transkrypcja": (
            "Sub eodem actu. Andrzey Bombor ze wsi Gałęzowa sprzedawszy konia za złot. 34 y gro. 15... od jarmarku... y tylko odebrano Tynfów 10 a resztę przyrzekł...\n"
            "Sub eodem actu. W Imość X. Prokop z Dobrodzi kazał krowę przyprowadzić do urzędu naszego y prezentować, krowa pstrokata w pas... "
            "od szyje czerwona y krzyż czerwony rozchodzi się.\n"
            "Sub eodem actu. Zacnie Sławetny Magistracie Radziecki! Powtornie piszę do Wacpanów strony P. Bryszkiewicza który na życie moie uwierzył "
            "obiecuie mnie zabić, wszak wczorayszego dnia z tym się odezwał... nie spodziewałem się ażebyście Wacpanowie mieli między sobą zabójcę... "
            "więc potrzebuję areszt kłaść, bo jeżeli Wacpanowie pierwszy raz areszt teraz nie przyjmiecie zapewnie za to Wacpanowie odpowiedzą... "
            "u Sławet. P. Szankiewicza puki się ja z Panem Bryszkiewiczem nie zgodzę..."
        ),
        "uwagi": "Niezwykły list-protest do Magistratu oskarżający pisarza Bryszkiewicza o groźbę zabójstwa.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 148,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 71r (pag. 71)",
        "data_rok": "1759",
        "data_szczegolowa": "21 II 1759 (Feria 4ta ante S. Mathiae)",
        "kategoria": "Manifestacja Franciszka Koszyńskiego przeciw cieśli Haimowi; intromisja Żyda Herszka i Chawy w kramnicę za 16 dukatów",
        "osoby_i_podmioty": "Michał Ignacy Krzywicki (wójt i pisarz); Franciszek Koszyński [Koszyk?]; Haim [Heym] (Żyd, mistrz ciesielski); Herszek (Żyd); Chawa [Faba?] (żona Herszka); Berek (arendarz); Haymkowa (wdowa matka); Judko (syn); Szmul (syn)",
        "kwoty_podatki": "16 czerwonych złotych (dukatów)",
        "opis_pozycji": "1) Podpis wójta M. J. Krzywickiego u góry. 2) Manifestacja uczciwego Franciszka Koszyńskiego [Koszyka?] przeciw Żydowi Haimowi [Heymowi] mistrzowi kunsztu ciesielskiego o pobicie w plecy. 3) Intromisja z 21 II 1759 r. (Feria 4ta ante Festum S. Mathiae) wyprowadzona przez Żyda Herszka i jego żonę Chawę [Fabę?] w kramnicę i kuchenkę z komorą kupioną za 16 czerwonych złotych od wdowy Haymkowej oraz jej synów Juda i Szmula (przy kramnicy arendarza Berka).",
        "transkrypcja": (
            "Dla lepszey wiary podpisuję się: M[ichał] J[gnacy] Krzywicki Woyt y Pis[arz] m[iasta] Kras. mpp.\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszemi W. L. stanąwszy personaliter uciwy Franciszek Koszyński [lub Koszyk?] solennie y jak naysolemniey "
            "manifestował się y protestował przeciw niewiernego Heyma [Haima] magistra kunsztu Ciesielskiego który manifestanta niewinnie bił uderzywszy kilka razy "
            "w grzbiet bez dania racyi...\n"
            "Actum Coram officio Advocatiali et Scabinali Jurato Crasnicensi Feria 4ta ante Festum Sancti Mathiae anno 1759 [21 II 1759].\n"
            "Intromissya wyprowadzona przez niewiernego Herszka y żony jego Chawy [Faby?] małżonków kupili... kramnicę y z kuchenką komorą... od szewca... "
            "przy kramnicy Berka arendarza... aż do studni mieyskiej który kupili u niewiernych Haymkowej wdowy matki y synów niewiernych Judy y Szmula za sumę "
            "czerwonych złotych 16 z kosztami... przy tey intromissyi byli Sławet. M[ichał] J[gnacy] K[rzywicki] W. Kras. y Pis. [ciąg dalszy na fol. 71v]."
        ),
        "uwagi": "Paginacja 71; wzmianka o żydowskim magistrze kunsztu ciesielskiego Haimie oraz transakcji kramnicy na rynku za 16 dukatów.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 149,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 71v",
        "data_rok": "1759",
        "data_szczegolowa": "23 II 1759 (Feria 6ta ante S. Mathiae)",
        "kategoria": "Dokończenie intromisji Herszka; sprawa Szymona Krzeszowskiego przeciw Żydom Brusiowi i Pesli o 35 złp",
        "osoby_i_podmioty": "Szymon Szankiewicz (prezydent); Łukasz Krzeszowski; Stanisław Bryszkiewicz (burmistrz); Szymon Krzeszowski (ławnik); Bruś [Aruś?] (Żyd); Pesla (siostra); Leyzorowicz (starszy kahalny)",
        "kwoty_podatki": "35 złp długu",
        "opis_pozycji": "1) Dokończenie listy urzędników obecnych przy intromisji Herszka (Szymon Szankiewicz prezydent, Łukasz Krzeszowski, Stanisław Bryszkiewicz burmistrz, Szymon Krzeszowski ławnik). 2) Sprawa z 23 II 1759 r. (Feria 6ta ante S. Mathiae) ławnika Szymona Krzeszowskiego przeciw Żydom Brusiowi [Arusiowi?] i siostrze Pesli o 35 złp długu (starszy kahalny Leyzorowicz odesłał sprawę do sądu wójtowskiego dla wykonania przysięgi).",
        "transkrypcja": (
            "[Dokończenie z fol. 71r:] ...Pisarz mieys. Kras., Szymon Szankiewicz Prezyd. Kras., Łukasz Krzeszowski, Stanisław Bryszkiewicz Bur. Kras., "
            "Szymon Krzeszowski Ław.\n"
            "Actum Coram officio Advocatiali et Scabinali Jurato Crasn. Feria 6ta ante Festum Sancti Mathiae Apostoli Proxima anno Domini 1759 [23 II 1759].\n"
            "Jako Sławetny Szymon Krzeszowski maiąc prawo z niewiernymi Brusiem [lub Arusiem?] y z siostrą Peslą strony długu złotych y resztę... 35... "
            "Sławet. Szymon Krzeszowski wydając uciekę [?] od niewiernych Brusia y Pesli pozwał ych do starszych na co negowali złotych 35 y zapierali "
            "prawdziwych rzetelnych pieniędzy... a starszy pan Leyzorowicz widząc że sami odsyłali odesłał do sądu woytowskiego ażeby Szymon Krzeszowski "
            "na swey pretensyi juramentem konprobował w dzień piątkowy to jest dnia 23 miesiąca Lutego..."
        ),
        "uwagi": "Współpraca jurysdykcyjna kahału (starszy Leyzorowicz) z sądem wójtowskim w 1759 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 150,
        "sygnatura_arch": "35/40/0/1/24",
        "pagina": "fol. 72r (pag. 72)",
        "data_rok": "1759",
        "data_szczegolowa": "23 II i 14 IX 1759",
        "kategoria": "Obdukcja Wojciecha Ćwieka pobitego przez Łukasza i Wojciecha Pełków; areszt braci Pilaszkiewiczów przeciw Grzegorzowi Pilaszkiewiczowi",
        "osoby_i_podmioty": "Wojciech Ćwiek (poszkodowany); Łukasz Petka [Pełka?]; Wojciech Petka [Pełka?]; Tomasz Pilaszkiewicz (brat rodzony); Wawrzyniec Pilaszkiewicz (brat rodzony); Grzegorz Pilaszkiewicz",
        "kwoty_podatki": "brak",
        "opis_pozycji": "1) Obdukcja ran uczciwego Wojciecha Ćwieka z 23 II 1759 r. (rany krwawe na lewej stronie pod okiem, na nosie i twarzy spuchniętej od bicia pięściami) z pobicia w gospodzie żydowskiej przez Łukasza Petkę [Pełkę?] i Wojciecha Petkę [Pełkę?]. 2) Areszt z 14 IX 1759 r. (Feria 6ta in Crastino Exaltationis SS. Crucis) złożony przez braci rodzonych Tomasza i Wawrzyńca Pilaszkiewiczów przeciw Grzegorzowi Pilaszkiewiczowi oraz stawiennictwo Grzegorza Pilaszkiewicza przed urzędem.",
        "transkrypcja": (
            "Sub eodem actu 1759. Obdukcya uciwego Woyciecha Ćwieka ktory przyszedłszy do urzędu naszego prezentował rany swoie zbite sine y krwawe: "
            "naprzód na lewey stronie ranę krwawą pod okiem na cal wzdłuż y wszerz, na jagodzie raz napuchnięta krwawa, na prawey stronie zdrap. niżej jagody mały "
            "y krwawy, na nosie zdrap. mały krwawy, nos cały napuchły, pod okiem lewym siniak na dwa cale, y tak sama połowa twarzy spuchła od bicia pięściami, "
            "to pobicie było w gospodzie u żydówki izbowey. Winę dają uciwym Łukaszowi Petce [Pełce?] y Woyciechowi Petce [Pełce?], twarze cała była krwią skroczona.\n"
            "Actum Coram officio Advocatiali et Scabinali Jurato Crasn. Feria 6ta in Crastino Festi Exaltationis SS. Crucis anno 1759 [14 IX 1759].\n"
            "Przed urzędem y aktami niniejszemi P. K. stanąwszy personaliter uciwi Tomasz y Wawrzyniec Pilaszkiewiczowie bracia rodzeni aresztowali intromissyą "
            "do tego puki nie będą pozwani od Sławet. Grzegorza Pilaszkiewicza Oyca swego.\n"
            "Sub eodem actu. Przed urzędem y aktami niniejszemi P. K. stanąwszy personaliter Sławet. Grzegorz Pilaszkiewicz..."
        ),
        "uwagi": "Paginacja 72; dalszy ciąg konfliktu rodzinnego Pilaszkiewiczów (synowie Tomasz i Wawrzyniec vs ojciec Grzegorz).",
        "link_swa": SWA,
    },
]

assert len(new_scans) == 25
data.extend(new_scans)
assert len(data) == 150

with open("main_data_j24_part6.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("Zapisano main_data_j24_part6.json, liczba rekordów:", len(data))
