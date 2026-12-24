import json

SWA_URL = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990317"

records = [
    {
        "nr_skanu": 351,
        "pagina": "fol. 172v",
        "data_rok": "1760 (po 4 VIII)",
        "osoby_i_podmioty": (
            "Matyasz Żucheń [Matyasz Żuchnia] (pozwany syn); "
            "Krystyna Żuchniowa [Krystyna wdowa] (powódka matka); "
            "Antoni Latosiewicz (strona sporu o plac i gruszkę); "
            "Stanisław Pilaszkiewicz (strona sporu o plac i gruszkę); "
            "Antoni Piotrkowski (rajca kraśnicki, świadek wizji); "
            "Matyasz Fruziński (świadek wizji); "
            "Andrzej Marczewicz (świadek wizji)"
        ),
        "kategoria": "Dekret i wizja",
        "opis_sprawy": (
            "Dokończenie dekretu nakazującego Matyaszowi Żuchniowi dobrowolne więzienie do czasu zaspokojenia matki "
            "Krystyny wdowy. Następnie wpis 'Sub eodem actu': wizja sądowa na spornym placu między Antonim "
            "Latosiewiczem a Stanisławem Pilaszkiewiczem w sprawie szkody z gruszki; świadkowie Antoni Piotrkowski "
            "(rajca), Matyasz Fruziński i Andrzej Marczewicz zeznali, że miedza biegnie równo przez środek, a gruszka "
            "stoi połową na gruncie Pilaszkiewicza i połową na gruncie Latosiewicza (cd. na skanie #352)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "własnego nie ma, do więzienia dobrowolnego ma iść y póty siedzieć ma póki Matki swoiey nie zaspokoi "
            "y ze wszystkiego nie uczyni satysfakcyi, y na tym dekrecie strony przestały.\n"
            "Sub eodem actu.\n"
            "Wizya wyprowadzona na plac sporny między Uczciwym Antonim Latosiewiczem y Stanisławem Pilaszkiewiczem "
            "o szkodę z gruszki w połowie granicy, na którey wizyi byli Sławetny Antoni Piotrkowski Rayca, "
            "Matyasz Fruziński y Andrzej Marczewicz, którzy zgodnie zeznali, iż granica między temi placami iest "
            "równo przez pół, tak iż ta gruszka stoi w samey miedzy połową w gruncie Stanisława Pilaszkiewicza, "
            "a drugą połową w gruncie Antoniego Latosiewicza..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 352,
        "pagina": "fol. 173r",
        "data_rok": "1760 (11 VIII)",
        "osoby_i_podmioty": (
            "Stanisław Pilaszkiewicz (odpowiedzialny za przeniesienie gruszy); "
            "Antoni Latosiewicz (strona wizji); "
            "Grzegorz Jardzik (przedmieszczanin kraśnicki, obdukowany); "
            "Urząd Wójtowski, Ławniczy i Radziecki Przysięgły Kraśnicki (sąd)"
        ),
        "kategoria": "Wizja i obdukcja",
        "opis_sprawy": (
            "Dokończenie wizji na spornym placu: Stanisław Pilaszkiewicz ma odpowiadać za przeniesienie gruszy bez "
            "rozsądku sądowego. Nowa sesja: Feria 2da ante Festum Assumptionis B.V. Mariae (11 VIII 1760 r.) — "
            "obdukcja ran przedmieszczanina kraśnickiego Grzegorza Jardzika (rany pod skronią, pod brwią, spuchnięta "
            "jagoda; cd. na skanie #353)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...y za to przeniesienie gruszy bez rozsądku sądowego Stanisław Pilaszkiewicz odpowiadać powinien.\n"
            "Actum Coram Officio Advocatiali et Scabinali Consulari Jurato Cras[nicense] Ferya Secunda Ante Festum "
            "Assumptionis B. V. Mariae proxima 1760 anno.\n"
            "Obdukcya uczciwego Grzegorza Jardzika Przedmieszczanina Kraśnickiego, który stanąwszy przed Urzędem "
            "naszym pokazał rany na głowie pod skronią iednę, drugą pod brwią, jagodę spuchniętą siną..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 353,
        "pagina": "fol. 173v",
        "data_rok": "1760 (11 VIII)",
        "osoby_i_podmioty": (
            "Grzegorz Jardzik (przedmieszczanin kraśnicki, obdukowany i oskarżony o duszenie); "
            "Mikołaj Nowak (przedmieszczanin kraśnicki, oskarżony o pobicie i obdukowany); "
            "Józef Nowak [Józef Nowaczek] (syn Mikołaja, oskarżony o pobicie); "
            "Wawrzyniec Starobrat (oskarżony o pobicie); "
            "Urząd Wójtowski i Ławniczy Przysięgły Kraśnicki (sąd)"
        ),
        "kategoria": "Obdukcja",
        "opis_sprawy": (
            "Dokończenie obdukcji Grzegorza Jardzika (guz na tyle głowy, 6 ran krwawych na prawej stronie, wytargana "
            "czupryna; winą obarcza Mikołaja Nowaka, jego syna Józefa i Wawrzyńca Starobrata). 'Sub eodem actu': "
            "wzajemna obdukcja Mikołaja Nowaka przedmieszczanina kraśnickiego (rana pod gardłem od duszenia na półtora "
            "członka; winą obarcza Grzegorza Jardzika). Poniżej nagłówek kolejnej sesji z 11 VIII 1760 r."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...na tyle głowy guz wielki, na prawey stronie ran krwawych sześć y czuprynę wytarganą, w czym winę "
            "daie Mikołaiowi Nowakowi, synowi iego Jozefowi Nowakowi y Wawrzyńcowi Starobratowi.\n"
            "Sub eodem actu.\n"
            "Obdukcya uczciwego Mikołaia Nowaka Przedmieszczanina Kraśnickiego, który pokazał ranę pod gardłem od "
            "duszenia na półtora członka, w czym winę daie Grzegorzowi Jardzikowi.\n"
            "Actum Coram Officio Advocatiali et Scabinali Jurato Crasn[icense] Ferya Secunda Ante Festum "
            "Assumptionis B. V. M. in Cr[astino] proxima 1760 anno."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 354,
        "pagina": "fol. 174r",
        "data_rok": "1760 (11–12 VIII)",
        "osoby_i_podmioty": (
            "Stanisław Pilaszkiewicz (strona ugody, znak krzyża); "
            "Antoni Latosiewicz (strona ugody, znak krzyża); "
            "Jan Szubertowski (ławnik, mediator ugody); "
            "Antoni Kołtun (przyjaciel, mediator ugody); "
            "Łukasz Knieszowski (ustępujący prezydent/burmistrz); "
            "Grzegorz Pilaszkiewicz (obejmujący prezydencję)"
        ),
        "kategoria": "Ugoda i przekazanie urzędu",
        "opis_sprawy": (
            "Ugoda Stanisława Pilaszkiewicza (+) i Antoniego Latosiewicza (+) w sprawie spornego placu i gruszki, "
            "zawarta za pośrednictwem ławnika Jana Szubertowskiego i Antoniego Kołtuna pod wadium 14 grzywien i 3 dni "
            "wieży za kłódką. Nowa sesja: Feria 3tia ante Festum Assumptionis B.V.M. (12 VIII 1760 r.) — sławetny "
            "Łukasz Knieszowski zdaje swoją prezydencję sławetnemu Grzegorzowi Pilaszkiewiczowi (cd. na skanie #355)."
        ),
        "kwoty_i_podatki": "14 grzywien (wadium)",
        "transkrypcja": (
            "Ugoda między uczciwemi Stanisławem Pilaszkiewiczem (+) y Antonim Latosiewiczem (+) o plac sporny y "
            "gruszkę za pośrednictwem przyiaciół Sławetnego Jana Szubertowskiego Ławnika y Antoniego Kołtuna pod "
            "wadymem grzywien czternaście y trzech dni wieży za kłódką.\n"
            "Actum Coram Officio Advocatiali et Scabinali Consulari Jurato Crasn[icense] Ferya 3tia Ante Festum "
            "Assumptionis B. V. M. in C[rastino] proxima 1760 anno.\n"
            "Sławetny Łukasz Knieszowski zdaie swoię prezydencyą sławetnemu Grzegorzowi Pilaszkiewiczowi..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 355,
        "pagina": "fol. 174v",
        "data_rok": "1760 (12 VIII)",
        "osoby_i_podmioty": (
            "Łukasz Knieszowski (burmistrz kraśnicki, ojciec Wojciecha); "
            "Grzegorz Pilaszkiewicz (nowy prezydent); "
            "Antoni Suliczyński (ławnik); "
            "Antoni Pilaszkiewicz (ławnik); "
            "Adam Radło (ławnik); "
            "Andrzej Rzatkowski (exaktor); "
            "Tomasz Młynarczyk (dziesiętnik); "
            "Wojciech Knieszowski (syn Łukasza, mąż Agnieszki); "
            "Agnieszka Knieszowska [Agnieszka Gąska] (żona Wojciecha); "
            "Józef Gąska (ojciec Agnieszki, pozwany); "
            "Gąskowa [żona Józefa Gąski] (matka Agnieszki)"
        ),
        "kategoria": "Przekazanie urzędu i sprawa małżeńska",
        "opis_sprawy": (
            "Dokończenie przekazania prezydencji Grzegorzowi Pilaszkiewiczowi w obecności ławników Antoniego "
            "Suliczyńskiego, Antoniego Pilaszkiewicza i Adama Radła, exaktora Andrzeja Rzatkowskiego, dziesiętnika "
            "Tomasza Młynarczyka oraz całego magistratu i pospólstwa. 'Sub eodem actu': sprawa burmistrza Łukasza "
            "Knieszowskiego w imieniu syna Wojciecha Knieszowskiego, którego żona Agnieszka bez przyczyny porzuciła "
            "podburzana przez rodziców Józefa Gąskę i jego żonę (cd. na skanie #356)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...przy bytności Sławetnych Ławników Antoniego Suliczyńskiego, Antoniego Pilaszkiewicza, Adama Radła, "
            "Exaktora Andrzeia Rzatkowskiego, Dziesiętnika Tomasza Młynarczyka y za wiadomością całego Magistratu "
            "y Pospólstwa.\n"
            "Sub eodem actu.\n"
            "Sprawa Sławetnego Łukasza Knieszowskiego Burmistrza Kraśnickiego względem syna swego Woyciecha "
            "Knieszowskiego, którego małżonka Agnieszka bez żadney przyczyny porzuciła, będąc podburzana przez "
            "rodziców swoich Jozefa Gąskę y żonę iego..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 356,
        "pagina": "fol. 175r",
        "data_rok": "1760 (12 VIII)",
        "osoby_i_podmioty": (
            "Łukasz Knieszowski (burmistrz kraśnicki, powód i manifestant); "
            "Józef Gąska (pozwany ojciec Agnieszki); "
            "Agnieszka Knieszowska [Agnieszka Gąska] (żona Wojciecha); "
            "Szymon Frankiewicz (burmistrz, pozwany w manifestacji)"
        ),
        "kategoria": "Dekret i manifestacja",
        "opis_sprawy": (
            "Dokończenie dekretu w sprawie Łukasza Knieszowskiego: rodzice nie mają prawa odbierać córki z małżeństwa; "
            "Józef Gąska skazany na 3 grzywny za przetrzymywanie cudzej żony pod wadium 14 grzywien i 4 niedziele wieży. "
            "'Sub eodem actu': manifestacja burmistrza Łukasza Knieszowskiego przeciw burmistrzowi Szymonowi "
            "Frankiewiczowi, który bez przyczyny porwał się na niego z nożem i lżył go słowami 'szelmo, bestyo' "
            "(cd. na skanie #357)."
        ),
        "kwoty_i_podatki": "3 grzywny (kara dla Józefa Gąski); 14 grzywien (wadium)",
        "transkrypcja": (
            "...iż rodzice nie mogą odbierać córki z małżeństwa, przeto Jozef Gąska za przetrzymywanie cudzey żony "
            "ma dać grzywien trzy pod wadium grzywien czternaście y czterech niedziel wieży.\n"
            "Sub eodem actu.\n"
            "Manifestacya Sławetnego Łukasza Knieszowskiego Burmistrza przeciwko Sławetnemu Szymonowi Frankiewiczowi "
            "Burmistrzowi, który bez żadney przyczyny porwał się do noża na manifestanta y lżył go słowami niegodziwemi "
            "mówiąc szelmo, bestyo..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 357,
        "pagina": "fol. 175v",
        "data_rok": "1760 (12–13 VIII)",
        "osoby_i_podmioty": (
            "Łukasz Knieszowski (burmistrz, manifestant); "
            "Szymon Frankiewicz (burmistrz, pozwany); "
            "Grzegorz Jardzik (powód); "
            "Mikołaj Nowak (pozwany); "
            "Wawrzyniec Starobrat (pozwany); "
            "Józef Nowak [Józef Nowaczek] (pozwany)"
        ),
        "kategoria": "Manifestacja i sprawa o pobicie",
        "opis_sprawy": (
            "Dokończenie manifestacji Łukasza Knieszowskiego przeciw Szymonowi Frankiewiczowi. Nowa sesja: Feria 4ta "
            "ante Festum Assumptionis B.V.M. in Coelum (13 VIII 1760 r.) — sprawa Grzegorza Jardzika przeciwko "
            "Mikołajowi Nowakowi, Wawrzyńcowi Starobratowi i Józefowi Nowaczkowi [Nowakowi] o pobicie "
            "(cd. na skanie #358)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...o co manifestant przed Urzędem naszym solennie protestuie.\n"
            "Actum Coram Officio Advocatiali et Scabinali Consulari Jurato Cras[nicense] Ferya 4ta Ante Festum "
            "Assumptionis B. V. M. in Coelum proxima 1760 anno.\n"
            "W sprawie przez uczciwego Grzegorza Jardzika przeciwko Mikołaiowi Nowakowi, Wawrzyńcowi Starobratowi "
            "y Jozefowi Nowaczkowi o pobicie..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 358,
        "pagina": "fol. 176r",
        "data_rok": "1760 (13 VIII)",
        "osoby_i_podmioty": (
            "Grzegorz Jardzik (powód i prowokator); "
            "Wawrzyniec Starobrat (pozwany); "
            "Mikołaj Nowak (pozwany); "
            "Józef Nowak [Józef Nowaczek] (syn Mikołaja, pozwany)"
        ),
        "kategoria": "Dekret",
        "opis_sprawy": (
            "Dokończenie dekretu w sprawie Grzegorza Jardzika: Jardzik jako motor i prowokator ma dać Wawrzyńcowi "
            "Starobratowi 1 grzywnę i 2 grzywny sądowi; Starobrat za odmowę żniw 2 grzywny; Mikołaj Nowak za włączenie "
            "się z synem Józefem 1 grzywnę, a syn Józef 4 grzywny, wszystko pod wadium 14 grzywien i 3 dni wieży."
        ),
        "kwoty_i_podatki": "1 grzywna + 2 grzywny + 2 grzywny + 1 grzywna + 4 grzywny (kary); 14 grzywien (wadium)",
        "transkrypcja": (
            "...Grzegorz Jardzik iako motor y prowokator ma dać Wawrzyńcowi Starobratowi grzywnę iednę y sądowi dwie; "
            "Wawrzyniec Starobrat za odmowę żniw grzywien dwie; Mikołay Nowak za włączenie się z synem Jozefem grzywnę "
            "iednę, syn zaś Jozef grzywien cztery, pod wadium grzywien czternaście y trzech dni wieży, z zastrzeżeniem "
            "dla synów Jozefa którzy byli motorami."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 359,
        "pagina": "fol. 176v",
        "data_rok": "1760 (13 VIII)",
        "osoby_i_podmioty": (
            "Antoni Suliczyński (contumax / ławnik kraśnicki); "
            "Szymon Szajewski [Szymon Zajewski] (puszkarz?, contumax); "
            "Antoni Okoń (contumax); "
            "Antoni Dudek (contumax); "
            "Walenty Szafrański (contumax); "
            "Aaron Abrahamowicz [Aaron Abrachowicz] (starozakonny obywatel kraśnicki, nabywca); "
            "Uryelowa [Uryelowa wdowa] (starozakonna wdowa, sprzedająca); "
            "Zaruszkowie [Zaruszka] (sąsiad gruntu); "
            "Łukasz Knieszowski (prezydent); "
            "Grzegorz Pilaszkiewicz (prezydent); "
            "Antoni Pilaszkiewicz (ławnik); "
            "Adam Radło (ławnik)"
        ),
        "kategoria": "Dekret zaoczny i intromisja",
        "opis_sprawy": (
            "Dekret zaoczny ('contumaces') przeciwko Antoniemu Suliczyńskiemu, Szymonowi Zajewskiemu [Szajewskiemu], "
            "Antoniemu Okoniowi, Antoniemu Dudkowi i Walentemu Szafrańskiemu (kara 4 grzywien sądowi per medium i wieża). "
            "Następnie intromisja starozakonnego Aarona Abrahamowicza obywatela kraśnickiego do domu na tyłach nad "
            "wałem od Zarzyca (22 łokcie wzdłuż, 11 wszerz, między ulicą publiczną a Zaruszką), kupionego od "
            "starozakonnej wdowy Uryelowej za 200 złt, przy prezydentach Łukaszu Knieszowskim i Grzegorzu Pilaszkiewiczu "
            "oraz ławnikach Antonim Suliczyńskim, Antonim Pilaszkiewiczu i Adamie Radle."
        ),
        "kwoty_i_podatki": "4 grzywny (kara zaoczna); 200 złt (cena domu)",
        "transkrypcja": (
            "Sub eodem actu.\n"
            "Dekret zaoczny contumaces przeciwko Antoniemu Suliczyńskiemu, Szymonowi Zaiewskiemu puszkarzowi?, "
            "Antoniemu Okoniowi, Antoniemu Dudkowi, Walentemu Szafrańskiemu na grzywien cztery sądowi per medium y wieżę.\n"
            "Sub eodem actu.\n"
            "Intromissya Starozakonnego Aarona Abrachowicza obywatela kraśnickiego do domu na tyłach nad wałem od "
            "Zarzyca kupionego od starozakonney wdowy Uryelowy za złotych dwieście, między ulicą publiczną a Zaruszką, "
            "łokci dwadzieścia dwa wzdłuż, iedenaście wszerz, przy prezydentach Łukaszu Knieszowskim, Grzegorzu "
            "Pilaszkiewiczu y ławnikach Antonim Suliczyńskim, Antonim Pilaszkiewiczu y Adamie Radle."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 360,
        "pagina": "fol. 177r (przekr. 176)",
        "data_rok": "1760 (13 VIII)",
        "osoby_i_podmioty": (
            "Szymon Rodak (pracowity ze wsi Opole Wielkie, niesłusznie aresztowany); "
            "Mizer [JMć Pan Mizer] (dziedzic/posiadacz Opola Wielkiego); "
            "Grzegorz Jardzik (przedmieszczanin kraśnicki, poszkodowany); "
            "Józef Nowak [Jorc / Józef] (sprawca awantury); "
            "Marcin (nieboszczyk, ojciec?)"
        ),
        "kategoria": "Dekret i skarga",
        "opis_sprawy": (
            "Sprawa pracowitego Szymona Rodaka ze wsi Opoły Wielgiej (Opola Wielkiego), poddanego JMć Pana Mizera, "
            "bezpodstawnie aresztowanego podczas jarmarku przez partacza ze wsi Stołoczna — sąd przyznał mu odszkodowanie "
            "(utratę na urząd 4 złt, partacz ma być przekwotowany na jarmarku). Następnie rekwizycja Grzegorza Jardzika "
            "P.K. o pobicie na drodze bez powodu i awanturę: Józef za wywołanie burdy ma zapłacić Grzegorzowi 3 grzywny, "
            "sądowi przez połowę (cd. na skanie #361)."
        ),
        "kwoty_i_podatki": "4 złt (na urząd); 3 grzywny (kara dla Grzegorza i sądu)",
        "transkrypcja": (
            "Sub eodem actui.\n"
            "Ponieważ Pracowity Szymon Rodak ze wsi Opoły Wiel[giej] Jgomości Pana Mizer nik[t]o niewinie y "
            "bezpotrzeb[n]i[e] podczas Jarmarku był aresztowany przez partacza ze wsi Stołoczna, więc temuż wyżey "
            "wyrażonemu Pracowitemu Szymonowi Rodakowi przyznał urząd nasz, że wtra[c]ił na urząd złot 4. więc swego "
            "czasu podczas Jarmarku będzie przekwo[t]owany.\n"
            "Sub eodem actui.\n"
            "Ponieważ zastała rekwiżya OD uczciwego Grzegorza Jardzika P.K. ktory się skarżył przed Urzędem naszym, "
            "że go pobili na drodze bez dania racyiy y tenże skarżył wyżey wyrażony Grzegorz Jardzik Jako Syn "
            "nieboszczyka Marcina koła uczynił Hałas y pobił, bez dania racyi więc do dalszey Dyspozycyi naszey za te "
            "niegodziwą akcyą naznacza Jozefowi że brawarią zrobił ma grzywien..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 361,
        "pagina": "fol. 177v",
        "data_rok": "1760 (13 VIII)",
        "osoby_i_podmioty": (
            "Grzegorz Jardzik (poszkodowany); "
            "Marcin Kwiatkowski (uczciwy mieszczanin kraśnicki, szwagier Jakuba Pawłoskiego); "
            "Agnieszka Pawłoska [Agnieszka z d. ...] (siostra żony Marcina Kwiatkowskiego, żona Jakuba Pawłoskiego); "
            "Jakub Pawłoski (mąż Agnieszki, szwagier Marcina Kwiatkowskiego); "
            "Szymon Knieszowski (ławnik kraśnicki, sąsiad gruntem)"
        ),
        "kategoria": "Dział majątkowy i komplanacja",
        "opis_sprawy": (
            "Dokończenie dekretu z #360 (3 grzywny Grzegorzowi, sądowi przez połowę). Następnie dział majątkowy i "
            "komplanacja między uczciwym Marcinem Kwiatkowskim mieszczaninem kraśnickim a siostrą jego żony Agnieszką "
            "(żoną Jakuba Pawłoskiego): połowa sadu z placem dla Kwiatkowskiego, druga połowa dla Agnieszki, z wyłączeniem "
            "góry Wolakowskiej kupionej przez Kwiatkowskiego za własne pieniądze; Jakub Pawłoski ma dopłacić 20 złt "
            "(cd. na skanie #362)."
        ),
        "kwoty_i_podatki": "3 grzywny; 20 złt (spłata od Jakuba Pawłoskiego)",
        "transkrypcja": (
            "Grzegorzowi 3. Sądowi przez połowę.\n"
            "Sub eodem actui.\n"
            "Ponieważ uczciwy Kwiatkowski Marcin Mies: krasno: Według komplanacyi opisaney z siostrą Żony swoiey na "
            "Imię Agnieszką ktorzy przywędrony Domostwo całe, a płac z ogródkiem na pół naznaczony, To iest uczciwemu "
            "Marcinowi Kwiatkowskiemu połowę Sadu z placem, druga połowa Sadu y z placem Siostrze Agnieszce, kto teraź "
            "zostaie w Małżeństwie za Jakubem Pawłoskim, Oprocz gury Wolakowskiey, ponieważ Marcin Kwiatkowski kupił "
            "za własne pieniądze y Intromissyą wyprowadził, z tegoż Domostwa należy spłacunku złot: 20. zupełnych od "
            "wyżey wyrażonego Jakuba Pawłoskiego, Oprocz opisany komplanacyi y innych rzeczy y Gruszka przypadła wielka "
            "w tym podziale od gruntu Sławet: Szymona Knieszowskiego Ł:K: y grunt szerszy zostaie, ponieważ Marcin "
            "Kwiatkowski ustąpił gruntu na tyłu o swo[ie]..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 362,
        "pagina": "fol. 178r (przekr. 177)",
        "data_rok": "1760 (13 VIII) / oblata 5 VII 1756",
        "osoby_i_podmioty": (
            "Jakub Pawłoski (strona ugody); "
            "Marcin Kwiatkowski (szwagier Jakuba Pawłoskiego); "
            "Szymon Knieszowski (ławnik kraśnicki); "
            "Mikołaj Biegaj (ławnik, wójt przy rozporządzeniu); "
            "Matyasz Łapka (uczciwy mieszczanin kraśnicki, świadek); "
            "Piotr Kowal (pracowity ze wsi Grabówki, darczyńca); "
            "Szymon Marszałkowski [ś.p. Szymon Marszałkowski] (dłużnik z karty); "
            "Bractwo Różańca Świętego Konwentu Kraśnickiego (obdarowane)"
        ),
        "kategoria": "Rozporządzenie i roboracja legatu",
        "opis_sprawy": (
            "Dokończenie rozporządzenia między Jakubem Pawłoskim a Marcinem Kwiatkowskim w obecności ławników "
            "Mikołaja Biegaja i Szymona Knieszowskiego oraz Matyasza Łapki M.K. pod wadium dwoje 14 grzywien i tygodnia "
            "wieży. Następnie roboracja karty z 5 VII 1756 r. pracowitego Piotra Kowala ze wsi Grabówki, który z długu "
            "100 złt u ś.p. Szymona Marszałkowskiego legował 50 złt Bractwu Różańca Świętego Konwentu Kraśnickiego, "
            "a 50 złt zatrzymał na własne potrzeby (cd. na skanie #363)."
        ),
        "kwoty_i_podatki": "28 grzywien (dwoje czternaście wadium); 100 złt (dług); 50 złt (legat); 50 złt (dla Piotra Kowala)",
        "transkrypcja": (
            "...ponieważ Jakub Pawłoski z żoną swoią prosili że niech ustąpi szwagier, a ja ustępuię w drugim końcu od "
            "Sławet: Szymona Knieszowskiego Ł:K:, na tym Rozporządzeniu byli Sławet: Woytowie Mikołay Biegay Ławnik, "
            "Szymon Knieszowski ŁK: Uczciwy Matyasz Łapka M.K., y tym rozporządzeniem kontentowali się obie strony, "
            "a na potym Jeżeliby ktora strona ponowiła o padku zapisuie się grzywien dwoie czternaście y więży tydzień.\n"
            "Sub eodem actu.\n"
            "Roboracya karty Pracowitego Piotra Kowala ze wsi Grabowki Poddanego ktory z własney pracy swoiey Legował "
            "do Rozanca Świętego Konwentu Krasnickiego Anno 1756. d. 5 Lipca.\n"
            "Niżey podpisany dobrowolnie z moiey Ochoty y Łaski maiący dług u ś.p. Nieboszczyka Szymona Marszałkowskiego "
            "złot 100. ktore mu przed kilkoma lat pożyczył oddaię y obliguię Bractwu Różańca Świętego złot Pol: 50. "
            "na co się podpisuię y daię moy znak Jako moia nieodmienna Intencya, drugie zaś złot: nro 50. do swych rąk "
            "na swoią własną potrzebę mam sobie obrócić na co..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 363,
        "pagina": "fol. 178v",
        "data_rok": "1760 (22/23 VIII)",
        "osoby_i_podmioty": (
            "Piotr Kowal (z Grabówki, znak krzyża); "
            "Wawrzyniec Paluchowski (mieszczanin sieniawski, powód); "
            "Tadeusz Moniuszko (mieszczanin sieniawski, powód); "
            "Józef Kaczorowski (mieszczanin sieniawski, powód); "
            "Łukasz Łatka (przedmieszczanin kraśnicki, pozwany)"
        ),
        "kategoria": "Roboracja i sprawa o gwałt na drodze",
        "opis_sprawy": (
            "Dokończenie podpisu Piotra Kowala z Grabówki (+). Nowa sesja: Feria 6ta Sabathi ante Festum S. Bartholomei "
            "(22/23 VIII 1760 r.) — sprawa mieszczan sieniawskich Wawrzyńca Paluchowskiego, Tadeusza Moniuszki i Józefa "
            "Kaczorowskiego przeciwko Łukaszowi Łatce P.K. o gwałt na drodze, wyrwanie sukni oraz zabranie masła, sera, "
            "garnków i gęsi (cd. na skanie #364)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...co dla lepszey wiary y uwagi Jako nie umieiący pisać znakiem krzyża świętego utwierdzam, Piotr Kowal z Grabówki (+).\n"
            "Actum Coram Officyo Advocaciali et Scabinali Jurato Crasn[icense] Ferya 6ta Sabathi ante Festum Sancti "
            "Bartholomei proxima 1760 anno.\n"
            "W sprawie przez Sławet: Wawrzyńca Paluchowskiego, Tadeusza Moniuszkę y Jozefa Kaczorowskiego Mieszczanów "
            "Sieniawskich aktorow sprawy osobiscie iedney, a pozwanego uczciwego Łukasza Łatki P.K: osobiscie z drugiey, "
            "a to ratione wiolencyi na drodze gdy się nie miał nikogo do swoiey roboty Lubo się pozwany skarżył że "
            "z tey kompani gdzieś iak uderzył pozwanego Lecz pozwany przyznał się przed Sądem naszym że mnie aktorowie "
            "nie bili, y do tego aktorowie skarżyli się przed sądem naszym że nam pozwany suknię wyrwał y wiozł do siebie "
            "takie masło w garczku będące pozwany..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 364,
        "pagina": "fol. 179r (przekr. 178)",
        "data_rok": "1760 (22/23 VIII)",
        "osoby_i_podmioty": (
            "Łukasz Łatka (pozwany); "
            "Wawrzyniec Paluchowski (aktor); "
            "Tadeusz Moniuszko (aktor); "
            "Józef Kaczorowski (aktor); "
            "Jan Szubertowski [Pan Szubertowski] (ławnik, aresztujący wóz)"
        ),
        "kategoria": "Dekret i areszt",
        "opis_sprawy": (
            "Dokończenie dekretu w sprawie mieszczan sieniawskich z Łukaszem Łatką: pozwany za gwałt na drodze publicznej "
            "ma zapłacić 3 grzywny sądowi per medium, przeprosić wszystkich aktorów i zwrócić suknię, masło oraz ser; "
            "aktorowie za najście cudzego gruntu mają zapłacić 1 grzywnę; pozwany idzie do dobrowolnego więzienia do "
            "zaspokojenia stron, z zachowaniem regresu do zbiegłego pomocnika. 'Sub eodem actu': krótki zapis o aresztowaniu "
            "wozu rzeczy przez sławetnego pana Szubertowskiego za własną szkodę."
        ),
        "kwoty_i_podatki": "3 grzywny (kara pozwanego); 1 grzywna (kara aktorów)",
        "transkrypcja": (
            "...pozwany ser y garynki obrócił, y gęsi wziął, iako się aktorowie skarżyli, y sam pozwany przyznał że "
            "te rzeczy u mnie zostaią, to się działo że pies ktory się porwał do nayemnika ale ten nayemnik alias "
            "pomocnik uciekł. Sąd nasz obopulny schiliwszy się do Sprawiedliwości nakazuie ażeby pozwany za wiolencyą "
            "aktorów że suknię wziął y masło y syr na publiczney drodze y za prawne koszta ma dać grzywien 3. Sądowi "
            "per medium y obronną pozwany aktorom wszystkim uczynić deprekacyą, suknię masło y syr w całości oddać "
            "powinien, aktorowie zaś za naście cudzego gruntu powinny się uskarżyć y manifestować maią za to dla dalszey "
            "przestrogi maią dać grzywnę jednę, po przeczytanym Dekrecie pozwany ma puść na więzienie y puty siedzieć "
            "będzie puki stronie y sądowi nie uspokoy, salvę zaś pozwanemu zostawuie do tego pomocnika ktory go pobił, "
            "aktorowie kontentowali się Dekretem.\n"
            "Sub eodem actu.\n"
            "Wuz rzeczy sławetny Pan Szubertowski ŁŁ za szkodę swoię aresztuie."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 365,
        "pagina": "fol. 179v",
        "data_rok": "1760 (22/23 VIII i 18 VIII)",
        "osoby_i_podmioty": (
            "Antoni Suliczyński (ławnik kraśnicki, manifestant); "
            "Michał Prymara (mieszczanin kraśnicki, konsyliarski magister); "
            "Józef Łatka (przedmieszczanin kraśnicki, prowadzący kondescensję)"
        ),
        "kategoria": "Manifestacja i kondescensja",
        "opis_sprawy": (
            "Manifestacja ławnika Antoniego Suliczyńskiego przeciwko Michałowi Prymarze M.K. o obelgi ('twoy Pan gonił "
            "do Bychawy y chciał się bić... chcesz być cechmistrzem podobno byś chciał ale tego nie doczekasz'). "
            "Nowa sesja: Feria 2da ante Festum S. Bartholomei (18 VIII 1760 r.) — początek kondescensji Józefa Łatki P.K. "
            "(cd. na skanie #366)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "Sub eodem actu.\n"
            "Przed Urzędem y aktami Ninieyszemi stanowszy personaliter Sławet: Antoni Suliczyński Ł:K: solennie y "
            "iak naysolennyey manifestował się y protestował przeciw uczciwego Michała Prymary M.K. Konsiliarskiego "
            "Magistra, ktory zapomniawszy Boiaźni Pana Boga y Miłości Bliźniego, niewiedzieć z iakiey racyi Manifestanta "
            "łajał y Bestał, mówiąc te słowa że twoy Pan gonił do Bychawy y chciał się bić zaś tobie nie powinieneś "
            "nami rządzić tak się do biiasz że chcesz być cechmistrzem podobno byś chciał ale tego nie doczekasz o co "
            "manifestant oświadczywszy się qtem atq[ue] qtem Manifestat[ur] et protestat[ur].\n"
            "Actum Coram Officyo Advocaciali et Scabinali Jurato Crasnicensi Ferya Secunda ante Festum Sacti Bartholomei "
            "proxima 1760 anno.\n"
            "Kondescensia wyprowadzona przez uczciwego Jozefa Łatki PK: ktory według krzywdy swoiey wyprowadził..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 366,
        "pagina": "fol. 180r (przekr. 179)",
        "data_rok": "1760 (18 VIII)",
        "osoby_i_podmioty": (
            "Józef Łatka (PK, poszkodowany); "
            "Michał Stachowicz (poddany XX Kanoników Zawichojskich, oskarżony o podorywanie); "
            "XX Kanonicy Zawichojscy [Kanonicy Zawichojscy] (zwierzchność Michała Stachowicza); "
            "Michał Ignacy Krzywicki (urodzony wójt i pisarz); "
            "Szymon Knieszowski (ławnik); "
            "Andrzej Rzatkowski (uczciwy świadek); "
            "Marcin Rymarczyk (uczciwy świadek); "
            "Andrzej Rymarczyk (przedmieszczanin kraśnicki, świadek)"
        ),
        "kategoria": "Kondescensja (wizja graniczna)",
        "opis_sprawy": (
            "Dokończenie kondescensji Józefa Łatki P.K. do jego ćwierci przeciwko pracowitemu Michałowi Stachowiczowi, "
            "poddanemu XX Kanoników Zawichojskich, o wielokrotne podorywanie gruntu (4, 5, 10 łokci z jęczmieniem i owsem, "
            "2,5 łokcia w siedlisku, 4,25 łokcia w ulicy; pomiary sznurem wykazały 26 snopów jęczmienia i 8 snopów owsa). "
            "Obecni: wójt i pisarz Michał Ignacy Krzywicki, ławnik Szymon Knieszowski, Andrzej Rzatkowski, Marcin Rymarczyk "
            "i Andrzej Rymarczyk P.K. (cd. na skanie #367)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...dził kondescensią do ćwierci swoiey przeciw pracowitemu Michałowi Stachowiczowi poddanemu Wielebnych "
            "Jchmościów XX Kanoników Zawiechwoyskich ktory to poddany zawsze krzywdę czynił dla tych oraz poniżej "
            "opisani tak urząd Jako osobliwie sąsiedzi wiadomi tego gruntu zeznali, jako wyżey z połku podorał łokci 4. "
            "y z jęczmieniem zasiał, w drugim mieyscu łokci 5. w trzecim Mieyscu łokci 10. bez cali 4 y z jęczmieniem "
            "zasiano, y tego jęczmienia było snopow 26. owsa snopow 8, w siedlisku łokci 2 y pół, w ulicy łokci 4 y "
            "ćwierć iedna, Jako do kupy wspomnianego Jozefa Łatki należy, ponieważ według Prawa sznurem obie ćwierci "
            "odmierzone. Na tey Kondescensyi byli Urodzony Michał Ign: Krzywicki Woyt y Pisarz na ten czas, Sławet: "
            "Szymon Knieszowski Ławnik, Uczciwi Andrzej Rzatkowski, Marcin Rymarczyk, Andrzej Rymarczyk P:K: y bliźni sąsiedzi..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 367,
        "pagina": "fol. 180v",
        "data_rok": "1760 (18 VIII i 20 VIII)",
        "osoby_i_podmioty": (
            "Józef Łatka (poszkodowany); "
            "Michał Stachowicz (sprawca szkody); "
            "Walenty Jorgiel [Walenty Jargiel] (mieszczanin kraśnicki, manifestant); "
            "Paweł Piasecki (przedmieszczanin kraśnicki, pozwany)"
        ),
        "kategoria": "Kondescensja i manifestacja",
        "opis_sprawy": (
            "Dokończenie kondescensji Józefa Łatki (zniszczenie miedzy i owsa aż do pół dołu). 'Sub eodem actu': "
            "manifestacja Walentego Jargiela M.K. przeciwko Pawłowi Piaseckiemu P.K. o wyrządzenie szkody i obelgi "
            "('ten ułakas nie wiedzieć z kąd się wziął mógł y psy bić, a teraz Myszką został'). Na dole nagłówek sesji: "
            "Feria 4ta ante Festum S. Bartholomei (20 VIII 1760 r.)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...miedzę zaś od siedliska gdzie y z gnoiem Jako zdawna była, jak owies zasiano do pół dołu zabrał y w niwecz obrócił.\n"
            "Sub eodem actu.\n"
            "Przed Urzędem y aktami Ninieyszemi stanowszy personaliter Uczciwy Walenty Jargiel M.K. solennie y iak "
            "naysolennyey Manifestował się y protestował przeciw Uczciwego Pawła Piaseckiego PK. ktory zapomniawszy "
            "Boiaźni Pana Boga y Miłości Bliźniego, naprzód zrobiwszy szkodę Manifestantowi, y tym się nie kontentuiąc "
            "Manifestanta niegodziwemi słowy lżył, mówiąc te słowa ten ułakas nie wiedzieć z kąd się wziął mógł y psy bić, "
            "a teraz Myszką został, a my go musimy opłacać, na ktor[e] słowa Manifestant Jnkwiżycyami dowodzić będzie, "
            "o ktorą qterq[ue] atq[ue] qterq[ue] Manifest[atur] et protest[atur].\n"
            "Actum Coram Officyo advocaciali et Scabinali Jurato Cras[nicense] Ferya 4ta ante Festum Sacti Bartholomei "
            "proxima 1760 anno."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 368,
        "pagina": "fol. 181r (przekr. 180)",
        "data_rok": "1760 (20 VIII)",
        "osoby_i_podmioty": (
            "Sebastian Piórkowski (przedmieszczanin kraśnicki, powód); "
            "Józef Koza (przedmieszczanin kraśnicki, pozwany); "
            "Pan Podstarości [Podstarości]"
        ),
        "kategoria": "Sprawa gruntowa",
        "opis_sprawy": (
            "Sprawa Sebastiana Piórkowskiego P.K. przeciwko Józefowi Kozie P.K. o samowolne zaoranie połowy sznura "
            "gruntu na Stawisku, lekceważenie aresztu urzędowego i pozwów oraz udanie się do jurysdykcji Pana "
            "Podstarościego (cd. na skanie #369)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "W sprawie przez uczciwego Sebestyana Piórkowskiego PK. aktora Sprawy osobiscie iedney, a pozwanego uczciwego "
            "Jozefa Kozy PK: osobiscie z drugiey a to ratione Sznura na Stawisku Leżącego ktoren Sznur aktor w possessyi "
            "trzymał, lat kilka y ten sznur aktor uprawiał bez lat kilka, o ktoren Sznur w całości aktor upomina się, "
            "że uprawiał wywożąc z miasta na wóz, Lecz pozwany nie wiedzieć z iakiey racyi zaorał pół sznura bez "
            "dozwolenia Urzędowego y aresztu pozwany Urzędowego nie słuchał, y w obencyą sobie uczynił, a do tego za "
            "pozwem urzędowym od aktora nie stanął y lekce sobie ważył, ponieważ nie do urzędu, ale do Pana Podstarościego "
            "udał się, y Prawo pozwany przełamał, y po kilka razy będąc pozwany od aktora nie stawał Sąd nasz obopulny "
            "schiliwszy się do Sprawiedliwości nakazuie ażeby pozwany, za wiolencyą gruntu aresztu urzędowego nie "
            "słuchania, także za..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 369,
        "pagina": "fol. 181v",
        "data_rok": "1760 (20 VIII)",
        "osoby_i_podmioty": (
            "Sebastian Piórkowski (powód); "
            "Józef Koza (pozwany); "
            "Józef Łatka (PK, prowadzący wizję); "
            "Antoni Pilaszkiewicz (ławnik przy wizji); "
            "Szymon Knieszowski (ławnik przy wizji)"
        ),
        "kategoria": "Dekret i wizja szkód",
        "opis_sprawy": (
            "Dokończenie dekretu w sprawie Sebastiana Piórkowskiego z Józefem Kozą: pozwany za niestawiennictwo i udanie "
            "się do innej jurysdykcji skazany na 5 grzywien sądowi per medium oraz dzień więzienia za kładką; jęczmień "
            "ma zebrać po połowie z aktorem, kapustę sam, czynsz oddaje aktor do skarbu pańskiego, a sznur wraca do "
            "dyspozycji urzędu. 'Sub eodem actu': wizja wyprowadzona przez Józefa Łatkę P.K. do półłanka Łysakowskiego "
            "w obecności ławników Antoniego Pilaszkiewicza i Szymona Knieszowskiego (cd. na skanie #370)."
        ),
        "kwoty_i_podatki": "5 grzywien (kara sądowa); czynsz do skarbu pańskiego",
        "transkrypcja": (
            "...pozwem że za pozwem kilka razy nie stawał, y do inszey udawał się Jurysdykcyi, grzywien ma dać grzywien 5. "
            "Sądowi per medium, y w więży za kładką siedzieć będzie bez dzień ieden, Jęczmień zaś ktoren wyrósł pozwany "
            "z pół z aktorem ma zbierać, kapustę zaś sam pozwany ma zbierać, czynsz aktor z całego sznura do skarbu "
            "Pańskiego ma oddać, na potym zaś Ten sznur ktory trzyma Aktor do dalszey Dyspozycyi Urzędney oddaie się, "
            "y skarbu całego, po przeczytanym Dekrecie pozwany ma puść na więzienie za kładką y puty siedzieć będzie "
            "pukiey według Dekretu satysfakcyą nie uczyni mocą zwierzchności naszey przykazuiemy.\n"
            "Sub eodem actu.\n"
            "Wizyia wyprowadzona przez Uczciwego Jozefa Łatki PK: ktory wyprowadził Urzędną wizyą do półłanka nazwany "
            "Łysakowski, na ktorey wizyi byli sławetni Mężowie Antoni Pilaszkiewicz, Szymon Knieszowski Ł:K: ktorzy to "
            "Urzędnicy uznali szkody na przód..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 370,
        "pagina": "fol. 182r (przekr. 181)",
        "data_rok": "1760 (20 VIII)",
        "osoby_i_podmioty": (
            "Józef Łatka (poszkodowany); "
            "Antoni Panek (PK, obwiniony o szkodę); "
            "Andrzej Piotrowicz (PK, obwiniony o szkodę); "
            "Wojciech Ziemba (PK, obwiniony o szkodę); "
            "Walenty Jorgiel [Walenty Jargiel] (aktor); "
            "Szymon Knieszowski (ławnik kraśnicki, pozwany)"
        ),
        "kategoria": "Wizja szkód i dylacja",
        "opis_sprawy": (
            "Dokończenie wizji na półłanku Łysakowskim Józefa Łatki: szkody w jarym życie (23 snopy wyciągnięte z kopy, "
            "10 + 11 snopów zamokłych, cała kopa zamokła, 6 snopów zjedzonych przez bydło) oraz w grochu (2 snopki); "
            "winą obarczono Antoniego Panka, Andrzeja Piotrowicza i Wojciecha Ziembę P.K. 'Sub eodem actu': sprawa "
            "Walentego Jargiela przeciwko ławnikowi Szymonowi Knieszowskiemu o obrobione słupki wzięte z lasu przez "
            "synów pozwanego — dylacja do piątku na przedstawienie dowodów (cd. na skanie #371)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...przód w jarym żicie z kopy wyciągniony snop: 23. w dziedzionych snopów 10 a dwa starganych na szczęst, "
            "iedenaście wymknionych, ale nie obiedzionych tylko zamokłych, tegoż samego żyta kopa cała na kiko nacy "
            "zamokła, w stygłym życie na pniu bydło pochodziło, pło zjadło na snopów 6. w grochu zaś w całym zagonie "
            "bez mała na snopków dwa szkody, winę daie uczciwym Antoniemu Pankowi, Andrzejowi Piotrowiczowi, y "
            "Woyciechowi Ziembie PK:\n"
            "Sub eodem actu.\n"
            "W sprawie przez uczciwego Walentego Jargiela aktora Sprawy iedney, a pozwanego sławet: Szymona Knieszowskiego "
            "ŁK osobiscie z drugiey, a to ratione słupków wziętych z lasu obrobionych ktorą słupki pozwanego synowie "
            "wzięli z lasu, więc Sąd nasz obopulny schiliwszy się do sprawiedliwości daie dylacyą do piąntku następuiącego, "
            "ażeby obie strony bez pozwów stawali tak na dowód..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 371,
        "pagina": "fol. 182v",
        "data_rok": "1760 (20 VIII i 22 VIII)",
        "osoby_i_podmioty": (
            "Szymon Knieszowski (ławnik kraśnicki, ukarany i manifestant); "
            "Walenty Jorgiel [Walenty Jargiel] (MK, uderzony przez Knieszowskiego); "
            "Michał Ignacy Krzywicki (wójt na ten czas w prezydencji siedzący)"
        ),
        "kategoria": "Areszt sądowy i manifestacja",
        "opis_sprawy": (
            "Dokończenie dylacji z #370. Nowa sesja: Feria 6ta ante Festum S. Bartholomei (22 VIII 1760 r.) — urząd "
            "radziecki skazuje ławnika Szymona Knieszowskiego na areszt oraz pozbawienie głosu czynnego i biernego "
            "('carebit voce activa et passiva') za gwałt sądowy, zlekceważenie wójta i uderzenie w twarz Walentego "
            "Jargiela w izbie sądowej. 'Sub eodem actu': manifestacja Szymona Knieszowskiego przeciwko Walentemu "
            "Jargielowi (cd. na skanie #372)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...a dopiero surowa Sądu naszego nastąpi Egzekucya.\n"
            "Actum Coram Officyo Consulari Jurato Crasnicensi Feria 6ta ante Festum Sancti Bartholomei Apostoli proxima "
            "Anno Domini 1760.\n"
            "Ponieważ sławetny Szymon Knieszowski ŁK uczynił wiolencyą Sądowi y bie[gł] y samego Woyta na ten czas w "
            "prezydencyi siedzącego, nie szanował, ani obserwował y dla Uczciwego Walentego Jargiela w gęby uderzył, "
            "więc według Prawa Maydeburskiego Stathumi tegoż do samey Egzekucyi aresztuiemy, ponieważ carebit voce activa et pasiva.\n"
            "Sub eodem actu.\n"
            "Przed Urzędem y aktami Ninieyszemi stanowszy personaliter Sławetny Szymon Knieszowski M.K. solennie y iak "
            "naysole[n]niey manifestował się y protestował przeciw uczciwego..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 372,
        "pagina": "fol. 183r (przekr. 182)",
        "data_rok": "1760 (22 VIII)",
        "osoby_i_podmioty": (
            "Szymon Knieszowski (MK, manifestant i pozwany); "
            "Walenty Jorgiel [Walenty Jargiel] (MK, pozwany i manifestant); "
            "Wielmożny Pan Wybranowski [Wybranowski] (okradziony)"
        ),
        "kategoria": "Wzajemne manifestacje",
        "opis_sprawy": (
            "Dokończenie manifestacji Szymona Knieszowskiego przeciwko Walentemu Jargielowi o publiczne posądzenie w izbie "
            "sądowej o przechowywanie złodziejów Wiel. Pana Wybranowskiego oraz nazwanie jego synów złodziejami słupków. "
            "'Sub eodem actu': wzajemna manifestacja Walentego Jargiela przeciwko Szymonowi Knieszowskiemu o pobicie w sieni "
            "izby sądowej (cd. na skanie #373)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...uczciwego Walentego Jargiela MK ktory zapomniawszy Boiaźni Pana Boga y miłości Bliźniego, w Sądowey Izbie "
            "Manifestantowi zadał że Wiel: Pana Wybranowskiego złodzieyów przechowywał, y do tego Manifestantowi że twoi "
            "synowie są złodzieie co mi słupki ukradli, więc z tey materyi Manifestant maiąc tak wielką krzywdę iako nay "
            "Solenniey qtest[atur] atq[ue] Manifestat[ur] et protestat[ur].\n"
            "Sub eodem actu.\n"
            "Przed Urzędem y aktami ninieyszemi stanowszy personaliter uczciwy Walenty Jargiel MK. solennie y iak "
            "naysolennyey Manifestował się y protestował przeciw sławet: Szymona Knieszowskiego MK ktory zapomniawszy "
            "Boiaźni Pana Boga y Miłości Bliźniego, tudzież na Prawo nieuważaiąc ktory większemi iest zaostrzony karami "
            "według Prawa Maydeb[urskiego] Manifestanta w Sądowey..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 373,
        "pagina": "fol. 183v",
        "data_rok": "1760 (22 VIII i 27 VIII)",
        "osoby_i_podmioty": (
            "Walenty Jorgiel [Walenty Jargiel] (MK, pobity i oskarżający); "
            "Szymon Knieszowski (MK, aresztowany do oczyszczenia); "
            "Wielmożny Pan Wybranowski [Wybranowski] (wspomniany)"
        ),
        "kategoria": "Manifestacja i areszt",
        "opis_sprawy": (
            "Dokończenie manifestacji Walentego Jargiela przeciwko Szymonowi Knieszowskiemu o ciężkie uderzenie w twarz "
            "na ustępie w sieni sądowej aż do omdlenia oraz wyzwiska ('ty złodzieiu'). 'Sub eodem actu': ponieważ Jargiel "
            "zarzucił Knieszowskiemu przechowywanie złodziejów WP. Wybranowskiego, Knieszowski pozostaje w areszcie "
            "dopóki się z zarzutu nie wywiedzie. Na dole nagłówek sesji: Feria 4ta ante Festum S. Augustini (27 VIII 1760 r.)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...Sądowey Izbie na ustępie w sieni uderzył w gęby y złodzieystwo zadał mu tak dobrze że Manifestant ledwie "
            "nie zemdlał od uderzenia cienszkiego y do tego lżył te słowa ty złodzieiu, w ktory materyi Manifestant maiąc "
            "tak wielką krzywdę qtest[atur] atq[ue] qterq[ue] Manifestat[ur] et protestat[ur].\n"
            "Sub eodem actu.\n"
            "Ponieważ uczciwy Walenty Jargiel MK. zadał złodzieystwo sławet: Szymonowi Knieszowskiemu publice w Domu "
            "sądowym mówiąc że ty złodziey boś przechowywał złodzieyów WP. Wybranowskiego, więc z tey racyi wyżey "
            "wyrażonemu Szymonowi Knieszowskiemu statum aresztowane[g]o puty pukiey się nie wywiedzie z tego.\n"
            "Actum Coram Officyo Advocaciali Scabinali Consulari Jurato Crasnicen[se] Feria 4ta ante Festum Sancti "
            "Augustini Pontificis 1760 anno."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 374,
        "pagina": "fol. 184r (przekr. 183)",
        "data_rok": "1760 (27 VIII)",
        "osoby_i_podmioty": (
            "Nauch Lejzurowicz [Naw? Leyzurowicz] (starozakonny obywatel kraśnicki, kupiec, manifestant); "
            "Beruś Abrahamowicz [Beruś Abrachomowicz] (starozakonny obywatel kraśnicki); "
            "Berusiowa [żona Berusia Abrahamowicza] (oskarżona o zniesławienie)"
        ),
        "kategoria": "Manifestacja",
        "opis_sprawy": (
            "Manifestacja starozakonnego kupca kraśnickiego Naucha [Naw?] Lejzurowicza przeciwko żonie starozakonnego "
            "Berusia Abrahamowicza, która nazwała go hultajem i bankrutem żyjącym z cudzych pieniędzy oraz rozgłaszała, "
            "że w Gdańsku zostaną zaaresztowane statki za pańskie długi manifestanta. Manifestant zaręcza pod karą "
            "100 czerwonych złotych, że nie oczerniał Berusia (cd. na skanie #375)."
        ),
        "kwoty_i_podatki": "100 czerwonych złotych (zakład / wadium)",
        "transkrypcja": (
            "Przed Urzędem y aktami Ninieyszemi stanowszy personaliter Starozakonny Naw[?] Leyzurowicz obywatel Krasnicki "
            "kupiec sławny, w niczym nienotowany solennie y iak naysolenniey Manifestował się y protestował przeciw "
            "Starozakonnego Berusia Abrachomowicza obyw: Krasnić: Żony ktora nierespektuiąc na Manifestanta mówiła te "
            "słowa ten Hultay, Bankret, cudzemi pieniędzmi życie, y w Gdańsku statki za manifestanta będą zaaresztowane "
            "ponieważ Pańskie długi za manifestanta długi będą aresztowane, Więcey słów niegodziwych wyżey wyrażonego "
            "żona co mówiła będzie swego czasu opowiedziano, Więc z tey racyi Manifestant maiąc tak wielką krzywdę "
            "qtest[atur] atq[ue] Manifestat[ur] et protestat[ur].\n"
            "Z tey samey racyi Manifestant zapisuie się pod grzywnami sto czerwonych złot: jeżeli kiedy iakie słowo "
            "kiedy przeciw Berusiowi mówił..."
        ),
        "link_swa": SWA_URL,
    },
    {
        "nr_skanu": 375,
        "pagina": "fol. 184v",
        "data_rok": "1760 (27 VIII i 3 IX)",
        "osoby_i_podmioty": (
            "Nauch Lejzurowicz [Naw? Leyzurowicz] (manifestant); "
            "Beruś Abrahamowicz (obywatel kraśnicki); "
            "Pan Stachurski [Stachurski] (pisarz skarbowy / prowentowy); "
            "Stanisław Grzędzik (pracowity ze wsi Wilkołaza, poddany Ordynacji Zamojskiej); "
            "Wielmożny Pan Rudnicki [Rudnicki] (pan, do którego uciekł Grzędzik); "
            "Matyasz Banasik (pracowity ze wsi Wilkołaza, ręczyciel); "
            "Samuel Adam (pracowity ze wsi Wilkołaza, ręczyciel); "
            "Marcin Grzanczyk (pracowity ze wsi Wilkołaza, ręczyciel)"
        ),
        "kategoria": "Manifestacja i poręka",
        "opis_sprawy": (
            "Dokończenie manifestacji Naucha Lejzurowicza (kłótnia odbyła się przy pisarzach skarbowych, w tym panu "
            "Stachurskim). Nowa sesja: Feria 4ta ante Festum Nativitatis B.V. Mariae (3 IX 1760 r.) — pracowici Matyasz "
            "Banasik, Samuel Adam i Marcin Grzanczyk ze wsi Wilkołaza (poddani Ordynacji Zamojskiej) dają porękę za "
            "Stanisława Grzędzika z Wilkołaza, osadzonego w więzieniu przez pisarza prowentowego Stachurskiego za "
            "ucieczkę do Wiel. Pana Rudnickiego (cd. na skanie #376)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "...y kasy iego nie odbiera ani w interesie żadnym nie przeszkadzał, ponieważ w Urzędzie naszym nie czuiąc "
            "się do tego powtórnie qtem atq[ue] qtem Manifest[atur] et protest[atur]. Ta kłutnia była przy Jchmosciów "
            "Panach Pisarzach skarbowych, To iest Jgomości Panu Stachurskim y drugim.\n"
            "Actum Coram Officyo advocaciali et Scabinali et Consulari Jurato Crasni[cense] Feria 4ta ante Festum "
            "Nativitatis B. V. Mariae 1760 anno.\n"
            "Ponieważ Pracowity Stanisław Grzędzik ze wsi Wilkołaza poddany Ordynacyi Zamoyskiey był in detencione "
            "w więzieniu y do Innego Pana uciekł Wiel: Pana Rudnickiego, z tey materyi Pan Pisarz Stachurski Pisarz "
            "Prowentowy kazał go do więzienia wsadzić Dlatego racz[ey] Pracowici Matyasz Banasik, Samuel Adam, Marcin "
            "Grzanczyk ze wsi Wilkołaza poddani ordynacyi Zamoyskiey porękę za niego uczynili..."
        ),
        "link_swa": SWA_URL,
    },
]

out_path = "/home/ubuntu/workspace/Gen/main_data_j37_part15.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)
print(f"Zapisano {len(records)} rekordów do {out_path}")
