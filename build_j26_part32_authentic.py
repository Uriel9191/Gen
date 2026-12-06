import json

with open("/home/ubuntu/workspace/Gen/main_data_j26_part31.json", "r", encoding="utf-8") as f:
    data = json.load(f)

assert len(data) == 775, f"Oczekiwano 775 skanów, jest {len(data)}"

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990198"

new_records = [
    {
        "nr_skanu": "776",
        "pagina": "fol. 380v",
        "data_rok": "1737",
        "osoby_i_podmioty": "[Adamowa Poskowiczowa / Adamową Poskowiczową Aktorką], [Jan Fissier / Janem Fissierem Kotlarzem], [Jan Skrzypek / Pracowitego Jana Skrzypka ze Wsi Rzeczyce Xięzey]",
        "kategoria": "Proces o czary",
        "opis_sprawy": "Dokończenie dekretu w sprawie Adamowej Poskowiczowej przeciw kotlarzowi Janowi Fissierowi o zadanie czarostwa; skazanie Jana Skrzypka z Rzeczycy Księżej na 4 funty wosku do zakrystii i kaplicy Różańcowej oraz zakład 10 grzywien z więzieniem.",
        "kwoty_i_podatki": "4 funty wosku (2 funty do zakrystii, 2 funty do kaplicy Różańcowej); zakład 10 grzywien i więzienie",
        "transkrypcja": (
            "miał Aktorkę czarostwo zadawac. Pozwany zas chciał poprzysiądz\n"
            "iakom słyszał od Jana Skrzypka ze nie kto inny uczarował tey\n"
            "że krowę tylko ona Sąd między Stronami Sprawy wyrozumiawszy\n"
            "poniewasz się\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Sławetną Adamową Poskowiczową Aktor\n"
            "ką a Pozwanym Janem Fissierem Kotlarzem ato ratione zada\n"
            "nia Czarostwa Aktorke Które zadanić pozwany miał zezna\n"
            "ć albo z Pracowitego Jana Skrzypka ze Wsi Rzeczyce Xięzey\n"
            "iako się z Inkwizycyi pokazało ze pomieniony Jan Skrzypek\n"
            "mowił do pozwanego ktory się przed nim Zalił ze Krowa iego\n"
            "chuda y mleka dawac niechce atenże Skrzypek mowił do\n"
            "pozwanego aby Aktorkę albo [iego] prosił aby mu Odcyniła albo\n"
            "ze iey kim przestał y więcey Słow mowił na też Aktorkę a\n"
            "zaparł się y prawie przysiągł iakom niemowił po ktory przy\n"
            "siędze lepszy się dokument na niego pokazał iako mu mo\n"
            "wił y sam się do niektorych Słow przyznał a przedtym się\n"
            "ich zapierał Sąd między Stronami Sprawy wyrozumiawszy\n"
            "nakazuie aby pracowity Jan Skrzypek dał za tę Winę Wosku\n"
            "fontow Cztery dwa fonty do Zakrystyi drugie dwa fonty Wo\n"
            "sku do Kaplice Rozancowey iż On niemieiąc żadnego do\n"
            "kumcntu na Aktorkę aby Czarowac umiała a kazał iey przed\n"
            "ludźmi aby odczyniła krowę Aktorkę aby ten że Skrzypek prze\n"
            "prosił Oraz pozwany aby iey z swą Małzonką przeprosili y sądo\n"
            "wi pozwana Strona aby Grzywnę iedną dała Vadia zas\n"
            "między Stronami zakłada się inquantum by ktora Strona\n"
            "Stronie Okazyą dac miała albo wywoływac na siebie ta strona\n"
            "ma dac Grzywien 10 per medium parti et Judicio y więzienia\n"
            "za kłodkę siedziec Koszta zas Aktorka iakie kolwiek\n"
            "będzie miała o ktore ma upraszac Wielmoznego IMci Proboszcza\n"
            "aby ich nakazał Janowi Skrzypkowi gdyż On do wszystkich\n"
            "kłotni przyprowadził"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "777",
        "pagina": "fol. 381r",
        "data_rok": "1737",
        "osoby_i_podmioty": "[Berek Moszkowicz / Berkiem Moskowiczem], [Kazimierz Barankowicz / Kazimirzem Barankowiczem], [Andrzej Rymarz Piotrowczyk / Andrzeiem Rymar Augustynowym Piotrowczykiem], [Andrzej Rymarczyk / Andrzeiem Rymarczykiem], [Sebastyan Kozaczek / Sebastyanem Kozaczkiem]",
        "kategoria": "Dekret / Proces o szkodę",
        "opis_sprawy": "Dekret w sprawie Berka Moszkowicza przeciw Kazimierzowi Barankowiczowi o 2 poduszki, rębki, chustkę i rękawice oraz 8 zł długu; początek procesu Andrzeja Rymarza Piotrowczyka przeciw Andrzejowi Rymarczykowi i Sebastyanowi Kozaczkowi o złamanie nogi klaczy pod Pniewem.",
        "kwoty_i_podatki": "8 zł (dług); 1 zł 15 gr + 15 gr (koszty i zwrot dla pozwanego); grzywna dworowi i bruskowie",
        "transkrypcja": (
            "Actum Crasnicii Coram Officio Consulari Feria Sexta\n"
            "post Festum Sancti Valentini Martyris Proxima 1737mo Anno\n"
            "W sprawie y Akcyi między Starozakonnym Berkiem Moskowiczem Aktorem\n"
            "a Pozwanym Ucciwym Kazimirzem Barankowiczem ato ratione pograbie\n"
            "nia Aktora bez żadnego Sądu co pozwany Według protestacyi Akto\n"
            "rowey wziął poduszek dwie a dwoch rąbkow Chustki y rękawic nie\n"
            "przyznaie ze tylko wziął dwie poduszki a rąbkow ani Chustki y ręka\n"
            "wic niebyło Ktore pograbienie z tey racyi ze pozwany Aktorowi po\n"
            "zyczył Złotych Osmin na to Złotych Osm odebrał pozwany Złotych\n"
            "szesc bez groszy Osmiu Szelągow item Aktor roznemi Czasy wydał na\n"
            "trunck Złoty ieden co sobie pozwany kazał kupowac y gotowych pienią\n"
            "dzy gr 15 coby uczyniło to Aktor oddał pozwanemu Złotych siedm gr\n"
            "gr 15 Sąd między Stronami Sprawy wyrozumiawszy uwazaiąc ze\n"
            "Aktor pozwanego do niewinnych kosztow przyprowadził y konfuzyi\n"
            "za ktora Konfuzyą aby Aktora przeprosił y Dworowi Bruzkowie\n"
            "aby dał Grzywnę zato ze się nieskarzył iako się nalezy na Żyda\n"
            "we Dworze zalec a swą wolą pograbił Rąbki zas Chustkę y rękawi\n"
            "ce ma pozwany uderzyc się w piersi przed Krucifixem iako tych rąb\n"
            "kow niebrał ani ich widział Aktor zas ma eo instanti Oddac\n"
            "pozwanemu Złoty ieden groszy 15 do Złotych Osmiu a drugie gr 15 co\n"
            "konia brał y trzymał usiadac do drugiego dnia odebrawszy pozwany Zło\n"
            "ty tenże Aktorowi naznacza aby poduszki Oddał Aktorowi\n"
            "Actum Crasnicii Coram Officio Consulari Feria Tertia\n"
            "ante Festum Sancti Mathiae Apostoli Proxima 1737mo\n"
            "W sprawie y Akcyi między Ucciwym Andrzeiem Rymar Augustynowym\n"
            "Piotrowczykiem Aktorem a Pozwanemi Ucciwemi Andrzeiem\n"
            "Rymarczykiem y Sebastyanem Kozaczkiem ato ratione Okaleczenia\n"
            "Aktorowey klaczy ktorą dał Aktor Pozwanym pod Pniewo na\n"
            "Koscioł ktorą to klacz ma nogę złamaną pod biodrą Cizas pozwa\n"
            "ni wymawiaią się ze ony tey klaczy ani bili ani okaliczyli Sąd mię\n"
            "dzy Stronami Sprawy wyrozumiawszy nakazuie pozwanym aby kla\n"
            "czę wzięli do siebie aby mieli Opatrznosc dobrą koło niey aby iey mogli"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "778",
        "pagina": "fol. 381v",
        "data_rok": "1737",
        "osoby_i_podmioty": "[Andrzej Rymarz Piotrowczyk / Aktorowi], [Andrzej Rymarczyk / Andrzey Rymarczyk], [Sebastyan Kozaczek / Sebastyan Kozaczek], [Saul Wigdorowicz / Saulem Wigdorowiczem], [Wojciech Tokarczyk / Woyciechem Tokarczykiem], [Walenty Tokarczyk / Walentey Tokarczyk], [Stanisław Myśliwiec / Stanisław Mysliwiec], [Marcin Zdyb / Marcinem Zdybem], [Józef Zdyb / Jozefem Zdybem], [Bartosz Zdyb / Bartoszowi Bratu Swemu]",
        "kategoria": "Dekret / Długi / Spadki",
        "opis_sprawy": "Dokończenie dekretu o okaleczonej klaczy (Rymarczyk i Kozaczek winni 11 zł); sprawa Saula Wigdorowicza z Wojciechem Tokarczykiem o dług brata Walentego Tokarczyka (24 zł 9 gr, spłatę przejmuje szwagier Stanisław Myśliwiec za użytkowanie połowy niwki); początek procesu Marcina Zdyba z bratem Józefem Zdybem o 11 zł.",
        "kwoty_i_podatki": "10 zł 20 gr / 4 zł 10 gr + 6 zł 10 gr / 11 zł (za klacz); 9 zł 29 gr 1 szel. + 14 zł 10 gr = 24 zł 9 gr (dług Tokarczyka); 11 zł (sprawa Zdybów)",
        "transkrypcja": (
            "wykurrowac a wykurrowawszy aby iey Oddali Aktorowi a bron Boze inquan\n"
            "tum by ta klacza zdechła maią pozwani dac Aktorowi Złotych\n"
            "dziesięc y groszy 20 to iest ma dać Andrzey Rymarczyk Złotych cztery\n"
            "y groszy 10 a Sebastyan Kozaczek ma dać Złotych szesc y groszy 10\n"
            "za to powinien będzie Sebastyan Kozaczek więtszą częsc dac ze u\n"
            "Jezuie niechciały ciągnąc ani dotow Swych niechciał zaprzec trzeciey\n"
            "Częsci zas ma Aktor szkodowac to iest na Złotych piąciu y groszy\n"
            "20 Te zas Złotych 11 maią pozwani Oddac Aktorowi w przecią\n"
            "inquantum tey szkapy niewykurruią aby sobie mógł na to mieysce\n"
            "taką szkapę kupic Aktor dołożywszy\n"
            "Actum Crasnicii Coram Officio Consulari\n"
            "Feria Quarta ante Festum Sancti Mathiae\n"
            "Apostoli Proxima [1736 / 1737?] Anno\n"
            "W sprawie y Akcyi między Starozakonnym Saulem Wigdorowiczem Obywatelem\n"
            "Krasnickim a Pozwanym Woyciechem Tokarczykiem ato ratione Muy\n"
            "rozonemi Czasy nabranego Złotych 9 y groszy 29 szeląg 1 Ktory to dług\n"
            "ciągnął był Brat rodzony pozwanego Nieboszczyk Walentey Tokarczyk Także po\n"
            "zwany ma swego Własnego długu co nabrał na pogrzeb brata swego Wa\n"
            "lentego Złotych 14 y groszy 10 Co uczyni Wszystkiego długu Złotych\n"
            "24 gr 9 Ten dług wyzey Wymieniony przy Sądzie podiął się wypła\n"
            "cac Ucciwy Stanisław Mysliwiec Szwagier pozwanego Aktorowi\n"
            "wi Złotych 9 y groszy 29 iako y Szwagrowi swemu Złotych 14 y gr 10\n"
            "W ktorey Summie Wyrazoney Sąd puszcza nieboszczykowską dziewaterę polo\n"
            "wicznej rybitwowstey ktorey połowę pola dotąd ma zażywać poki\n"
            "Summa wyzey wyrażona Oddana niebędzie Ten zas dług Akto\n"
            "rowi deklarował odwieść furami otrawić co y Aktor nato przystał\n"
            "że mu deklarował w furach potrącać połowę za co się między Sobą\n"
            "uredznią\n"
            "Actum Crasnicii Coram Officio Consulari Feria\n"
            "Sexta ante Festum Sancti Mathiae Proxima 1737mo\n"
            "W sprawie y Akcyi między Ucciwym Marcinem Zdybem Aktorem a Pozwa\n"
            "nym Ucciwym Jozefem Zdybem ato ratione Złotych 11 ktore się\n"
            "Aktorowi należą z placunku Według Komplanacyi na którą ktorą\n"
            "mężow zasiadało Sub Actu Feria Quarta post Festum Solennis Resu\n"
            "rrectionis Christi Anno Domini 1734 Co iuz pozwany Według teyże\n"
            "Komplanacyi Oddał iednę Część Bartoszowi Bratu Swemu Złotych 11"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "779",
        "pagina": "fol. 382r",
        "data_rok": "1737",
        "osoby_i_podmioty": "[Bartosz Zdyb / Bartosz Zdyb], [Saul Wigdorowicz / Saulowi Wigdorowiczowi], [Marcin Zdyb / Marcinowi bratu swemu], [Józef Zdyb / pozwanemu], [Michał Hrywniak / Pracowity Michał Hrywniak Furman], [Lejbuś Ajzykowicz / Leybusia Ayzykowicza], [Lejbowa Szapsowa / Niewierną Leową Szapszycą], [Jan Kępka / Janem Kępką], [Sebastyan Bartoszek / Nieboszczyka Sebastyan Bartoszek]",
        "kategoria": "Dekret / Kwitacja / Długi",
        "opis_sprawy": "Dokończenie dekretu Marcina i Józefa Zdybów; kwitacja furmana Michała Hrywniaka dla Lejbusia Ajzykowicza z przysięgi w sprawie szkody na czerwone złote i talara bitego; początek procesu Lejbowej Szapsowej z Janem Kępką o 23 zł długu i kożuch po Sebastyanie Bartoszku.",
        "kwoty_i_podatki": "11 zł (sprawa Zdybów); Czerwony Złoty i Talar bity (szkoda Hrywniaka); 23 zł / 21 zł / 6 zł (pretensja Szapsowej i Kępki)",
        "transkrypcja": (
            "a tę iedenaście Oddał Bartosz Zdyb Saulowi Wigdorowiczowi na dług\n"
            "nabrali Wszyscy trzy bracia na pogrzeb Nieboszczyka Oyca swego Sąd\n"
            "między Stronami Sprawy wyrozumiawszy przychylaiąc się do komplanacyi\n"
            "komplanacyi y uwagi ludzkiey iako iuz Oddał iednemu bratu Częsc\n"
            "iego tak y teraz aby także Oddał drugą Częsc Złotych 11 Aktorowi\n"
            "to iest Marcinowi bratu swemu albo ten dług przeiął nasie co Saulowi\n"
            "winni aby niemiał Saulowie żadnego interessu do Marcina Zdyba\n"
            "Actum Crasnicii Coram Officio Consulari\n"
            "Feria Secunda post Festum Sancti Mathiae\n"
            "Apostoli Proximo 1737mo Anno\n"
            "Niżey na podpisie Wyrazony Ia Pracowity Michał Hrywniak\n"
            "Furman iz mnie szkoda potkała w Koniu Czerwonych Złotych\n"
            "y Talera bitego ktore mi nocuiąc wyięto u Leybusia Ayzy\n"
            "kowicza Ktoregom do Sądu wezwał y nakazano mu aby sa\n"
            "mo wtory z słusznym Gospodarzem przysiągł ktorych ia\n"
            "Juramentu według roty w Saxonie Opisaney słuchałem kto\n"
            "ry przysięgli iako ani Samże on ani Zona iego ani Syn\n"
            "iego ani żaden z domowych podejrzanych Leybusiowych Na\n"
            "co dla lepszey wagi y wiary dania Swą ręką Własną iako\n"
            "pisac nieumieiący kładę Znak Krzyża Swiętego iako\n"
            "niemam żadney pretensyi do niego anim się niepowinien\n"
            "o tę zgubę upominać ani nikt z moich krewnych ani\n"
            "Kollegow moich Michał Hrywniak X\n"
            "Actum Crasnicii Coram Officio Consulari\n"
            "Jurato Crasnicensi Feria Quarta post Fe\n"
            "stum Sancti Mathiae Apostoli 1737mo Anno\n"
            "W sprawie y Akcyi między Niewierną Leową Szapszycą Aktorką a Pozwa\n"
            "nym Ucciwym Janem Kępką ato ratione długu Aktorczynego\n"
            "u Pozwanego Złotych 23 a pozwany nieprzyznaie tylko Złotych\n"
            "21 Pozwany ma pretensyą do Aktorki o Kozuch ktory dał\n"
            "Aktorce Nieboszczyk Sebastyan Bartoszek w ciąży a Aktorka"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "780",
        "pagina": "fol. 382v",
        "data_rok": "1737",
        "osoby_i_podmioty": "[Lejbowa Szapsowa / Aktorką], [Jan Kępka / pozwany], [Sebastyan Bartoszek / Nieboszczyka Bartoszka], [Szapsa Lewkowicz / Szapsą Lewkowiczem], [Berek / Berkiem Szwagrem], [Wojciech Leś / Nieboszczykowi Woyciechowi Lesiowi], [Saul / Saulowey], [Piotrek / Piotrkowi Zydowi], [Cyruliczka / Cyruliczce]",
        "kategoria": "Dekret / Taksa majątku",
        "opis_sprawy": "Dokończenie dekretu Lejbowej Szapsowej z Janem Kępką (18 zł w trzech ratach i przysięga na rodał w bożnicy co do kożucha wartego 10 zł); sprawa Szapsy Lewkowicza i jego szwagra Berka o rozliczenie długów i taksę koni, wozu i sukmany po nieboszczyku Wojciechu Lesiu.",
        "kwoty_i_podatki": "18 zł w 3 ratach po 6 zł + 10 zł za kożuch (Kępka); 30 zł (szkapa Lesia), 6 zł, 5 zł (Szapsa), 3 zł 10 gr (Saulowa), 2 zł 17 gr (Piotrek), 2 zł 16 gr (Cyruliczka); taksy: sukmana 6 zł, klacz 22 zł, koń 10 zł",
        "transkrypcja": (
            "na tego Kozucha neguie ze mi Kozucha niedał Za ktory kozuch\n"
            "pozwany pretenduie sobie Złotych szesc Sąd między Stronami\n"
            "mi Sprawy wyrozumiawszy naprzod z tych Dwadziescia Złotych\n"
            "y iednego wytrąca Złotych 4 Sprzecznych zas Złotych dwa\n"
            "rozrywa na puł aby iako Aktorka tako pozwany bez Obrazy Bo\n"
            "zey w tak małey Kwocie nieprzysięgali Co się należy Aktorce\n"
            "długu Złotych 18 Ktore Sąd nakazuie aby pozwany ratami\n"
            "trzema po Złotych szesc Oddawał to iest pierwsza rata na Srodopos\n"
            "tą druga rata na Swięty Serwacy 3tia rata na Wniebowzięcie N.\n"
            "Swiętszey Panny Mariey przy Ostatniey racie zas inquantum by\n"
            "Aktorka upierała o Kozuch ze się przy niey niezostał ani go\n"
            "brała od Nieboszczyka Bartoszka to się ma odprzysiądz w Bo\n"
            "znicy na Rodale według roty w Saxonie Opisanej po ktorey przy\n"
            "siędze ma Oddac przy Ostatniey racie Złotych 10 po uspokoie\n"
            "nie wyzey wyrażoney kwocie Aktorka aby bez żadney rura\n"
            "cyi y Prawnych Terminow Zastaw ktory ma u siebie wydała pozwa\n"
            "nemu Koszta Prawne aby pozwany wrocił Aktorce\n"
            "Actum Crasnicii Coram Officio Consula\n"
            "ri Feria Sexta ante Dominicam Invocavit\n"
            "Proxima 1737mo Anno\n"
            "W sprawie y Akcyi między Starozakonnemi Szapsą Lewkowiczem\n"
            "y Berkiem Szwagrem Spciowym Aktorami ktorych\n"
            "Aktorowie kupili byli szkapę Nieboszczykowi Woyciechowi\n"
            "Lesiowi za ktorą dali Złotych 30 item pomieniony Bo\n"
            "dat za tegoż Lesia co był przyręczył za Wymiar pułkorca\n"
            "grochu swemu Zł. 6 tenże Berek dał na buty Złotych 5\n"
            "ktore buty wziął do siebie Tenże Nieboszczyk Les zosta\n"
            "winien Szapsywi Zł. 5 Saulowey Zł. 3 gr 10 Piotrowi\n"
            "Zydowi Zł. 2 gr 17 Cyruliczce Zł. 2 gr 16 Na ktore dłu\n"
            "gi zostało Koni para z Waśkiem y pułkoszkiem wozem y\n"
            "poslednią Sukmaną Siwą ktorą otaxowano Złotych 6 Klacz\n"
            "zrebna Zł. 22 Kon otaxowany Zł. 10 Woz otaxo"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "781",
        "pagina": "fol. 383r",
        "data_rok": "1737",
        "osoby_i_podmioty": "[Szapsa Lewkowicz / Szapsa], [Berek / z Berkiem], [Wojciech Leś / Nieboszczyka Wisia], [Saulowa / Saulowey], [Piotrek / Piotrkowi], [Cyruliczka / Cyruliczke], [Jan Garczyński / Jan Garczynski], [Szłoma Słomowicz / Szłoma Słomowicz], [Jakub / Jakubowi Młynarzowi Grzebiennemu]",
        "kategoria": "Dekret / Protestacja",
        "opis_sprawy": "Dokończenie dekretu w sprawie majątku i długów nieboszczyka Wojciecha Lesia (konie za 32 zł dla Szapsy i Berka, spłaty dla Saulowej, Piotrka i Cyruliczki przez Jana Garczyńskiego); protestacja Szłomy Słomowicza w imieniu arendarzy przeciw młynarzowi grzebiennemu Jakubowi o przyniesienie wrzeciona i paprzycy; początek ugody przy administratorze Macieju Kamińskim.",
        "kwoty_i_podatki": "4 zł (taksa wozu), 32 zł (para koni); 2 zł 20 gr (Saulowej), 2 zł (Piotrkowi)",
        "transkrypcja": (
            "wano Zł. 4 Sąd wyrozumiawszy Aktorow sprawę przeciw tym\n"
            "ktorym został Nieboszczyk winien co ich Sąd temi rzeczami dzie\n"
            "li naprzod aby Szapsa z Berkiem wzięli Koni parę w Złotych 32\n"
            "Woz y Sukmanę z ktorego Wozu y Sukmany aby Oddali długu\n"
            "Saulowey Zł. 2 gr 20 Piotrkowi Zł. 2 Cyruliczke zas\n"
            "ma uspokoic w iey długu Jan Garczynski\n"
            "Actum Crasnicii Coram Officio Consulari Jurato\n"
            "Crasnicensi Feria Quarta post Dominicam Invo\n"
            "cavit Proxima 1737mo Anno\n"
            "Przed tenże Urząd personaliter Stanąwszy Starozakonny Szło\n"
            "ma Słomowicz Solenną uczynił Protestacyą imieniem Aren\n"
            "darzow Krasnickich przeciw Jakubowi Młynarzowi Grzebienne\n"
            "mu ktory przyniosł w Dzien Wtorkowy przed tym Aktem do\n"
            "Arendarzow Wrzeciono y paprzycę z tą mową do Arenda\n"
            "rzow aby Arendarze wiedzieli o Młynie ktorzy Arenda\n"
            "rze Dzis Dnia Odesłali też Wrzeciono y paprzycę aby\n"
            "iako przed tym mełł tako y teraz aby żadney szkody\n"
            "nie było iako we Młynie tako y Skarbowi Ciż zas Aren\n"
            "darze y protestans imieniem Ich z tym się Odzywaią y pro\n"
            "testuią się ze my nie nalegamy na Młynarza aby nam\n"
            "pewną kwotę dał ze Młyna ale to Odkładamy do By\n"
            "tnosci Wielmoznego IMci Pana Kommissarza do rozsąd\n"
            "ku Jego aby tym Czasem Skarb Panski nieginął Oco\n"
            "y powtore tenże protestans protestował się\n"
            "Actum Crasnicii Coram Officio Consulari Jurato\n"
            "Crasnicensi Feria Quinta post Dominicam\n"
            "Invocavit Proxima 1737 Anno\n"
            "Przy bytnosci IMci Pana Macieia Kaminskiego Administra\n"
            "tora Klucza Krasnickiego tudziesz przy Urzędzie Radzie\n"
            "ckim Stała się Ugoda między Starozakonnemi Opcią y Spó\n"
            "łą Arendarzami Krasnickiemi iedną a między Ucci\n"
            "wym Jakubem Młynarzem Grzebiennym ktory przyobie"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "782",
        "pagina": "fol. 383v",
        "data_rok": "1737",
        "osoby_i_podmioty": "[Jakub / Młynarz], [Maciej Kamiński / Administratora], [Stanisław Wolaczek / Stanisław Wolaczek], [Jan Garczyński / Jana Garczynskiego], [Michał Grzęda / Nieboszczyk Michał Grzęda], [Sebastyan Bartoszek / Nieboszczykowi Sebastyanowi Bartoszkowi], [Janowa Garczyńska / Janowa Garczynska], [Benedykt Strzałkowski / Benedyktem Strzałkowskim], [Stanisław Myśliwiec / Stanisławem Mysliwcem]",
        "kategoria": "Ugoda / Długi / Handel",
        "opis_sprawy": "Dokończenie ugody arendarzy z młynarzem grzebiennym (8 korcy 2 ćwierci rocznie wymiaru chlebowego); sprawa Stanisława Wolaczka z małżonką przeciw Janowi Garczyńskiemu i małżonce o 5 zł długu (2 zł do spłaty po św. Franciszku); początek rozliczenia spółki handlowej w Opolu między Benedyktem Strzałkowskim a Stanisławem Myśliwcem (453 zł i prowizje żydowskie).",
        "kwoty_i_podatki": "8 korcy 2 ćwierci (wymiar roczny); 5 zł -> 3 zł przepadło, 2 zł do oddania (Wolaczek vs Garczyński); 453 zł, 104 zł, 69 zł 10 gr, 832 zł 3 gr (spółka opolska)",
        "transkrypcja": (
            "cał dac Wymiaru Chlebowego od Dnia którego da Bog do\n"
            "czekać Swiętego Jana Chrzciciela w Roku Ninieyszym 1737\n"
            "tym pomienionym Arendarzom korcy Osm cwierci dwie\n"
            "na ktore korcy Osm cwierci dwie Arendarze przystali y do\n"
            "kontentowali się ktory to Wymiar bez żadney kłotni powinien\n"
            "będzie Oddawac co Miesiąc Częsc iedną\n"
            "Sub Eodem Actu\n"
            "Przed tenże Urząd Radziecki przypozwał Ucciwy Stanisław\n"
            "Wolaczek z Małzonką Swoią Ucciwego Jana Garczynskiego\n"
            "y Małzonkę iego o Złotych pięc ktore pozyczył Nieboszczyk\n"
            "Michał Grzęda Nieboszczykowi Sebastyanowi Bartoszkowi\n"
            "Ktore Złotych pięc przyznała Janowa Garczynska ze iey\n"
            "mąż pierwszy zaciągnął był Co teraz Złotych trzy ciż\n"
            "Wolaczkowie Małzonkowie priscipili a Złotych dwa maią\n"
            "Oddac ciż Garczyńscy Małzonkowie da Bog doczekac\n"
            "nowego nazaiutrz po Swiętym Franciszku bez żadney\n"
            "kłotni y Prawa\n"
            "Actum Crasnicii Coram Officio Consulari Jurato\n"
            "Crasnicensi Feria Sexta post Dominicam Invoca\n"
            "vit Proxima 1737mo Anno\n"
            "W sprawie y Akcyi między Sławetnym Benedyktem Strzałkowskim\n"
            "Aktorem Sprawy a Pozwanym Ucciwym Stanisławem Mysliwcem\n"
            "ato ratione Handlu z Sobą na ktory Handel zaciągnęli pie\n"
            "niędzy z Opola Złotych 453 Od ktorych pieniędzy\n"
            "według rachunku Wydał pozwany prowizyi Żydowskiey za\n"
            "Niedziel 12 Złotych 104 Aktor zas temu neguie żem\n"
            "był niepowinien płacic tylko za Niedziel Osm Za któ\n"
            "re niedziel Osm należałoby się prowizyi Zł. 69 gr 10 Za\n"
            "zas Towar co z soba przyprowadzili y Skonmi y z wozem\n"
            "Według porachunku uczyni Złotych 832 gr 3 Co sku\n"
            "purowawszy brane pieniądze y z prowizyą za Niedziel"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "783",
        "pagina": "fol. 384r",
        "data_rok": "1737",
        "osoby_i_podmioty": "[Benedykt Strzałkowski / Aktorem], [Stanisław Myśliwiec / pozwanego], [Szymon Marszałek / Sławetny Szymon Marszałek Burmistrz Krasnicki], [Małgorzata Frankiewiczówna / Małgorzatą de gente Frankiewiczowną Małzonką Swoią], [Szymon Szankiewicz / Sławetnemu Szymonowi Szankiewiczowi], [Maryanna Piaseczanka / Maryannie de gente Piaseczonce]",
        "kategoria": "Dekret / Sprzedaż gruntu",
        "opis_sprawy": "Dokończenie dekretu Benedykta Strzałkowskiego i Stanisława Myśliwca w sprawie handlu opolskiego (857 zł 3 gr, prowizja 86 zł 20 gr za 10 niedziel, 3 zł od pozwanego dla aktora i umorzenie pretensji); początek sprzedaży zagonów 8 niwki Buczyńskiej przez burmistrza Szymona Marszałka i Małgorzatę Frankiewiczównę Szymonowi Szankiewiczowi i Maryannie Piaseczance.",
        "kwoty_i_podatki": "857 zł 3 gr (rachunek); 86 zł 20 gr (prowizja za 10 niedziel); 17 zł 9 gr (niedobór); 3 zł (dla aktora)",
        "transkrypcja": (
            "12 facit Złotych 857 / 3 Sąd między Stronami Sprawy wy\n"
            "rozumiawszy y ich expensa porachowawszy widząc ze pozwany\n"
            "nad to Wydał nad Zarobek ich chociaz Sąd odcina dwie\n"
            "Niedziel ze tylko za Niedziel 10 przysądza pozwanemu ze\n"
            "On sam za te niedziel 10 powinien płacic za ktore dwie nie\n"
            "dziel rząda Sąd prowizyi od 104 odcinaiąc ktorey prowizyi nale\n"
            "zy się Zł. 86 / 20 Co ieszcze niedostaie pozwanemu Zło\n"
            "17 / 9 Jednak maąc w tym rozsądek ze Aktor bidował\n"
            "przez Niedziel Osm y prawie się przez to w niwecz Obrocił\n"
            "a do tego ze przy żadney mierze niebył Aktor lubo w kupnie\n"
            "y pieniędzy przy sobie nienosił co bez Krzywdy Aktorowey\n"
            "niemogło byc ale bez Obrazy Pana Boga Sąd nakazuie\n"
            "aby pozwany dał Aktorowi Złotych trzy y Worki aby\n"
            "mu Oddał pretensye zas ktore mieli do siebie w tym\n"
            "Handlu te Wszystkie Sąd umarza y aby się Spolnie prze\n"
            "prosili a iezeli zas co nie iest dopłacono Żydom lub do Sum\n"
            "my albo prowizyi do ktorego dopłacenia Aktor niena\n"
            "leży ale pozwany powinien Wszystko uspokoic\n"
            "Actum Crasnicii Coram Officio Consulari Jurato\n"
            "Crasnicensi Feria Quarta ante Dominicam\n"
            "Oculi Quadragesimalem Proxima 1737mo Anno\n"
            "Przed tenże Urząd Radziecki personaliter Stanąwszy Sławetny\n"
            "Szymon Marszałek Burmistrz Krasnicki wespół z Małgorzatą\n"
            "de gente Frankiewiczowną Małzonką Swoią Oboie Zdrowi\n"
            "na Ciele y Umysle nieprzymuszeni ani żadnym błędem\n"
            "uwiedzeni iawnie iasnie y dobrowolnie zeznali y wyra\n"
            "zliwemi Słowy wyznali Iz Oni z swey Niwki Własney\n"
            "Buczynskiey po Rodzicach ich naturalnym Sposobem nalezącey upra\n"
            "zali Zagonow ośm po sliwinię y bez ciągnącej się według\n"
            "dwoygi Stai leżącey wedle Miedzy Niwki Piaseckiego"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "784",
        "pagina": "fol. 384v",
        "data_rok": "1737",
        "osoby_i_podmioty": "[Szymon Marszałek / Szymonowi], [Szymon Szankiewicz / Sławetnemu Szymonowi Szankiewiczowi], [Maryanna Piaseczanka / Maryannie de gente Piaseczonce Małzonce Jego], [Wojciech Wilczyński / Woyciechem Wilczynskim], [Antoni Wilczyński / Antonim Wilczynskim Bratem rodzonym], [Jan Fijałkowicz / Jan Fijałkowicz]",
        "kategoria": "Sprzedaż gruntu / Spadki / Zastaw",
        "opis_sprawy": "Dokończenie sprzedaży zagonów niwki Buczyńskiej Szymonowi Szankiewiczowi i Maryannie z Piaseczków za 24 zł; dylacja w sprawie działowej Wojciecha Wilczyńskiego przeciw bratu Antoniemu Wilczyńskiemu; zeznanie Jana Fijałkowicza o trzymaniu w zastawie niwki Piaseckiej (między Buczyńską a Kępińską) za 60 zł odrobionych przez ojca i niego samego.",
        "kwoty_i_podatki": "24 zł (cena zagonów niwki Buczyńskiej); 60 zł (zastaw niwki Piaseckiej)",
        "transkrypcja": (
            "z drugiey Strony teyże Niwki Buczynskiey Sławetnemu Szymo\n"
            "nowi Szankiewiczowi y Maryannie de gente Piaseczonce Mał\n"
            "zonce Jego y ich Sukcessorom Czasy Wiecznemi za Summę\n"
            "Złotych Polskich Dwadziescia y Cztery sprzedali daro\n"
            "li y wiecznemi Czasy rezygnowali\n"
            "Actum Crasnicii Coram Officio Consulari Jurato\n"
            "Crasnicensi Feria Quinta ante Dominicam\n"
            "Oculi Proxima 1737mo Anno\n"
            "W sprawie y Akcyi między Ucciwym Woyciechem Wilczynskim\n"
            "Aktorem a Pozwanym Antonim Wilczynskim Bratem\n"
            "rodzonym Aktorowym ato ratione podziału pozostałych\n"
            "tako Gruntow iako y innych rzeczy ktorzy żadney gotowosci\n"
            "niemieli aby się Sąd mogł informować w czym ich dział\n"
            "zaczym Sąd Stronom Obiema daie dyllacyi do dnia iu\n"
            "trzeyszego aby sobie Strony wzięli ludzi ktorzy aby te rze\n"
            "czy Wszystkie zwazyli ktore się zostały tudziesz aby so\n"
            "bie wydali pozwy na dzien iutrzeyszy bratu y Siostrze\n"
            "aby Oni przy tym podziale byli Strony zas aby bez Po\n"
            "zwu Stawali pod temi Terminami na dzien iutrzeyszy\n"
            "Sub Eodem Actu\n"
            "Przed tenże Urząd Radziecki przysięgły Krasnicki personaliter\n"
            "Stanąwszy Ucciwy Jan Fijałkowicz Zdrowy będąc na Ciele\n"
            "y Umysle nieprzymuszony ani żadnym błędem Uwiedzio\n"
            "ny ale iasnie iawnie dobrowolnie zeznał y Wyrazliwemi Sło\n"
            "wy wyznał Iz ten trzymaiąc Niwkę nazwaną Piasecką\n"
            "lezącą między Miedzami z iedney Niwki Buczynskiey z dru\n"
            "giey Strony Niwki Kępinskiey w Zastawie w Złotych\n"
            "60 Ktorą Summę Ociec Nieboszczyk Odrabiał y po Smierci\n"
            "Oyca Swego ten że pomieniony Jan Fijałkowicz do Ostat\n"
            "ka Odrobił Ktorą to pomienioną Niwkę trzymał przez"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "785",
        "pagina": "fol. 385r",
        "data_rok": "1728",
        "osoby_i_podmioty": "[Kasper Frankiewicz / Kasper Frankiewicz], [Wawrzyniec Pilaszkiewicz / Wawrzyniec Pilaszkiewicz], [Adam Wilczyński / Adam Wilczynski], [Maciej Rurzyński / Maciey Rurzynski], [Andrzej Sadowski / Andrzey Sadowski], [Jan Ślusarczyk / Jana Slusarczyka Woznego Miey.], [Dominik Młynarski / Dominikowi Młynarskiemu], [Maryanna / Maryannie Małzonkom]",
        "kategoria": "Nadanie gruntu",
        "opis_sprawy": "Wszyta karta z 1728 r.: nadanie przez urząd złożony (burmistrz Kasper Frankiewicz, wójt Wawrzyniec Pilaszkiewicz, Adam Wilczyński, Maciej Rurzyński, Andrzej Sadowski in defectu pisarza, woźny Jan Ślusarczyk) opuszczonego ogródka Osietkowski za furtką ku stokom i łaźni żydowskiej Dominikowi Młynarskiemu i żonie Maryannie z intromisją.",
        "kwoty_i_podatki": "brak (nadanie pustego gruntu)",
        "transkrypcja": (
            "Actum Crasnicii Coram Officio Composito Jurato Crasni.\n"
            "Feria 6ta ante Festum Sanctorum Filippi et Jacobi Apostolorum\n"
            "1728 Anno\n"
            "Będąc Ogrodek pusty za furtką ku Stokom y Łazni Zydowskiey\n"
            "nazwany Osietkowski do ktorego Ogrodka żadnego Sukcessora\n"
            "niebyło Więc maiąc to Urząd in Commissis aby nadać kawałek\n"
            "Grunta takowemu ktory się pobudowac chce ad swego kawałka rzą\n"
            "du Zaczym tenże kawałek z Intromissyą Odwołaną po trzy kroć\n"
            "my Starsi Mężowie Kasper Frankiewicz Wuyt Wawrzyniec Pilas\n"
            "zkiewicz Adam Wilczynski Maciey Rurzynski B.K. Andrzey\n"
            "Sadowski in defectu Pisarza, Deputat Ray. Sąd. Tryb. Oddali\n"
            "przez Opatrznego Jana Slusarczyka Woznego Miey. Ucciwemu\n"
            "Dominikowi Młynarskiemu y Maryannie Małzonkom y Ich\n"
            "Sukcessorom Czasy Wiecznemi"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "786",
        "pagina": "fol. 386r",
        "data_rok": "1729",
        "osoby_i_podmioty": "[Wojciech Koza / Ucciwego Woyciecha Kozy], [Szymon Kwiatek / Szymonem Kwiatkiem], [Paweł Kwiatek / Pawłem Kwiatkiem], [Stanisław Kwiatek / Nieboszczyku Stan. Kwiatku], [Szymon Młynarczyk / Ucciwy Szymon Młynarczyk], [Mikołaj Biegaj / Ucciwy Mikołay Biegay], [Tomasz Kępka / Ucciwy Tomasz Kępka], [Łukasz Wójcik / Ucciwy Łukasz Woycik], [Stanisław Dębski / Ucciwy Stanisław Dębski Woyt Zarzecki]",
        "kategoria": "Inkwizycja / Spadki",
        "opis_sprawy": "Wszyta karta z listopada 1729 r.: inkwizycja Wojciecha Kozy przeciw Szymonowi i Pawłowi Kwiatkom o sukcesję po zmarłym Stanisławie Kwiatku (zeznania Szymona Młynarczyka, Mikołaja Biegaja, Tomasza Kępki, Łukasza Wójcika i wójta zarzeckiego Stanisława Dębskiego).",
        "kwoty_i_podatki": "brak (wzmianki o wołach, klaczy, żelazach, statkach, wianie, antpendium i tabernakulum)",
        "transkrypcja": (
            "[Ac]tum Coram Officio Composito Cras. Feria 6ta ante Festum\n"
            "[S.] Catharinae Virginis et Martiris proxima Anno 1729.\n"
            "Inquisitia Ucciwego Woyciecha Kozy przeciw Ucciwym Szymonowi y Pawło[wi]\n"
            "Kwiatkom ato ratione Sukcessyi pozostałey po N. Stan. Kwiatku bracie ich\n"
            "1mus Testis Ucciwy Szymon Młynarczyk Sub Juramento hec formalia recognovit Iżem to [wiedział]\n"
            "zostało po Nieboszczyku Stan: Kwiatku zostało Wołow parę klacza zazrebiaiąca [się]\n"
            "Obronę y bydła żadnego tego niemam co zostało także zbożaniewiem co zostało ale\n"
            "tam niewiem tylko iedną stodołę nawałoną Żyta nieniałki Także Sprzęty jak[ie]\n"
            "niemam bom tam niebywał u Czeladniku, Statki miał do Folwarku były a zaś\n"
            "Domowych niewiem Także o pianiądzach niewiem czy tam zostały słyszałem tylko że\n"
            "słyszał za chleb z dawna pokładł Nieboszczyk Kwiatek ktory ich w dany był w nich [?]\n"
            "pieniądzey ale niewiem kto tam podniósł będąc za swadkowaniem okazyi Dni\n"
            "czest. zeznały też iż także wziął pieniędzy tego niewiem wiele po tym kupiono\n"
            "do Kościoła do Bractwa antepedium y tabernaculum, Zas ratione odchodzenia\n"
            "od Nieboszki na pierwszym czasie czy tam chodził czy nie wiedział także o obiecany[m]\n"
            "tego niepamiętam ale temi czasy przed śmiercią nic słyszałem czy był Brat\n"
            "2dus Testis Ucciwy Mikołay Biegay Sub Juramento Similia recognovit\n"
            "3tius Testis Ucciwy Tomasz Kępka Sub Juramento Similia recognovit\n"
            "4tus Testis Ucciwy Łukasz Woycik hec formalia Similia recognovit\n"
            "5tus Testis Ucciwy Stanisław Dębski Woyt Zarzecki Sub Juramento hec formalia\n"
            "recognovit Iż ia byłem proszony od Woyciecha Kozy na temu Sołtysowi\n"
            "do Małzonki Jego w poselstwie z tymi słowy abym się dowiedział od niey\n"
            "za co ona sobie ma męża swego czy za gospodarza czyli za parobka albo in\n"
            "nego sługę, Ona nato odpowiedziała izem dobrego za niego nieprzyjmawała\n"
            "odeysc iako Parobka albo sługę ale za Męża przysięgliśmy sobie oboje\n"
            "wiec co wozdy był y co iest od tego go nieodłączam Zbieraj Oyczyzny przyjdą\n"
            "żniwa to zbieramy to mnie niebronię A poczobyś to robił Ludzie Sprawni\n"
            "ichez bym radnie przeżyła to też powiedziała mi y stanisławowi Zalesie\n"
            "przed tobą przepadł i klacza spłaciłam Kazał sobie jeszcze dac dałam com"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "787",
        "pagina": "fol. 386v",
        "data_rok": "1729",
        "osoby_i_podmioty": "[Stanisław Dębski / 5tus Testis], [Szymon Kwiatek / Szymonem], [Paweł Kwiatek / Pawłem Kwiatkami], [Wojciech Koza / Woyciecha Kozy], [Stanisław Kwiatek / Nieboszczyku Stanisławie Kwiatku], [Zofia Jardzikówna / Zofiej Jardzice], [Józef Jardzik / Jozef Jardzik]",
        "kategoria": "Dekret / Spadki",
        "opis_sprawy": "Dokończenie zeznań Stanisława Dębskiego oraz dekret w sprawie Szymona i Pawła Kwiatków przeciw Wojciechowi Kozie o sukcesję po nieboszczyku Stanisławie Kwiatku i Zofii Jardzikównie (woły, klacz, świnie, gęsi, statki polowe i domowe, 18 zł długu pogrzebowego, grzywny i podatki).",
        "kwoty_i_podatki": "18 zł (dług na pogrzeb i obiad)",
        "transkrypcja": (
            "miała ieszcze kaza chciał iam brodno miała. Lecz bom niepisał on mnie powo\n"
            "zągłową y podobnie kregow narwał bo mnie boty chcieli się gorzien sąsiad\n"
            "miał o nas swoiey sukcessyi po Nieboszczyku Kwiatku tego mniemie\n"
            "wiadom bom ia od nich daleki sąsiad\n"
            "Sub Eodem Actu\n"
            "W sprawie dylacyi toczącej się między Ucciwemi Szymonem y Pawłem Kwia\n"
            "tkami Aktorami, A pozwanym Ucciwym Woyciechem Kozą ato ratione suk\n"
            "cessyi pozostałey po Nieboszczyku Stanisławie Kwiatku y Zofiej Jardzi\n"
            "kownie Małzonce primi Voti Nieboszczyka Stan: Kwiatka 2di Vero Voti Woycie\n"
            "cha Kozy iż około Wołow pary Klacze zazrebieniem Krow bydła młodego\n"
            "y innego Zboza pieniędzy Sprzet Statkow Polnych y Domowych Swini Pozwa\n"
            "ny nato odpowiedział Wołow para iest, Klacza iest bez zrebienia Krow dwie ia\n"
            "łowek mniejszych dwie, Swini troie Stara iedna małych dwoie Gęsi 4 ale na\n"
            "chłopca Jedzienia Jardzika z tych dwoig a dwie się zostaią Statkow Polnych\n"
            "Pług radło Woz Sama kłotka bez żelaza żelazo było w tych kłotkach Mosiężnych\n"
            "Pieniądzy żadney niebyło tylko kilka groszy oddał Jozef Jardzik Statki domowe\n"
            "Zas dwie Koszule bez przykrywadeł Tok wienny koryto pięć kapustnych dzie\n"
            "zek dwie Skrzynia iedna Koszałek małych dwie Siekiera iedna Swider śrubo\n"
            "wany ieden długow zostało się za życia Nieboszki Małzonki na pogrzeb\n"
            "Nieboszki nałożyłem się tak na pogrzeb y Na obiad Zł 18 Zboza zas co miał\n"
            "było w komorze małzonki bez puł roku Sąd ninieyszy Sprawę między Stro\n"
            "nami przesłuchawszy one Skontynowawszy Poniewasz się pokazało z Inquizycyi\n"
            "Wołow parę Klaczą ze zrebieniem iako poprzyjęto przyznał tylko srebrania niemasz\n"
            "Krowy bydła Pełną Krowę a Polnego to pozwany przyznał Woz z żelazem skrojnych\n"
            "z rzeką Stodoły pieniędzy Inquizycyi niemasz Koni 3 Statki iak Polne iak\n"
            "domowe Put faski roli y z Budynkiem Sąd nakazuie aby Poz\n"
            "wany Puł faski roli z Budynkiem do Sądowego Pana podatku\n"
            "płacic od S Jana ma się to wrocić Aktorom z tą kondycyą aby Aktorowie dla\n"
            "li dodatki Statki Polne inbia kolwiek to te się maią zostać na gruncie Statki\n"
            "Domowe ktorzy tymi maią się Aktorowie z Pozwanym ugodzić Szable Bydło\n"
            "świnie Sprzęty zboże ktora pozwany ma z tego długu płacić na podatki"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "788",
        "pagina": "fol. 387r",
        "data_rok": "1729",
        "osoby_i_podmioty": "[Łukasz Wójcik / N. Luck Woycik], [Mikołaj Kawka / Kawkom obiema Braci y Mikołaiowi Gzymkowi], [Wojciech Kawka / Kawkom], [Mikołaj Gzymek / Mikołaiowi Gzymkowi], [Andrzej Boguta / Andrzeiem Bogutą], [Jan Boguta / Janem Bogutą Bratem Stryiecznym], [Józef Panek / Jozefa Panka Mieszczanina przedmiejskiego], [Franciszek Kosidło / Franciszkowi Kosidle], [Stanisław Rola / Ucciwy Stanisław Rola]",
        "kategoria": "Obdukcja / Dylacja / Protestacja",
        "opis_sprawy": "Obdukcja ran Łukasza Wójcika po pobiciu przez braci Kawków i Mikołaja Gzymka; dylacja w sprawie Andrzeja Boguty przeciw bratu stryjecznemu Janowi Bogucie o pobicie; protestacja Józefa Panka przeciw Franciszkowi Kosidle o pobicie laską dębową wraz z zeznaniem świadka Stanisława Roli.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "Actum Coram Officio Composito Feria 6ta Ipso Festo S. Catha\n"
            "rinae Virginis et Martyris proxima Anno 1729.\n"
            "Obductio Vulnerum N. Luck Woycik Ktory pokazał takowe rany na pra\n"
            "wey stronie na gębie raz zdarty krwawy o członek razow małych zdartych\n"
            "na teyże stronie za iagodą Oko podbite sine krwią zaszłe ręka prawa stłu\n"
            "czona sina krwią zaszła napuchła Łokiec bardzo napuchły y ta łokiec\n"
            "od Łokcia az do pięsci temu pobiciu daią winę Kawkom obiema Braci y Mikoła\n"
            "iowi Gzymkowi na gębie włosy wydarte na kręgi y gębie lituią\n"
            "Actum Coram Officio Composito Die Sabbato post Festum S. Ca\n"
            "tharinae Virginis et Martyris proxi 1729\n"
            "Między Ucciwym Andrzeiem Bogutą y Małzonką iego Aktorami, a poz\n"
            "wanym Janem Bogutą Bratem Stryiecznym Aktora, ato ratione po\n"
            "wadzenia się y pobicia z sobą w tym daie się dylacyi do poniedziałku\n"
            "blisko przyszłego aby strony obiedwie stawiły Inquisitią y stawały sami\n"
            "pod temi terminami na czas naznaczony\n"
            "Actum Coram Officio Composito Cras. Feria 2da ante Fe\n"
            "stum Sancti Andreae Apostoli Proxa 1729 Anno\n"
            "Protestatio Ucciwego Jozefa Panka Mieszczanina przedmieyskiego przeciw Franciszko\n"
            "wi Kosidle Mieszczaninowi Krasnickiemu ktory protestanta niewinie\n"
            "turbowal na Gospodzie y laskę protestantowi rąmblakiem w ręki ze\n"
            "rwał co się protestant zalił że mi ręki ledwo nieurwał zy\n"
            "iaę laskę wymawiaiąc się zem mu nic niewinien przez co mu\n"
            "protestant przedtem ze Handlową maiący robotę pilną musiał się\n"
            "do rozsądku zabawic na co ma Swiadectwo protestant iak\n"
            "zadney Okazyi niedał\n"
            "Sub Eodem Actu\n"
            "Na instancyą Ucciwego Jozefa Panka wysłuchana iest Inkwizycya kto\n"
            "rey Inkwizycyi iest tenor takowy\n"
            "1mus Testis Ucciwy Stanisław Rola bona Conscientia to zeznał\n"
            "Ucciwy Franciszek Kosidło wybiegłszy do sieni za Jozefem Panka\n"
            "wziął laskę y przyszedłszy z nią do Izby to powiedział a dwie ta\n"
            "laskę iest\n"
            "Sub Eodem Actu"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "789",
        "pagina": "fol. 387v",
        "data_rok": "1729",
        "osoby_i_podmioty": "[Łukasz Wójcik / Ucciwego Łukasza Wuycika], [Stanisław Kilianek / Ucciwy Stanisław Kilianek], [Lejbuś Boruchowicz / Leybusia Boruchowego], [Mikołaj Kawka / Mikołay Kawka], [Michał Kawka / Misiek Kawka], [Mikołaj Gzymek / Mikołay Gzymek], [Antoni Wilgocki / Ucciwego Antoniego Wilgockiego], [Jan Fijałkowski / Jan Fijałkowski]",
        "kategoria": "Inkwizycja",
        "opis_sprawy": "Zeznanie Stanisława Kilianka na instancję Łukasza Wójcika w sprawie bójki u Lejbusia Boruchowicza z Mikołajem Kawką, Miśkiem Kawką i Mikołajem Gzymkiem (złamanie ręki kijem); początek zeznania tegoż Stanisława Kilianka na instancję Antoniego Wilgockiego o uderzenie w gębę jego żony przez Jana Fijałkowskiego podczas robienia świec brackich na cmentarzu.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "Na Affektacyą Ucciwego Łukasza Wuycika wysłuchana\n"
            "iest Inkwizycya ktorey Inkwizycyi iest tenor takowy\n"
            "1mus Testis Ucciwy Stanisław Kilianek tacto pectore hec\n"
            "Formalia recognovit Że Łukasz Wuycik zdybawszy się ze\n"
            "mną y z innemi Przedmieszczanami rzekł do mnie zobys my się\n"
            "napili gorzałki z kwaterkę com mu te słowa odpowiedział\n"
            "że ia swoich pieniędzy nie mam chociaz mam to ludzkie\n"
            "Łukasz Wuycik rzekł podzmy do Leybusia Boruchowego\n"
            "Syna y kazał dac Wuycik kwaterkę Wodki w tym piekny\n"
            "niepiąc przyszedł Mikołay Kawka iam go poczęstował\n"
            "Wodką po tym wyszedł y zakurzył sobie tytoniu y przyszedłszy\n"
            "do Wuycika rzekł mu tyś kiep y drugi raz y trzeci raz\n"
            "tyś kiep y Skurwysyn to rzekłszy do niego aby niekonfundowac\n"
            "człowieka y Sąsiada co za swą konfuzyą prawda uderzył w te\n"
            "czas Kawkę a Kawka go za Włosy alias za Czuprynę zatam chwy\n"
            "cił do siebie y rozerwał żem ich w tym Kawka Misiek po\n"
            "szedł po brata Swego do Apciowey y przybiegł z kijem bez\n"
            "wszelkiey Uwagi dał raz w głowę po tym chciał y drugi\n"
            "raz uderzyć zastawił się ręką uderzył kijem w rękę Wuy\n"
            "cik prawda rzekł do niego za co mnie biiesz ty urwipołu\n"
            "com ci winien za ktore słowo Mikołay Gzymek uderzył Wuyci\n"
            "ka w gębę na coż ty przed tym na niego nie wołał poki ręki\n"
            "z uwagą niezłamał\n"
            "Sub Eodem Actu\n"
            "Na instancyą Ucciwego Antoniego Wilgockiego wysłuchana iest Inkw\n"
            "izycya ktorey inkwizycyi iest tenor takowy\n"
            "Ucciwy Stanisław Kilianek bona Conscientia to zeznał żem widział\n"
            "y słyszał iakie słowa mowił Jan Fijałkowski małzonce urodzo\n"
            "nego Wilgockiego ze podczas Swiec robienia Brackich to iadł y pił\n"
            "co y drudzy teraz Jan Fijałkowski a Jey się upominał mowiąc"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "790",
        "pagina": "fol. 388r",
        "data_rok": "1729",
        "osoby_i_podmioty": "[Jan Fijałkowski / Jan Fijałkowski], [Antoni Wilgocki / Ucciwego Andrzeia Boguty], [Andrzej Boguta / Ucciwego Andrzeia Boguty], [Jan Posoniak / Ucciwy Jan Posoniak], [Wawrzyńcowa Jędrzejkowa / Wawrzyńcowa Jędrzejkowa], [Jan Boguta / Jan Boguta], [Kazimierz Stachowicz / Ucciwy Kazimirz Stachowicz]",
        "kategoria": "Inkwizycja / Dekret",
        "opis_sprawy": "Dokończenie inkwizycji w sprawie znieważenia żony Antoniego Wilgockiego przez Jana Fijałkowskiego na cmentarzu; inkwizycja Jana Posoniaka i Kazimierza Stachowicza na instancję Andrzeja Boguty w sprawie bójki z Janem Bogutą oraz początek dekretu między braćmi stryjecznymi.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "gdzie się podziały kapłony kury y mięso w tym się odezwała do niego\n"
            "ze miły bracie co ci na tym było niemiał dosyć toś iadł co y inni\n"
            "a On ią niewiele mysląc dał w gębę aż się o trochę niewywró\n"
            "ciła w mięszkaniu Tek na Cmentarzu com do niego rzekł ze mi\n"
            "bracie day pokoy bo gdyby Jey mąż niepodpiły był to byś nie\n"
            "boże był turbowany\n"
            "Sub Eodem Actu\n"
            "Na Affektacyą Ucciwego Andrzeia Boguty wysłuchana iest\n"
            "Inkwizycya ktorey Inkwizycyi iest tenor takowy\n"
            "Ucciwy Jan Posoniak hec Formalia bona Conscientia recognovit ze\n"
            "ia iadąc z Dzierzkowic tom widział ze Wawrzyncowa Jędrzeykowa\n"
            "bez Czepca pod płotem siedziała y Jan Boguta Jędrzeia Bogutę\n"
            "iedną ręką za Czuprynę trzymał a drugą ręką bił ia zsiągłszy ich\n"
            "dałem pokoy mowiąc do siebie zeby się y mnie niedostało a że\n"
            "Wawrzyńcowa rzekła do mnie ze ich rozwaz ich bo się pozabijaią ia\n"
            "poszedłszy rozrywaiąc ich to co raz Jan Boguta Jędrzeia Bogutę a drugi\n"
            "raz mnie a potym opuściwszy Jędrzeia nuż po mnie Włosy porwał\n"
            "y na zem ci całowieka nic niewinien z tym wziąwszy się y pojechałem\n"
            "a ich zostawiwszy po moim odjezdzie niewiem co się tam stało\n"
            "Sub Eodem Actu\n"
            "Ucciwy Kazimirz Stachowicz Sub bona Conscientia to zeznał że iadąc\n"
            "z Lasu snopy niosąc tom widział y słyszał co Jędrzey Boguta\n"
            "na tego bodył było y o wyło rzekł że dla niego ani psa ani\n"
            "kury uchowac niemogę ale tego człowieka niewypominał\n"
            "na kogo mowił\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi z dylacyi toczącey się między U: Andrzeiem Bogutą\n"
            "y Małzonką Jego Aktorami a Pozwanym U. Janem Bogutą\n"
            "Bratem Aktora Stryiecznym ato ratione powadzenia się y po\n"
            "bicia między Sobą Osobliwie Aktora pozwany pobił ciężko"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "791",
        "pagina": "fol. 388v",
        "data_rok": "1729",
        "osoby_i_podmioty": "[Andrzej Boguta / Aktorom], [Jan Boguta / Pozwany], [Łukasz Wójcik / Ucciwym Łukaszem Wuycikiem], [Wojciech Kawka / Woyciechem], [Mikołaj Kawka / Mikołaiem Bracią rodzonemi], [Mikołaj Gzymek / Mikołaiem Gzymkiem]",
        "kategoria": "Dekret",
        "opis_sprawy": "Dokończenie dekretu przeciw Janowi Bogucie za pobicie Andrzeja Boguty z żoną (8 grzywien aktorom, 4 grzywny sądowi, tydzień więzienia, deprekacja i zakład 12 grzywien); dekret Łukasza Wójcika przeciw braciom Wojciechowi i Mikołajowi Kawkom oraz Mikołajowi Gzymkowi za pobicie w gospodzie.",
        "kwoty_i_podatki": "8 grzywien aktorom + 4 grzywny sądowi + zakład 12 grzywien (Boguta); 4 grzywny + 2 grzywny + 2 grzywny (Kawki i Gzymek)",
        "transkrypcja": (
            "y Małzonkę Jego iako Oddali Swiadki po dwa razy Sąd Ni\n"
            "nieyszy Sprawy między Stronami wyrozumiawszy y One kontynowa\n"
            "wszy tudziesz Inkwizycye ploducne przeczytawszy nakazuie aby\n"
            "Pozwany Aktorom dał za cierpliwosc y Omieszkania podwa razy\n"
            "w swych robotach Grzywien Osm, Sądowi grzywien Cztery y wię\n"
            "zienia tydzien ma siedziec za zamknieniem z ktorego niewynidzie\n"
            "az uspokoi iako Aktorow tak Sąd powysziu zas z Więzienia\n"
            "ma deprekacyą uczynic Aktorom Czteroma godnemi ludźmi\n"
            "w Domu Ich Vadia na potym aby ta Strona ktora by Okazyą\n"
            "dac miała ma dac Grzywien Dwanascie połowę Stronie\n"
            "drugą połowę na Wosk do Kaplice N. P. Rozancowey y\n"
            "Więzienia Niedziel dwie siedziec\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Ucciwym Łukaszem Wuycikiem Aktorem\n"
            "a Pozwanemi Ucciwemi Woyciechem y Mikołaiem Bracią ro\n"
            "dzonemi trzecim Mikołaiem Gzymkiem ato ratione pobicia\n"
            "ciężkiego na Gospodzie Aktora bez dania Okazyi pozwany\n"
            "ktorzy nadszedłszy na Gospodzie Aktora z Sąsiadem spokoynie\n"
            "siedzącego pobili Ninieyszy Sprawy między Stronami\n"
            "przesłuchawszy tudziesz y z Obdukcyi y Inkwizycyi wyrozumia\n"
            "wszy nakazuie aby pozwani dali Aktorowi za Cierpliwosc\n"
            "y Omieszkanie Jego wszyscy trzech naprzod Mikołay Ka\n"
            "wka Ktory dał Okazyą Aktorowi siedzącemu spokoynie na\n"
            "Gospodzie y dawał znac bratu Swemu y inszym ma dac\n"
            "Grzywien Aktorowi Cztery y Więzienia trzy dni za zamknie\n"
            "niem aby siedział brat Jego Woyciech tylko ma dac Grzy\n"
            "wien y więzienia siedziec Mikołay Gzymek ma dać A\n"
            "ktorowi grzywien dwie y więzienia dzien ieden siedziec\n"
            "Odprawiwszy więzienie y Grzywny uspokoiwszy Aktorowi maią"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "792",
        "pagina": "fol. 389r",
        "data_rok": "1729",
        "osoby_i_podmioty": "[Łukasz Wójcik / Ucciwym Łukaszem Wuycikiem], [Wojciech Kawka / Ucciwym Woyciechem Kawką], [Mikołaj Kawka / Kawkowie], [Mikołaj Gzymek / Mikołay Gzymek], [Kazimierz Kacimierski / Ucciwym Kazimirzem Kacimierskim], [Szymon Truśkawka / Szymonem Truskawką], [Kazimierz Żagański / Kazimirza Zagayskiego], [Andrzej Boguta / Andrzeiowi Bogucie]",
        "kategoria": "Dekret / Komplanacja / Długi",
        "opis_sprawy": "Dokończenie dekretu oraz dobrowolna komplanacja Łukasza Wójcika z Wojciechem Kawką (darowanie więzienia po oddaniu 2 grzywien); początek sprawy Kazimierza Kacimierskiego przeciw Szymonowi Truśkawce o 45 zł długu sprzed 35 lat za zboże według karty Kazimierza Żagańskiego oraz 11 zł 20 gr z arendy sadu Andrzejowi Bogucie za 8 zł.",
        "kwoty_i_podatki": "1,5 grzywny sądowi; 2 grzywny (Kawka); 45 zł (dług sprzed 35 lat) + 11 zł 20 gr (pogrzeb żony Żagańskiego); 8 zł (arenda sadu Bogucie)",
        "transkrypcja": (
            "deprekacyą godnemi Ludźmi w Jego domu deprekacyą uczynic Sądowi w\n"
            "syscy trzech maią dac Grzywien Kawkowie bracia po pułtory a Mikołay\n"
            "Gzymek redone Vadia na potym ktora by Strona Stronie Okazyą\n"
            "dac miała ma dac Grzywien tylko dwie y Więzienia tylko\n"
            "dwoie siedziec\n"
            "Sub Eodem Actu\n"
            "Między Ucciwym Łukaszem Wuycikiem Stała się Kompla\n"
            "nacya dobrowolna z iedney Strony a między Ucciwym Woycie\n"
            "chem Kawką Że pomieniony Woyciech Kawka Oddał\n"
            "dwoie Grzywny ktore są naznaczone na Jego osobę\n"
            "pomienionemu Łukaszowi Wuycikowi Ktorych to\n"
            "Grzywien Oddał Cztery z ktorych to Odebrania kwi\n"
            "tuie pomieniony Łukasz Wuycik pomienionego Woycie\n"
            "cha Kawkę Więzienia zas mu nie darował ktore\n"
            "iest w Dekrecie naznaczone Przeciw zas inszym\n"
            "manifestował się że zadosyc Aktorowi czynic niechcie\n"
            "li Quod iterum atque iterum manifestatur\n"
            "Actum Coram Officio Composito Cras. Feria 5. post Festum S. An\n"
            "dreae Appostoli proxima anno 1729.\n"
            "W sprawie między Ucciwym Kazimirzem Kacimierskim Aktorem A pozwa\n"
            "nym Ucciwym Szymonem Truskawką ato ratione długu za Zboże Zł. 45 iuz\n"
            "temu lat 35. iako karta swiadczy Aktora z podpisem ręki Kazimirza Zagay\n"
            "skiego Ktory tego długu zaciągnął u Kazimirza Kacimierskiego, Zas po\n"
            "zwany Szymon Truskawka pokazał karty długu na Zł. 11 gr 20. Ktory dług iest ta\n"
            "kowym Sposobem wydany na Pogrzeb Nieboszki Małzonki Kazimirza Zagayskiego\n"
            "y dzierż ich Kłorego długu wszystkiego iak Kacimierskiego y Truskawki Zł. 56 gr 20\n"
            "na ten dług niemasz tylko Ogrotek pusty ten Ogrotek z Sądkiem trzymał w sobie Szymon\n"
            "Truskawka y on do tych czas trzymał Ktorym Sadku był tego Roku Owoc Ktory Sadek zaa\n"
            "rendował Poswany Andrzeiowi Bogucie za Zł. Osm, Sąd ninieyszy Sprawę między Stro\n"
            "nami"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "793",
        "pagina": "fol. 389v",
        "data_rok": "1729",
        "osoby_i_podmioty": "[Kazimierz Kacimierski / Kacimierskiemu], [Szymon Truśkawka / pozwanego], [Andrzej Boguta / Andrzeia Boguty], [Jan Boguta / Janowi Bogucie Bratu Swemu], [Józef Gadowski / Jozef Gadowski], [Jan Jardzik / Jana Jardzika], [Augustyn Biskup / Nieboszczyka Biskupa]",
        "kategoria": "Dekret / Manifestacja / Zgoda",
        "opis_sprawy": "Dokończenie dekretu Kacimierskiego i Truśkawki (intromisja w ogródek z sadem na 45 zł długu); manifestacja Andrzeja Boguty przeciw bratu Janowi Bogucie o niewykonanie dekretu; zeznanie Andrzeja Boguty i Józefa Gadowskiego w sprawie zgody Jana Jardzika z Kazimierzem Kacimierskim z r. 1728.",
        "kwoty_i_podatki": "8 zł (za owoc sadu); 3 zł 20 gr (umarza); 45 zł (dług Kacimierskiego)",
        "transkrypcja": (
            "przesłuchawszy one Skontynowawszy nakazuie aby pozwany te Złotych Osm\n"
            "Ktore za owoc wziął u Andrzeia Boguty odebrał sobie na swoy dług resztę zas\n"
            "długu Zł. 3. 20. umarza, Zas na dług Kacimierskiego Zł 45. długu po\n"
            "zwalany ten Ogrotek z Sądkiem na osobę Kacimierskiego wyprowadziwszy Intromissyą\n"
            "po Intromissyi Wolno mu będzie otaxowawszy przedac lub sam na siebie potrzymać\n"
            "Sub Eodem Actu\n"
            "Ucciwy Andrzey Boguta Sollennie się z wielkim żalem manifestował na\n"
            "przeciw Ucciwemu Janowi Bogucie Bratu Swemu Rodzonemu Ktory według Dekretu\n"
            "zadosyc nieczyni a Manifestanta do Kosztu y turbacyi także omieszkania roboty przy\n"
            "wodzi de quo Iterum atque Iterum Manifestatur\n"
            "Actum Coram Officio Composito Feria die Sabbatho post Festum S. Andreae\n"
            "Appostoli proxa Anno 1729\n"
            "Do Sądu Akt ninieyszych oboynych Krasnickich Osobiście Stanąwszy Ucciwi\n"
            "Andrzey Boguta Jozef Gadowski S.R. stelyli z kupienia Ucciwego Jana Jar\n"
            "dzika Ktory maiąc Dekret Urzędowy w Roku przeszłym 1728. po smierci Swiętey\n"
            "Augustyna Biskupa z Ucciwym Kazimirzem Kacimierskim y małzonką Jego\n"
            "Ktoremu Dekretowi natenczas zadosyc nieuczynił Teraz dnia dzisieyszego\n"
            "stało się zadosyc pomienionym Kacimierskim od Jana Jardzika Którego dekretu\n"
            "y dosyć Uczynienia Kacimierski Jana Jardzika kwituie y każdego dysyguie\n"
            "Jan Jardzik według takowey powinien zgodzie y rubosci iak z pomienionemi Ka\n"
            "cimierskiemi także y z innemi Sąsiadami tudziesz y z Małzonką Swoią Nies\n"
            "piac y Urzędu we wszystkim [zgodzie] na każdy dzień słuchać"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "794",
        "pagina": "fol. 390r",
        "data_rok": "1729",
        "osoby_i_podmioty": "[Paweł Kwiatek / Ucciwego Pawła Kwiatka], [Wojciech Koza / Ucciwym Woyciechem Kozą], [Stanisław Kwiatek / Nieboszczyku Stanisławie Kwiatku], [Zofia Jardzikówna / Zofii Jardzikownie], [Jakub Zysko / Jakub Łysko?], [Augustyn Piotrowczyk / Augustyn Piotrowczyk], [Bartosz Rymarczyk / Bartosz Rymarczyk], [Wojciech Piotrowczyk / Woyciech Piotrowczyk], [Jędrzej Jardzik / Synowi Nieboszczyka Jędrzeia Jardzika]",
        "kategoria": "Komplanacja / Spadki",
        "opis_sprawy": "Komplanacja z 13 XII 1729 r. między Pawłem Kwiatkiem a Wojciechem Kozą w sprawie sukcesji po Stanisławie Kwiatku i bezpotomnie zmarłej Zofii Jardzikównie (zwrot klaczy, 20 zł na Trzech Króli 1730, sprzętu rolnego i sukmany; zapis 10 zł dla syna Jędrzeja Jardzika; podpisy krzyżami świadków).",
        "kwoty_i_podatki": "20 zł (na Trzech Króli 1730); 10 zł (synowi Jędrzeja Jardzika na Świątki 1730)",
        "transkrypcja": (
            "Działo się w Krasniku 13 Xbris 1729 Roku Między Ucciwym Pawłem\n"
            "Kwiatkiem z iedney Strony a między Ucciwym Woyciechem Kozą z drugiey Stro\n"
            "ny Stanęła się Komplanacya w niżej Opisanym Sposob ratione Sukcessyi\n"
            "pozostałey po Nieboszczyku Stanisławie Kwiatku bracie Rodzonym Pawła\n"
            "Kwiatka y po Zofii Jardzikownie primi Voti Małzonki Stanisława\n"
            "Kwiatka Secundi vero Voti Woyciecha Kozy Małzonki ktora bez\n"
            "potomnie z Obiema Małzonkami z tego Swiata zeszła. Ciż Wyżey\n"
            "pomienieni Paweł Kwiatek y Woyciech Koza Zaprosiwszy Sobie lu\n"
            "dzi na zgodę aby między niemi uczynili ktorzy wyrozumia\n"
            "wszy y Oczami Swemi widziawszy nakazuią aby Woyciech\n"
            "Koza Oddał Pawłowi Kwiatkowi eo instanti Klaczę y Obliguie się\n"
            "aby dał Złotych Dwadziescia na Swięto SS. Trzech Kro\n"
            "low w Roku przyszłym 1730 na razem pług radło y bronę aby\n"
            "Oddał, siekier zastał dwie Woyciech Koza na gruncie, ma odku\n"
            "pic Pawłowi Kwiatkowi iedną y oddac Swider ma Oddac Tak\n"
            "beczułkę pułtorak Korcowy beczułkę Skarubek Tok Słomiankę iedną\n"
            "ma Oddac Pawłowi Kwiatkowi puł Woza ma Oddac obrychwowanego\n"
            "y Okuwanego siekiernicę do Sprawiania Ulow ma Oddac Pawłowi\n"
            "Sukmanę niebieską Pawłowi ma Oddac do krowy Cielęcia Swini niema\n"
            "się Interessowac Paweł Kwiatek Na Co Obiedwie Strony dawszy so\n"
            "bie ręce y Ludziom na Komplanacyą zasiadaiącym Kontente\n"
            "były y żadna Strona nie apellowała Ci zas ludzie iako pisac\n"
            "nieumieiętni Kładą Znaki Krzyża Swiętego\n"
            "Jakub [Łysko / Zysko?] +\n"
            "Augustyn Piotrowczyk +\n"
            "Bartosz Rymarczyk +\n"
            "Woyciech Piotrowczyk +\n"
            "Przy Wyzey pomienionych Osobach Obligał się Oddac za dun pra\n"
            "ni psrot Synowi Nieboszczyka Jędrzeia Jardzika Złotych N 10\n"
            "da Bog na Swiątki w Roku 1730 na co iako pisac nieumieiący\n"
            "Swą ręką kładę Znak Krzyża Swiętego Woyciech Koza +"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "795",
        "pagina": "fol. 390v",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Józef Bniacki / Jozef Bniacki Mieszczanin y Rzeznik Urzędowski], [Lachman Komowicz / Lachmanem Komowiczem], [Lejba Rędzany / Leybą Rędzanym?], [Jan Barankowicz / Janem Barankowiczem], [Michał Kępka / Michałem Kępką], [Balcer Kacimierski / Balcerem Kacimierskim], [Jakub Tokarczyk / Jakuba Tokarczyka]",
        "kategoria": "Taksa / Długi / Obdukcja",
        "opis_sprawy": "Taksa trzech krów z folwarku wyżnickiego przez rzeźnika urzędowskiego Józefa Bniackiego (16 XII 1729); otwarcie roku 1730 (Novus Annus 1730): sprawa Lachmana Komowicza i Lejby Rędzanego z Janem Barankowiczem o 50 zł i 27 zł długów z przysięgą w bożnicy na rodał; kontumacja Balcera Kacimierskiego za pobicie Michała Kępki i syna; początek obdukcji ran Jakuba Tokarczyka.",
        "kwoty_i_podatki": "10 zł, 10 zł, 8 zł (taksa 3 krów); 50 zł (30 zł gotówką + 3 zł + 17 zł), 27 zł, 60 zł 6 gr (dług Barankowicza); 2 grzywny (kontumacja)",
        "transkrypcja": (
            "Roku 1729. Dnia 16. Grudnia Taxa Krow trzech z Folwarku Wyżnickie\n"
            "go. Te Krowy Taxował Sławetny Jozef Bniacki Mieszczanin y Rzeznik\n"
            "Urzędowski dwie Krowie Taxował po Zł. 10. Trzecią Zł. 8. przytym był Xiądz\n"
            "Kanonik Ktorzy widzieli te krowy starą chudą y małą naymniey niechał żaden\n"
            "Novus Annus 1730\n"
            "Actum Coram Officio Composito Feria 2da post Festum SS. Trium Regum Eodem Anno\n"
            "W sprawie między Niewiernym Lachmanem Komowiczem y Leybą [Rędzanym?] Małzonkami\n"
            "Aktorami, A pozwanemi Sław. Janem Barankowiczem y Małzonką Jego, ato ratio[ne]\n"
            "na długu Zł. 50. Pozyczanych gotowych pieniędzy Roku przeszłym 1729 Dnia 7 Lutego\n"
            "te pieniądze miały byc oddane Dnia 11 Kwietnia tegoż Roku 1729. Pozwany nieprzyzn[aie]\n"
            "iż lubom dał na siebie kartę na Zł. 50. alem tylko wziął gotowych pieniędzy Zł. 30. a rachun[ek]\n"
            "Zł. 3. a Zł. 17. przypisałem na komisyę na tę kartę dałem Zł. 17 co Aktor przyznaie 17 fl.\n"
            "Summa więc Aktorowi rachuią się Zł. 50 fl. 15. gr. 6.\n"
            "Item pokazał Aktor drugą kartę w ktorey iest opisano te fl. 27. aby były wy\n"
            "płacone na rat pięc przez Zł. 5 a temu iuz iest lat 5. Aktor nieprzyznaie zem nie\n"
            "wziął według rat opisanych niewiem żadney raty tylko wziąłem przy pierwszym długu 15. Poz\n"
            "wany zas neguie żem ia na tę kartę niemiałem nic wypłacałem wszystko fl. 27. Sąd ninieys[zy]\n"
            "tey Sprawy między Stronami przesłuchawszy karty przeczytawszy nakazuie aby Aktorom\n"
            "nie na swym długu napisawszy kartę iako prawdziwą wyliczył fl. 50. prowizyi od tych pie\n"
            "niędzy fl. 5. 6. 2. na drugą kartę za fl. 27. iako pozwany niewypłacał maią przysiądz\n"
            "w szkole oboięg w Bożnicy na rodale na pięcioro Ksiąg Moyżeszowych Według Saxonu tey\n"
            "opisanej przysięgi Pozwani maią płacic długu fl. 60. — 6 srez. 2.\n"
            "Sub Eodem Actu\n"
            "W sprawie między Ucciwym Michałem Kępką Aktorem, A pozwanym Ucciwym Balcerem\n"
            "Kacimierskim ato ratione pobicia chłopca alias Syna Aktorowego y Samego Aktora\n"
            "w obducyi Swiadki Sąd ninieyszy Sprawy między Stronami przesłuchawszy poniewasz\n"
            "Pozwany będąc dnia wczorayszego z Dekretu niestawał ale poszedł od Dekretu w ipe[...]\n"
            "Kazią aby pozwany za nieposłuszeństwo nadac Grzywien dwie Stronie y Sądowi per\n"
            "medium y więzienia tydzien z ktorego nie ma wysc az wszystko uspokoi wygrodzic z nier\n"
            "niemogą się przeprosic\n"
            "Sub Eodem Actu\n"
            "Obductio Vulnerum Ucciwego Jakuba Tokarczyka oko lewe podbite sine krwią zasz[łe]"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "796",
        "pagina": "fol. 391r",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Jakub Tokarczyk / Jakuba Tokarczyka], [Zajdel Kopłowicz / Niewiernego Zeydla Kopłowicza], [Szymon Dudek / Szymon Dudek], [Wilkotarski / Wilkotarskiego], [Jędrzej Pąkowicz / Jędrzeja Pankowicza], [Andrzej Sadowicz / Andrzey Sadowicz], [Franciszek Przybyłowski / Franciszek Przybyłowski], [Wojciech Rojek / Woyciech Roiek Straznik Mieyski], [Chyrzek / Chyrzka], [Maryanna / Maryanny]",
        "kategoria": "Obdukcja / Inkwizycja",
        "opis_sprawy": "Dokończenie obdukcji ran Jakuba Tokarczyka; zeznania świadków (Szymon Dudek, Andrzej Sadowicz, Franciszek Przybyłowski, strażnik miejski Wojciech Rojek) w inkwizycji na instancję Żyda Zajdla Kopłowicza o wybuch nocnego pożaru w domu Wilkotarskiego i chałupie Jędrzeja Pąkowicza.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "na tey stronie na zadzie wrzos [?] starych zdarych na karku raz zdarty od ucha do ucha ra\n"
            "zow mnieyszych na plecach lituią temu pobiciu daią winę Paniewiom młynarzowi y Małzonce\n"
            "Jego Gniewnym\n"
            "Actum Coram Officio Composito Jurato Crasnicensi Feria 3tia\n"
            "ante Festum Sanctae Agnetis Virginis 1730\n"
            "Na Instancyą Niewiernego Zeydla Kopłowicza wysłuchana iest In\n"
            "kwizycya ktorey Inkwizycyi iest tenor takowy\n"
            "1mus Testis Szymon Dudek Sub Juramento hec Formalia re\n"
            "cognovit Ze iakem prędko wybiegł na Dwor bo so tom widział\n"
            "że się Wilkotarskiego Dom naypierwey od Kuchni palił y po tym\n"
            "Izba się tylnia naypierwey zaięła od ktory Izby ogień prze\n"
            "biegł do Jędrzeja Pankowicza y Jego się Chałupa zaięła\n"
            "ytom słyszał to w tym Domie Furmani spali ale tego nie\n"
            "wiem z kąd się Ogien czyli z Furmanow czyli z Gospoda\n"
            "rzewy z okazii zaiął\n"
            "2dus Testis Ucciwy Andrzey Sadowicz Sub Juramento Similiter\n"
            "recognovit\n"
            "3tius Testis Franciszek Przybyłowski Sub Juramento hec For\n"
            "malia recognovit Zem w Miescie cały dzień zarabiał\n"
            "w Miescie za nocym prawie przyszedł w tym że Domu\n"
            "stali na noc Furmani ktorzy w nocy Ogien Furmani\n"
            "naypierwey postrzegli y nas wszystkich pobudzili iakem\n"
            "powybiegali tom widział ze się Ogien w Kuchni palił nie\n"
            "wiem z kąd się Ogien zaiął czyli z Alembika czyli\n"
            "z tego co praczka polewała Chusty y paliła Ogien w tyl\n"
            "niey Izbie na kominie\n"
            "4tus Testis Woyciech Roiek Straznik Mieyski Sub Juramento\n"
            "hec Formalia recognovit Ze iakem przybiegł do tego\n"
            "Domu gdzie się paliło naypierwey dom Chyrzka zastał\n"
            "co wynosił skromnicę skrzynię przed Maryannę y mnie\n"
            "prosił abym mu pomogł y ponosiło się wszystko skromnice\n"
            "nic w rzeczy nieupraszało"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "797",
        "pagina": "fol. 391v",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Herszek Lejbusiowicz / Herszko Leybusiowicz], [Zajdel Kopłowicz / Zeydla Kopłowicza], [Zajdel Złowie / Niewierny Zeydel z łowie?], [Józef Zymek / Jozefa Zymka], [Adam Wilczyński / Adam Wilczynski]",
        "kategoria": "Zeznanie / Manifestacja / Kwitacja",
        "opis_sprawy": "Zeznanie Herszka Lejbusiowicza o przechowywaniu zwojów Dziesięciorga Bożego Przykazania należących do Zajdla Kopłowicza, których nie uratowano z pożaru; manifestacja Zajdla przeciw Herszkowi o przejęty dom za 300 zł i zaginione rzeczy ze skrzyniami oraz Dwoiste Dziesięcioro Bożego Przykazania; kwitacja na 27 zł od Józefa Zymka oraz wpis z 29 VI 1730 r. na 60 zł z podpisem Adama Wilczyńskiego.",
        "kwoty_i_podatki": "300 zł (zastaw domu); 27 zł (kwitacja od Józefa Zymka); 60 zł (29 VI 1730 r.)",
        "transkrypcja": (
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem publice Herszko Leybusiowicz zeznał zem\n"
            "ia zażywał dwoistego Dziesięciorga Bożego przykazania w swoim domu\n"
            "kiedy mi potrzeba było y znowum do szkoły chował kto\n"
            "re to przykazanie Boże było Zeydla Kopłowicza ale tego dzie\n"
            "sięciorga Bożego z Ognia niewyratowali\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem Personaliter Stanąwszy Niewierny Zeydel [z łowie?]\n"
            "S wielkim Zalem Solennie się manifestował przeciw\n"
            "Niewiernemu Herszkowi Leybusiowiczowi Iz Ociec mani\n"
            "festantow wziąwszy trzech set złotych pożyczanym sposobem\n"
            "u pomienionego Herszka Leybusiowicza w ktorych puścił\n"
            "mu Dom ze dwiema Izbami ze wszystkiemi y trzema pobudynkami w ktorym\n"
            "domu zostawił tako wiele rzeczy na Gorze na Izbie za swo\n"
            "ią kłodką, y Skrzyn dwie zakluczone Herszkowym Leybusio\n"
            "wiczowym Item tenże manifestant zostawił Dwoistego Dziesię\n"
            "cioro Bożego przykazania Temuż Herszkowi Leybusiowiczowi\n"
            "niekazano budować się na przodzie Siedlki ani się nikogo nie\n"
            "radził aby wlepiał alembik przeciwko temuż manifestant\n"
            "manifestował się ze przez Jego nie ostrożnosc do ciężkiey ruiny\n"
            "przyprowadził\n"
            "Sub Eodem Actu\n"
            "Ia niżej na podpisie Wyrażony zaym tey karty moiey zem Ode\n"
            "brał od Jozefa Zymka na dług moy złotych fl. 27\n"
            "dico Dwadziescia Siedm na co się podpisuię\n"
            "[podpis nieczytelny]\n"
            "Roku 1730 Oddalismy Zydowi Koronny Kowemsy [?] na\n"
            "Pieniądzy Złotych szesdziesiąt Dnia 29 Czerwca\n"
            "Adam Wilczynski\n"
            "Bełem przytem\n"
            "od dawania."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "798",
        "pagina": "fol. 392r",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Herszek Lejbusiowicz / Niewiernego Herszka Leybusiowicza], [Grzegorz Kasprowicz / Grzegorz Kasprowicz Żołnierz z Otrocza], [Stanisław Kilianek / Ucciwy Stanisław Kilianek], [Pełka Dawidowicz / Pełka Dawidowicz], [Jakub Tokarczyk / Jakub Tokarczyk], [Janicki / Pana Janickiego Pisarza Kompanii], [Abduta / Imci Pana Abduty Rotmistrza]",
        "kategoria": "Inkwizycja",
        "opis_sprawy": "Zeznanie żołnierza z Otrocza Grzegorza Kasprowicza na instancję Herszka Lejbusiowicza o pożarze w domu Herszka i utracie 2 zł 20 gr z kaftana; zeznanie Stanisława Kilianka na instancję Towarzystwa JKM o pobiciu Jakuba Tokarczyka (podatkowego pisarza kompanii Pana Janickiego) na weselu u Pełki Dawidowicza przez siostrę Młynarkę Gniewną i jej męża młynarza.",
        "kwoty_i_podatki": "2 zł 20 gr (utracone w kieszeni w kaftanie)",
        "transkrypcja": (
            "Sub Eodem Actu\n"
            "Na Affektacyą Niewiernego Herszka Leybusiowicza\n"
            "wysłuchana iest Inkwizycya ktorey Inkwizycyi iest te\n"
            "nor takowy\n"
            "1mus Testis Grzegorz Kasprowicz Żołnierz z Otrocza Sub bo\n"
            "na Conscientia to zeznał Nocuiąc w domu u Herszka\n"
            "tom widział iako Nas iusz Furmani pobudzili y wybie\n"
            "głszy do sieni to iusz między Izbami od Kuchni Her\n"
            "szkowey obiedwie Strony gorzały iako Leybowa tako\n"
            "Herszkowa y mnie Samemu zgorzał na grze nasz Kaśtan\n"
            "pendens ucieka woytok y Chałchutek y pieniędzy\n"
            "w Kieszeni w Kaśtanie Zł. N. 2 gr 20\n"
            "Actum Coram Officio Composito Feria 4ta ante Festum\n"
            "S. Agnetis V. et Mar. 1730 Anno\n"
            "Na Instancyą Ich Mciow Panow Towarzystwa J.K.M. wysłu\n"
            "chana iest Inkwizycya ktorey inkwizycyi iest tenor takowy\n"
            "1mus Testis Ucciwy Stanisław Kilianek tacto pectore hec Forma\n"
            "lia recognovit Będąc my z Weselem u Pełki Dawidowicza tom\n"
            "widział y inni ludzie ze Jakub Tokarczyk podatkowy Pana\n"
            "Janickiego Pisarza Kompanii Imci Pana Abduty Kapitana\n"
            "Rotmistrza J.K.M. Ktoren sobie kraiał tytoń na rogu sto\n"
            "łu w tym go zawołały między się kobity między ktoremi była\n"
            "Siostra Jego Młynarka Gniewna y poczęła go zaraz konfundo\n"
            "wac ze ty młody a tak sobie Starą Kobitę bierzesz w tym on\n"
            "odszedł y potym poczęstował Swoię Oblubienicę y założył cos\n"
            "za nim rękę Młynarka przybiegłszy do niego dała mu w gębę a potym\n"
            "y Oni poczęła bic iam wybiegłszy z Zastola rzekłem Jey żenie\n"
            "rob Chałasu na Weselu mogła byś go zawołac do Domu toby\n"
            "mu tam rozmawiała w tym się y Mąż Jey w to wmięszał z dziw\n"
            "mu gołą z pochew wyciągnął ale się Jakub Tokarczyk nieporywał"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "799",
        "pagina": "fol. 392v",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Kazimierz Tokarczyk / Kazimirz Tokarczyk], [Jakub Tokarczyk / Jakuba Tokarczyka], [Sobek Bartoszek / U. Sobek Bartoszek], [Józef Ołochowski / U. Jozefem Ołochowskim], [Stanisław Mędal / U. Stanisławem Mędalem], [Grzegorz Kowal / Grzegorza Kowala], [Janicki / Pan Janicki]",
        "kategoria": "Inkwizycja / Dekret / Manifestacja",
        "opis_sprawy": "Zeznanie Sobka Bartoszka o zajściu młynarza i Kazimierza Tokarczyka z Jakubem Tokarczykiem o szablę; dekret w sprawie Józefa Ołochowskiego przeciw Stanisławowi Mędalowi o posądzenie i rewizję domu za zaginionymi butami; początek manifestacji Pana Janickiego przeciw młynarzowi grzebiennemu i żonie o ucieczkę z izby sądowej przed więzieniem.",
        "kwoty_i_podatki": "1 grzywna aktorowi + 1 grzywna sądowi (Mędal)",
        "transkrypcja": (
            "potym ią Kazimirz Tokarczyk wziął y wetychnął Ją w pochwy dla\n"
            "krótszego chałasu żeby nieczynił Wyprowadzilismy Ich na podcienie\n"
            "2dus Testis U. Sobek Bartoszek tacto pectore hec Formalia recognovit\n"
            "Zem przy tym Chałasie niebył Kiedy biła Młynarka Jakuba\n"
            "Tokarczyka tylko idąc przez Sien to Skakała idąc Oblubienica\n"
            "Jakubowa potym wszedłszy do Izby tom widział ze Młynarz\n"
            "szarpał go chcąc mu Szablę wydrzec iako y Wydarł Szablę\n"
            "iam iako mogł takem rozbraniał y tom mowił Młynarzowi nie\n"
            "day pokoy nie rob Chałasow prosiliście Pana Jego a toś\n"
            "iako Pan na swym mieyscu posłał Czeladnika iakobyście\n"
            "Pana Samego bili potym się wyprowadzili na podcienie tego\n"
            "nie wiem co się tam działo bom za niemi niewychodził\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między U. Jozefem Ołochowskim Aktorem\n"
            "a Pozwanym U. Stanisławem Mędalem ato ratione zada\n"
            "nia zgubionych butow u Grzegorza Kowala na podworzu w\n"
            "zborach posądził Pozwany Aktora z powieści Kowala y że\n"
            "ny Jego y w domu Aktora pozwany rewidował a nielazł\n"
            "Sąd Ninieyszy Sprawy między Stronami wyrozumiawszy\n"
            "nakazuie Pozwanemu za Złodziejstwo y rewidowanie w Jego\n"
            "domu a niedokazał Więc pozwany ma dac Aktorowi Grzy\n"
            "wnę iedną za Koszta y Konfuzyą Jego a drugą Grzywnę\n"
            "Sądowi y Więzienia trzy dni siedziec po wysciu zas z Więzie\n"
            "nia aby deprekacyą w Domu Aktora pozwany godnemi ludzmi\n"
            "przeprosił\n"
            "Sub Eodem Actu\n"
            "Pan Janicki w Imieniu Ich Mciow\n"
            "Przed tymże Urzędem personaliter Stanąwszy Solennie się mani\n"
            "festował przeciw Młynarzowi Grzebiennemu y Małzonce Jego\n"
            "Iż Oni lubo za drugim pozwem Stanęli y to iusz ku wieczorowi ku\n"
            "temu to Młynarzowi za Jego nieposłuszeństwo rzekący racyi a dru"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "800",
        "pagina": "fol. 393r",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Janicki / Pan Janicki], [Szapsa Lewkowicz / Niewiernego Szapsy Lewkowicza], [Franciszek Kosidło / U. Franciszek Kosidło], [Ignacy / Parobkowi Imieniem Ignacemu], [Jan Barankowicz / Stary Jan Barankowicz], [Wawrzyniec / Wawrzynca]",
        "kategoria": "Manifestacja / Inkwizycja",
        "opis_sprawy": "Dokończenie manifestacji Pana Janickiego przeciw młynarzowi grzebiennemu za ucieczkę z izby sądowej; zeznania Franciszka Kosidły i starego Jana Barankowicza w inkwizycji na instancję Szapsy Lewkowicza w sprawie rewizji parobka Ignacego ze złotym sznurkiem gdańskim.",
        "kwoty_i_podatki": "brak (złoty sznurek gdański, żupan, kontusz)",
        "transkrypcja": (
            "giey mieysc że nie będzie iescze przysięgał kazał mu Urząd puść na\n"
            "więzienie dobrowolne ktory wyszedłszy z Izby Sądowey uciekł\n"
            "y na Więzienie nieposzedł y z tym się słowem wymowiła że co maią\n"
            "Tatarowie do tego na co się w to wścibaią że za Swym bratem pobi\n"
            "tą się\n"
            "Sub Eodem Actu\n"
            "Na instancyą Niewiernego Szapsy Lewkowicza wysłuchana iest In\n"
            "kwizycya ktorey Inkwizycyi iest tenor takowy\n"
            "1mus Testis U. Franciszek Kosidło Sub Juramento hec Formalia\n"
            "recognovit Przystali Żydzi pomnie do Jastowney mowiąc że\n"
            "mamy Złodzieia przyszedłszy ia niewiedząc co z tym czynić czy\n"
            "li on iest złodziey czyli nie żadnym go niewidział na Zło\n"
            "dzieystwie ale że Żydzi instygowali żeby go trząsc iam niechciał\n"
            "trząsc Jego bo mi się niegodzi Jam go kazał trząsc Paro\n"
            "bkowi Imieniem Ignacemu Tenże z kazał zade powiedział\n"
            "że ia się sam będę trząst naypierwey się rozpasał nic z niego\n"
            "niewypadło potym rzeklismy z kieszeń się trząs Sam że\n"
            "sięgnął do Kieszeni y wyjął sznureczek Sznurek Złotego\n"
            "Gdanskiego y położył go na Stole dopiero potym począł\n"
            "lamentowac ach dla Boga z kąd mi się to wzięło w kiesze\n"
            "ni ieżelis tego sznurka niekupił pytalismy Jego czylis ten\n"
            "sznurek kupił dla kogo tako powiedział że nie kupował\n"
            "Obaczywszy Żydzi lice kazali z niego zdymować Odzienie\n"
            "On sam dobrowolnie zdjąwszy Żupan y Kontusz położył\n"
            "na Stole\n"
            "2dus Testis Stary Jan Barankowicz Sub Juramento hec For\n"
            "malia recognovit Zem ia zaprosił Wawrzynca a Syna Jego\n"
            "dama z Folwarku Dzierzkowskiego do Siebie na Wodkę iuz wiecz\n"
            "orem my w Izbie siedząc a w sieni Chałas się wszczął"
        ),
        "link_swa": LINK_SWA,
    },
]

assert len(new_records) == 25, f"Oczekiwano 25 nowych skanów, jest {len(new_records)}"
data.extend(new_records)
assert len(data) == 800, f"Oczekiwano 800 skanów, jest {len(data)}"

with open("/home/ubuntu/workspace/Gen/main_data_j26_part32.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j26_part32.json: łącznie {len(data)} skanów (dodano {len(new_records)} nowych).")
