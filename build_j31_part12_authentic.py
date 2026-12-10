#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 12 Jednostki 31 (skany 276-300 z 497, pag. 135v-145v, lata 1742-1743, wzm. 1698, 1739-1740).
Łączy rekordy Partii 1-11 (#1-#275) z nowymi rekordami (#276-#300) do main_data_j31_part12.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990269"

with open("/home/ubuntu/workspace/Gen/main_data_j31_part11.json", "r", encoding="utf-8") as f:
    part11 = json.load(f)

records_part12 = [
    {
        "nr_skanu": "276",
        "pagina": "pag. 135v",
        "data_rok": "1742 (oblata testamentu z 1739)",
        "osoby_i_podmioty": (
            "Paweł Rymarczyk (nieboszczyk, testator); Żona Pawła Rymarczyka [Pawłowa Rymarzowa]; "
            "Szymon Rymarczyk (starszy syn Pawła); Matyasz Rymarczyk (starszy syn Pawła); "
            "Ewa Rymarczykówna (córka Pawła); Zofia Rymarczykówna (córka Pawła); "
            "Czworo dzieci z drugiego małżeństwa Pawła Rymarczyka; Brat Pawła Rymarczyka; "
            "Bartosz Mendala (wierzyciel); Kazimierz Bartoszek (świadek / płatnik); Leybuś Ayzykowicz (wierzyciel); "
            "Wojciech Tokarz (sąsiad, świadek); Jakub Zysko (sąsiad, świadek); Antoni Kłaczyk [Antoni Łapka?] (sąsiad, świadek); "
            "Jan Czołej (sąsiad, świadek); Jan Kępa (sąsiad, świadek); Szymon Wiatrek (sąsiad, świadek)"
        ),
        "kategoria": "Testament Pawła Rymarczyka (16 III 1739)",
        "opis_sprawy": (
            "Oblata testamentu z 16 marca 1739 r. (Pawła Rymarczyka): prośba o pochówek w Kościele Farnym Kraśnickim, zapis dożywocia żonie na chałupie i gruncie, nadanie chałupy i łąki Tkaczukowskiej (50 zł) starszym synom Szymonowi i Matyaszowi z obowiązkiem spłaty sióstr Ewy i Zofii (po 20 zł), a pustej ćwierci Rymarczykowskiej na Zarzeczu czworgu dzieciom z drugiego małżeństwa; spis długów (14 zł Bartoszowi Mendali u Kazimierza Bartoszka, 6 zł Leybusiowi Ayzykowiczowi) i 7 świadków sąsiedzkich."
        ),
        "kwoty_i_podatki": "40 zł (po 20 zł dla Ewy i Zofii), 50 zł (łąka Tkaczukowska), 14 zł (Bartosz Mendala), 6 zł (Leybuś Ayzykowicz)",
        "transkrypcja": (
            "135v\n"
            "W Imię Oyca y Syna y Ducha Świętego Amen.\n"
            "Będąc z woli Bożey ciężko chorobą złożonym tego zaś nie wiem czy do zdrowia przyidę co dłużey zostaię przy dobrey rospamięci takową moiego dobra y gruntu czynię dyspozycyą. Naprzód ieżeli mnie Pan Bóg powoła z tego świata duszę moię polecam Panu Bogu, ciało zaś iako iest proszę aby było pochowane w Kościele Farnym Krasnickim. Na pogrzeb ponieważ pieniędzy nie masz gotowych to się u kogo zadłużyć a powoli z onego oddać. Żonie zaś zapisuię dożywocie na chałupie y na gruncie wdowim dziale to iest synów dwoch którym chałupę leguię y z gruntem na którym chałupa stoi. A zaś synowie pierwszego małżeństwa z tego gruntu y domostwa aby dali swym siostrom dwiema Ewie y Zofii po złotych dwadzieścia złotych czterdzieści. Tymże synom starszym Szymonowi y Matyaszowi iako karta świadczy leguię łąkę Tkaczukowską na którey mam złotych pięćdziesiąt. Powtórnego zaś małżeństwa dzieciom czworgu leguię pustą ćwierć Rymarczykowską na Zarzeczu leżącą. Zofii starszey obliguię aby sobie kupiła kożuch nowy dla Pana Boga. Konie dwoie y parę wołów aby na gruncie zostawały iednak aby ten dług zapłacony był co wydadzą na pogrzeb, z których cztery krowy się mi należy od brata mego to aby oddał na pogrzeb. Bydła zaś cokolwiek zostanie krom wołów to wszytko żonie leguię, lato roczne tegoroczne to leguię córce starszey Zofii. Statki rolne y insze statki te leguię synom starszym aby się na gruncie zostawały. Długów więcey nie winienem krom Bartoszowi Mendali złotych czternaście którem przekazał u Kazimierza Bartoszka, Leybusiowi Ayzykowiczowi złotych sześć. To rozporządzenie uczyniłem dnia 16 marca 1739 roku przy obecności sąsiadów niżey wyrażonych na co iako pisać nieumiejący swą ręką własną kładę znak krzyża świętego:\n"
            "My zaś sąsiedzi iako pisać nieumiejętni kładziemy znaki krzyża świętego: Woyciech Tokarz +, Jakub Zysko +, Antoni Kłaczyk [?] +, Jan Czołej +, Jan Kępa +, Szymon Wiatrek +, Kazimierz Bartoszek +"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "277",
        "pagina": "pag. 136",
        "data_rok": "1742 (wzm. 1740)",
        "osoby_i_podmioty": (
            "Katarzyna Mendalina (kwitująca); Paweł Rymarczyk (nieboszczyk); Kazimierz Bartoszek; "
            "Pawłowa Rymarzowa (wdowa, kwitowana); Dzieci Pawła Rymarczyka; Maciej Rużyński (Sławetny, rezydent); "
            "Maciej Fruga (Uczciwy, manifestant); Maciej Rysiek (Uczciwy, pozwany); "
            "Chana Herszkowa (Niewierna, wdowa, obywatelka kraśnicka, aktorka); Franciszkowa Kościelska (Uczciwa, obywatelka dzierżkowska, pozwana)"
        ),
        "kategoria": "Kwitacja z 1740 r. / Manifestacja / Dekret o korale",
        "opis_sprawy": (
            "Trzy wpisy (1740/1742 r.): 1) kwitacja z 29 lutego 1740 r. (w domu Sławetnego Macieja Rużyńskiego rezydenta) Katarzyny Mendaliny dla Pawłowej Rymarzowej wdowy i jej dziatek z odbioru 14 zł od Kazimierza Bartoszka z testamentu Pawła Rymarczyka; "
            "2) manifestacja z poniedziałku przed św. Augustynem 1742 r. Macieja Frugi przeciw Maciejowi Ryśkowi o szkodę w życie jarym; "
            "3) początek dekretu w dzień św. Augustyna 1742 r. w sprawie Niewiernej Chany Herszkowej przeciw Franciszkowej Kościelskiej z Dzierżkowic o pobicie na jarmarku w Urzędowie na św. Wawrzyńca i zaginięcie 15 nitek korali (8 zł) oraz fura i ekspensy (razem 11 zł — dokończenie na pag. 136v)."
        ),
        "kwoty_i_podatki": "14 zł (kwitacja K. Mendaliny); 8 zł (15 nitek korali po 16 gr) + 3 zł 18 gr = 11 zł (Chana Herszkowa)",
        "transkrypcja": (
            "136.\n"
            "Sub Eodem Actu\n"
            "Ja niżey na podpisie wyrażona zeznaię tym skryptem moim iż mi się stało zadosyć w złotych czternastu którem miała u nieboszczyka Pawła Rymarczyka a pomieniony nieboszczyk testamentem legował y przekazał u Uczciwego Kazimierza Bartoszka od którego pomienione złotych czternaście odebrała z których kwituię Pawłową Rymarzową wdowę y iey dziatki na co iako pisać nieumiejąca kładę swą ręką własną znak krzyża świętego. Działo się w domu Sławetnego Macieia Rużyńskiego Rezydenta na ten czas dnia 29 lutego 1740 roku: Katarzyna Mendalina +.\n"
            "PS. Karty zaś inquantum by się wynaleźć miały które były na Pawła Rymarczyka po tym odebraniu reszty długu odebranego te powinny być nullitatis y żadnego waloru mieć nie powinny.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda ante Festum Sancti Augustini Episcopi pxa Anno Dni 1742\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Maciey Fruga solennie się z wielkim żalem manifestował przeciw Uczciwemu Macieiowi Ryśkowi który manifestantowi na pole przyszedłszy przy ludziach którzy wyszli do szkody w życie jare powiedział 'co ty tu masz nie o co się tu wdasz między nas'.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Ipso Festo Sancti Augustini Episcopi pxa Anno Dni 1742\n"
            "W sprawie y Akcyi między Niewierną Żydówką Chaną Herszkową Wdową Obywatelką Krasnicką Aktorką sprawy która maiąc słuszną y wiadomą pretensyą do Uczciwey Franciszkowey Kościelskiey Obywatelki Dzierżkowskiey o pobicie na jarmarku w Urzędowie w dzień świętego Wawrzyńca przy którym pobiciu y chałasie w ten czas kiedy ią Żydówkę pomieniona Franciszkowa Kościelska przyzwała do siebie Sławetnego Urzędu Miasta Urzędowa koralików zginęło drobnych nitek 15 a nitka iedna po gr 16 tudzież taż Żydówka kosztu ma za furę uczynił zło 3 y groszy 18 które koraliki y za furę obrachowawszy facit złotych 11 krom inney ekspensy o które pobicie y koralików zginienie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "278",
        "pagina": "pag. 136v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Chana Herszkowa (Niewierna, wdowa, aktorka); Franciszkowa Kościelska (Uczciwa, z Dzierżkowic, pozwana); "
            "Badowski (Wielmożny JMć Pan, ekonom starostwa urzędowskiego); Paniński (JMć Pan, administrator klucza kraśnickiego); "
            "Eliasz Moskowicz (Starozakonny, obywatel kraśnicki, manifestant); Boruch (Niewierny, były winiarz Eliasza, pozwany); "
            "Jakub Wojciechowski (Uczciwy, ślusarz)"
        ),
        "kategoria": "Dekret o korale (zakończenie) / Manifestacja o kradzież pszenicy",
        "opis_sprawy": (
            "Dwa wpisy z sierpnia 1742 r.: 1) dokończenie dekretu Chany Herszkowej przeciw Franciszkowej Kościelskiej (kasacja dwóch wcześniejszych dekretów ekonoma urzędowskiego Badowskiego i administratora Panińskiego oraz nakaz zapłaty Żydówce 6 zł bez przysięgi); "
            "2) początek manifestacji z środy po św. Augustynie 1742 r. Starozakonnego Eliasza Moskowicza przeciw swojemu byłemu winiarzowi Boruchowi o potajemne wyniesienie ćwierci pszenicy z przechowania u ślusarza Jakuba Wojciechowskiego do młyna pod miasto (dokończenie na pag. 137)."
        ),
        "kwoty_i_podatki": "6 zł (zasądzone Chanie Herszkowej)",
        "transkrypcja": (
            "136v\n"
            "...przed Wielmożnym JMcią Panem Badowskim Ekonomem Starostwa Urzędowskiego J.K.Mci którą sprawę między wyżey pomienionemi sądził lubo in scriptis dekretu aktorka nie pokazała ale ustnie wiedziała przed sądem naszym ażeby Żydówka pomieniona jurament przysięgła iako iey koralików nitek 15 piętnaście zginęło w tym chałasie. W teyże samey okazyi zabiły się pomienione przed JMcią Panińskim Administratorem Klucza Krasnickiego takiż dekret wydał ażeby też pomieniona Żydówka przysięgła w bożnicy na rodale według roty w zakonie opisaney iako iey koraliki w mieście zginęły a po wykonanym juramencie ażeby pomieniona Franciszkowa Kościelska za koraliki zapłaciła y koszta wróciła. A ponieważ dwa dekreta iusz są forowane pomienionych Ich Mciów których sądowi naszemu nie można kassować iednak unikaiąc obrazy Pana Boga ażeby bez juramentu pomieniona Franciszkowa Kościelska dała Żydówce złotych sześć lubo by więcey Żydówce potrzeba dać za iey ból niewinny ponieważ pomieniona Franciszkowa Kościelska świadków żadnego nie stawiła a żalowała Żydówce złodzieystwo zadawać a ona ią ważyła się bić y siniaki zadawać a ieszcze podczas jarmarku choć mizernemu marcowi handel zepsowała.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quarta post Festum Sancti Augustini Episcopi pxa Anno Dni 1742\n"
            "Przed tymże Urzędem personaliter stanąwszy Starozakonny Eliasz Moskowicz Obywatel Krasnicki manifestował się przeciw Niewiernemu Boruchowi Winiarzowi swemu przeszłemu którego manifestant od ośmiu niedziel odprawił a tenże winiarz będący ieszcze winiarzem u pomienionego manifestanta miał przechowanie u Uczciwego Jakuba Woyciechowskiego ślusarza który to winiarz dziedzinia od tegoż ślusarza wyniósłszy ćwierć pszenice zaniósł do młyna pod miasto co manifestantowi dano znać że pszenicę zaniósł iego przeszły winiarz. Manifestant też iak skoro..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "279",
        "pagina": "pag. 137",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Eliasz Moskowicz (Starozakonny, manifestant); Boruch (Niewierny, winiarz); Ślusarz Młyński [Jakub Wojciechowski]; "
            "Maciej Fruga (Uczciwy, aktor); Mikołaj Grzymek (Sławetny, pozwany); Jakub Troyczak (Uczciwy, pozwany); "
            "Tomasz Kępka (Uczciwy, pozwany); Tomasz Młynarczyk (Uczciwy, pozwany); Wojciech Michoń (pozwany); "
            "Krzysztof Grzymek (pozwany); Maciej Strażniczek (pozwany); Antoni Tokarczyk (pozwany)"
        ),
        "kategoria": "Manifestacja (zakończenie) / Dekret o szkodę w życie na Górach",
        "opis_sprawy": (
            "Dwa wpisy z sierpnia–września 1742 r.: 1) dokończenie manifestacji Eliasza Moskowicza przeciw Boruchowi winiarzowi (ślusarz potwierdził zabranie pszenicy do młyna); "
            "2) dekret z piątku po św. Augustynie 1742 r. w sprawie Macieja Frugi przeciw mieszkańcom Przedmieścia Gór o wypasienie żyta (szkoda 3,5 kopy): główny winowajca Jakub Troyczak skazany na 45 snopów żyta, 1 grzywnę i dzień więzienia, a pozostali sąsiedzi mają oddać snopy żyta (Wojciech Michoń 10, Tomasz Kępka 20, Tomasz Młynarczyk 20, Krzysztof Grzymek 20, Mikołaj Grzymek 15, Maciej Strażniczek 5, Antoni Tokarczyk 5)."
        ),
        "kwoty_i_podatki": "3,5 kopy szkody; 45 + 10 + 20 + 20 + 20 + 15 + 5 + 5 = 140 snopów żyta; 1 grzywna",
        "transkrypcja": (
            "137.\n"
            "...na sznur kazał do siebie ze młyna wziąć ią co dla lepszey wagi y wiary zaprosił z sobą ślusarza Młyńskiego ażeby tey pszenice probkę wziął który iako manifestantowi tak przy którey był winiarz zaniósł wór do młyna wziął co się zgadzało gdyż iedna iest.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Sexta post Festum Sancti Augustini pxa Anno Dni 1742\n"
            "W sprawie y Akcyi między Uczciwym Macieiem Frugą Aktorem sprawy a Pozwanemi Sławetnym Mikołaiem Grzymkiem y Uczciwemi Jakubem Troyczakiem, Tomaszem Kępką, Tomaszem Młynarczykiem y innemi prawie wszystkiemi na Górach mieszkaiącemi ato ratione żyta wypasionego aktorowego na łanie Chałupowskim do którey szkody wywodził aktor wizyą urzędną y sąsiadów w którem życie uznali szkody półtrzeciey kopy. Sąd między strony sprawy przesłuchawszy ponieważ się pokazało na Jakuba Troyczaka że z niego naywiększa racya y naypierwsza szkoda w tym życie a do tego przez upór tegoż Troyczaka którego sąsiedzi przestrzegali aby szkody nie robił on na to nic nie dbaiąc innych sąsiadów do mierzczki przyprowadził z aktorem gdyż widząc sąsiedzkie pastuchy że onego bydło y inszy dobytek prawie samo pas chodziło y oni też nie przestrzegali tego aby się szkoda nie działa. Któremu Troyczakowi Sąd nakazuie iako naywinnieyszemu tey szkody aby dał snopów żyta 45 y grzywnę iednę per medium Parti et Judicio y więzienia dzień aby siedział. Drudzy zaś maią dać każdy z osoby swoiey według uznania sądu to iest: Woyciech Michoń snopów 10, Tomasz Kępka snopów 20, Tomasz Młynarczyk snopów 20, Krzysztof Grzymek snopów 20, Mikołay Grzymek snopów 15, Maciey Strażniczek snopów 5, Antoni Tokarczyk snopów 5, inquantum by zaś który sąsiad był uporny ażeby według dekretu naznaczonego dnia jutrzeyszego żyta nie oddał powinien będzie dwie grzywny dać połowę stronie drugą połowę sądowi y więzienia dwa dni siedzieć."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "280",
        "pagina": "pag. 137v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Stanisław Kilianek (Uczciwy, aktor); Michał Pefsoniak [Michał Pepsoniak?] (Uczciwy, pozwany); "
            "Bracia Bractwa Różańca Świętego Kraśnickiego (protestanci); Franciszek Jazdzyk (Uczciwy, eleemozynariusz Bractwa Różańca Św., pobity); "
            "Wojciech Żakowski (Uczciwy, obwiniony o pobicie)"
        ),
        "kategoria": "Dekret o dług i wiolencję / Protestacja Bractwa Różańca Św.",
        "opis_sprawy": (
            "Dwa wpisy z września 1742 r.: 1) dekret w sprawie Stanisława Kilianka przeciw Michałowi Pefsoniakowi o wzajemne pretensje (6 tynfów zabranych na gospodzie i porwanie się z drewnem do bicia) — sąd nakazuje pozwanemu oddać 1 zł oprócz 6 tynfów, a za wiolencję dać 2 grzywny stronie, 2 grzywny sądowi, dzień więzienia i przeprosiny; "
            "2) początek protestacji z poniedziałku przed Narodzeniem NMP 1742 r. Braci Bractwa Różańca Św. Kraśnickiego przeciw Wojciechowi Żakowskiemu o napaść na drodze publicznej na Franciszka Jazdzyka eleemozynariusza Bractwa zbierającego jałmużnę (dokończenie na pag. 138)."
        ),
        "kwoty_i_podatki": "6 tynfów + 1 zł, 2 grzywny + 2 grzywny (Michał Pefsoniak)",
        "transkrypcja": (
            "137v\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Stanisławem Kiliankiem Aktorem a Pozwanym Uczciwym Michałem Pefsoniakiem ato ratione pretensyi swych do siebie, aktor za oranie co orał pozwanemu a pozwany aktorowi za siano y trawę które pretensye przewyższaią aktora złotych czterema y groszy dziesięcią z przecinami o które prawo byc nie rozsądziwszy się pozwany z aktorem ani się słusznie porachowawszy pozwany wziął aktorowi tynfów sześć na gospodzie ieszcze do drewna na niego porywał się chcąc go bić. Sąd między stronami zważywszy ich pretensye nad pozwanego pretensye więc nakazuie ażeby pozwany dodał aktorowi złoty ieden krom tych pieniędzy wziętych od aktora tynfów sześciu, y te tynfów sześć bez kosztu żadnego ażeby co instanti oddał, za wiolencyą zaś że nie winnego ażeby dał pozwany grzywien dwie stronie a sądowi drugą grzywnę y więzienia aby dzień siedział a po wyjściu z więzienia ażeby przeprosił aktora y więcey do niego nie miał żadney pretensyi.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda ante Festum Nativitatis Beatissimae Virginis Mariae pxa Anno Dni 1742\n"
            "Przed tymże Urzędem osobiście stanąwszy solennie się protestowali Bracia Bractwa Różańca Świętego Krasnickiego przeciw Uczciwemu Woyciechowi Żakowskiemu który zapomniawszy boiaźni Bożey y miłości bliźniego zastąpiwszy na drodze publiczney w polu idącemu Uczciwemu Franciszkowi Jazdzykowi eleemozynariuszowi do Bractwa pomienionego który chodził po kupie do tegoż Bractwa, tenże pomieniony Woyciech Żakowski ważył się bez dania okazyi bić pomienionego eleemozynariusza prawie na śmierć gdyby byli sąsiedzi nie nadeszli y nie obronili, któremu takowe razy pozadawał naprzód oko prawe tak podbite że nie znać gdzie oko było tylko butwa sinawa..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "281",
        "pagina": "pag. 138",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Franciszek Jazdzyk (Uczciwy, eleemozynariusz); Wojciech Żakowski (Uczciwy, obwiniony); "
            "Bartłomiej Zdyb [Bartosz Zdyb] (Uczciwy, obdukujący / instygator); Jan Ćwieka (Uczciwy, świadek); "
            "Jędrzej Bielecki (Uczciwy, ślusarz, aktor); Maryanna Bielecka (małżonka Jędrzeja, aktorka); "
            "Grzegorz Rycerz (Uczciwy, kowal, pozwany z małżonką)"
        ),
        "kategoria": "Protestacja i obdukcja (zakończenie) / Inkwizycja / Dekret o rzeczy służącej",
        "opis_sprawy": (
            "Trzy wpisy z września 1742 r.: 1) dokończenie protestacji Franciszka Jazdzyka i obdukcja Bartłomieja Zdyba (ramię lewe spuchłe i rana na prawej ręce) pobitego przez Wojciecha Żakowskiego; "
            "2) inkwizycja z wtorku przed Narodzeniem NMP 1742 r. na instancję Bartłomieja Zdyba: 1. świadek Jan Ćwieka potwierdza pobicie Jazdzyka i Zdyba przez Żakowskiego ('ty psie dziadu zjedliście wszyscy pracę moię'); "
            "3) początek dekretu z poniedziałku po Narodzeniu NMP 1742 r. w sprawie Jędrzeja Bieleckiego ślusarza i żony Maryanny przeciw Grzegorzowi Rycerzowi kowalowi i żonie jego o zatrzymane rzeczy służącej (fartuchy, koszula, nożyki, chustka, paciorki, spinka — dokończenie na pag. 138v)."
        ),
        "kwoty_i_podatki": "Brak (7 zł w dokończeniu na pag. 138v)",
        "transkrypcja": (
            "138.\n"
            "...y krwią zaszłe, prawa strona twarzy wszytka spuchła y krwią zaszła, nos spuchły y krwią zaszły, na piersi y szyi ustękuie krwią wszytek zbroczony y na ręce utłuczenie, któremu pobiciu daie winę pomienionemu Woyciechowi Żakowskiemu. Także Bartłomiey Zdyb pokazał rany od tegoż Woyciecha Żakowskiego zadane na głowie raz zbity z skóry aż do krwi, ramię lewe spuchłe, na ręce prawey przy samych palcach na dwa członki rana o co iterum atque iterum protestuie się.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Tertia ante Festum Beatissimae Mariae Virginis pxa Anno Dni 1742\n"
            "Na Instancyą Uczciwego Bartłomieia Zdyba wysłuchana iest inkwizycya którey inkwizycyi iest tenor takowy:\n"
            "1mus Testis Uczciwy Jan Ćwieka tacto pectore zeznał że ia idący do chałupy iusz było niewidno było byłem w ten czas podpiły tego nie pamiętam co tam mówili gdyż iusz w ten czas bił Franciszka Jazdzyka, tylko to pamiętam że zawołał gwałtu a on go bił Woyciech Żakowski bił go y mówił do niego 'ty psie dziadu zjedliście wszyscy pracę moię' ia posłyszawszy gwałt wróciłem się y rzekłem do niego 'kumie day pokój' a on nic nie uważał tylko bił a mówił 'ty psie ziadłeś pracę moię' Bartosz Zdyb na ten chałas nadszedł 'dać dziadowi pokój' a Bartosza Zdyba zaczął bić tenże Żakowski, potem Bartosza Zdyba uderzył Żakowskiego, zamiast niego uderzył Jana drogę.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Secunda post Festum Nativitatis Beatissimae Mariae Virginis pxa Anno Dni 1742\n"
            "W sprawie y Akcyi między Uczciwym Jędrzeiem Bieleckim Ślusarzem y Maryanną małżonką iego aktorami a pozwanym Uczciwym Grzegorzem Rycerzem Kowalem y z małżonką iego ato ratione zatrzymanych czyli wziętych rzeczy pomienioney aktorce na ten czas służącey u domów pozwanych które pozwana aktorce wzięła to iest fartuszek lniany przechodzony za fartuch konopny mało przechodzony dwa fartuchów zgrzebnych koszulę lnianą w którey było złote sznurówki pół łokcia nożyki wrybney kości paciorki nitek 3 chustka cienka spinka z których chustek aktorka nie przyznała kilka..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "282",
        "pagina": "pag. 138v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Jędrzej Bielecki [Andrzej Bielecki] (Uczciwy, ślusarz, aktor / kwitujący); Maryanna Bielecka (małżonka Jędrzeja); "
            "Grzegorz Rycerz (Uczciwy, kowal, pozwany / płacący); Wojciech Troyczak (Uczciwy, pozwany / płacący)"
        ),
        "kategoria": "Dekrety o zasługi i rzeczy służącej / Kwitacja (Jędrzej Bielecki)",
        "opis_sprawy": (
            "Trzy wpisy z września 1742 r.: 1) dokończenie dekretu Jędrzeja Bieleckiego przeciw Grzegorzowi Rycerzowi (zwrot paciorków, nożyków i spinki oraz zapłata 7 zł za pozostałe rzeczy); "
            "2) dekret w sprawie Jędrzeja Bieleckiego przeciw Wojciechowi Troyczakowi o 12 zł dawnych zasług aktorki (sąd zasądza 7 zł według oszacowania sąsiedzkiego); "
            "3) własnoręczna kwitacja Andrzeja Bieleckiego z małżonką Maryanną z odbioru 7 zł od Wojciecha Troyczaka i 7 zł od Grzegorza Rycerza."
        ),
        "kwoty_i_podatki": "7 zł (Grzegorz Rycerz), 7 zł (Wojciech Troyczak)",
        "transkrypcja": (
            "138v\n"
            "...paciorki lniane paciorki chustkę spinkę sznurówkę którą powiada aktorka że myśli zadziurawiły iako ią prezentowała w sądzie potarganą a aktorka powiada żem ledwo dwa razy w niey była. Item pretensye do aktorki pozwaney że iey wzięła aktorka kaftanik konopny fartuch konopny y chustkę na które rzeczy y z talerem bitym którego pozwany nie dowiódł czy był dobry czy zły więc zakazawszy płacenia tenże paciorki nożyki spinkę y talerów Sąd nakazuie pozwanemu ażeby oddał bez obrazy Pana Boga tak z tey strony aktorce iako y pozwaney ażeby dał złotych siedm a po oddaniu złotych siedmiu ażeby iusz nie miał aktor żadney pretensyi do pozwanego.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Jędrzeiem Bieleckim Ślusarzem a Pozwanym Uczciwym Woyciechem Troyczakiem ato ratione złotych 12 które sobie aktorowie pretenduią u pozwanego ato różnemi czasy różne posługi domowe w ten czas kiedy aktorka służyła u pozwanego których pozwany neguie iako y dawno negował gdy sąsiedzi byli przy tym kiedy sobie w oczy wymawiali wraz y rachowali się za zasługi co sąsiedzi uznali byli złotych siedm więc stosuiąc się do dawnego rachu zania aby ią był uspokoił y oddał tych złotych siedm których lubo nie oddał teraz tedy Sąd nakazuie aby ich dziś dnia oddał aktorowi.\n"
            "Sub Eodem Actu\n"
            "Niżey na podpisie wyrażony z Maryanną małżonką moią że nam się stało zadosyć od Uczciwego Woyciecha Troyczaka to iest z dekretu pod aktem dzisieyszym wyżey wyrażonym przysądzone to iest złotych siedm z których odebrania pomienionego Woyciecha Troyczaka kwituiemy y iusz nie tylko teraz ale y napotym żadney pretensyi do osoby iego nie mamy na co iako pisać nieumiejący kładę znak krzyża świętego: Andrzej Bielecki +.\n"
            "Także pod tym aktem iako wyżey wyrażony kwituię z Maryanną małżonką moią Uczciwego Grzegorza Rycerza żem odebrał z dekretu urzędnego złotych siedm z których odebrania kwituię y ręką własną podpisuię się: Andrzey Bielecki."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "283",
        "pagina": "pag. 139",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Paweł Świetliński (Uczciwy, protestant); Maryanna Świetlińska (małżonka Pawła, protestantka); Maciej Fruga (Uczciwy, pozwany); "
            "Kazimierz Barankowicz (Sławetny, sprzedający); Agnieszka Barankowiczowa (małżonka Kazimierza); "
            "Jakub Latoszowicz (Uczciwy, nabywca); Franciszka Latoszowiczowa (małżonka Jakuba); "
            "Adam Pefsoniak [Adam Pepsoniak?] (Sławetny, burmistrz kraśnicki); Jan Morel (Sławetny, ławnik); Józef Latoszowicz (Sławetny, ławnik); "
            "Franciszek Potokowicz (Sławetny, ławnik); Szymon Marszałek (Sławetny, deputat); Andrzej Sadowski (Sławetny, pisarz); "
            "Andrzej Surowiak (Opatrzny, sługa miejski); Wojciech Żakowski (Uczciwy, instygator); "
            "Stanisław Kidacz (Sławetny, świadek); Antoni Kępka (ojciec zmarłego dziecięcia); Franciszek Jazdzyk"
        ),
        "kategoria": "Protestacja o zabicie wieprza / Intromisja niwki Barankowiczowskiej / Inkwizycja",
        "opis_sprawy": (
            "Trzy wpisy z września 1742 r.: 1) protestacja Uczciwych Pawła i Maryanny Świetlińskich przeciw Maciejowi Frudze o zabicie wieprza wygnanego na ludzkie podwórze aż na Góry; "
            "2) intromisja z wtorku przed św. Mateuszem 1742 r. na niwkę Barankowiczowską sprzedaną przez Kazimierza i Agnieszkę Barankowiczów Jakubowi i Franciszce Latoszowiczom za 66 zł z kosztami; "
            "3) początek inkwizycji z środy przed św. Mateuszem 1742 r. na instancję Wojciecha Żakowskiego: Sławetny Stanisław Kidacz zeznaje o zajściu w gospodzie po pogrzebie dziecięcia Antoniego Kępki między Wojciechem Żakowskim a Franciszkiem Jazdzykiem (dokończenie na pag. 139v)."
        ),
        "kwoty_i_podatki": "66 zł (cena niwki Barankowiczowskiej)",
        "transkrypcja": (
            "139.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Paweł Świetliński z Maryanną małżonką swoją solennie się z wielkim żalem protestowali przeciw Uczciwemu Macieiowi Frudze który protestantów wieprza ledwo wlazł w zboże iego wlazł natychmiast tego wieprza nie bywszy nigdy dopiero pierwszy raz w żywcie zbożu tenże pomieniony Maciey Fruga zabił, tego protestanci bardzo żałuią że nie w żywcie zbożu zabił gdzie go zdybał ale go zagnał na ludzkie podwórze aż na Góry y tam go zabił o co protestanci y powtóre protestuią się.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Tertia ante Festum Sancti Mathaei Apostoli et Evangelistae pxa Anno Dni 1742\n"
            "Intromissya do niwki nazwaney Barankowiczowskiey do którey intromisyey przypuścił Sławetny Kazimierz Barankowicz z Agnieszką małżonką iego Uczciwego Jakuba Latoszowicza y Franciszkę małżonkę iego y sukcesorów ich za którą niwkę zgodzili się między sobą za złotych sześćdziesiąt sześć krom kosztów na którey intromisyey byli Sławetni Mężowie Adam Pefsoniak Burmistrz Krasnicki, Jan Morel, Józef Latoszowicz, Franciszek Potokowicz Ławnicy, Szymon Marszałek Deputat Naywyższych Sądów Trybunału Zamoyskiego, Andrzej Sadowski Pisarz którzy według Prawa Maydeburskiego po trzy kroć obwoławszy przez Opatrznego Jędrzeia Surowiaka Sługę Mieyskiego pod zieloną rózgą oddali.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta ante Festum Sancti Mathaei pxa Anno Dni 1742\n"
            "Na Instancyą Uczciwego Woyciecha Żakowskiego wysłuchana iest inkwizycya którey inkwizycyi iest tenor takowy:\n"
            "Sławetny Stanisław Kidacz zeznał że u nas tak wiele było ludzi na gospodzie po pogrzebie dziecięcia Antoniego Kępki tom widział że przyszedł Woyciech Żakowski do Franciszka Jazdzyka y mówił mu o tabakę on dobywszy z torby dał mu róg z tabaką potym przy-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "284",
        "pagina": "pag. 139v",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Stanisław Kidacz (Sławetny, świadek); Bartosz Zdyb (Uczciwy); Franciszek Jazdzyk (Uczciwy); Wojciech Żakowski (Uczciwy, instygator); "
            "Szymon Dudek (Uczciwy, świadek); Jan Boguta (Uczciwy, świadek); Żona Jana Boguty"
        ),
        "kategoria": "Inkwizycja o bójkę na gospodzie (ciąg dalszy)",
        "opis_sprawy": (
            "Dokończenie inkwizycji na instancję Wojciecha Żakowskiego (zeznania Stanisława Kidacza, Szymona Dudka i Jana Boguty) w sprawie bójki na gospodzie po pogrzebie dziecięcia Antoniego Kępki między Bartoszem Zdybem, Franciszkiem Jazdzykiem a Wojciechem Żakowskim (uderzenie laską eleemożynarską między łopatki)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "139v\n"
            "...szedłszy Bartosz Zdyb z poza stołu izby y rzekł do Franka Jazdzyka 'iepis na coś mu dał' y wyzwał Żakowskiemu, Bartosz Zdyb potym wziął laskę elemożynarską y wybił Żakowskiego po ulicy dwa razy na izbie y rzekł do ludzi 'umkniycie się umkniycie' a Woyciech Żakowski nachylił się był do Jazdzyka w tym czasie nachylonego Bartosz Zdyb uderzył Żakowskiego tą laską między łopatki iako długiego ledwo co nie w głowę potym Żakowski siadł na ławie y rzekł 'o dla Boga gwałtu' potym go pytano kto wam stłukł a on mówił nic wziąwszy się ruchomuiąc poszedł z izby.\n"
            "2dus Testis Uczciwy Szymon Dudek toż samo zeznał co y pierwszy świadek strony tabaki y uderzenia było iednak te słowa przydał że ia sam do siebie mówiłem że ta laska musiała się od tego uderzenia spadać którą wziął y naginałem ią w rękach y przecież nie ale cała była nie spakana y rzekłem zaś dobra dębusia nie strzaskała.\n"
            "3tius Testis Uczciwy Jan Boguta sub Juramento zeznał położywszy dwa palce na krucyfiksie zeznał że ia przyszedłem z miasta do swey chałupy y siadłem na progu w sieni y usłyszałem chałas y spytałem żony co to za chałas aż mi odpowiedziała że się Galant z Bartkiem Zdybem y z Frankiem Jazdzykiem biią iam się zerwał idąc do nich sama mnie uchwyciła potym wyrwałem się iey y poszedłem do nich y zdybałem co się Galant uganiał w kuie z Bartkiem Zdybem iam skoczywszy do Galanta y uchwyciłem go ze tyłu on się począł szamotać y upadliśmy obadwa na ziemię żona moia przybiegła y wyrwała z ręki Galantowi y poszła z nim do domu w ten czas iako my na ziemi leżeli uderzył mnie Bartek Zdyb nie wiem iakieim ostrym za niego Bartek Zdyb uderzył na ziemi dwa razy a wreszcie zerwawszy się z ziemi Galant uciekł potym iak Galant uciekł wstałem iuz przychylony rozumieiąc że Galant uderzył mnie w głowę y na niego zawołałem 'stój Janie za co mnie bijesz' on mnie poznawszy po głosie uśmiał się y poszedł."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "285",
        "pagina": "pag. 139v (dublet mikrofilmu)",
        "data_rok": "1742",
        "osoby_i_podmioty": (
            "Stanisław Kidacz (Sławetny, świadek); Bartosz Zdyb (Uczciwy); Franciszek Jazdzyk (Uczciwy); Wojciech Żakowski (Uczciwy, instygator); "
            "Szymon Dudek (Uczciwy, świadek); Jan Boguta (Uczciwy, świadek); Żona Jana Boguty"
        ),
        "kategoria": "Dublet mikrofilmu / Inkwizycja",
        "opis_sprawy": (
            "Powtórna klatka (dublet mikrofilmu) karty pag. 139v: ciąg dalszy inkwizycji na instancję Wojciecha Żakowskiego (zeznania S. Kidacza, Sz. Dudka i J. Boguty)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "[Dublet mikrofilmu karty pag. 139v — pełna treść jak na skanie #284:]\n"
            "139v\n"
            "...szedłszy Bartosz Zdyb z poza stołu izby y rzekł do Franka Jazdzyka 'iepis na coś mu dał' y wyzwał Żakowskiemu, Bartosz Zdyb potym wziął laskę elemożynarską y wybił Żakowskiego po ulicy dwa razy na izbie... 2dus Testis Uczciwy Szymon Dudek... 3tius Testis Uczciwy Jan Boguta..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "286",
        "pagina": "pag. 140",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Wojciech Żakowski (Uczciwy, obdukujący); Antoni Okoń (syn Mikołaja Okonia, obwiniony); Szwagrzyk [Szewczyk?] (przybysz do Kraśnika, obwiniony); "
            "Jakub Cerulik (Niewierny, więzień); Boruch Lewkowicz (poręczyciel); Szlamo Mośkowicz [Szlamo?] (poręczyciel); "
            "Mosiek Chaimowicz (poręczyciel); Wulw Chaimowicz (poręczyciel); Wigdor Leybowicz (poręczyciel); "
            "Mosiek Herszkowicz (poręczyciel); Lewek Szymonowicz (poręczyciel); "
            "Szymon Decyk (Pracowity ze wsi Budzynia, instygator); Zbysław (JMć Pan, administrator wyżnicki); "
            "Wojciech Pułtowski (Urodzony Pan, pisarz solnego skarbu J.K.Mci, świadek)"
        ),
        "kategoria": "Obdukcja (1743) / Poręczenie Żydów za więźnia / Inkwizycja przy administratorze",
        "opis_sprawy": (
            "Trzy wpisy z września 1743 r.: 1) obdukcja z środy przed Narodzeniem NMP 1743 r. Wojciecha Żakowskiego pobitego przez Antoniego Okonia i Szwagrzyka; "
            "2) poręczenie (z podpisami hebrajskimi) za więźnia Niewiernego Jakuba Cerulika wystawione przez sześciu/siedmiu Żydów (Boruch Lewkowicz, Szlamo, Mosiek Chaimowicz, Wulw Chaimowicz, Wigdor Leybowicz, Mosiek Herszkowicz, Lewek Szymonowicz); "
            "3) początek inkwizycji z 1743 r. na instancję Pracowitego Szymona Decyka ze wsi Budzynia przy JM Panu Zbysławie administratorze wyżnickim: 1. świadek Urodzony Pan Wojciech Pułtowski pisarz solnego skarbu J.K.Mci (dokończenie na pag. 140v)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "140.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasniciensi Feria Quarta ante Festum Nativitatis Beatissimae Mariae Virginis pxa Anno Dni 1743\n"
            "Obductio Uczciwego Woyciecha Żakowskiego któren pokazał oko prawe sine y krwią zaszłe, z czupryny włosy wyrwane, na kark obdukant ustękuie y na wszystkie kości od pobicia razami suchemi któremu pobiciu daie winę Antoniemu Okoniowi synowi Mikołaia Okonia y drugiemu Szwagrzykowi [Szewczykowi?] którzy z nim przywędrowali do Krasnika.\n"
            "Sub Eodem Actu\n"
            "Będąc osadzonym Niewierny Jakub Cerulik w więzieniu krasnickim za pewny interes, którego z więzienia poręczyli Niewiernych sześć Żydów to iest Boruch Lewkowicz, Szlamo [?], Mosiek Chaimowicz, Wulw Chaimowicz, Wigdor Leybowicz, Mosiek Herszkowicz, Lewek Szymonowicz ciż pomienieni obligowali się tegoż pomienionego Jakuba Cerulika stawić do sprawy kiedy tego będzie potrzeba na co się podpisali:\n"
            "[6 linii podpisów hebrajskich]\n"
            "Na Instancyą pracowitego Szymona Decyka ze wsi Budzynia wysłuchana iest inkwizycya przy prezencyi JM Pana Zbysława Administratora Wyżnickiego w dzień czwartkowy przed Świętem Świętego Mathausza Ewangelisty w Roku 1743.\n"
            "1mus Testis Urodzony Pan Woyciech Pułtowski Pisarz solnego skarbu J.K.Mci zeznał iż szedłem do kościoła na nieszpór widząc tedy kłótnię iednego trzymającego luśnię okowaną którą drugi mu wydzierał w tym na podsieniu ociec tegoż trzymał luśnię y złapał tego za łeb..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "287",
        "pagina": "pag. 140v",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Wojciech Pułtowski (Urodzony Pan, świadek); Jan Okoń (Uczciwy, świadek); Żona Jana Okonia; "
            "Franciszek Penczyk (Uczciwy, świadek); Mikołaj Przepad (Pracowity z Budzynia); Maciej Przepad [Maciek Przepadzik] (syn Mikołaja); "
            "Piotr Grzędka; Adamowa Pefsoniakowa [Adamowa Pepsoniakowa?] (córka Mikołaja Przepada); "
            "Szymon Decyk (Pracowity z Budzynia); Żona Szymona Decyka; Pani Janicka; Jan Jazdzyk (Uczciwy, świadek)"
        ),
        "kategoria": "Inkwizycja o bójkę budzyńską luśnią na rynku (ciąg dalszy)",
        "opis_sprawy": (
            "Dalszy ciąg inkwizycji Szymona Decyka ze wsi Budzynia: dokończenie zeznania Urodzonego Wojciecha Pułtowskiego oraz zeznania Uczciwych Jana Okonia i Franciszka Penczyka (i początek 4. świadka Jana Jazdzyka) o krwawej bójce na rynku i pod podsieniem kramnicy, gdzie Mikołaj Przepad i jego syn Maciej z pomocą córki Adamowej Pefsoniakowej pobili okowaną luśnią z woza Szymona Decyka w zęby i jego żonę przez łopatki."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "140v\n"
            "...a syn przyskoczywszy uderzył go tą okowaną luśnią aż upadł na ziemię więcey nie widziałem.\n"
            "2dus Testis Uczciwy Jan Okoń sub Juramento zeznał żeśmy szli we troie do kościoła żona moia, Franciszek Penczyk y ia szliśmy mimo idąc pod podsieniem, w tym wybiegł z gospody Mikołay Przepad z synem y poszli na rynek ku kłodzie na mieście leżącey, Mikołay Przepad wparł się w kłodzie y krew mu z nosa szła, a syn iego poszedł do woza drabiniastego y wyrwał luśnię okowaną którą mu wydzierał Piotr Grzędka ale mu iey nie wydarł, w tym przyszła Adamowa Pefsoniakowa córka Mikołaia Przepada y poczęła mówić do Piotra Grzędki że 'niechay mu kija', potym ten Grzędka poszedł od niego y tenże Maciek Przepadzik z tą luśnią zaszedł temuż Szymonowi Decykowi z tyłu naprzód pochwyciwszy tegoż Decyka Mikołay Przepad za czuprynę a syn przypadłszy z luśnią uderzył go w zęby, tenże Decyk upadł na ziemię a potym tą luśnią uderzył y żonę Decykową przez łopatki więcey nie widziałem gdyż do kościoła mi było potrzeba iść.\n"
            "3tius Testis Uczciwy Franciszek Penczyk sub Juramento zeznał żem szedł w dzień niedzielny do kościoła na nieszpór nie byłem na początku zwadki alem widział w batalii że ukrwawiony był Mikołay Przepad siedzący na kłodzie a Pani Janicka go [opatrywała?], a Szymon Decyk stał na podsieniu przed kramnicą, potym przyszła Adamowa Pefsoniakowa y wołała na Decyka 'ty psie coś miał za sprawę do mego oyca' on się tu wyswarzał a nie był tamony aż dopiero od siebie w tym stary Przepad przybiegł y złapał go za głowę z tyłu a syn uderzył kłonicą w zęby y do samey Decykowey odwróciwszy się uderzył ią tą luśnią przez barki więcey nie widziałem bom poszedł do kościoła.\n"
            "4tus Testis Uczciwy Jan Jazdzyk sub Juramento zeznał że woz-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "288",
        "pagina": "pag. 141",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Jan Jazdzyk (Uczciwy, świadek); Mikołaj Przepad (Pracowity ze wsi Budzynia, strona); Maciej Przepad (syn Mikołaja); "
            "Szymon Decyk (Pracowity ze wsi Budzynia, strona); Żona Szymona Decyka"
        ),
        "kategoria": "Inkwizycja (zakończenie) / Ugoda o wybicie zębów w Budzyniu",
        "opis_sprawy": (
            "Dwa wpisy z września 1743 r.: 1) dokończenie zeznania Jana Jazdzyka o sporze o wypasanie i kopę pszenicy między Przepadem i Decykiem oraz uderzeniu Decyka okowaną luśnią pod kramnicą Dworu; "
            "2) początek ugody z czwartku przed św. Mateuszem 1743 r. między Pracowitym Szymonem Decykiem a Mikołajem Przepadem ze wsi Budzynia o skaleczenie okowaną luśnią i wybicie czterech przednich zębów w dzień Narodzenia NMP (dokończenie na pag. 141v)."
        ),
        "kwoty_i_podatki": "Brak (40 zł + 20 zł + 6 zł w dokończeniu na pag. 141v)",
        "transkrypcja": (
            "141.\n"
            "...wstał y słyszał wadzących się Przepad stary mówił do Decyka takie że 'obiedwie strony tey kopy coś cie wypaśli, a może teraz zabrali pszenicę kopę na siedm wyście obiecali się y ię' na to Decyk odpowiedział że 'twój parobek zawiódł ieszcze y drugich z sobą wabił' y poczęli się wadzić między sobą, przychodzi sama Decykowa y mówi do samego że 'póydź od niego od tego szalbierza bo się z prawdy szczyci a nie ma iey nigdy' tamże go sama Decykowa pcha żeby na Dwór a Przepad idzie mu wedle boku mówiąc 'nie masz ia prawdy' a sama Decykowa odpowiedziała że 'nie masz' w tym rzekł Przepad 'ponieważ ia prawdy nie mam toście wy złodzieie gdyżem ia złodziey to mnie było do Dworu udać albo do Urzędu a tu na mnie nie wetować' w tym się pięściami na siebie poczęli zanosić Decyk pierwey uderzył Przepada jeżeli go pręto uderzył Decyka ale mu zaraz Przepad oddał tamże się do izby wepchnąć kazał y za łby się darli potargawszy się rozwadzili ich ludzie, potym Decyk idący na Dwór mówił 'poczekay stary poczekay oprawię ia się o honor dokażesz ty mnie tego złodzieystwa' wyszedłszy na Dwór na podsienie y wsparł się ręką na kramnicy y sama iego żona wedle niego Przepad stary przed nim stał z nim się przemawiał syn z luśnią dębową okowaną skoczywszy y uderzył go w zęby aż upadł pod kramnicę, potym uderzył y żonę iego przez łopatki aż także upadła na ziemię więcey nie uważałem bom odsedł.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quinta ante Festum Sancti Mathaei Evangelistae Anno Dni 1743\n"
            "Między Pracowitym Szymonem Decykiem ze wsi Budzynia z iedney a między Pracowitym Mikołaiem Przepadem z teyże wsi pomienioney z drugiey strony stała się ugoda ratione skaleczenia kłonicą alias luśnią okowaną w zęby y wybicia czterech zębów przednich w dzień niedzielny w który było Święto Narodzenia Matki Nayświętszey za które okaliczenie niżey na podpisach wyrażeni mężowie na tę ugodę uproszeni od wyżey pomienionych stron przysądzili..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "289",
        "pagina": "pag. 141v",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Mikołaj Przepad (Pracowity z Budzynia); Maciej Przepad (syn Mikołaja); Szymon Decyk (Pracowity z Budzynia); "
            "Cerulik (leczący Szymona Decyka); Zbysław (JMć Pan, administrator); Szymon Szankiewicz (Sławetny, wójt kraśnicki); "
            "Szymon Marszałek (świadek ugody); Józef Jazdzyk (świadek ugody); Mikołaj Biegaj (świadek ugody); "
            "Bartłomiej Grzędka (świadek ugody); Franciszek Lazarz (świadek ugody)"
        ),
        "kategoria": "Ugoda budzyńska (zakończenie) / Nagłówek ugody przed św. Michałem",
        "opis_sprawy": (
            "Dwa wpisy z września 1743 r.: 1) dokończenie ugody Szymona Decyka z Mikołajem Przepadem (zawartej w domu wójta Szymona Szankiewicza w obecności JM Pana Zbysława pod vadium 50 grzywien): Przepad zapłaci Decykowi 40 zł, cerulikowi 20 zł (wraz z wiktem i koniem), a do Kaplicy Różańcowej w Kraśniku 6 zł za zgorszenie w święto; świadkowie ugody: Szymon Marszałek, Józef Jazdzyk, Mikołaj Biegaj, Bartłomiej Grzędka, Franciszek Lazarz; "
            "2) nagłówek ugody z poniedziałku przed św. Michałem 1743 r. (dokończenie na pag. 142)."
        ),
        "kwoty_i_podatki": "40 zł (Szymon Decyk), 20 zł (cerulik), 6 zł (Kaplica Różańcowa), vadium 50 grzywien",
        "transkrypcja": (
            "141v\n"
            "...ażeby pomieniony Mikołay Przepad za swego syna Macieia który tegoż pomienionego Szymona Decyka dał temuż okaleczonemu złotych czterdzieści za iego cierpliwość y omieszkanie w gospodarstwie, krom cerulika któremu dać powinien pomieniony Przepad według zgodzenia złotych dwadzieścia któremu cerulikowi powinien będzie dać y zapłacić co spendował na niego na tegoż skaleczenia od tegoż dnia który zaczął u niego leżeć iako to na masło chleb piwo y inszy wikt. A za ten czas że się ważył w tak wielkie święto czynić publice na mieście pomieniony Mikołay Przepad powinien dać złotych sześć do Kaplice Różańcowey w Krasniku którą ugodę strona skaleczona kontentowała się y publice przy prezencyi JM Pana Zbysława w domu Sławetnego Pana Szymona Szankiewicza Woyta Krasnickiego także przy bytności iego y innych urzędnych mężach przeprosili się y darowali sobie wszelką winę do siebie maiącą y przyrzeczeniem iako się żaden z nich upominać iusz nie powinien będzie ani wspomnieniami wywoływać żaden na żadnego takowego złością pod zakładem grzywien pięćdziesiąt na Dwór dostać się maiących która by strona miała dać okazyą albo wywoływała. Po którey uczynioney zgodzie przyobiecał pomieniony Przepad pod cerulika konia dawać ażeby na tymże koniu do tegoż skaleczonego ieździł do tąd poko się dobrze nie wygoi. Na teyże ugodzie świadki byli iako pisać nieumiejętni znaki krzyża świętego położyli:\n"
            "Szymon Marszałek [podpis], Józef Jazdzyk +, Mikołay Biegay +, Bartłomiey Grzędka +, Franciszek Lazarz +\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda ante Festum Sancti Michaelis pxa Anno Dni 1743"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "290",
        "pagina": "pag. 142",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Jan Gąsiorowski (Pan, żołnierz, obdukujący / kwitujący); Antoni Okoń (Sławetnie Urodzony, strona); Antoni Dudkowski (Uczciwy, strona); "
            "Stanisław Kidacz (Sławetny, protestant); Maciej Bryczek (Uczciwy, pozwany); "
            "Jakub Bielecki (Uczciwy, obdukujący); Jędrzej Rzadkowski (Uczciwy, zięć Jakuba Bieleckiego, obwiniony)"
        ),
        "kategoria": "Ugoda żołnierza z mieszczanami / Protestacja / Obdukcja zięcia",
        "opis_sprawy": (
            "Trzy wpisy z września–października 1743 r.: 1) dokończenie ugody między Panem Janem Gąsiorowskim żołnierzem a Sławetnie Urodzonym Antonim Okoniem i Uczciwym Antonim Dudkowskim o pobicie (krzyż Jana Gąsiorowskiego); "
            "2) protestacja z środy przed św. Michałem 1743 r. Sławetnego Stanisława Kidacza przeciw Maciejowi Bryczkowi o nachodzenie w domu i zaczepki po gospodach; "
            "3) obdukcja z środy po Różańcu 1743 r. Uczciwego Jakuba Bieleckiego (oko lewe sine, drapy na twarzy i rękach, przegryziona warga, poszarpany żupan) pobitego na gospodzie przez zięcia swego Jędrzeja Rzadkowskiego."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "142.\n"
            "Między Panem Gąsiorowskim Żołnierzem z iedney a między Sławetnie Urodzonym Antonim Okoniem y Uczciwym Antonim Dudkowskim z drugiey strony stała się ugoda ratione pobicia pomienionego Pana Gąsiorowskiego którego ciż pomienieni przy ludziach wiarygodnych zgodzili y przeprosili którym swą krzywdę darował na co swą ręką iako pisać nieumiejący znak krzyża świętego położył iako się iusz więcey upominać ani mścić na tychże pomienionych nie będzie: Jan Gąsiorowski +.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quarta ante Festum Sancti Michaelis pxa Anno Dni 1743\n"
            "Przed tymże Urzędem osobiście stanąwszy Sławetny Stanisław Kidacz z wielkim żalem protestował się przeciw Uczciwemu Macieiowi Bryczkowi który protestanta bez dania okazyi szukał po gospodach chcąc bić słowy besztaiąc nieuczciwemi przy ludziach wiarygodnych a protestant w domu swoim siedział nie mogąc protestanta na gospodzie nigdzie naleźć w domu nachodził po dwa razy mówiąc y wyzywaiąc ażeby był protestant do niego na dwór wyszedł czego protestant nie uczynił że nie wyszedł o które naście iterum atque iterum protestuie się.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quarta post Dominicam Rosariorum proxima Anno Dni 1743\n"
            "Obductio Uczciwego Jakuba Bieleckiego który takowe pokazał razy oko lewe sine y połowa twarzy napuchła y krwią zaszła na lewey stronie twarzy drapów dwa z skóry zdartych na obu rękach drapów trzy w ustach od uderzenia w policzek dziura od zębów uczyniona aż do krwi przebita y na głowę obdukant ustękuie od włóczenia za czuprynę żupan we trzech mieyscach poszarpany któremu pobiciu daie winę Uczciwemu Jędrzeiowi Rzadkowskiemu zięciowi swemu które pobicie stało się na gospodzie przy ludziach któremi obdukant oświadczył."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "291",
        "pagina": "pag. 142v",
        "data_rok": "1743 (wzm. 1698)",
        "osoby_i_podmioty": (
            "Paweł Biegaj (Uczciwy, protestant); Antoni Szulciński (Uczciwy, pozwany); JMć Pan Komisarz; "
            "Antoni Pilaszkiewicz (Uczciwy, aktor); Jakub Manelowicz (Niewierny, pozwany); Człowiek ze Skorczyc; "
            "Marcin Ćwieka (Uczciwy, aktor z małżonką); Tomasz Kępka (Uczciwy, pozwany); Grzegorz Kępka (Uczciwy, pozwany); Antoni Kępka (Uczciwy, pozwany)"
        ),
        "kategoria": "Protestacja (karta z 1698 r.) / Dekret o skradzioną żupkę / Dekret o jałówkę",
        "opis_sprawy": (
            "Trzy wpisy z października 1743 r.: 1) protestacja z poniedziałku przed św. Jadwigą 1743 r. Uczciwego Pawła Biegaja przeciw Antoniemu Szulcińskiemu o wyrobienie konsensu na sad Partyczyński z pominięciem długu 36 zł udokumentowanego kartą z 1698 r. pisaną przy dwóch burmistrzach; "
            "2) dekret z środy przed św. Łukaszem 1743 r. w sprawie Antoniego Pilaszkiewicza przeciw Niewiernemu Jakubowi Manelowiczowi o niebieską żupkę podbitą futrem wyjętą w nocy z komory i kupioną przez Żyda w Skorczycach (nakaz zapłaty 6 zł); "
            "3) początek dekretu z piątku w św. Łukasza 1743 r. w sprawie Marcina Ćwieki z małżonką przeciw braciom Tomaszowi, Grzegorzowi i Antoniemu Kępkom o jałówkę (dokończenie na pag. 143)."
        ),
        "kwoty_i_podatki": "36 zł (karta z 1698 r.); 6 zł + 6 zł (żupka w Skorczycach); 14 zł (jałówka)",
        "transkrypcja": (
            "142v\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda ante Festum Sanctae Hedvigis Virginis et Martiris pxa Anno Dni 1743\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Paweł Biegay solennie się protestował przeciw Uczciwemu Antoniemu Szulcińskiemu iż on dobrze wiedzący o długu na sadzie Partyczyńskim na któren postarał się o konsens u JMci Pana Kommissarza y Dobrodzieia o którym długu nie doniósł Urzędowi którą kartę na tenże dług to iest na złotych 36 protestant prezentował ręką Pisarza Mieyskiego pisana przy którey karcie daniu byli praesentes dwóch Burmistrzów krasnickich ta zaś karta iest pisana w Roku 1698 o co y powtóre protestant protestuie się.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quarta ante Festum Sancti Lucae Evangelistae proxima Anno Dni 1743\n"
            "W sprawie y Akcyi między Uczciwym Antonim Pilaszkiewiczem Aktorem a Pozwanym Niewiernym Jakubem Manelowiczem ato ratione żupki niebieskiey futrem podszytey którą żupkę z komory wydobyto dziurą w nocy tenże pomieniony Jakub Manelowicz będący w Skorczycach na roli kupił u człowieka przy ludziach skorczyckich. Sąd tedy zważywszy między stronami sprawy nakazuie aktorowi ażeby pozwanemu dał złotych sześć a na drugich sześciu ażeby szkodował albo swego czasu na tymże człowieku tey szkody wetował.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Sexta ipso Festo Sancti Lucae pxa Anno Dni 1743\n"
            "W sprawie y Akcyi między Uczciwym Marcinem Ćwieką y małżonką iego aktorami a pozwanemi Uczciwemi Tomaszem Grzegorzem y Antonim Kępkami ato ratione jałówki którą powiadaią aktorowie że ią darmo wziął Grzegorz szwagier aktorów a pozwany powiada że dał złotych 14 siostrze pomienioney aktorce..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "292",
        "pagina": "pag. 143",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Marcin Ćwieka (Uczciwy, aktor z małżonką); Tomasz Kępka (Uczciwy, pozwany); Grzegorz Kępka (Uczciwy, pozwany); "
            "Antoni Kępka (Uczciwy, pozwany); Jakub Kępka (brat rodzony); "
            "Szymon Jastrząbek (Uczciwy, protestant); Bartłomiej Laskowski (Uczciwy, pozwany); "
            "Kazimierz Młynarski (Uczciwy, manifestant); Maciej Fruga (Uczciwy, pozwany); Wojciech Potokowicz (cechmistrz)"
        ),
        "kategoria": "Dylacja / Protestacja / Manifestacja po kłótni na cmentarzu Św. Ducha",
        "opis_sprawy": (
            "Trzy wpisy z października 1743 r.: 1) dokończenie sprawy Marcina Ćwieki przeciw braciom Kępkom o jałówkę, stodołę, owce i pole zapisane testamentem bratu Jakubowi (nakaz okazania testamentu w środę); "
            "2) protestacja z wtorku po św. Urszuli 1743 r. Uczciwego Szymona Jastrząbka przeciw Bartłomiejowi Laskowskiemu o uderzenie na gospodzie w szyję, ramię i plecy; "
            "3) początek manifestacji z środy po św. Urszuli 1743 r. Kazimierza Młynarskiego przeciw Maciejowi Frudze o kłótnię o laskę w sieni, próbę pojednania przy cechmistrzu Wojciechu Potokowiczu oraz dalsze wyzwiska po odprowadzeniu aż na cmentarz do Świętego Ducha (dokończenie na pag. 143v)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "143.\n"
            "...też konia stodołę owiec pięć y o polu który testamentem nieboszczyk ociec ich legował Jakubowi bratu rodzonemu Sąd między stronami sprawy wyrozumiawszy nakazuie aby pozwani dla informacyi sądu pokazali testament da Bóg w przyszłą środę a inquantum by testamentu nie było to aby ludzi tych którzy byli przy testamencie do sądu stawili y sami pozwani ażeby na termin wyżey wyrażony to iest na środę ażeby bez pozwu stawali pretensye zaś maiące do siebie strony ażeby na piśmie przyniosły dla informacyi sądu.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Tertia post Festum Sanctae Ursulae Virginis et Martiris pxa Anno Dni 1743\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Simon Jastrząbek solenną uczynił protestacyą przeciw Uczciwemu Bartłomiejowi Laskowskiemu który zapomniawszy boiaźni Bożey y miłości bliźniego protestanta bez dania okazyi na gospodzie uderzył w szyię za uchem w ramię y w plecy razów trzy o co protestant ma świadectwo o co iterum atque iterum protestant protestuie się.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quarta post Festum Sanctae Ursulae Virginis et Martiris pxa Anno Dni 1743\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Kazimierz Młynarski solennie się z wielkim żalem manifestował przeciw Uczciwemu Macieiowi Frudze który manifestantowi wziął laskę w sieni którą zostawił manifestant z którey stała się okazya do zwadki gdy się manifestant upominał iako o swoię a pomieniony Fruga nie chciał mu iey dać która zwadka stała się przy bytności Cechmistrza Woyciecha Potokowicza któren kazał przeprosić na gospodzie pomienionego Frugę iako y przeprosił y kwartę miodu dał, w tym kazał się prowadzić z sobą tenże Fruga manifestantowi którego odprowadził aż na cmentarz do Świętego Ducha y tam na cmentarzu usiadłszy Fruga począł besztać manifestanta których słów nie mogąc mu wycierpieć za cmentarz wyszedłszy manifestant począł iść a tenże Fruga..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "293",
        "pagina": "pag. 143v",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Kazimierz Młynarski (Uczciwy, manifestant); Maciej Fruga (Uczciwy); "
            "Józef Saulowicz (Starozakonny, manifestant / instygator); Małżonka Józefa Saulowicza; "
            "Wojciech Czostkowicz (Uczciwy, pozwany); Małżonka Wojciecha Czostkowicza; Pani Turzyńska; "
            "Zofia Tokarczykowa (Uczciwa z Przedmieścia Gór, świadek); Berek (Żyd)"
        ),
        "kategoria": "Manifestacja (zakończenie) / Manifestacja i inkwizycja Józefa Saulowicza",
        "opis_sprawy": (
            "Trzy wpisy z października 1743 r.: 1) dokończenie manifestacji Kazimierza Młynarskiego przeciw Maciejowi Frudze (o powołanie do cechu i apelację do sądu); "
            "2) manifestacja Starozakonnego Józefa Saulowicza z żoną przeciw Wojciechowi Czostkowiczowi i jego żonie o fałszywe pomówienie o pobicie; "
            "3) początek inkwizycji z czwartku po św. Urszuli 1743 r. na instancję Józefa Saulowicza: Uczciwa Zofia Tokarczykowa z Przedmieścia Gór zeznaje o spotkaniu w poniedziałek 21 października 1743 r. w domu Żyda Berka i w jatkach rzeźniczych z Czostkowiczową (dokończenie na pag. 144)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "143v\n"
            "...o które kłótnie do cechu manifestanta pozywał y za to nie chciał być sądzony w cechu od którego dekretu manifestant appellował do sądu.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Starozakonny Józef Saulowicz solennie się manifestował przeciw Uczciwemu Woyciechowi Czostkowiczowi y małżonce iego iż manifestant nie czuiący się do tego ani na to świadectwa nie masz a pomienionego Woyciecha Czostkowicza małżonka obwinia manifestanta y małżonkę iego że teyże małżonce Czostkowiczowey dała małżonka manifestantowa w izbie w gębę a potym sam manifestant skoczywszy do niey wypchnął z izby za drzwi y tam taż Czostkowiczowa powiada że ią nogami kopał o co się iterum atque iterum pomieniony manifestant y z swoią małżonką manifestuią że iey ani palcem tykali ani wypychali iak też tychże manifestantów niewinnie y niepotrzebnie turbuią pomienieni Czostkowiczowie małżonkowie gdyż w nocy u tychże manifestantów nie była ani poszła tylko za dnia z Panią Turzyńską.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quinta post Festum Sanctae Ursulae Virginis et Martiris pxa Anno Dni 1743\n"
            "Na Instancyą Starozakonnego Józefa Saulowicza wysłuchana iest inkwizycya którey inkwizycyi iest tenor takowy:\n"
            "Uczciwa Zofia Tokarczykowa z Przedmieścia Gór pod przysięgą zeznała żem przyszła w dzień poniedziałkowy 21 miesiąca października w roku teraźnieyszym do domu Żyda Berka y tam zastała mnie y męża mego Woyciechowa Czostkowiczowa y rzekła do mnie 'day ci Boże zdrowie żeś mnie obroniła' iam nic na to nie rzekła tylko się zdumiła iednakom się iey spytała kiedy ia cię obroniłam 'day mi pokój gdyż ia ciebie nigdy nie obroniłam' potym poszłam do iatek rzeźniczych a ona za mną poszła samo trzec z mężem y z zięciem y mnie namawiali abym poszła do Urzędu świadczyć..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "294",
        "pagina": "pag. 144",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Zofia Tokarczykowa (świadek); Maryanna Zubrzycka (Pani, świadek); Wojciechowa Czostkowiczowa; "
            "Franciszek Potokowicz; Szatan [Satówka?]; "
            "Wojciech Łonyński [Wojciech Łosiński?] (protestant); Stanisław Kwiecia [Stanisław Kwik / Kilianek?] (Uczciwy, przedmieszczanin kraśnicki, pozwany)"
        ),
        "kategoria": "Inkwizycja Józefa Saulowicza (zakończenie) / Protestacja o wybicie zęba",
        "opis_sprawy": (
            "Dwa wpisy z października–listopada 1743 r.: 1) dokończenie inkwizycji Józefa Saulowicza: zeznanie Zofii Tokarczykowej oraz drugiego świadka Pani Maryanny Zubrzyckiej (o noclegu Wojciechowey Czostkowiczowej w piątek przed św. Janem Kantym, jej skargach na pobicie i prośbie o wezwanie cerulika do puszczenia krwi, zaprzysiężone przed krucyfiksem); "
            "2) protestacja z poniedziałku po św. Marcinie 1743 r. Wojciecha Łonyńskiego przeciw Stanisławowi Kwieci przedmieszczaninowi kraśnickiemu o uderzenie pięścią w gębę na gospodzie i wybicie zęba."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "144.\n"
            "...żeby ty tam mówiła że day mi pokój iak ia mam gdzie iść kiedy ia ani ciebie widziałam ani Saulowego syna w domu tego wieczora nie postało y dawała mi szóstak bity między iatkami na mięso abym szła świadczyć a iam trudno miała iść kiedym nic nie widziała które zeznanie uderzywszy się w piersi przed krucyfiksem approbowała.\n"
            "Drugi świadek P. Maryanna Zubrzycka zeznała że iusz by to blisko północy z piątku na sobotę przed świętem świętego Jana Kantego do sieni przyszła Woyciechowa Czostkowiczowa y poczęła kołatać w okno mówiąc 'proszę Pani Zubrzycka ażebyś mnie puściła przenocować' iam się iey pytała co tak nierychło zewąd, obiecała się przyść u Franciszka Potokowicza iam ią puściła y narzekała mówiąc że mnie kolka prze y pokrywkę kazała mnie grzać w ogniu na bok przykładać y tam u mnie przez dzień sobotni przesiedziała narzekaiąc na kolki potym w tenże sobotni wieczór po szabacie mówiła te słowa 'póydę na Podlesie satówek przedawać' z Podlesia przyszedłszy powiedziała żem sobie poprawiła bom się rozbiła y gorzey narzekała na drugą noc nocuiąc z soboty na niedzielę w niedzielę rano prosiła mnie ażeby się iey dało wiesławić mówiąc że 'póydę do cerulika krew puścić bo mnie bardzo prze' potym iusz u mnie nie była w niedzielę wieczór na odpuszczenie dziatek od niey tam które zeznanie przed krucyfiksem na stole stojącym pięścią w piersi uderzywszy się approbowała.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda post Festum S. Martini pxa 1743 Anno\n"
            "Przed tymże Urzędem personaliter stanąwszy Woyciech Łonyński [Łosiński?] solennie protestował przeciw U. Stanisławowi Kwieci przedmieszczaninowi krasnickiemu iż bez dania okazyi na gospodzie dał pięścią w gębę y zęba wybił o co protestant ma świadectwo."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "295",
        "pagina": "pag. 144v",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Wojciech Kępka (młodzian, instygator / aktor); Piotrowa Rodzenkowa (Uczciwa, świadek); Stanisław Wójcik (Uczciwy, pozwany); "
            "Wojciech Ćwieka (młodzian, świadek); Wojciech Latoszewski (Uczciwy, świadek); "
            "Stanisław Piotrowczyk (Uczciwy); Wojciech Potokowicz (Uczciwy)"
        ),
        "kategoria": "Inkwizycja o bójkę o cholewę / Dylacja",
        "opis_sprawy": (
            "Trzy wpisy z listopada–grudnia 1743 r.: 1) inkwizycja z środy przed św. Andrzejem 1743 r. na instancję Wojciecha Kępki młodziana (zeznania Piotrowej Rodzenkowej, Wojciecha Ćwieki i Wojciecha Latoszewskiego o bójce ze Stanisławem Wójcikiem o skradzioną cholewę); "
            "2) dylacja w sprawie Wojciecha Kępki przeciw Stanisławowi Wójcikowi (stawienie świadków Stanisława Piotrowczyka i Wojciecha Potokowicza); "
            "3) nagłówek z środy przed św. Mikołajem 1743 r. (dalszy ciąg na pag. 145)."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "144v\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quarta ante Festum Sancti Andreae Apostoli pxa 1743 Anno\n"
            "Na Instancyą Woyciecha Kępki Młodziana wysłuchana iest inkwizycya:\n"
            "1mus Testis Uczciwa Piotrowa Rodzenkowa zeznała że wlazł do izby pomieniony Kępka y chciał sobie tytoniu zakurzyć tam będący Stanisław Wuycik dał okazyą o ukradzenie cholewy o którą się umawiali między sobą a zatym skoczywszy Wuycik do Kępki dał mu ze dwa razy w gębę aż go krew oblała z nosa y z gęby.\n"
            "2dus Testis Woyciech Ćwieka Młodzian zeznał similiter co y Piotrowa Rodzenkowa.\n"
            "3tius Testis z strony Stanisława Wuycika Uczciwy Woyciech Latoszewski zeznał że na smuszkach siedząc Stanisław Wuycik tam przyszedł Woyciech Kępka y uderzył pięścią Stanisława Wuycika.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Woyciechem Kępką młodzianem aktorem sprawy a pozwanym Uczciwym Stanisławem Wuycikiem ato ratione okaleczenia aktora które okaleczenie stało się z cholewy że iakoby miał aktor iemu tę cholewę wziąć Sąd daie dylacyi do piątku blisko przyszłego ażeby dowodził pozwany aktorowi iako tę cholewę wziął oraz pozwany ma na świadectwo stawić Uczciwego Stanisława Piotrowczyka y Woyciecha Potokowicza sam zaś pozwany ma stawać bez żadnego pozwu pod temi terminami.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quarta ante Festum Sancti Nicolai Episcopi pxa Anno Dni 1743"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "296",
        "pagina": "pag. 145",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Marcin Zdyb (Uczciwy, aktor); Jan Jayczyk [Jan Jajczyk] (Uczciwy, pozwany); "
            "Jasiewiczowa (Uczciwa, wdowa, aktorka); Jakub Bielecki (Uczciwy, młynarz grzebienny, pozwany); "
            "Mosiek Rzeźnik (Niewierny, aktor z małżonką); Dominik Młynarski (pozwany z małżonką)"
        ),
        "kategoria": "Dekret o siekierę / Dylacja młyńska / Dekret o pobicie i zabranie rzeczy",
        "opis_sprawy": (
            "Trzy wpisy z grudnia 1743 r.: 1) dekret w sprawie Marcina Zdyba przeciw Janowi Jayczykowi o zaginioną siekierę (pozwany ma przysiąc w środę, że jej nie wziął); "
            "2) dylacja w sprawie Uczciwej Jasiewiczowej wdowy przeciw Jakubowi Bieleckiemu młynarzowi grzebiennemu o półkorca zboża zaginionego ze młyna; "
            "3) początek dekretu w sprawie Niewiernego Mośka rzeźnika z żoną przeciw Dominikowi Młynarskiemu z żoną o pobicie aktorki po sporze o koszulę zaginioną w praniu oraz zabranie futra, serów i dwóch poduszek (dokończenie na pag. 145v)."
        ),
        "kwoty_i_podatki": "Brak (2 grzywny w dokończeniu na pag. 145v)",
        "transkrypcja": (
            "145.\n"
            "W sprawie y Akcyi między Uczciwym Marcinem Zdybiem Aktorem a Pozwanym Uczciwym Janem Jayczykiem ato ratione siekiery aktorowey którey aktor zapomniawszy poszedłszy aktorowi zginęła, znaleziono u niego przy chałupie od którey siekiery pozwany porąbał na sieni powiadaiąc tenże pozwany że to toporzysko znalazł na górze ale gołe bez siekiery o którey siekierze aktor obwinia pozwanego że nie kto inszy wziął tylko on, pozwany zaś się wymawia żem tey siekiery nie brał, Sąd między stronami sprawy wyrozumiawszy nakazuie ażeby pozwany od aktu dzisiejszego to iest w przyszłą środę przysiągł w tę rotę przysięgi iako siekiery tey nie brał ani wie o takowey kto by ią miał wziąć po wykonanym juramencie nie ma żadney pretensyi aktor do pozwanego.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwą Jasiewiczową Wdową Aktorką a Pozwanym Uczciwym Jakubem Bieleckim Młynarzem Grzebiennym ato ratione półkorca zboża które aktorka przyniosła do mlewa y to zboże zginęło ze młyna tylko nie wiedzą strony obiedwie którego dnia zginęło. Sąd między stronami zważywszy nakazuie stronom obiema ażeby strony obiedwie wywiadywały kto by mógł przez ten czas po drugim mleć tym stronom daie Sąd dylacyi do środy blisko przyszłey inquantum się nie wywiedzą ażeby strona pozwana bez pozwu stawała.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Niewiernym Mośkiem Rzeźnikiem y małżonką iego aktorami a pozwanym Dominikiem Młynarskim y iego małżonką ato ratione powadzenia się małżonki tak aktorowey jako y pozwanego między sobą o koszulę którą zgubiła w praniu małżonka pozwanego do którey sprawy wmięszał się pozwany y kiiem w policzek aktorkę y twarz o którem skaleczeniu futro y sery które skalanie aktorka prezentowała w urzędzie y dwie poduszki ważyli się pozwani..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "297",
        "pagina": "pag. 145v",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Dominik Młynarski (pozwany); Mosiek Rzeźnik (Niewierny, aktor z małżonką); "
            "Stanisław Pryczek (Pracowity, gospodarz szpitala Kościoła Św. Ducha, obdukujący ojciec); Córka Stanisława Pryczka (skaleczona); "
            "Maciej Zdyb (syn Bartłomieja Zdybia, obwiniony); Bartłomiej Zdyb (Uczciwy); "
            "Jasiewiczowa (Uczciwa, wdowa, aktorka); Córka Jasiewiczowej; Jakub Bielecki (Uczciwy, młynarz grzebienny, pozwany)"
        ),
        "kategoria": "Dekret (zakończenie) / Obdukcja córki gospodarza szpitala Św. Ducha / Dekret młyński",
        "opis_sprawy": (
            "Trzy wpisy z grudnia 1743 r.: 1) dokończenie dekretu Mośka rzeźnika przeciw Dominikowi Młynarskiemu (więzienie dniowe, 1 grzywna sądowi, 1 grzywna aktorom, przeprosiny i koszta prawne); "
            "2) obdukcja z poniedziałku przed św. Łucją 1743 r. córki Pracowitego Stanisława Pryczka gospodarza szpitala Kościoła Św. Ducha (rana na lewej skroni głowy) zadana przez Macieja syna Bartłomieja Zdybia; "
            "3) początek dekretu z środy przed św. Łucją 1743 r. w sprawie Jasiewiczowej wdowy przeciw Jakubowi Bieleckiemu młynarzowi grzebiennemu o półkorca zboża zaginionego ze młyna (sąd uznaje odpowiedzialność młynarza — dokończenie w Partii 13 na pag. 146)."
        ),
        "kwoty_i_podatki": "1 grzywna (sądowi) + 1 grzywna (aktorom)",
        "transkrypcja": (
            "145v\n"
            "...wziąć z domu aktorów do swego domu bez żadney skargi sprawiedliwość sobie czynili. Sąd między stronami sprawy wyrozumiawszy nakazuie ażeby pozwany poszedł na więzienie dniowe y sądowi za nieposłuszeństwo y uczynienie sobie sprawiedliwości grzywnę iednę a po wyjściu z więzienia ma aktorów przeprosić za publikę y za tem skalanie y za koszta prawne ażeby dał aktorom grzywnę iednę.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Secunda ante Festum Sanctae Luciae Virginis et Martiris pxa Anno Dni 1743\n"
            "Przed tymże Urzędem personaliter stanąwszy Pracowity Stanisław Pryczek Gospodarz Szpitala Kościoła Św. Ducha skroni swoiey córkę prezentował skaleczoną w głowę na lewey skroni którey rany przeciętey pod chustką na lato temu skaleczeniu daie winę pomieniony Stanisław Pryczek synowi Macieiowi Uczciwego Bartłomieia Zdybia.\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quarta ante Festum Sanctae Luciae Virginis et Martiris pxa 1743\n"
            "W sprawie y Akcyi między Uczciwą Jasiewiczową Wdową Aktorką a Pozwanym Uczciwym Jakubem Bieleckim Młynarzem Grzebiennym ato ratione półkorca zboża zginionego ze młyna o którem zbożu nie wiedzą kto to zboże ukradł. Sąd między stronami sprawy wyrozumiawszy ponieważ aktorka y z córką swoią nie miały pilności ażeby to zboże ich nie zginęło było iednak Sąd uważaiąc że y młynarza w tym winnym czyni że powinien mieć baczność ażeby szkoda we młynie nie działa się więc maią na tym zbożu..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "298",
        "pagina": "pag. 144v (dublet mikrofilmu)",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Wojciech Kępka (młodzian, instygator / aktor); Piotrowa Rodzenkowa (Uczciwa, świadek); Stanisław Wójcik (Uczciwy, pozwany); "
            "Wojciech Ćwieka (młodzian, świadek); Wojciech Latoszewski (Uczciwy, świadek); Stanisław Piotrowczyk (Uczciwy); Wojciech Potokowicz (Uczciwy)"
        ),
        "kategoria": "Dublet mikrofilmu / Inkwizycja i dylacja",
        "opis_sprawy": (
            "Powtórna klatka (dublet mikrofilmu) karty pag. 144v: inkwizycja i dylacja w sprawie Wojciecha Kępki młodziana przeciw Stanisławowi Wójcikowi o pobicie i cholewę."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "[Dublet mikrofilmu karty pag. 144v — pełna treść jak na skanie #295:]\n"
            "144v\n"
            "Actum Crasnicij Coram Officio Aduocatiali et Scabinali Jurato Crasniciensi Feria Quarta ante Festum Sancti Andreae Apostoli pxa 1743 Anno\n"
            "Na Instancyą Woyciecha Kępki Młodziana wysłuchana iest inkwizycya: 1mus Testis Uczciwa Piotrowa Rodzenkowa... 2dus Testis Woyciech Ćwieka Młodzian... 3tius Testis Uczciwy Woyciech Latoszewski..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "299",
        "pagina": "pag. 145 (dublet mikrofilmu)",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Marcin Zdyb (Uczciwy, aktor); Jan Jayczyk [Jan Jajczyk] (Uczciwy, pozwany); "
            "Jasiewiczowa (Uczciwa, wdowa, aktorka); Jakub Bielecki (Uczciwy, młynarz grzebienny, pozwany); "
            "Mosiek Rzeźnik (Niewierny, aktor z małżonką); Dominik Młynarski (pozwany z małżonką)"
        ),
        "kategoria": "Dublet mikrofilmu / Dekrety i dylacja",
        "opis_sprawy": (
            "Powtórna klatka (dublet mikrofilmu) karty pag. 145: dekret w sprawie siekiery (Marcin Zdyb vs Jan Jayczyk), dylacja młyńska Jasiewiczowej przeciw Jakubowi Bieleckiemu oraz początek dekretu Mośka Rzeźnika przeciw Dominikowi Młynarskiemu."
        ),
        "kwoty_i_podatki": "Brak",
        "transkrypcja": (
            "[Dublet mikrofilmu karty pag. 145 — pełna treść jak na skanie #296:]\n"
            "145.\n"
            "W sprawie y Akcyi między Uczciwym Marcinem Zdybiem Aktorem a Pozwanym Uczciwym Janem Jayczykiem ato ratione siekiery aktorowey... W sprawie y Akcyi między Uczciwą Jasiewiczową Wdową Aktorką a Pozwanym Uczciwym Jakubem Bieleckim... W sprawie y Akcyi między Niewiernym Mośkiem Rzeźnikiem..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "300",
        "pagina": "pag. 145v (dublet mikrofilmu)",
        "data_rok": "1743",
        "osoby_i_podmioty": (
            "Dominik Młynarski (pozwany); Mosiek Rzeźnik (Niewierny, aktor z małżonką); "
            "Stanisław Pryczek (Pracowity, gospodarz szpitala Kościoła Św. Ducha); Córka Stanisława Pryczka; "
            "Maciej Zdyb (syn Bartłomieja Zdybia); Bartłomiej Zdyb (Uczciwy); "
            "Jasiewiczowa (Uczciwa, wdowa); Córka Jasiewiczowej; Jakub Bielecki (Uczciwy, młynarz grzebienny)"
        ),
        "kategoria": "Dublet mikrofilmu / Dekret / Obdukcja",
        "opis_sprawy": (
            "Powtórna klatka (dublet mikrofilmu) karty pag. 145v: dokończenie dekretu Mośka Rzeźnika przeciw Dominikowi Młynarskiemu, obdukcja córki Stanisława Pryczka gospodarza szpitala Św. Ducha oraz początek dekretu Jasiewiczowej przeciw Jakubowi Bieleckiemu."
        ),
        "kwoty_i_podatki": "1 grzywna + 1 grzywna",
        "transkrypcja": (
            "[Dublet mikrofilmu karty pag. 145v — pełna treść jak na skanie #297:]\n"
            "145v\n"
            "...wziąć z domu aktorów do swego domu... Actum Crasnicij Feria Secunda ante Festum Sanctae Luciae 1743 Pracowity Stanisław Pryczek Gospodarz Szpitala Kościoła Św. Ducha... Actum Crasnicij Feria Quarta ante Festum Sanctae Luciae 1743 W sprawie y Akcyi między Uczciwą Jasiewiczową Wdową Aktorką a Pozwanym Uczciwym Jakubem Bieleckim Młynarzem Grzebiennym..."
        ),
        "link_swa": LINK_SWA,
    },
]

merged = part11 + records_part12
out_path = "/home/ubuntu/workspace/Gen/main_data_j31_part12.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(merged, f, ensure_ascii=False, indent=2)

print(f"Zapisano {out_path}: {len(merged)} rekordów (skany 1-{len(merged)}).")
