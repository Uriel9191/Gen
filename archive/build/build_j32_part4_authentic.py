import json

with open("/home/ubuntu/workspace/Gen/main_data_j32_part3.json", "r", encoding="utf-8") as f:
    part3_records = json.load(f)

SWA_LINK = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990281"

part4_records = [
    {
        "nr_skanu": "76",
        "pagina": "36",
        "data_rok": "1746 (29 IV)",
        "osoby_i_podmioty": "Antoni Tokarczyk (Uczciwy, aktor); Antoni Troyczak (Uczciwy, pozwany); Mordka [Morkiy?] Abramowicz (Starozakonny, aktor); Wojciech Żakowski (Uczciwy, pozwany); Dawid Toruchowicz [Doruchowicz?] z Chaną małżonką (Niewierni, zbywcy); Jan Okoń (Uczciwy, nabywca); Franciszek Potokowicz (intromitujący); Antoni Petrykowski (Burmistrz); Mikołaj Okoń (Ławnik); Maciej Latoszowicz (Ławnik); Andrzej Sadłowski (Pisarz); Wojciech Płaza (sługa miejski)",
        "kategoria": "Spór gruntowy / Dług / Intromisja",
        "opis_sprawy": "Dokończenie sporu A. Tokarczyka z A. Troyczakiem o ćwierć; dekret w sprawie M. Abramowicza z W. Żakowskim o 17 zł 10 gr (8 zł gotówki, 3 zł za śledzie, 6 zł 10 gr za trunek); intromisja ogródka Kowalikowskiego za Łaźnią stroną żydowską nabytego od D. i Ch. Toruchowiczów przez J. Okonia za 22 zł.",
        "transkrypcja": """36.
Chruściska. Przez to zaś ogrodzisko któregdy nieboszczyk ociec Pozwanego woził nawóz na tę ćwierć Sąd pozwala mieć zaiązd Antoniemu Tokarczykowi ażeby mu nie bronił zaiązdu Antoni Troyczak tylko szkody w tym nie miał Antoni Troyczak przez ten zaiązd. Ci zaś Sukcessorowie do tych półtoru ćwierci należący mają sobie wziąć dnia iutrzeyszego Sąsiadów z innych Przedmieścian ażeby otaxowali tenże Grunt do tychże Sukcessorów należący po którey Taxie Sąd nastąpi komu się ma co dostać w Piętek da Bóg przyszły.
Sub Eodem Actu.
W sprawie y Akcyi między Starozakonnym Morkiem [Mordką?] Abramowiczem Aktorem A Pozwanym Ucciwy Wojciechem Żakowskim oto ratione Złotych Siedmnastu y groszy dziesięciu które sobie pretenduie Aktor u Pozwanego za towary sposobem zabranych gotowych pieniędzy Złotych Ośm za śledzie Złotych trzy za trunek Złotych Sześć y groszy dziesięć którego długu Pozwany iest lugą nieprzyznaie mówiąc nieraz przed Sądem iakom niewinien. Sąd między Stronami sprawę wyrozumiawszy nakazuie Pozwanemu od Dnia dzisieyszego za Tydzień przysięgę samo wtór w tę rotę przysięgi iako lubo brał iak pieniądze tak y trunek alem zapłacił y nic nie zostałem winien po wykonanym Juramencie tę grabież którą ma u siebie Aktor ażeby Pozwanemu oddał y z tego długu ażeby kwitował.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta ante Festum Sanctorum Philippi et Jacobi Apostolorum Proxima Anno Dni 1746.
Intromissya Ogródka kawałka nazwanego Kowalikowski za Łaźnią Stroną Żydowską leżący któren Ogródek przedał czasy wiecznemi Niewierny Dawid Toruchowicz [Doruchowicz?] y Chana Małżonka iego Ucciwemu Janowi Okuniowi za Summę Złotych Dwadzieścia dwu na którey Intromissyi byli Sławetni Mężowie Franciszek Potokowicz Antoni Petrykowski Bur. Kras. Mikołaj Okoń Maciej Latoszowicz Ławnicy ktorzy Andrzej Sadłowski Pisarz ktorzy Według Prawa Maydeburskiego po trzy kroć Obwoławszy przez Opatrznego Woyciecha Płazę pod Zieloną rózgą oddali.""",
        "kwoty_podatki": "17 zł 10 gr (8 zł + 3 zł + 6 zł 10 gr); 22 zł",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "77",
        "pagina": "36v",
        "data_rok": "1746 (6–9 V)",
        "osoby_i_podmioty": "Antoni Petrykowski (Sławetny, aktor); Grzegorz Jazdzyk (Uczciwy, pozwany); Jan Jazdzyk (nieboszczyk); Janowa Jazdzykowa (żona Jana, w Dzierzkowicach); Imć Pan Komisarz (wzm.); Imć Ksiądz Wiktor [Wincenty?] (Zakonnik Franciszkan, aktor); Piotr Potokowicz (Sławetny, pozwany); Wawrzyniec Pefsoniak (Uczciwy, pozwany)",
        "kategoria": "Spór gruntowy / Obraza duchownego",
        "opis_sprawy": "Proces Sławetnego Antoniego Petrykowskiego z Grzegorzem Jazdzykiem o sad Kępińskiego i niwkę trzymaną dawniej przez Jana Jazdzyka (2 grzywny sądowi i 6 dni więzienia); skarga ks. Wiktora [Wincentego?] Franciszkana na P. Potokowicza i W. Pefsoniaka o podarcie obedyencyi i pobicie na gospodzie przy kwestowaniu elemozyny.",
        "transkrypcja": """36v.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Sanctorum Philippi et Jacobi Proxima Anno Dni 1746.
W sprawie y Akcyi między Sławetnym Antonim Petrykowskim Aktorem A Pozwanym Uczciwym Grzegorzem Jazdzykiem oto ratione sadu Kępińskiego y Niwki do tegoż sadu należącey któren sad y Niwkę Nieboszczyk Jan Jazdzyk trzymał y po śmierci Jego Żona trzymała do którego Sadu Sukcessor mieszka w Dzierzkowicach Tenże sad Janowa Jazdzykowa daley trzymać niechciała Urząd tedy mieyski ponieważ Sukcessora niemasz za swoim pozwoleniem puścił do którego czasu Aktorowi ażeby podatek z niego płacił iakoz zapłacił czynsz y podatek y do tego nawiózł z Miasta na kawałek mały nawozu y płotem ogrodził którego płotu Pozwany kawałec wywrócił a Ostatek Aktor iako swój własny wziął. Sąd między Stronami sprawę wyrozumiawszy lubo Pozwany powiada że mu Sukcessor pozwolił siać do którego sadu teraz choć Sukcessor iest nie mieszka ale powinien w Urzędney dyspozycyi bydź y pod czas bytności W. IMci Pana Kommissarza ma ten donieść gdyż takowe Grunta do Dyspozycyi Pańskiey należą. Więc Sąd ponieważ z pozwoleniem swoim puścił Aktorowi y teraz że uprawiał nawożono ią pozwala Aktorowi ażeby ten kawałek co iest w Sadzie na ten Rok osiał a do trawy ażeby się nie interessował Aktor y do drzewiny Pozwany zaś ażeby ogrodził. Za tę zaś pań [winę] że się nieopowiedziawszy Urzędowi ważył się Aktorowi pługi zganiać y płoty wywracał ma dać Sądowi Grzywien dwie y Więzienia dzień siedzieć.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Secunda post Festum Sancti Stanislai Episcopi Proxima Anno Dni 1746.
W sprawie y Akcyi między IMcią Xiędzem Wiktorem [Wincentym?] Zakonnikiem Franciszkanem Świętego Aktorem A Pozwanemi Sławetnym Piotrem Potokowiczem y Ucciwym Wawrzyńcem Pefsoniakiem oto ratione na których żalił się przed Sądem Aktor że przyszedłszy po elemozynę na gospodę Ciż pozwani na teyże gospodzie siedzieli po czym się pytał""",
        "kwoty_podatki": "2 grzywny; 6 dni więzienia [lub dzień siedzieć]",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "78",
        "pagina": "37",
        "data_rok": "1746 (9–11 V)",
        "osoby_i_podmioty": "Imć Ksiądz Wiktor [Wincenty?] (Zakonnik Franciszkan, aktor); Piotr Potokowicz (Sławetny, pozwany); Wawrzyniec Pefsoniak (Uczciwy, pozwany); Szymon Szankiewicz (Sławetny, Deputat Trybunału Zamoyskiego, aktor); Mikołaj Okoń (Sławetny Ławnik); Jan Morel (Sławetny Ławnik); Maciej Latoszowicz (Sławetny Ławnik); Augustyn Piotrowczyk (Uczciwy); Tomasz Młynarczyk (Przedmieszczanin na Górach); Krzysztof Grzymek (Przedmieszczanin na Górach); Katarzyna Kępina (Przedmieszczanka na Górach)",
        "kategoria": "Obraza duchownego / Wizja szkody",
        "opis_sprawy": "Wyrok na P. Potokowicza (1 grzywna aktorowi, 1 grzywna sądowi, 1 dzień więzienia) i W. Pefsoniaka (2 grzywny aktorowi, 1 grzywna sądowi, 2 dni więzienia) w sprawie ks. Wiktora; wizja spaszonego żyta ozimego S. Szankiewicza (8 kop szkody) i proces z przedmieszczanami na Górach: T. Młynarczykiem, K. Grzymkiem i K. Kępiną.",
        "transkrypcja": """37.
Aktora Piotr Potokowicz o Obedyencyją. Aktor wyjąwszy z kieszeni z rąk y dał do rąk Piotrowi Potokowiczowi którey czytał Wawrzyniec zaś Pefsoniak z rąk Potokowiczowi wydarłszy w rękach zmiął y podarł teyże obedyencyi na członkach według y zmiąwszy cisnął na ziemię ieszcze według powieści Aktora nogą kopnął y słowy konfundował mówiąc ty pałko. Sąd między Stronami sprawę wyrozumiawszy nakazuie ażeby Piotr Potokowicz dał Aktorowi Grzywnę iednę y sądowi drugą grzywnę ponieważ z niego okazyja się stała że mało do niego nie należało aby się pytał o obedyencyją y czytać bywszy nieumiejętnym Łaciny. Wawrzyniec zaś Pefsoniak za tę pań [winę] że się ważył wydzierać zmiąć y nogą podeptać ma dać Aktorowi Grzywien dwie y Sądowi Grzywnę iednę y więzienia maią siedzieć Piotr Potokowicz dzień ieden a Wawrzyniec Pefsoniak dwa dni po wyjściu z którego więzienia puty nie wynidą póki nie uspokoią Aktora w Grzywnach y Sąd przy oddaniu Grzywien maią Aktora przeprosić.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Tertia post Dominicam Cantate Proxima Anno Dni 1746.
Wizya Żyta Ozimiego Spasionego Sławetnego Szymona Szankiewicza na którey wizyi byli Sławetni Mikołaj Okoń Jan Morel Maciej Latoszowicz Ławnicy y Ucciwy Augustyn Piotrowczyk ciż uznali szkody w tym Życie spasionym kop Ośm któremu spaseniu daie Winę Przedmieszczanom na Górach mieszkaiącym iako to Katarzynie Kępinie Tomaszowi Młynarczykowi Krzysztofowi Grzymkowi y innym Przedmieszczanom.
Sub Eodem Actu In Crastino Feria Quarta Anno 1746.
W sprawie y Akcyi między Sławetnym Szymonem Szankiewiczem Deputatem Trybunału Zamoyskiego Aktorem Sprawy A Pozwanemi Ucciwemi Tomaszem Młynarczykiem Krzysztofem Grzymkiem Katarzyną Kępiną y innemi Przedmieszczanami na Przedmieściu Górach mieszkaiącemi oto ratione Szkody uczynioney w Ozimim Życie Aktorowym które ma na Ubatdowszczyźnie na Staiu Sześciu Ćwierciach którey szkody uznali Deputowani Sławetni Mikołaj Okoń Jan Morel Matyjasz Latoszowicz Ławnicy ciż pomienieni przybrali do siebie Ucciwego Augustyna Piotrowczyka Przedmieszczanina Kraśnickiego którzy to szkody uznali kop ośm. Sąd między Stronami sprawę wyrozumiawszy a lubo Wyżey pomienieni Ławnicy taką szkodę w tymże Życie uznali iednak mając uwagę iż w tym Lato Żyto może się odmłodzić zaczyna tę sprawę odtąd do Poniedziałku pierwszego po Świątkach Przystoycy także natenczas może miarkować się po Życie na tymże polu będący Pozwani zaś Sąd nakazuie że będzie napotym [bydło puszczane].""",
        "kwoty_podatki": "1 grzywna; 2 grzywny; 8 kop żyta",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "79",
        "pagina": "37v",
        "data_rok": "1746 (11–14 V)",
        "osoby_i_podmioty": "Szymon Szankiewicz (Sławetny, Deputat Trybunału Zamoyskiego); Franciszek Potokowicz (deputowany); Andrzej Sadłowski (deputowany, Pisarz); Łukasz Macał (Uczciwy, obwiniony); Tomasz Rachoń (Uczciwy, taksator); Marcin Zdyb [Macin Zdyb] (taksator); Jędrzej Leśniowski z dwoma synami (Uczciwy, kramarz); Wawrzyniec Dankowski (Uczciwy, kramarz)",
        "kategoria": "Apelacja / Obdukcja / Cech kramarski",
        "opis_sprawy": "Apelacja S. Szankiewicza do Trybunału Zamoyskiego w sprawie o żyto; obdukcja pasierba S. Szankiewicza pobitego przez Łukasza Macała oraz wizja półkopy szkody w życie przez T. Rachonia i M. Zdyba; spór kramarzy J. Leśniowskiego z W. Dankowskim o chodzenie po wsiach i niezapłacenie młotkowego (Dankowski składa testimonia z trzech miast).",
        "transkrypcja": """37v.
a dobytek swóy puszczali iako Aktor zaijmował onymże więc za każde bydlę Aktorowi po Grzywnie iedney y Sądowi per medium po przeczytanym Dekrecie maią iść na więzienie z którego nie wynidą póko nie uspokoią w Grzywnach tak Aktora iak y Sąd. Tym Dekretem Aktor nie kontentował ale sobie appellował do Najwyższych Sądów Trybunału Zamoyskiego.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quinta post Dominicam Cantate Proxima Anno Dni 1746.
Na Instancyją Sławetnego Szymona Szankiewicza Deputata Trybunału Zamoyskiego byli deputowani Sławetni Mężowie Franciszek Potokowicz y Andrzej Sadłowski na oglądanie Pasierba Jego który takowe razy od szyi aż do wżey [niżej] lewą smutną twarzą aż do połowy udów raz wedle razu sinie od którego bicia srece sirca y krwią iako iaka wątroba zapchła y spuchła któremu biciu daie Winę Ucciwemu Łukaszowi Macałowi.
Sub Eodem Actu.
Wizya Szkody bydłem w Życie poczynioney którey szkody uznali półkopy Żyta Ucciwi Thomasz Rachoń y Macin [Marcin] Zdyb tey szkodzie daie Winę Łukasz Macał Pasierbowi Pana Deputata.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Sabbato post Dominicam Cantate Proxima Anno Dni 1746.
Przed Sądem naszym Oboyga Urzędu stanąwszy Ucciwy Jędrzey Leśniowski mieszczanin z Miasta Rakowa [Lublina?] ze dwiema Synami swemi y z innem Kupiectwem Kramarskim handlującemi żalili się przed Sądem naszym na Ucciwego Wawrzyńca Dankowskiego także kramarza iż tenże Wawrzyniec Dankowski pomienionym Leśniowskim konfuzyją czyni y przeszkodę że po wsiach po proszonym chlebie chodzi y towar przedaie także y to wnieśli skargę na tegoż W. Dankowskiego że On nieopowiedziawszy się pomienionym Leśniowskim niebędąc według ich Praw za Kolegę przyjęty którzy się obostali Młotkowym według swego zwyczaju y tegoż W. Dankowskiego tak że obostali który młotka nie przyjął y swóy Towar wyłożył. Sąd tedy nasz zważywszy między temi pomienionemi Stronami nakazuie pomienionemu W. Dankowskiemu za iego hardość ażeby dał pomienionym Leśniowskim Grzywnę iednę y Sądowi Grzywnę iednę y ażeby ich przeprosił uważając zaś Sąd na Testimonia pomienionemu Wawrzyńcowi Dankowskiemu ze trzech Miast dane iako iuz się iuz wkupował innym Kramarzom y przyjęli go za Kolegę.""",
        "kwoty_podatki": "1 grzywna od bydlęcia; półkopy żyta; 1 grzywna",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "80",
        "pagina": "38",
        "data_rok": "1746 (14–16 V)",
        "osoby_i_podmioty": "Wawrzyniec Dankowski (kramarz); Jędrzej Leśniowski (kramarz); Sebastyan Grabos (Uczciwy, mieszczanin janowski, manifestant); Jędrzej Piasecki (Sławetny, Cechmistrz Starszy Kunsztu Szewskiego Janowskiego); Jakub Łyć (Uczciwy); Żołnierz Skarbowy (wzm.); Targownik Żyd (wzm.); Szymon Peret (Sławetny, Cechmistrz Młodszy); Szymon Szankiewicz (Sławetny, Deputat Trybunału Zamoyskiego, aktor); Łukasz Macał (Uczciwy, pozwany)",
        "kategoria": "Cech kramarski / Manifestacja cechowa / Pobicie",
        "opis_sprawy": "Dokończenie sprawy kramarzy (przyjęcie W. Dankowskiego); manifestacja mieszczanina janowskiego S. Grabosa przeciw cechmistrzom szewskim J. Piaseckiemu i Sz. Peretowi oraz J. Łyciowi o pobicie na jarmarku kraśnickim i bezprawne pobranie kosztów (z 200 zł przyznanych juramentem dano mu tylko 1 zł); początek wyroku w sprawie S. Szankiewicza przeciw Ł. Macałowi.",
        "transkrypcja": """38.
iako Testimonia temuż Waw. Dankowskiemu dane świadczą. Więc y nasz Sąd nakazuie ażeby był tenże Dankowski od pomienionych Leśniowskich y innych Kramarzów za Kolegę przyjęty ażeby iuz nie był nigdy grabiony aresztowany ani tamowany na każdy Jarmarku ażeby mu wolno Towar swóy iaki ma przedawać.
Sub Eodem Actu.
Przed tymże Urzędem personaliter stanąwszy Ucciwy Sebastyan Grabos Mieszczanin Janowski Solennie Manifestował się przeciw Sławetnemu Jędrzeiowi Piaseckiemu Cechmistrzowi Starszemu Kunsztu Szewskiego Janowskiego y przeciw Ucciwemu Jakubowi Łyciowi którzy będąc będący poranieni y pobici na Jarmarku Kraśnickim iako ich Obdukcyje opisane świadczą a Manifestant wszystek koszt od ich obdukcyi łożył które kosty w punktach podaie od razów Jędrzeia Piaseckiego tynfa od szycia Jakuba tynfa Żołnierzowi Skarbowemu który wydał tych chłopów którzy bili tynfa Targownikowi Żydowi szóstak bity od szycia drzewa tynfa za Obrok y za siano dla koni przez dni trzy tynfów trzy. Item Manifestant powtórnie ieździł swoią furą z Janowa do Kraśnika y do Stróżskiego Dworu dwa razy strawił cztery dni pretenduie tynfów 4 Woźnemu Mieyskiemu szóstak bity Kozakom trzema groszy 9 na mięso szóstak bitych na wino Bracia z Cechmistrzem młodszym ziedli Tenże Manifestant manifestuie się przeciw Sławetnemu Szymonowi Peretowi Cechmistrzowi Młodszemu iż Manifestantowi dał złotych Dwieście za iego szkodę na którą to szkodę iuramentem poprawił złotych Ośmnaście a na te pretensyje wszystkich zł 200 dano mu tylko ieden Złoty Oco iterum atque iterum Manifestuie się.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Secunda post Dominicam Rogationum Proxima Anno Dni 1746.
W sprawie y Akcyi między Sławetnym Szymonem Szankiewiczem Deputatem Najwyższych Sądów Trybunału Zamoyskiego Aktorem sprawy A Pozwanym Ucciwym Łukaszem Macałem oto ratione pobicia Pasierba Aktorowego którego Pozwany złożywszy we dwoy bicz wziął mieysce wedle mieysca od połowy szyi zaś aż do połowy udów że wszystko ciało smutney twarzy na którym są na połowie udów iako węzły sinie napuchłe y krwią zaszłe które to pobicie szacuiąc Aktorów pasierb y z innemi pastuchami wpuścili bydło w Żyto Pozwanego którey szkody uznali dwóch Sąsiadów w tym Życie półkopy. Sąd między Stronami sprawę wyrozumiawszy nakazuie Pozwanemu ażeby dał Aktorowi za pobicie pasierba iego za cierpliwość iako świadectwo na to.""",
        "kwoty_podatki": "200 zł; 18 zł; 1 zł; 4 tynfy; 3 tynfy; 6 gr; 9 gr; półkopy żyta",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "81",
        "pagina": "38v",
        "data_rok": "1746 (16–17 V)",
        "osoby_i_podmioty": "Szymon Szankiewicz (Sławetny, Deputat Trybunału Zamoyskiego, aktor); Łukasz Macał (Uczciwy, pozwany); Tomasz Antoni Ordynat Zamoyski (Wojewoda Lubelski, Płoskirowski i Tarnowski Starosta); Tomasz Kępa (Uczciwy, Przedmieszczanin kraśnicki, pozwany); Tomasz Młynarczyk (Uczciwy, Przedmieszczanin kraśnicki, pozwany); Krzysztof Grzymek (Uczciwy, Przedmieszczanin kraśnicki, pozwany)",
        "kategoria": "Wyrok pobicia / Pozew Trybunału Zamoyskiego",
        "opis_sprawy": "Zakończenie wyroku Sz. Szankiewicza przeciw Ł. Macałowi (6 grzywien aktorowi, 2 grzywny sądowi, 3 dni więzienia, 15 snopów żyta); wpis pozwu Trybunału Zamoyskiego wydanego przez Ordynata Tomasza Antoniego Zamoyskiego na instancyję Sz. Szankiewicza przeciw T. Kępie, T. Młynarczykowi i K. Grzymkowi (data pozwu: 16 V 1746).",
        "transkrypcja": """38v.
by to ze krwią srogo temuż pasierbowi widział po kilka razy więc ma pozwany dać grzywien sześć y Sądowi grzywien dwie Więzienia aby trzy dni siedział za którą z tego więzienia nie wynidzie póty póko Aktora y Sąd nie uspokoi po wyjściu zaś więzienia ma Aktora y Jego Małżonkę a Matkę tego pasierba przeprosić. A że zaś pokazało z Inkwizycyi że Pozwany niepodbiegł pierwey bydła z Żyta swego wygnać ieno za tym pasierbem gonił y bawił się goniąc y bijąc a bydło tak daleko tak iadło więc że sam sobie winien tey szkodzie iednak Sąd Aktorowi nakazuie ażeby tey szkody y złomi czyie natenczas bydło było połu [połowę?] to iest piętnaście snopów a na drugich 15 Pozwany sobie dochodzić ma.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Tertia post Dominicam Rogationum Proxima Anno Dni 1746.
Thomasz Antoni na Zamościu Ordynat Zamoyski Wojewoda Lubelski Płoskirowski Tarnowacki etc. Starosta Wam Ucciwym Tomaszowi Kępie Tomaszowi Młynarczykowi Krzysztofowi Grzymkowi Przedmieszczanom kraśnickim z Osób y Dóbr Waszych Juryzdykcyi moiey podległych Pozew do Sądów moich Najwyższych Trybunału Miast Państwa Zamoyskiego wydać rozkazałem na dzień 21 Maia w Roku Ninieyszym 1746 albo kiedy ta sprawa przywołana będzie kto na Instancyją Sławetnego Szymona Szankiewicza Mieszczanina Kraśnickiego Deputata Najwyższych Sądów Trybunału Zamoyskiego Aktora sprawy do ty was pozywa że wy udawszy się na Aktora staie Żyta Sześcią Ćwierciami dobytkiem Waszym wypaśliście w którym to Życie na kilkanaście kop szkody uczyniliście będący wy od Aktora przez ludzi napominani y proszeni abyście szkody nie czynili nic nie uważając przez Waszę złość y zawziętość na Aktora w tymże Życie z wołmi y końmi waszemi noclegi odprawialiście z którego to Żyta Wasze bydła zajmowane były od Aktora y stawiany onego do naszego dworu po któreście przyść niechcieli mówiąc że chociaż głodem niech pomorzą a my po nie nie poydziemy y to ieszcze zamiast dobrego słowa onegoż Aktorowi różne słowami nieucciwemi besztali mówiąc nieraz w łeb y policzkować chcieli. Stawayciesz tedy na Termin wyżey wyrażony y bądźcie gotowi na odpowiedź bo czyli staniecie czy nie Sąd móy Najwyższy Trybunału Miast Państwa Zamoyskiego przychyliwszy się do słuszności będzie osądzi osądziwszy do surowey exekucyi przywieść każe. Działo się w Kancellaryi Najwyższych Sądów Trybunału Zamoyskiego Dnia 16 Maia Roku Pańskiego 1746.""",
        "kwoty_podatki": "6 grzywien; 2 grzywny; 3 dni więzienia; 15 snopów żyta",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "82",
        "pagina": "39",
        "data_rok": "1746 (20 V); wzm. 1719, 1724, 1726, 1739, 1741, 1744",
        "osoby_i_podmioty": "Imć Ksiądz Mikołaj Pawlikiewicz (Promotor Bractwa Różańca Świętego); Maciej Fruga (Uczciwy, Podskarbi Bractwa); Antoni Tokarczyk (Uczciwy, Podskarbi Bractwa); Józef Wilk (dłużnik 1719); Wojciech Tokarz (dłużnik 1726); Mikołaj Biegay (dłużnik 1739); Bartłomiej Zdyb (dłużnik 1739); Marcin Zdyb (dłużnik 1739); Józef Zdyb (dłużnik 1739); Benedykt Strzałkowski (dłużnik 1741); Ewa Potokowiczowa (wzm. 1741); Wojciech Szot (gumienny wilkołaski, 1744); Szymon Szankiewicz (Sławetny); Mikołaj Grzymek (Uczciwy); Jakub Zdyb (nieboszczyk, testament); Józef Troyczak (wzm.); Ordynat Zamoyski (wzm. 1724)",
        "kategoria": "Sprawy brackie / Wyderkaf / Uniwersał Ordynata",
        "opis_sprawy": "Rejestr zapisów i długów Bractwa Różańca Świętego wniesiony przez ks. M. Pawlikiewicza oraz podskarbich M. Frugę i A. Tokarczyka (zapisy z lat 1719–1744: J. Wilk 50 zł, W. Tokarz 30 zł, M. Biegay i Zdybiowie 50 zł, B. Strzałkowski 61 zł, W. Szot 100 zł, testament J. Zdyba 30 zł) w oparciu o uniwersał Ordynata Zamoyskiego po dekrecie Trybunału Lubelskiego z 1724 r.",
        "transkrypcja": """39.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta post Dominicam Rogationum Proxima Anno Dni 1746.
W sprawie wniesioney do Urzędu Oboynego przysięgłego kraśnickiego przez IMci Xiędza Mikołaja Pawlikiewicza Promotora Bractwa Różańca Świętego kraśnickiego y przez Ucciwych Macieja Frugę Podskarbiego y Antoniego Tokarczyka Obu Podskarbiego tegoż Bractwa ratione pieniędzy branych od Bractwa jako tychże kredytorów świadczą Urzędowe Zapisy który to brat Pierwszy Zapis sub Actu Feria Secunda ante Festum Sancti Francisci Confessoris Proxima Anno 1719 Józef Wilk branych Zło. pięćdziesiąt od którey summy co Rocznie płacić powinien pro Festo Corporis Christi zł 3 gr [?] Drugi Zapis sub Actu Feria Sexta ante Pentecosten Proxima Anno Dni 1726 Woyciech Tokarz branych pieniędzy Złotych Trzydzieści pro Festo S. Andreae Ap. zł 2 Trzeci Zapis sub Actu Feria Quarta ante Festum Sancti Nicolai Episcopi Proxima Anno Dni 1739 Mikołaj Biegay Bartłomiej Marcin y Józef Zdybiowie Ciż czterech branych pieniędzy maią u siebie Złotych Pięćdziesiąt od którey summy co Rocznie Wyderkauffu maią płacić Zło. 3 y gro. 15 pro Festo Corporis Christi. Czwarty zapis Benedykta Strzałkowskiego branych pieniędzy u Ewy Potokowiczowey iako Zapis świadczy na Złotych Sześćdziesiąt ieden sub Data 17 Xbris Anni 1741 Piąty Zapis sub Actu Feria Secunda infra Octavam Corporis Christi Proxima Anno 1744to Złotych Sto które oddał do Bractwa R.S.K. Woyciech Szot Gumienny Wilkołaski że zaś pieniądze są oddane do rąk Pana Szymona Szankiewicza z tych pieniędzy wzięli PP. Podskarbiowie niedołężnie [?] Mikołay Grzymek y Maciey Fruga Tynfów 15 na Suchodni IMci Xiędzu Promotorowi y sami między sobą rozebrali u Mikołaia Grzymka z tychże pieniędzy czerwony złoty ieden y dwa Talary bite facit złotych dwadzieścia trzy y groszy 15 Maciey Fruga wziął z tychże pieniędzy dwa Czerwone złote facit złotych Trzydzieści pięć. Z tychże pieniędzy u Mikołaia Biegaja Zło. Trzynaście. Item Odkazanych do Bractwa z Testamentu Nieboszczyka Jakuba Zdyba y odebranych od Józefa Troyczaka do rąk Pana Szymona Szankiewicza Złotych Trzydzieści z których pieniędzy iako Pan Szankiewicz iako y Pan Podskarbi powinni kalkulacyją uczynić. A ponieważ Jaśnie Wielmożnego IMci Pana Ordynata Dziedzica Całey Ordynacyi Zamoyskiey Pana Pana y Dobrodzieia naszego Wyszedł Uniwersał na Całe Państwo Ordynacyi Zamoyskiey po Dekrecie Trybunału Lubelskiego w Roku 1724 ażeby żadnych pieniędzy nie zaciągali Mieszczanie.""",
        "kwoty_podatki": "50 zł (1719); 30 zł (1726); 50 zł (1739); 61 zł (1741); 100 zł (1744: 15 tynfów, 23 zł 15 gr, 35 zł, 13 zł); 30 zł (testament)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "83",
        "pagina": "39v",
        "data_rok": "1746 (20–23 V)",
        "osoby_i_podmioty": "Bracia Różańca Świętego (wzm.); Jan Szubartowski (Uczciwy, protestant); Maciej Fruga (Uczciwy, obwiniony); Tomaszowa Kępina (Uczciwa, instancyonująca); Wojciech Płatko (Pracowity, 1mus testis); Antoni Troyczak (Uczciwy, obwiniony); Wojciechowa Słowikowa (Uczciwa, 2dus testis); Paweł Biegay (Uczciwy, pozwany)",
        "kategoria": "Wyrok bracki / Protestacja / Inkwizycja",
        "opis_sprawy": "Nakaz sądu zwrotu długów brackich przy wyderkafach; protestacja J. Szubartowskiego przeciw M. Frudze o publiczne wyzwiska; inkwizycya na instancyję Tomaszowej Kępiny (świadkowie W. Płatko i W. Słowikowa) o pobicie w gospodzie przez A. Troyczaka; początek sprawy J. Szubartowskiego przeciw P. Biegayowi o skradzioną we młynie pszenicę z jęczmieniem.",
        "transkrypcja": """39v.
nie na Grunta swoie ani żadnych nie czynili legat na swoich Gruntach. Sąd nasz czyniąc zadosyć rozkazowi Jaśnie Wielmożnego Pana Pana y Dobrodzieia naszego Miłościwego Sądem naszym ninieyszym nakazuiemy ażeby ciż pomienieni Kredytorowie Summy swoie których pozaciągali Ich Oycowie starali się ażeby były oddane przy przyszłym Wyderkauffie według Zapisu każdą z Osoby swoiey co kto winien do Bractwa Różańca Świętego kraśnickiego.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Die Sabbathi ante Dominicam Exaudi Proxima Anno 1746.
Przed tymże Urzędem Osobiscie stanąwszy Ucciwy Jan Szubartowski Solennie się z wielkim żalem protestował przeciw Ucciwemu Maciejowi Frudze iż On zapomniawszy boiaźni Bożey y miłości Bliźniego bez dania okazyi prorecta słowa nieuczciwe zbeształ mówiąc w Oczy protestantowi pijże bykowe ruco mu protestant odpowiedział alboś krowę iałowicę wodził na co znowu odpowiedział że ty będziesz z twoią dziewką bity y wiązany publicznie za niepoczciwe rzeczy na co mu protestant znowu odpowiedział pytając się gdzieś ty mnie widział z moią dziewką potym znowu Maciey Fruga protestantowi rzekł powinni nie zaprzesz się tego które słowa kilka razy powtarzał protestant niechcąc hałasów czynić ustąpił Oco iterum atque iterum protestuie się.
Actum Crasnicii Coram Officio Composito Feria Secunda post Dominicam Exaudi Proxima Anno Dni 1746.
Na Instancyją Ucciwey Tomaszowey Kępiny wysłuchana iest Inkwizycyja którey Inkwizycyi iest tenor takowy
1mus Testis Pracowity Woyciech Płatko zeznał że we czwartek po nieśporze siedziałem na gospodzie tamże był y Antoni Troyczak w tym przyszła Tomaszowa Kępina a przed tym tenże Troyczak pobił iey był dziewczynę y iak przyszła spytała się go za co ty moią dziewczynę pobił On odpowiedział za co mówi klgna [?] potym go uderzyła w gębę a On ią na odwrót za ucho iak ią uderzył ona się ku niemu darła a On ią pchnął y padła na wznak na ziemię aż ią podniosła Słowikowa potym się przemawiali z sobą ale iuz więcey nie bili się.
2dus Testis Ucciwa Woyciechowa Słowikowa Similia recognovit.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwym Janem Szubartowskim Aktorem sprawy A Pozwanym Ucciwym Pawłem Biegaiem oto ratione kradzionego Zboża Pszenice kowny z Jęczmieniem we Młynie które przyniosła dziewczyna.""",
        "kwoty_podatki": "Brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "84",
        "pagina": "40",
        "data_rok": "1746 (23–25 V)",
        "osoby_i_podmioty": "Jan Szubartowski (Uczciwy, aktor); Paweł Biegay z małżonką (Uczciwy, pozwany); Tomaszowa Kępina (Uczciwa, aktorka); Antoni Troyczak (Uczciwy, pozwany); Szymon Leszczowski (Uczciwy, aktor); Józefowa Radziwiłowa (Uczciwa, pozwana); Maciej Fruga (Uczciwy, pozwany)",
        "kategoria": "Kradzież w młynie / Pobicie / Zastaw gruntu",
        "opis_sprawy": "Dylacyja w sprawie J. Szubartowskiego z P. Biegayem i żoną o zboże we młynie; wyrok w sprawie Tomaszowej Kępiny z A. Troyczakiem (oboje ukarani grzywnami i więzieniem); nakaz dla Józefowej Radziwiłowej w sprawie zastawionych za 20 zł trzech zagonów na niwce Chmarzyńskiej Sz. Leszczowskiemu; początek dekretu w sprawie J. Szubartowskiego przeciw M. Frudze.",
        "transkrypcja": """40.
rpaiska [?] y położyła na poydzie a Pozwanego Małżonka widząc osypkę na tę kypkę tey pszenice z Jęczmieniem wysypała na kosz co Aktor zafundując kamień chcąc kopać postrzegł że to nie osypka była ale zboże piękne które Zboże wziął był także taż dziewczyna co iey była pszenica y Jęczmień poczęła płakać y mówić że to moie zboże a Małżonka Pozwanego dała iey w gębę. Sąd między Stronami sprawę wyrozumiawszy daie dylacyją do Piątku blisko przyszłego ażeby świadectwo stawili na wyżey wyrażony Termin y pozwany aby z swym świadectwem bez Pozwu stawał oraz y z Małżonką swoią.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Pentecosten Proxima Anno Dni 1746.
W sprawie y Akcyi między Ucciwą Tomaszową Kępiną Aktorką A Pozwanym Ucciwym Antonim Troyczakiem oto ratione pobicia się na Gospodzie iako się z Inkwizycyi pokazało że Aktorka wprzód dała w gębę Pozwanemu którey nazad oddał Pozwany gdyż ią uderzył za ucho y pchnął aż na ziemię upadła albo Aktorka z tey racyi uderzyła Pozwanego że iey dziewczynę pobił czego nie powinna była czynić aby bić y mścić się ale się powinna była uskarżyć o pobicie dziewczyny. Sąd między Stronami sprawę wyrozumiawszy nakazuie ażeby się zobopolnie przeprosili za pobicie zaś dwoiste Aktorki y dziewczyny Pozwany ma dać Aktorce Grzywnę iednę y Sądowi Grzywnę iednę Aktorka że sobie sprawiedliwość czyniła y z niey się Okazyja wszczęła ma dać Sądowi Grzywnę iednę w więzieniu maią iść oboie z którego nie wynidą tak Pozwany iako Aktorka póko Grzywny nie będą oddane tak stronie iako y Sądowi.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwym Szymonem Leszczowskim Aktorem A Pozwaną Ucciwą Józefową Radziwiłową oto ratione trzech Zagonów w Staiu na Niwce Chmarzyńskiey które staie zastawiła Pozwana u Aktora iako się Karta świadczy że bez żadney przeszkody ma trzymać póty póko mu Złotych Dwadzieścia oddane nie będą. Sąd między Stronami sprawę wyrozumiawszy y kartę przeczytawszy nakazuie ażeby według Karty Aktor trzymał iako w tego Karta opisana iest a Pozwana według Obligacyi na siebie daney przeszkody Aktorowi nie czyniła.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwym Janem Szubartowskim Aktorem sprawy A Pozwanym Ucciwym Macieiem Frugą oto ratione publikowania y słów nie-""",
        "kwoty_podatki": "1 grzywna (×3); 20 zł",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "85",
        "pagina": "40v",
        "data_rok": "1746 (25 V)",
        "osoby_i_podmioty": "Jan Szubartowski (Uczciwy, aktor); Maciej Fruga (Uczciwy, pozwany); Imć Pan Komisarz (wzm.); Łukasz Załęski (Szlachetnie Urodzony Imć Pan, manifestant); Antoni Kępa z małżonką (Uczciwy, obwiniony); Józef Laska [Łapka?] (1mus testis); Paweł Biegay z małżonką (wzm.); Maciej Bryczek (Uczciwy, 2dus testis)",
        "kategoria": "Apelacja do Komisarza / Manifestacja szlachecka / Inkwizycja",
        "opis_sprawy": "Wyrok w sprawie J. Szubartowskiego z M. Frugą (1 grzywna od Szubartowskiego, 2 grzywny i 1 dzień więzienia od Frugi — apelacja Frugi do Komisarza); manifestacja Szlachetnego Łukasza Załęskiego przeciw A. Kępie i jego żonie o znieważenie przy rżnięciu prosa/żyta; inkwizycya na instancyję J. Szubartowskiego (świadkowie J. Laska [Łapka?] i M. Bryczek) w sprawie osypki we młynie przeciw Pawłowej Biegaiowej.",
        "transkrypcja": """40v.
ucciwych które od wielu ludzi były słyszane iako się w protestacyi opisano. Sąd między Stronami sprawę wyrozumiawszy nakazuie Aktorowi ażeby za tę pań [winę] dał Sądowi Grzywnę iednę [bo zdybawszy na złym uczynku] a nie [doniósł] ani sądowi nie doniósł. Pozwany zaś za tę winę Aktorowi ma dać Grzywien dwie y Sądowi [dwie] y w więzieniu aby siedział dzień ieden że lubo mu opowiedział o tey Akcyi dziewki swoiey y na gospodzie łączył Aktora do dziewki że się z nią zna czego mu był niepowinien wymawiać ale iako po sąsiedzku mu Aktor opowiedział tak y on Aktorowi powinien był rady dodać iako sobie ma postąpić a nie publikować na gospodzie z czego ledwo bitwa nie stała się. Tym Dekretem Strona Pozwana niekontentowała się ale Appellowała do W. IMci Pana Kommissarza.
Sub Eodem Actu.
Przed tymże Urzędem Osobiscie stanąwszy Szlachetnie Urodzony IMć Pan Łukasz Załęski Solennie Manifestował się przeciw Ucciwemu Antoniemu Kępie y przeciw Małżonce Jego iż w karności nie ma nieucciwemi zbeształa y z temi duchami idziesz ty złodzieju nie widząc żądząc się przywłaszczyć żebyś ziadł sto Milionów Milionami conieraz tego żyto tam mam swego Pana ażebyś złodzieju zabił moią chudobę a to z tey racyi iż im poszedłszy na swoy Ogród y zastawszy prosiąt kilkoro iegóż w tym kijem w poustki trafiłem iedno prosię ale z tym razem poszło do domu z tegoż te słowa nieucciwe y przeklęctwo usłyszałem.
Sub Eodem Actu.
Na Instancyją Jana Szubartowskiego wysłuchana iest Inkwizycyja Józef Laska [Łapka?] zeznał żem we Młynie był y siedziałem u kłonia tam słyszałem y widziałem że pusto stał kamień gdyż ostabiał Młynarz w tym przyszła Pawłowa Biegaiowa y nasypała na kosz po mały chwili przyszedł Młynarz y poszedł na pust y zepchnął kosz do kiepa ze Zbożem y radował kamień nakowawszy widział że to ma Osypkę aby omleć kamień niemógł się dowolać y nabrał na kiepen tego Zboża które było na koszu po tym rzekł że to nie osypka co to nasypała ona rzekła że osypka On widząc że to nie osypka ieno Zboże y zlazł z podu na ziemię do Ognia y rzekł do nas świadczę Wami że to nie osypka tylko Jęczmień z pszenicą a tych ziarn szukano we Młynie y pytano się o nie które to słowa zeznał pod przysięgą.
2dus Testis Ucciwy Maciey Bryczek to zeznał że mielący ia swoie zboże we Młynie tam słyszałem że się pytał Młynarz Pawłowey Biegaiowey mówiąc.""",
        "kwoty_podatki": "1 grzywna; 2 grzywny",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "86",
        "pagina": "41",
        "data_rok": "1746 (25 V)",
        "osoby_i_podmioty": "Maciej Bryczek (2dus testis); Pawłowa Biegaiowa (obwiniona); Jędrzejowa Skoczylasowa (Pracowita ze wsi Pasieki, 3tius testis); Jan Szubartowski (Uczciwy, aktor); Paweł Biegay (Uczciwy, pozwany); Szymon Marszałek (Sławetny Wójt Kraśnicki, aktor); Grzegorz Jazdzyk (Uczciwy, pozwany); Macał (wzm.)",
        "kategoria": "Inkwizycja / Wyrok / Szkoda w inwentarzu",
        "opis_sprawy": "Dokończenie zeznań M. Bryczka oraz zeznanie Jędrzejowej Skoczylasowej z Pasieki (właścicielki pszenicy z jęczmieniem); wyrok dla J. Szubartowskiego przeciw P. Biegayowi za niestawienie świadków (1 grzywna, 1 dzień więzienia); nakaz w sprawie Sławetnego Wójta Sz. Marszałka przeciw G. Jazdzykowi o obcięcie pazura świni siekierą przed Macałem.",
        "transkrypcja": """41.
Pawłowa maie wy te ziarna Pszenicę z Jęczmieniem na pięću u siebie a Ona odpowiedziała że są. Zaraz na te słowa rzekł Młynarz wyjąwszy rękę z kieszeni ze szczepuchą mówiąc do Pawłowey bo day cię Bóg zabił a iakież to Pszenica z Jęczmieniem ten szczepuch pokazawszy iey Ona na to y słowa nie odpowiedziała tylko nami oświadczył że nie była Pszenica z Jęczmieniem tylko szczepuch na które to oświadczenie przysiągł iako prawdziwie zeznał.
Sub Eodem Actu.
3tius Testis Pracowita Jędrzeiowa Skoczylasowa ze wsi Pasieki zeznała żem posłała dziewczynę swoią do Młyna z Ziarnami to iest była Pszenica z Jęczmieniem zmieszana przed wieczorem nie mogło się mleć aż nazaiutrz poszły obie moie dziewczyny do młyna y przyszedłszy szukały tych Ziarn gdzie były położyły y iuz nie zdybały y chciały z płaczem do domu puść w tym Młynarz kazał im szukać lepiey iednak niesłuchały sam Młynarz wziąwszy miarkę Zboża z kosza y obaczył że to była nie osypka ieno piękne ziarna y zawołał tychże dziewczyn mówiąc do nich patrzaycie ieżeli to nie wasze ziarna One obaczywszy uznały że Ich były te ziarna po tym starsza dziewczyna poczęła mówić do Pawłowey y poczęła ią besztać że tysze kurwo bestyjo niedowierzasz mi z swoim psim narodem aby ia miała twoie ziarna wysypować y chciała iey dać w gębę ale ią Młynarz zastawił y mówiła Pawłowa że to moie ziarna nie twoie potym Młynarz te ziarna wybrał z kosza y u siebie kazał wychędożyć ziarna z Osypki.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwym Janem Szubartowskim Aktorem A Pozwanym Ucciwym Pawłem Biegaiem stanął Dekret Delationis na dzień dzisieyszy ażeby był Pozwany swoie świadectwa stawił który czyli swoią dobroć czyli lekkomyślność świadków niestawił za które niewinną odwłokę że Pozwów nie dał świadkom y Mistrza tak Stronie iako y Sądowi za tę pań [winę] ma dać Sądowi grzywnę iednę y w więzieniu dzień siedzieć.
Sub Eodem Actu.
W sprawie y Akcyi między Sławetnym Szymonem Marszałkiem Wóytem Kraśnickim Aktorem sprawy A Pozwanym Ucciwym Grzegorzem Jazdzykiem oto ratione obcięcia pazura świni Aktorowey które Okaleczenie pokazało się z Inkwizycyi na Pozwanego że On siekierą uciął na Ulicy przed Macałem. Sąd zważywszy tę sprawę ponieważ nie w szkodzie okaleczył y to choćby szkodę miał to by powinien szkodę ludźmi obwieść a dobytku nie kaleczyć tedy Sąd nakazuie aby Pozwany tę świnię Aktorowi według taxy""",
        "kwoty_podatki": "1 grzywna; 1 dzień więzienia",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "87",
        "pagina": "41v",
        "data_rok": "1746 (27 V)",
        "osoby_i_podmioty": "Szymon Marszałek (Sławetny, Wójt Kraśnicki); Grzegorz Jazdzyk (Uczciwy); Łukasz Załęski (Szlachetnie Urodzony Imć Pan, aktor); Antonowa Kępina (Uczciwa, pozwana); Paweł Biegay z małżonką (instancyonujący); Drzysiówna Sobastyanowa Kozakowa [Rorakowa?] (1mus testis); Wolaczek Chłopczak (2dus testis); Jan Szubartowski (Uczciwy, Młynarz Miejski, aktor)",
        "kategoria": "Spór gruntowy / Inkwizycja / Młynarstwo",
        "opis_sprawy": "Dokończenie wyroku o świnię Wójta Sz. Marszałka; wyrok w sprawie Szlachetnego Ł. Załęskiego przeciw Antonowej Kępinie o obrazę i puszczanie bydła na jęczmień (2 grzywny, 1 dzień więzienia, deprekacyja); inkwizycya P. Biegaya (Drzysiówna Sobastyanowa Kozakowa [Rorakowa?] i Wolaczek Chłopczak); początek wyroku J. Szubartowskiego przeciw P. Biegayowi.",
        "transkrypcja": """41v.
zapłacił do którey taxy maią sobie tak Aktor iako y Pozwany ludzi wziąć albo osaczną to oddać y świnię zaś iako swoię wziąć.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta ante Pentecosten Proxima Anno Dni 1746.
W sprawie y Akcyi między Szlachetnym Panem Łukaszem Załęskim Aktorem A Pozwaną Ucciwą Antonową Kępiną oto ratione znieważenia słowami nieucciwemi Aktora iakoby zniewagi y przeklęstwa iakoż z tey racyi że w karty proszę [prosa?] raz pozwany na Ogród Aktorów co Aktorowi w tym Ogrodzie dopiero Jęczmień powschodził. Aktor się uwiodszy a skoro iedno prosię porzucił w bruzdę. Pozwana skarżywszy się potrącone prosię poczęła znieważać Aktora y kląć także Aktor Pozwaną według powieści y wymowy w Oczy że bezczelnie y bić kijem chciał y za Pozwaną kijem cisnął. Sąd sprawę wyrozumiawszy między Stronami nakazuie Pozwaney lubo iey potrącone było prosię o które potrącenie w dobry sposób przez przyjaciół rozmówić się było z Aktorem a nie znieważać Aktora za co ma iść na Więzienie w którym aby siedziała dzień ieden y Sądowi Grzywien dwie dała a po wyjściu z Więzienia aby deprekacyją Godnemi Ludźmi w Domu Aktora uczyniła którey sąd na dalszy czas nakazuie ażeby swóy dobytek kazała paść aby Aktorowi szkody więcey nie robić także y Aktora Sąd uprasza aby płota kazał poprawić aby przez płot zły szkody nie miał y z ludźmi przez to do hałasów niepotrzebnych nie przychodził.
Sub Eodem Actu.
Na Instancyją Pawła Biegaja wysłuchana iest Inkwizycyja którey Inkwizycyi iest tenor takowy
1mus Testis Drzysiówna Sobastyanowa Kozakowa [Rorakowa?] zeznała te słowa że będąc u ryku we młynie y to dziewczynę zawołała dziewczyna Biegaiowa mówiąc pódźże potrzymay worka ona poszła y trzymała worek z Biegaiową dziewczyną a Wolaczek Chłopczak wysypał z worka w worek zaraz iako prętko przynieśli.
2dus Testis Wolaczek Chłopczak to zeznał że ia będąc we Młynie przyniosły dziewczyny dwie Biegaiówna y Drzysiówna każda swoie ziarna y zawołała mnie Biegaiówna naprzód mówiąc do mnie wysyp też nam te ziarna w worek Biegaiówna trzymała worek z Drzysiówną a ia wziąwszy ten worek który Biegaiówna przyniosła wysypałem z worka w worek.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwym Janem Szubartowskim Młynarzem Mieyskim Aktorem A Pozwanym Ucciwym Pawłem Biegaiem y Mał-""",
        "kwoty_podatki": "2 grzywny; 1 dzień więzienia",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "88",
        "pagina": "42",
        "data_rok": "1746 (1–3 VI)",
        "osoby_i_podmioty": "Jan Szubartowski (Uczciwy, Młynarz Miejski, aktor); Paweł Biegay z małżonką (Uczciwy, pozwany); Skoczylasowa z Pasieki (wzm.); Szymon Marszałek (Sławetny, Wójt Kraśnicki, aktor); Grzegorz Jazdzyk (Uczciwy, pozwany); Jędrzej i Marcin Jajczykowie (wzm.)",
        "kategoria": "Wyrok oszczerstwa / Spór o konia",
        "opis_sprawy": "Wyrok w sprawie J. Szubartowskiego przeciw P. Biegayowi i jego żonie o pomówienie o osypkę (4 grzywny aktorowi, 2 grzywny sądowi, 2 dni więzienia); dwa procesy Wójta Szymona Marszałka przeciw Grzegorzowi Jazdzykowi o wyprzężenie konia z woza na drodze publicznej oraz rozliczenie 30 zł za konia kupionego u Jajczyków i ćwierć Smołowską.",
        "transkrypcja": """42.
żonką iego oto ratione Zboża którego to Zboże wsypała Pozwanego Małżonka na swoje osypkę a to Zboże było Skoczylasowey z Pasieki zaś Pozwana wymawia się że się omyłką stało którey się Aktor pytał ieżeli ma więcey tych Ziarn Pszenice y Jęczmienia w domu odpowiedziała że są na przeciw czego się Aktor doświadczył y poszedł do domu Pozwanych y nie zdybał tylko szczepucha trochę którey zaraz przy ludziach pokazał że w tym szczepuchu była y żadney nie było pszenice ani Jęczmienia. Sąd między Stronami sprawę wyrozumiawszy nakazuie ażeby za tę winę dał Pozwany Aktorowi grzywien cztery y Małżonka swoia Sądowi dwie y więzienia dwa dni aby Małżonka Pozwanego siedziała po wyjściu z więzienia aby się przeprosili z Skopolnie.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta post Pentecosten Proxima Anno Dni 1746.
W sprawie y Akcyi między Sławetnym Szymonem Marszałkiem Wóytem Kraśnickim Aktorem sprawy A Pozwanym Ucciwym Grzegorzem Jazdzykiem oto ratione wzięcia Konia Aktorowi na drodze dobrowolney którego to konia Aktor wziął targiem u Jayczyków w Złotych Trzydziestu na co dał Aktor złotych dwadzieścia Smołowne A ponieważ Pozwany wymawia się że mu Jayczykowie kazali tego konia wyprzęgać na drodze publiczney nieopowiedziawszy się Sądowi ani się żaląc na Aktora o nie oddanie złotych dwudziestu zaczyn Sąd daie dylacyją do Piątku przyszłego aby Pozwany stawił Jayczyków y sam także Pozwany aby stawał bez Pozwu na Termin wyżey wyrażony.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta ante Dominicam Trinitatis Proxima Anno Dni 1746.
W sprawie y Akcyi między Sławetnym Szymonem Marszałkiem Wóytem Kraśnickim Aktorem A Pozwanym Ucciwym Grzegorzem Jazdzykiem oto ratione Konia którego wziął Aktor targiem w Jesieni od Jędrzeia y Marcina Jayczyków w Złotych Trzydziestu y na te złotych trzydzieści dał złotych dziesięć y groszy 26 szelągów dwa co ostatek pieniędzy upraszał się Aktor według kompromisu aby mu chcieli poczekać gdyż te pieniądze miały bydź oddane Smołownie za Ćwierć Smołowską y dla tey racyi Aktor nie starał się o oddanie Złotych Dwadzieścia groszy dziewięciu szeląga iednego. A że zaś Pozwany uwiodszy się za Aktorem obciął samicę Aktorowi którą z Dekretu Urzędnego ażeby Aktor otaxowawszy Urzędnie y odesłał Pozwanemu którą to samicę Aktor trzymał trzy dni okaleczoną u siebie po wyjściu trzech dni widząc Aktor że Pozwany znać o nią nie czyni.""",
        "kwoty_podatki": "4 grzywny; 2 grzywny; 2 dni więzienia; 30 zł (10 zł 26 gr 2 szel. + 20 zł 9 gr 1 szel.)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "89",
        "pagina": "42v",
        "data_rok": "1746 (3 VI)",
        "osoby_i_podmioty": "Szymon Marszałek (Sławetny, Wójt Kraśnicki, aktor); Grzegorz Jazdzyk (Uczciwy, pozwany); Jędrzej Jajczyk (szwagier pozwanego); Żyd na jarmarku (wzm.); Tomaszowa Kępina (Uczciwa, aktorka); Tomasz Młynarczyk (Uczciwy, aktor); Krzysztof Grzymek (Uczciwy, aktor); Szymon Szankiewicz (Deputat Trybunału Zamoyskiego, wzm.); Jakub Wojciech [?] (pozwany); Michałowa Moskałowa Wdowa (pozwana); Żakowska Wdowa (pozwana); Antoni Troyczak (pozwany); Michał Grzymek (pozwany); Maciej Susułek [Susułka?] (pozwany); Antoni Tokarczyk (pozwany); Solecka Wdowa (pozwana)",
        "kategoria": "Spór o konia / Współudział w szkodzie polnej",
        "opis_sprawy": "Wyrok w sprawie Sz. Marszałka z G. Jazdzykiem (2 grzywny aktorowi, 1 grzywna sądowi, 2 dni więzienia, dopłata 13 zł 9 gr 1 szel. i zwrot konia); proces T. Kępiny, T. Młynarczyka i K. Grzymka przeciw 8 sąsiadom (21 sztuk bydła w jednym wygonie) o podział szkody w życie Sz. Szankiewicza (5 zł Kępina, 4 zł Grzymek, 3 zł Młynarczyk, pozostali po 10 gr od bydlęcia).",
        "transkrypcja": """42v.
a dobrego słowa nie dał Aktorowi ani się z nim rozmówić przyszedł y owszem złemi słowami ztemi przeciw Aktorowi mówił Aktor tedy tę samicę kazałszy włożyć na wóz y odesłał Pozwanemu do Jego domu. Pozwany tedy ani z szwagrem Jego Jayczykiem nie czekając z Aktorem o oddanie złotych dwudziestu y groszy dziewięciu szeląga iednego tegoż konia z Wozu wyprzągł co w tym wielką konfuzyją Aktorowi uczynił a do tego że Aktor naięty był z Żydem na Jarmark musiał innego konia naymować. Sąd między Stronami sprawę wyrozumiawszy nakazuie za tę czynioną konfuzyją y do kosztów niepotrzebnych ażeby dał Pozwany z swym szwagrem Jędrzeiem Jayczykiem Aktorowi Grzywien dwie y Sądowi Grzywnę iednę y więzienia aby siedzieli dwa dni odprawiwszy więzienie aby Aktora przeprosili. A ponieważ ta Samica iest otaxowana w złotych siedm y iest oddana według Dekretu Pozwanemu więc ma Aktor do tey Samice za konia resztę oddać teraz zaraz złotych trzynaście y groszy dziewięć y szeląg po odebraniu pieniędzy maią Konia oddać Aktorowi.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwemi Tomaszową Kępiną Tomaszem Młynarczykiem Krzysztofem Grzymkiem Aktorami A Pozwanemi Ucciwemi Jakubem Wojciechem Michałową Moskałową Wdową Żakowską Wdową Antonim Troyczakiem Michałem Grzymkiem Macieiem Susułkiem [Susułką?] Antonim Tokarczykiem Solecką Wdową u których to którego krów i bydła szkodę w pasieniu było połu [połowy?] dwadzieścia iedno które to bydło w ieden wygon chodzi z Aktorowemi bydłami A że zaś Aktorowie iako to Tomaszowa Kępina Tomasz Młynarczyk y Krzysztof Grzymek będąc Pozwani Pozwem Trybunalskim od Pana Szymona Szankiewicza Deputata Trybunału Zamoyskiego o poczynienie szkody w Życie za któremi to Pozwami niestaneli. Sąd tedy między Stronami sprawę wyrozumiawszy ponieważ w ieden Wygon bydło chodzi wyżey pomienionych Pozwanych tak y Aktorów Jednako Sąd pomienioną Tomaszową Kępinę y Krzysztofa Grzymka ze dwóch racyi winnemi czyni iedna że swoiem bydłem naywięcey szkodę w tym Życie czynili a druga że za Pozwem niestaneli więc za to ma Tomaszowa Kępina szkodować na Złotych pięciu Krzysztof Grzymek Złotych cztery Tomasz Młynarczyk Zło. trzy Drudzy zaś wyżey pomienieni maią dać od bydlęcia iednego po groszy 10 tym Aktorom trzema ażeby uspokoili Pana Szankiewicza w pretensyjach iego ażeby ich kwitował y do większych kosztów ani omieszkania nie przywodził.""",
        "kwoty_podatki": "2 grzywny; 1 grzywna; 7 zł (taksa samicy); 13 zł 9 gr 1 szel.; 5 zł + 4 zł + 3 zł; po 10 gr od bydlęcia",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "90",
        "pagina": "43",
        "data_rok": "1746 (6 VI)",
        "osoby_i_podmioty": "Imć Ksiądz Mikołaj Pawlikiewicz (Przeor Konwentu Kraśnickiego i Promotor Bractwa, aktor); Maciej Fruga (Uczciwy, 1mus testis); Reina Jazdzykówna (Uczciwa, 2dus testis); Maryanna Zawadzianka (Uczciwa, 3tius testis); Maciej Latoszowicz (Sławetny, pozwany); Jan Morel (Sławetny); Imć Ksiądz Proboszcz (wzm.)",
        "kategoria": "Inkwizycja / Sprawy kościelno-brackie",
        "opis_sprawy": "Inkwizycya na instancyję ks. Przeora Mikołaja Pawlikiewicza (Maciej Fruga, Reina Jazdzykówna, Maryanna Zawadzianka) przeciw Sławetnemu Maciejowi Latoszowiczowi i Janowi Morelowi o konfundowanie panien zbierających na obraz bracki do ołtarza; początek sprawy ks. Przeora przeciw M. Latoszowiczowi o publiczne pomówienie przed Proboszczem w Wielkanoc o utracenie pieniędzy z elemozyny.",
        "transkrypcja": """43.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Secunda post Festum Sanctissimae Trinitatis Proxima Anno Dni 1746.
Na Instancyją IMci Xiędza Mikołaia Pawlikiewicza Przeora Konwentu Kraśnickiego wysłuchana iest Inkwizycyja którey Inkwizycyi iest tenor takowy
1mus Testis Ucciwy Maciey Fruga tacto pectore recognovit że przyszła Reina Jazdzykówna do mnie na podcienie przed izbą y rzekła do mnie te słowa że nas Matyasz Latoszowicz konfundował mówiąc na coście wy ten Obraz wzięły do swego Ołtarza albo niemacie pieniędzy na Obrazy coście wybrały to sprawcie sobie o czym ia donosząc IMci Xiędzu Promotorowi powiedział mi że my tę pieniądze w swoiey skrzynce y będę ich prezentował podczas Elekcyi Brackiey.
2dus Testis Reina Jazdzykówna tacto pectore zeznała że idący z kościoła po pogrzebie y szedt Maciey Latoszowicz z Janem Morelem y gadali do siebie idąc co miały za sprawę brać Obraz z naszego Ołtarza potym w tymże czasie z posłuchawszy się ze mną y rzekł do mnie coście wy miały za sprawę brać Obraz z naszego Ołtarza y którem to wziął to co ia niewidząc kto mi włożyli tylko pod podchinem [podchorem?] dzierżąc rzekłam że go Ładowczanka wzięła potym poszłam do Matyasza Frugi na podcienie y rzekłam cicho do Matyasza Frugi Matyaszu ktoż to wziął to Obraz z Ołtarza a Maciey Fruga rzekł do mnie albo co sam go sam wziął y dał go go aby sobie wstawiły tom mu powiedziała że wymawiał że wy macie swoie pieniądze coście wybrały to sobie sprawcie a naszego niechaycie.
3tius Testis Maryanna Zawadzianka tacto pectore recognovit że na stoyce przed kościołem tenże Latoszowicz z Janem Morelem także stali y rzekł do mnie Latoszowicz moia Panno na coście ten Obraz wzięły z Ołtarza macie pieniądze to sobie sprawcie iam rzekła choćbyśmy wybrały pieniądze ale niewiem gdzie się podziały.
Sub Eodem Actu.
W sprawie y Akcyi między IMcią Xiędzem Pawlikiewiczem Przeorem Konwentu Kraśnickiego Aktorem sprawy A Pozwanym Sławetnym Macieiem Latoszowiczem oto ratione publikowania zadania utracenia pieniędzy które były z Elemozyny nazbierane iako o tychże pieniądzach przed IMcią Xiędzem Proboszczem gadał w Święta Wielkonocne także y o Obraz który był Pannom dany w kościele wstawić do noszenia z Ich Ołtarza alias Brackiego którego nie powinien był bronić ani Panny za to konfundować gdyż to wszystko na Chwałę Panu Bogu. Sąd między Stronami sprawę wyrozumiawszy y Inkwizycyją prze-""",
        "kwoty_podatki": "Brak",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "91",
        "pagina": "43v",
        "data_rok": "1746 (6–17 VI)",
        "osoby_i_podmioty": "Imć Ksiądz Mikołaj Pawlikiewicz (Przeor); Maciej Latoszowicz (Sławetny Ławnik, pozwany/protestant); Antoni Dudkowicz (Uczciwy, protestant); Wojciech Potokowicz (Sławetny Cechmistrz Kunsztu Szewskiego, Ławnik); Tomasz Kępa (Uczciwy); Tomasz Młynarczyk (Uczciwy); Krzysztof Grzymek (Uczciwy); Antoni Petrykowski (Burmistrz); Grzegorz Pilaszkiewicz (Burmistrz); Jan Morel (Ławnik); Augustyn Piotrowczyk (Uczciwy); Maciej Fruga (Uczciwy, obwiniony); Stanisław Wolak (Uczciwy, Przedmieszczanin kraśnicki); Kazimierz Tokarczyk (Uczciwy, służący pocztowo pod Znakiem Pancernym)",
        "kategoria": "Wyrok / Obraza w cechu / Wtórna wizja / Nadanie gruntu",
        "opis_sprawy": "Wyrok na M. Latoszowicza (deprekacyja w kaplicy Różańca Świętego i po 2 grzywny); protestacja A. Dudkowicza przeciw cechmistrzowi W. Potokowiczowi o dwa policzki w cechu; wtórna wizja w życie T. Kępy, T. Młynarczyka i K. Grzymka (żyto bez szkody); protestacja M. Latoszowicza przeciw M. Frudze; początek nadania pustej ćwierci Stasicowskiej na Piasku S. Wolakowi.",
        "transkrypcja": """43v.
słuchawszy nakazuie Pozwanemu aby IMci Xiędzu Przeorowi solenną uczynił deprekacyją w kaplicy Różańca świętego y do Maszki [Puszki?] aby dał Grzywien dwie y Sądowi Grzywien dwie.
Sub Eodem Actu.
Przed tymże Urzędem Osobiscie stanąwszy Ucciwy Antoni Dudkowicz Solennie z wielkim żalem protestował się przeciw Sławetnemu Woyciechowi Potokowiczowi Cechmistrzowi Kunsztu Szewskiego który protestantowi bez żadney Okazyi ani hałasu w Cechu dwa policzki wyciął na co ma Protestant Braci swoich przy których te policzki dał oco iterum atque iterum protestował się.
Sub Eodem Actu.
Na Instancyją Ucciwych Tomasza Kępy Tomasza Młynarczyka Krzysztofa Grzymka Deputowani byli z Urzędu na Wizyją do Żyta w którym Życie pomienieni z innemi Przedmieszczanami na Górach mieszkańcami szkodę uczynili byli do którego Żyta Wizya Urzędna wychodziła sub y uznali kop Osm. Teraz tedy do tego powtórna wyszła Urzędna Wizya przybrawszy do siebie sąsiadów którzy zgodnemi słowy zeznali że to Żyto iest nad inne Żyta na tymże Staiu naylepsze y żadney szkody nie znać aby miała bydź po pierwszym wypasieniu na którey Wizyi byli Sławetni Mężowie Antoni Petrykowski Grzegorz Pilaszkiewicz Bur. Kra. Jan Morel Maciey Latoszowicz Woyciech Potokowicz Ławnicy Ucciwy Augustyn Piotrowczyk.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Corporis Christi Proxima Anno Dni 1746.
Przed tymże Urzędem Osobiscie stanąwszy Sławetny Maciey Latoszowicz Solennie z wielkim żalem protestował się przeciw Ucciwemu Macieiowi Frudze że on zapomniawszy Boiaźni Bożey y miłości bliźniego Protestanta udał za które udanie niewinną kalumniją był publikowany y do niewinnych kosztów Protestanta przyprowadził Oco iterum atque iterum Protestant protestuie się.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta post Octavam Corporis Christi Proxima Anno Dni 1746.
Przed tymże Urzędem Osobiscie stanąwszy Ucciwy Stanisław Wolak Przedmieszczanin kraśnicki żądał od pomienionego Urzędu o nadanie Grun-""",
        "kwoty_podatki": "2 grzywny (×2)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "92",
        "pagina": "44",
        "data_rok": "1746 (17–21 VI); wzm. 1744",
        "osoby_i_podmioty": "Stanisław Wolak (Uczciwy, Przedmieszczanin kraśnicki); Kazimierz Tokarczyk (Uczciwy, służący pod Znakiem Pancernym); Jadwiga Tokarzówna (z matki Smokówny, aktorka); Jędrzej Jajczyk (pozwany, nabywca); Marcin Jajczyk (pozwany); Antoni Jajczyk (nieboszczyk, 1744); Anna (małżonka Jędrzeja Jajczyka)",
        "kategoria": "Nadanie gruntu / Dekret spadkowy / Intromisja",
        "opis_sprawy": "Nadanie pustej ćwierci Stasicowskiej na Piasku (po K. Tokarczyku służącym pod Znakiem Pancernym) S. Wolakowi; sprawa Jadwigi Tokarzówny (z matki Smokówny) z Jędrzejem i Marcinem Jajczykami o resztę spłaty za ćwierć Smokowską po A. Jajczyku (dekret z 1744 r. na 42 zł, wypłacone 12 zł na podymne i 17 zł 10 gr Jadwidze, nakaz dopłaty 8 zł do sumy 36 zł 20 gr); początek intromisyi ćwierci Smokowskiej na rzecz J. Jajczyka i Anny za 60 zł.",
        "transkrypcja": """44.
tu pustego do siania Zaczyno leżący Pusto Ćwierć Stasicowska na Przedmieściu Piasku do którey Ćwierci iest Sukcessorem dożywotnim Ucciwy Kazimierz Tokarczyk któren Pocztowo służy pod Znakiem Pancernym z którey to ćwierci podatek ginie y wszelkie powinności. Więc temuż pomienionemu Stanisławowi Wolakowi Urząd Oboyny puszcza tę ćwierć do czasu pewnego aby podatki z niey należyte tudzież y powinności tak Dworskie iako y Mieyskie.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Secunda ante Festum Sancti Joannis Baptistae Proxima Anno Dni 1746.
W sprawie y Akcyi między Ucciwą Jadwigą Tokarzówną a z Matki zrodzoną Smokówny na którą przypadła Ćwierć Smokowska według Dekretu ferowanego sub Actu Feria Quinta post Festum Sancti Kiliani Proxima Anno Dni 1744 w którym Dekrecie przyznano y nakazano aby Antoni Jayczyk dał za Ćwierć Smokowską Złotych Czterdzieści dwa z tey racyi że pomieniony Antoni Jayczyk miał pretensyi Złotych Dwanaście które wydał na podymne y na pacholstwa które są przyznane gdyż niestrony Przedmieszczanie trzymaią po dziś dzień w tymże samym podymnym płacili Na którą to ćwierć Smokowską pomieniona Jadwiga Tokarzówna wzięła iuz w tym spłacunku Złotych Siedmnaście y groszy dziesięć. A że zaś pomieniony Antoni Jayczyk którego Pan Bóg zabrał z tego świata deklarował za żywota swego że ią miał w dożywotney przy sobie trzymać którey według powieści teyże Jadwigi Tokarzówny żadney wiwency nie dawano. Sąd tedy referuiąc się do dawnego Dekretu nakazuie aby Złotych Dwadzieścia ośm y groszy 20 oddane teyże Jadwidze Smokównie oddane były y za tę wiwencyą Sąd nakazuie aby Jędrzey y Marcin Jayczykowie dali teyże Jadwidze Złotych ośm po odebraniu tych pieniędzy Zło. Trzydziestu Sześciu y groszy 20 ażeby taż Jadwiga pomienionych Jayczyków do wolney Intromissyi przypuściła. Tey zaś Jadwidze odebrać pomienioną summę od Jayczyków wolno gdzie chcieć lokować y do pewnych rąk oddać.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Tertia ante Festum Sancti Joannis Baptistae Proxima Anno Dni 1746.
Intromissya do Ćwierci Smokowskiey na Przedmieściu Piasku między miedzami z iedney strony Jayczykowską z drugiey strony drugiey Smokowskiey""",
        "kwoty_podatki": "42 zł (1744); 12 zł; 17 zł 10 gr; 28 zł 20 gr + 8 zł = 36 zł 20 gr",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "93",
        "pagina": "44v",
        "data_rok": "1746 (21–27 VI)",
        "osoby_i_podmioty": "Jadwiga Tokarzówna (zbywca); Jędrzej Jajczyk z Anną małżonką (nabywca); Antoni Petrykowski (Burmistrz); Grzegorz Pilaszkiewicz (Burmistrz); Jan Morel (Ławnik); Maciej Latoszowicz (Ławnik); Andrzej Sadłowski (Pisarz); Wojciech Płaza (sługa miejski); Jakub Bielecki (Uczciwy, aktor); Tomasz Rachoń (Uczciwy, pozwany); Mosiek Rzeźnik (Niewierny, aktor); Jędrzejowa Ignatowiczowa [Igraszowiczowa?] (Uczciwa, pozwana); Wawrzyniec Pefsoniak (Uczciwy, pozwany)",
        "kategoria": "Intromisja / Szkoda we młynie / Długi żydowskie",
        "opis_sprawy": "Zakończenie intromisyi ćwierci Smokowskiej za 60 zł; wyrok w sprawie J. Bieleckiego przeciw T. Rachoniowi o świnię zaginioną pod kołem we młynie (4 zł po jarmarku św. Kiliana i podział prosiąt); dwa wyroki dla Niewiernego Mośka Rzeźnika: przeciw Jędrzejowej Ignatowiczowej [Igraszowiczowej?] (3 zł 29 gr i 3 zł za czeladnika) oraz przeciw W. Pefsoniakowi (27 zł) — oba z nakazem więzienia.",
        "transkrypcja": """44v.
którą przedała Ucciwa Jadwiga Tokarzówna Ucciwemu Jędrzeiowi Jayczykowi y Annie Małżonce iego y ich Sukcessorom czasy wiecznemi za Summę Złotych Sześćdziesiąt na którey Intromissyi byli Sławetni Mężowie Antoni Petrykowski Grzegorz Pilaszkiewicz Burmistrze Kraśniccy Jan Morel Maciey Latoszowicz Ławnicy Andrzej Sadłowski Pisarz którzy według Prawa Maydeburskiego po trzy kroć Obwoławszy przez Opatrznego Woyciecha Płazę Sługę mieyskiego pod Zieloną rózgą oddali.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Festum Sancti Joannis Baptistae Proxima Anno Dni 1746.
W sprawie y Akcyi między Ucciwym Jakubem Bieleckim Aktorem A Pozwanym Ucciwym Tomaszem Rachoniem oto ratione świni która pod koło upadła we Młynie y koło ią zagniotło Sąd między Stronami sprawę wyrozumiawszy y Inkwizycyją przesłuchawszy a ponieważ się z Inkwizycyi pokazało że Pozwanego Małżonka wołała po dwa razy chymoś chymoś ani zastąpiła świni aby była nie wpadła pod koło y do tego że nie szukała dziewczyny dać znać tedy Sąd nakazuie Pozwanemu ażeby za tę świnię per medium po Jarmarku Kraśnickim po świętym Kilianie na tymże Zło. Cztery y prosiętami aby się podzielili na drugiey zaś połowie tey świni ma Aktor szkodować.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Secunda ante Festum Sancti Petri Apostoli Proxima Anno Dni 1746.
W sprawie y Akcyi między Niewiernym Mośkiem Rzeźnikiem Aktorem A Pozwaną Ucciwą Jędrzeiową Ignatowiczową [Igraszowiczową?] oto ratione winnych Złotych Trzy y groszy 29 Item taż Pozwana przyrzeczyła za swego Czeladnika Złotych trzy. Sąd między Stronami sprawę wyrozumiawszy nakazuie aby Pozwana poszła do więzienia z którego nie wynidzie póko się nie zaręczy na który czas pomieniony dług Aktorowi nie będzie oddany.
Sub Eodem Actu.
W sprawie y Akcyi między Niewiernym Mośkiem Rzeźnikiem Aktorem A Pozwanym Ucciwym Wawrzyńcem Pefsoniakiem oto winnych Aktorowi Złotych Dwadzieścia Siedm o które dług była decyzyja w Cechu aby był iuz ten dług wypłacony Sąd między Stronami sprawę wyrozumiawszy nakazuie aby poszedł na więzienie za którą z którego nie będzie wypuszczony póko nie będzie dług oddany albo się nie zaręczy na który czas ten pomieniony dług powinien będzie oddać.""",
        "kwoty_podatki": "60 zł; 4 zł; 3 zł 29 gr + 3 zł; 27 zł",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "94",
        "pagina": "45",
        "data_rok": "1746 (1 VII)",
        "osoby_i_podmioty": "Apolonia Mielczyńska [Mirkowska?] (Pani, Organiścina Kościoła Dzierzkowskiego, protestantka); Jan Szubartowski (Uczciwy, brat i plenipotent Apolonii); Piotrowa Potokowiczowa (Sławetna, pozwana); Imć Ksiądz Pleban Dzierzkowski (wzm.); Janowa Jazdzykowa Wdowa (Uczciwa, aktorka); Kazimierz Pilaszkiewicz (Uczciwy, pozwany)",
        "kategoria": "Zniesławienie na rynku / Spór o zasiewy",
        "opis_sprawy": "Protestacja i proces Apolonii Mielczyńskiej Organiściny Dzierzkowskiej (z bratem Janem Szubartowskim) przeciw Sławetnej Piotrowej Potokowiczowej o pomówienie na rynku, że zboże ks. Plebana Dzierzkowskiego jest usypane i małą miarką przedawane (2 grzywny aktorowi, 1 grzywna sądowi, deprekacyja i więzienie); początek sprawy Janowej Jazdzykowej Wdowy z Kazimierzem Pilaszkiewiczem o 3 kawałki żyta na polu pozwanego.",
        "transkrypcja": """45.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta in Vigilia Visitationis Beatissimae Mariae Virginis Proxima Anno Dni 1746.
Przed tymże Urzędem personaliter stanąwszy Pani Apolonia Mielczyńska [Mirkowska?] Organiścina Kościoła Dzierzkowskiego solennie z wielkim żalem protestowała się z Ucciwym Janem Szubartowskim Bratem swym Plenipotentem na mieyscu męża Protestanta w tey sprawie obstawaiącym przeciw Sławetney Piotrowey Potokowiczowey która niewidziawszy by to miała Protestantka czynić ani słyszała iakoby miała usypować Protestantka Zboża IMci Plebana Dzierzkowskiego które na Targ wozi protestantka y to usypane Zboże osobno za swoie przedawać iako taż Piotrowa Potokowiczowa na rynku przed ludźmi powiedziała na rynku na protestantkę ale y na gospodzie toż mówiła że my kupuiemy Zboże u niey IMci Xiędza Plebana a Ona z worów usypuie y Sworow usypuie y swoie przedaie oco iterum atque iterum Protestantka z Bratem swym protestuią się.
Sub Eodem Actu.
W sprawie y Akcyi między Panią Apolonią Mielczyńską Organiściną Kościoła Dzierzkowskiego w tey sprawie od Męża zastępującą z Ucciwym Janem Szubartowskim Aktorem do tey Sprawy od Męża Aktorki upraszanym oto ratione Ćwiartki Żyta które przywiozła Aktorka na targ y Sławetną Piotrową Potokowiczową oto ratione ćwiartka Żyta które przywiozła Aktorka swoie własne y to Żyto obaczywszy Pozwana supponowała że to było usypane z worków Jako się z Inkwizycyi pokazało że Pozwana przed ludźmi mówiła że ten ćwiartek Żyta musi bydź uszczerbiony gdyžem ia miała półkorca Żyta małą miarą y strącam na nim. Sąd między Stronami sprawę wyrozumiawszy nakazuie Pozwaney aby za to złe porozumienie y przed ludźmi publikowanie ma dać Pozwana Aktorce za koszta y omieszkanie Grzywien dwie y deprekacyją solenną aby się Pozwana godnemi ludźmi Aktorce uczyniła Sądowi Grzywnę iednę y Więzienie dobrowolne aby zasiadła z którego schodzić nie ma póko Aktorka Grzywien nie odda tak Aktorce iako y Sądowi a po wyjściu z więzienia aby deprekacyją uczyniła. Pozwaney się zaś daie wolne prawo ieżeli wie ktoby pierwey mówił przeciw Aktorce ze strony tego żyta.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwą Janową Jazdzykową Wdową Aktorką A Pozwanym Ucciwym Kazimierzem Pilaszkiewiczem oto ratione Żyta kawałków trzech które Aktorka zasiała swym Żytem na polu Pozwanego.""",
        "kwoty_podatki": "2 grzywny; 1 grzywna",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "95",
        "pagina": "45v",
        "data_rok": "1746 (1–11 VII)",
        "osoby_i_podmioty": "Janowa Jazdzykowa Wdowa (Uczciwa, aktorka); Kazimierz Pilaszkiewicz (Uczciwy, pozwany); Lubczyk [chłopczyk?] (wzm.); Imć Ksiądz Józef Pałkowski (Kaznodzieja Kościoła Kraśnickiego, aktor); Maciej Fruga (Uczciwy, pozwany); Maciej Skrzypek (Sławetny, mieszczanin urzędowski, manifestant) z Zofią małżonką; Maryanna Kiliankowa (Uczciwa, obwiniona)",
        "kategoria": "Spór o zasiewy / Należności kościelne / Obraza",
        "opis_sprawy": "Zakończenie sprawy Janowej Jazdzykowej z K. Pilaszkiewiczem (zwrot 3,5 zł za czapkę i buty przed zbiorem żyta); sprawa ks. Kaznodziei Józefa Pałkowskiego z M. Frugą o 3 zł za Mszę Św., pożyczoną czapkę i 2 talary bite od ślubu; manifestacja mieszczanina urzędowskiego M. Skrzypka z żoną Zofią przeciw M. Kiliankowej o wyzwiska.",
        "transkrypcja": """45v.
których kawałków między sobą umówili się na czynsz na to in Vim Czynszu dała Pozwanemu wołów do orania. Sąd między Stronami sprawę wyrozumiawszy nakazuie Pozwanemu ażeby nie bronił Aktorce tego Żyta zbierać Aktorka też ma oddać według umowy oddać czynsz. A że zaś ma Pozwany pretensyją do Aktorki że dał Lubczykowi [chłopczykowi?] mcowi czapkę za złotych dwa y buty za złotych półtoraczka których zeznał pod summieniem iako nie odbierał tak czapki tak butów ani na to od Lubczyka nic nie wziął. Więc Sąd nakazuie ażeby Aktorka oddała za tęż rzecz półtora złotego [półczwarta złotego] nim Żyto zwiezie z pola aby uspokoiła Pozwanego y wreszcie czynsze.
Sub Eodem Actu.
W sprawie y Akcyi między IMcią Xiędzem Pałkowskim [Ł.S. Kaznodzieią Kościoła Kraśnickiego] Aktorem A Pozwanym Ucciwym Macieiem Frugą oto ratione złotych trzech za Mszę Świętą o Czapkę którą pożyczanym sposobem wziął Pozwany item od ślubu Talarów bitych dwóch które to Złotych trzy Pozwany przyznaie y czapkę od ślubu zaś Pozwany powiada że mi IMć Xiądz Kaznodzieia darował na co ma mieć świadectwo. Sąd między Stronami sprawę wyrozumiawszy nakazuie Pozwanemu aby od aktu dzisieyszego za tydzień oddał Pozwany Złotych trzy y czapkę taką iaka była wtenczas kiedy pożyczał Od Ślubu zaś nie ma że Sąd tey mocy aby przymusił IMci Xiędza Aktora ażeby tym co Sąd nakaże kontentował się. Więc nakazuie Pozwanemu ażeby dobrowolnie zgodził Pozwany z IMcią Xiędzem Aktorem.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Secunda ante Festum Sanctae Margarithae V. et M. Proxima Anno Dni 1746.
Przed tymże Urzędem Osobiscie stanąwszy Sławetny Maciey Skrzypek mieszczanin Urzędowski y z Zofią Małżonką swoią Solennie z wielkim żalem Manifestowali się przeciw Ucciwey Maryannie Kiliankowey która zapomniawszy boiaźni Bożey y miłości bliźniego Manifestantkę słowy nieucciwemi bez dania żadney Okazyi zbeształa temi słowy publikuiąc idź sobie moia Pani czy cię tu diabli przynieśli y niewidziałam cię Manifestantka ią lepiey prosiła stróny który by iey chłopiec wziął mówiąc nie Bóg mnie skarał tym biegunem.""",
        "kwoty_podatki": "2 zł + 1,5 zł (półczwarta zł); 3 zł; 2 talary bite",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "96",
        "pagina": "46",
        "data_rok": "1746 (11–18 VII)",
        "osoby_i_podmioty": "Maciej Skrzypek z Zofią małżonką; Maryanna Kiliankowa; Imć Pan Kazimierz Modrzycki (Towarzysz, Plenipotent Imć Pana Kapitana, aktor); Imć Pan Kapitan (wzm.); Grzegorz Jazdzyk z żoną (pozwany); Pocztowy Imć Pana Kapitana (wzm.); Pan Strzygowski z małżonką (wzm.); Jan Tokarczyk (Uczciwy, manifestant); Jakub Młynarz Grzebienny (Uczciwy, obwiniony)",
        "kategoria": "Spór o pastwiska / Czary / Pobicie we młynie",
        "opis_sprawy": "Zakończenie manifestacji M. Skrzypka; potrójny wyrok przeciw Grzegorzowi Jazdzykowi i jego żonie w sprawie wniesionej przez Imć Pana Kazimierza Modrzyckiego (Towarzysza i Plenipotenta Imć Pana Kapitana): za pasienie wołów na łąkach wydzielonych dla Ich Mościów, za znieważenie pocztowego oraz za posądzenie żony Pana Strzygowskiego o czary pod płotem; początek manifestacji Jana Tokarczyka przeciw Jakubowi Młynarzowi Grzebiennemu.",
        "transkrypcja": """46.
Manifestantka zaszła do Komory a Ona rzekła czego mi będziesz zaglądała ty drabko czego mi będziesz zaglądała radź do świniego chlewa y innemi słowy nieucciwemi beształa co słyszało ludzi wiele o co załowanie y desztanie [?].
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Sanctae Margarithae Proxima Anno Dni 1746.
W sprawie y Akcyi wniesioney przez IM. Pana Kazimierza Modrzyckiego Towarzysza do tey sprawy za Plenipotenta od Wielmożnego IMci Pana Kapitana destynowanego ratione Ucciwego Grzegorza Jazdzyka który wiedząc dobrze o tym że iest W. IMci Pana Kommissarza y Dobrodzieia ażeby nikt z Przedmieszczan nie ważył się paść na tych łąkach które są wydzielone dla Ich Mościów a ponieważ pokazało się że pomieniony Grzegorz Jazdzyk ważył się tam kazać woły paść gdyż nie on sam pasł ale Żona iego. Więc za tę pań [winę] ma siedzieć dzień wieży. Od tegoż IMci pomienionego za Plenipotenta destynowanego druga rekwizycyja zaszła na tegoż Grzegorza Jazdzyka iż na tychże łąkach na spotkaniu zkaszły się z Pocztowym Imci Pana Kapitana mówiąc te słowa do pomienionego Pocztowego a ty czegoś ty godzien za wczoraysze iadę cię w tę duszę to cię diabli wezmą co sobie w oczy przy Sądzie wymówili za które słowa ma więzienia dzień za który siedzieć y temuż Pocztowemu grzywnę iednę aby Sądowi drugie Grzywnę a po ty z którego nie wynidzie póko nie uspokoi Borowego y Sąd. W sprawie zaś trzeciey przez Pana Strzygowskiego przeciw temuż Jazdzykowi wniesioney ratione Czarostwa iż Małżonka pomienionego Pana Strzygowskiego łupić pod płot wylazła czego był nie powinien tenże Jazdzyk ani Żona iego uważać gdyż w tym żadnego Czarostwa nie masz y nie powinna była Żona tegoż Jazdzyka Małżonkę Pana Strzygowskiego publikować słowy nieucciwemi ani paszponować rudziusz [?] y kurwowo zadawać. Więc za to publikowanie czego by ią nie można dokazywać y nie podobna gdyż to iest wszystko pokrył Pan Strzygowski ma z więzienia tenże Jazdzyk dzień siedzieć y stronie grzywnę iednę aby dał y Sądowi grzywnę iednę a po wyjściu z więzienia ma Pana Strzygowskiego y Małżonkę iego godnemi ludźmi przeprosić.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Secunda ante Festum Sanctae Mariae Magdalenae Proxima Anno Dni 1746.
Przed tymże Urzędem Osobiscie stanąwszy Jan Tokarczyk Solennie Manifestował.""",
        "kwoty_podatki": "1 grzywna (×4); 3 dni więzienia",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "97",
        "pagina": "46v",
        "data_rok": "1746 (17–23 VII)",
        "osoby_i_podmioty": "Jan Tokarczyk (Uczciwy, manifestant); Jakub Młynarz Grzebienny (Uczciwy, obwiniony); Mikołaj Nowaczek (Uczciwy, obwiniony); Jędrzej Rymarczyk (Uczciwy, obwiniony); Syn Kazimierzowej Sławiczkowej [Sławizkowey?] Wdowy (obwiniony); Icek Jarosławski (Starozakonny, Starszy Synagogi Kraśnickiej, instancyonujący); Łukasz Załęski (Szlachetnie Urodzony Imć Pan, świadek); Strzygowski (Pan, świadek); Antoni Okoń (obwiniony); Stary Okoń [Mikołaj Okoń] (obwiniony); Antoni Dudek (obwiniony); Pachołek Skarbowy (poszkodowany)",
        "kategoria": "Pobicie we młynie / Dekret delegacki (niedziela) / Bójka z pachołkiem skarbowym",
        "opis_sprawy": "Dokończenie manifestacji J. Tokarczyka przeciw J. Młynarzowi Grzebiennemu o pobicie w młynie; wyrok za pracę w niedzielę 17 VII 1746 r. wbrew dekretowi delegackiemu (M. Nowaczek, J. Rymarczyk, syn K. Sławiczkowej Wdowy — po funcie wosku do kaplicy Różańcowej, 1 grzywna, 1 dzień więzienia) z przypomnieniem obowiązku posiadania drabin i kadzi przez Żydów; zeznania Szlachetnego Ł. Załęskiego i P. Strzygowskiego na instancyję Icka Jarosławskiego o pobiciu pachołka skarbowego przez Okoniów i A. Dudka.",
        "transkrypcja": """46v.
wał się przeciw Ucciwemu Jakubowi Młynarzowi Grzebiennemu który zapomniawszy boiaźni Bożey y miłości bliźniego Manifestantowi rękę suchymi razami pobił poślady których razów na prawey ręce pokazał trzy sinych y krwią zaszłych tenże Manifestant powiadał że mi dwa razy dał kijem w biodra y w głowę pięściami obił które bicie we Młynie widziała Żydówka iako także sama zeznała że niewinnie pobił gdyż zepsuto y pszenica się pod pud [?] sypała y prosiła aby iey ci chłopcy naładowali to tylko poczęli ładować aż zaraz Młynarz przyszedł y zaraz począł bić.
Sub Eodem Actu.
Aponieważ Sąd Dekretował Urząd przeszły Sądem Delegackim iako Dekret opiewa któren przeczytawszy kazali obwołać na publicznym mieyscu w Dzień Niedzielny który był 17 Lipca 1746 Roku ażeby mieli Panowie Żydzi przy Domach swoich drabiny Kadzi na wodę ciągli y ażeby Chleba nie piekli w święta katolickie ani gorzałek nie kurzyli także y Przedmieszczanie ażeby się nie ważyli w święta robić żadney roboty a że pokazało się że w tęż Niedzielę robili iako to Ucciwy Mikołaj Nowaczek Jędrzey Rymarczyk Synowi Kazimierzowey Sławiczkowey [Sławizkowey?] Wdowy. Więc Urząd oboyny zabiegając aby się Obraza Pana Boga nie działa takowym tym pomienionym naznacza pań [winę] aby każdy z Osoby swoiey dał funt Wosku do Kaplice Nayświętszey Różańcowey Sądowi po grzywnie iedney y Więzienia dzień aby siedział.
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Die Sabbathi post Festum Sanctae Mariae Magdalenae Proxima Anno Domini Millesimo Septingentesimo Quadragesimo Sexto.
Na Instancyją Starozakonnego Icka Jarosławskiego Starszego Kraśnickiego wysłuchana iest Inkwizycyja którey Inkwizycyi iest tenor takowy
1mus Testis Szlachetnie Urodzony IMć Pan Łukasz Załęski y z Panem Strzygowskim zeznali iż Okoniowie bracia wadzili się z sobą y bili się w tym pachołek idący na ziemi na ten hałas z daleka bierze y rzekł te słowa do nich niechaycież nie się bo poydziecie do maszki w tym Antoni Okoń przypadłszy do pachołka y rzekł kiepie co ci do tego swoia rzecz pilnował arendarskiego Interessu wziąwszy sukienkę na ramię też słowo mówiąc do niego dał mu policzek Antoni zaś Dudek przyskoчиwszy wziął go za czuprynę y o ziemię uderzył w tym rozerwali chłopi iako ich rozerwali wypychali pachołka za drzwi mówiąc twoia rzecz do Żyda Stary Okoń z tyłu przybiegłszy nogą go kopnął y pięścią za plecy uderzył Ten pachołek mówił te słowa za co wy mnie po-""",
        "kwoty_podatki": "1 funt wosku; 1 grzywna; 1 dzień więzienia (×3)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "98",
        "pagina": "47",
        "data_rok": "1746 (23 VII)",
        "osoby_i_podmioty": "Łukasz Załęski (świadek); Pan Strzygowski (świadek); Icek Jarosławski (Starozakonny, Starszy Synagogi Kraśnickiej, aktor); Pachołek Skarbowy (poszkodowany); Mikołaj Okoń (Sławetny, pozwany); Antoni Okoń (pozwany); Jan Okoń (pozwany); Antoni Dudek (pozwany); Franciszek Panczyk (pozwany); W. Imć Pan Blumberg (Marszałek Sądów Komisarskich Państwa Zamoyskiego)",
        "kategoria": "Bójka z pachołkiem skarbowym / Apelacja do Marszałka Sądów Komisarskich",
        "opis_sprawy": "Dokończenie zeznań o pobiciu pachołka skarbowego (wybita ręka z ramienia) oraz wyrok w sprawie Starszego Synagogi Icka Jarosławskiego przeciw Mikołajowi, Antoniemu i Janowi Okoniom, Antoniemu Dudkowi oraz Franciszkowi Panczykowi (kary grzywien, więzienie, przeprosiny Starszych Synagogi; sprawa obrazy odesłana do cechu; apelacja pozwanych do Marszałka Sądów Komisarskich Blumberga).",
        "transkrypcja": """47.
niecieracie [?], Antoni Okoń powtórnie przybiegłszy dał pachołkowi w gębę iak przedtem Okoń uderzył tak zaraz Antoni Dudek wziął za czuprynę y o ziemię uderzył y na ziemi pięściami bił w tym wpadł Franciszek Panczyk do Izby tegoż Dudka odepchnął od pachołka y pachołka zwiódł z ziemie tedy pachołek stoiąc oparłszy się o stół plecami a Antoni Okoń rzekł do pachołka aby dał w gębę Panczykowi niewiele myśląc dał w gębę Panczykowi a Panczyk temuż pachołkowi nazad oddał po tym się rzucili na niego wszyscy y między sobą bili iako to Okoń Stary y synowie iego Panczyk y Dudek.
Sub Eodem Actu.
W sprawie y Akcyi między Starozakonnym Ickiem Jarosławskim Starszym Synagogi Kraśnickiej Aktorem w sprawie obstawaiącym o pobicie Pachołka Skarbowego A Pozwanemi Sławetnymi Mikołaiem Okoniem Antonim Janem Okoniami Antonim Dudkiem y Franciszkiem Panczykiem któren to pachołek będąc pod pitym spał a ci pozwani policzkowali za włosy włóczyli y o ziemię bili iako się w Inkwizycyi pokazało że wypychając pachołka z Izby Mikołay Okoń nogą kopnął y za plecy pięścią uderzył z którego bicia pachołek na wszystkie członki utyskuie a osobliwie na rękę mówiąc że w ramieniu wybita gdyż nią ruszyć ani podnieść nie może. Sąd między Stronami sprawę wyrozumiawszy nakazuie aby primario za postpozycyją Skarbu Pańskiego że się ważyli poniewierać Pachołka Skarbowego y barką na nim że po ziemi walali za to maią dać każdy z Osoby wyiąwszy Panczyka po grzywien dwie Pachołkowi za cierpliwość ma dać Mikołay Okoń Grzywien trzy Sądowi Grzywnę iednę Antoni Okoń Grzywien trzy Sądowi Grzywien dwie Jan Okoń Grzywien dwie Sądowi grzywnę iednę Antoni Dudek Grzywien pięć Sądowi grzywien dwie A że zaś Franciszek Panczyk był wziął policzek od pachołka ale za rozkazem Antoniego Okonia a nie był cierpliwym aby był się na niego żalił ale zaraz na odwrót oddał pachołkowi za to ma dać Sądowi grzywnę iednę po przeczytanym Dekrecie maią iść na więzienie z którego nie będą wypuszczeni póko według Dekretu zadosyć nie uczynią A po wyjściu z więzienia maią przeprosić tak Pachołka iako y Starszych Synagogi tuteyszey. A że zaś żalił się pomieniony Icek Jarosławski na Antoniego Dudka że publice na rynku konfundował więc tę sprawę Sąd odsyła do Cechu ażeby za tę publikę według schyłku braterskiego sądzony był. Tym Dekretem Pozwani nie kontentowali się appellowali do W. IMci Pana Blumberga Marszałka Sądów Kommissarskich Państwa Zamoyskiego.""",
        "kwoty_podatki": "2 grzywny (×4); 3+1 grz. (M. Okoń); 3+2 grz. (A. Okoń); 2+1 grz. (J. Okoń); 5+2 grz. (A. Dudek); 1 grz. (F. Panczyk)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "99",
        "pagina": "47v",
        "data_rok": "1746 (27 VII)",
        "osoby_i_podmioty": "Maciej Fruga (Uczciwy, manifestant); Antoni Tokarczyk (Uczciwy, pozwany); Andrzej Sadłowski (Sławetny, Pisarz Miejski, aktor); Marcin Kępa (Uczciwy, pozwany); Grzegorz Grymuza (pasierb Marcina Kępy, wagabunda); Franciszek Panczyk (Uczciwy)",
        "kategoria": "Kontumacja / Kradzież zboża / Jastka szewska",
        "opis_sprawy": "Manifestacja M. Frugi przeciw A. Tokarczykowi o niestawienie po dwóch pozwach (2 grzywny i 1 dzień więzienia); wyrok w sprawie Pisarza Miejskiego A. Sadłowskiego przeciw M. Kępie o 20 snopów skradzionego żyta przez jego pasierba Grzegorza Grymuzę (F. Panczyk ma wypłacić 5 zł z 20 zł ceny jastki szewskiej kupionej od Grymuzy, a o 15 zł inni wierzyciele mają okazać dokumenty).",
        "transkrypcja": """47v.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta post Festum Sanctae Annae Proxima Anno Dni 1746.
Przed tymże Urzędem personaliter stanąwszy Ucciwy Maciey Fruga solennie Manifestował się przeciw Ucciwemu Antoniemu Tokarczykowi iż On będąc dwiema pozwami od Manifestanta przypozwany za któremi nie dostąpił do Sprawy ergo ad Instantiam Manifestantis Contumax in Cuius Contumacia nunc decernitur poena duas Marcarum per medium parti et Judicio y Więzienia aby dzień siedział.
Sub Eodem Actu.
W sprawie y Akcyi między Sławetnym Andrzeiem Sadłowskim Pisarzem Mieyskim Aktorem Sprawy A Pozwanym Ucciwym Marcinem Kępą ratione podkradzenia Żyta w Snopach iako się z Inkwizycyi pokazało że Grzegorz Grymuza Pasierb pozwanego przywiózł do Stodoły Pozwanego y tam go złożył którego to Żyta według zeznania że było Dwadzieścia Snopów z czego się Pozwany iustifikował y pod Juramentem chciał wykonać y z Żoną swoją iako o tym Życie nie wiedzieli kiedy go ich Pasierb przywiózł y kiedy go omłócił to nie wiedzieli a że zaś tenże Pasierb ich iest Vagabunda persona y tym się bawi że kędy nie położy to weźmie a żadney inney Possessyi tu w Kraśniku nie ma tylko iednę Jastkę Szewską za którą się zgodził z Ucciwym Franciszkiem Panczykiem za Złotych Dwadzieścia. Zaczyn Sąd nasz Oboyny między Stronami sprawę wyrozumiawszy takową Decyzyją czyniemy y Dekretem naszym nakazujemy ażeby lubo Aktor pretenduie Żyta półkorca za te Dwadzieścia Snopów Żyta skradzionego iednak unikając Obrazy Pana Boga ninieyszym Dekretem nakazuiemy ażeby Ucciwy Franciszek Panczyk z tey Jastki którą stargował od Grzegorza Grymuzy dał Aktorowi Andrzeiowi Sadłowskiemu od Aktu dzisieyszego za Tydzień Zło. Pięć a że y o Złotych pietnaście maią inni pretensye na teyże Jastce więc ci maią dokumenta swoie innego czasu w Sądzie pokazać a uznawszy Sąd że będą słuszne o czym Sąd nastąpi.""",
        "kwoty_podatki": "2 grzywny; 20 zł (jastka szewska: 5 zł + 15 zł)",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": "100",
        "pagina": "48",
        "data_rok": "1746 (27–29 VII)",
        "osoby_i_podmioty": "Antoni Szulciński (Uczciwy, manifestant); Michał Grymuza (Sławetny, Starszy Cechmistrz Kunsztu Szewskiego); Franciszek Panczyk (Sławetny, Młodszy Cechmistrz Kunsztu Szewskiego); Jakub Gorayski (Niewierny Rzeźnik, aktor); Pawłowa Wiatrkowa Wdowa (Uczciwa, pozwana); Jan Charazoniak (wzm.); Bartosz Decyk (nieboszczyk, wzm.); Imć Pan Komisarz (wzm.); Pan Stankiewicz (Wójt, wzm.); Maciej Fruga (Uczciwy, aktor); Antoni Tokarczyk (Sławetny, pozwany); Jakub Troyczak (nieboszczyk, testament)",
        "kategoria": "Manifestacja cechowa / Dług gruntowy / Testament",
        "opis_sprawy": "Manifestacja A. Szulcińskiego przeciw cechmistrzom szewskim M. Grymuzie i F. Panczykowi o wykluczenie ze stołowego braterstwa; sprawa Niewiernego J. Gorayskiego Rzeźnika przeciw Pawłowej Wiatrkowej Wdowie o 85 zł długu na gruntach Charazoniakowskich (wzmianki o B. Decyku, dokumentach z Turowa, elekcyi przed Komisarzem i wójcie Stankiewiczu — dylacyja 4 niedziele); początek sprawy M. Frugi przeciw A. Tokarczykowi o 20 zł z testamentu J. Troyczaka.",
        "transkrypcja": """48.
Sub Eodem Actu.
Przed Urzędem personaliter stanąwszy Ucciwy Antoni Szulciński Solennie z wielkim żalem Manifestował się przeciw Sławetnym Michałowi Grymuzie Franciszkowi Panczykowi Starszemu y Młodszemu Cechmistrzom Kunsztu Szewskiego że Manifestant będąc Bratem Stołowym tylko co odszedł z Cechu do Chałupy swoiey y to z opowiedzią Panów Cechmistrzów y wszystkich Braci nie maiąc żadney racyi do zrucenia z stołowego Braterstwa Manifestanta gdyż w niczym notowany ledwo odszedł zaraz na iego Mieyscu innego obrali oco iterum atque iterum Manifestant Manifestuie się.
Actum Crasnicii Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta post Festum Sanctae Annae Proxima Anno Domini 1746.
W sprawie y Akcyi między Niewiernym Jakubem Gorayskim Rzeźnikiem Aktorem sprawy A Pozwaną Ucciwą Pawłową Wiatrkową Wdową oto ratione długu którego sobie Aktor pretenduie ośmdziesiąt Złotych pięć którego zaciągnął Jan Charazoniak u Oyca Aktorowego na którego to długu nie chce mieć Aktor na Gruntach Charazoniakowskich na którym Gruncie to iest na Nowey Peli [Woli?] pobudowała się Pozwana y powiada że Urzędnie spłaciła Bartoszowi Decykowi y na to kupienie iey dney [?] tewary ma bydź zapisany Zapis w Aktach Mieyskich któren miała Pozwana per Extractum wyiąć ale ten Zapis dała do podawania IMci Panu Kommissarzowi teraz niedawno Elekcyą tu w Mieście czyniącemu. Także y Aktor żadnych dokumentów przed Sądem nie pokazał na takowy dług tym się wymawiając żem iż przywiózł był dokument z Turowa od Charazoniaków na dług przyznany którym prezentował za Woytostwa Pana Stankiewicza któren ma bydź móy dokument w Aktach zapisany. Sąd między Stronami sprawę wyrozumiawszy a ponieważ Obudwie Strony tak Aktorowa iako y Pozwana żadnych do terminów przed Sąd dla informacyi nie pokazali Zaczyn Sąd w tey sprawie daie dylacyją do Czterech Niedziel od Aktu dzisieyszego nakazuie obiema Stronom aby w tych Niedzielach o swe dokumenta do Sprawy na przyszłą Kadencyją starali się a po wyjściu Czterech Niedziel aby z temi dokumentami do Sądu stawali.
Sub Eodem Actu.
W sprawie y Akcyi między Ucciwym Macieiem Frugą Aktorem A Pozwanym Sławetnym Antonim Tokarczykiem oto ratione Złotych Dwadzieścia które są Testamentem zapisane od Nieboszczyka Jakuba Troyczaka.""",
        "kwoty_podatki": "85 zł; 20 zł (testament)",
        "link_swa": SWA_LINK
    }
]

all_records = part3_records + part4_records
with open("/home/ubuntu/workspace/Gen/main_data_j32_part4.json", "w", encoding="utf-8") as f:
    json.dump(all_records, f, ensure_ascii=False, indent=2)

print(f"Zapisano /home/ubuntu/workspace/Gen/main_data_j32_part4.json: {len(all_records)} rekordów (skany 1-{len(all_records)}).")
