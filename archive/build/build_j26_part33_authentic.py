import json

with open("/home/ubuntu/workspace/Gen/main_data_j26_part32.json", "r", encoding="utf-8") as f:
    data = json.load(f)

assert len(data) == 800, f"Oczekiwano 800 skanów, jest {len(data)}"

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990198"

new_records = [
    {
        "nr_skanu": "801",
        "pagina": "fol. 393v",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Wawrzyniec / Wawrzyniec], [Lejbuś Zęblowicz / Niewiernego Leybusia Ząmblowicza], [Herszek Lejbusiowicz / Niewierny Herszko Leybusiowicz], [Adam Wilczyński / Adam Wilczynski], [Wawrzyniec Pilaszkiewicz / Wawrzyniec Pilaszkiewicz], [Maciej Rurzyński / Maciey Rurzynski Burmistrze], [Andrzej Zdybiowicz / Andrzey Zdybiowicz Ławnik], [Herwing / Imci Pana Herwinga Porucznika JKM Layb Regimentu], [Abus Josowicz / Niewierny Abus Josowicz Złotnik Krasnicki], [Mir / W. Im. Pan Generał Mir]",
        "kategoria": "Inkwizycja / Wizja",
        "opis_sprawy": "Dokończenie zeznania starego Jana Barankowicza; wizja spalonego domu Herszka Lejbusiowicza z wlepionym alembikiem przy ścianie drewnianej na afektację Lejbusia Zęblowicza (szkoda kilkadziesiąt złotych); początek zeznania złotnika Abusa Josowicza na instancję porucznika Herwinga z Lejb Regimentu JKM w sprawie rzędzika.",
        "kwoty_i_podatki": "kilkadziesiąt złotych (szkoda Lejbusia Zęblowicza)",
        "transkrypcja": (
            "tenże Wawrzyniec wybiegł do sieni ia mowiłem co tam za krzyk\n"
            "a On tak odpowiedział że mowię na Kaydzikowey Figcia że od\n"
            "bit kłotkę u komory y płotna pobierał y wrociwszy się zaraz\n"
            "ze mną się zabawił a potym ia poszedłem od niego a On tam\n"
            "się zabawiał z tymże Kaydzikowym Figciem\n"
            "Actum Coram Officio Composito Jurato Crasnicensi Feria\n"
            "2da ante Festum Conversionis Sancti Pauli Apo. 1730\n"
            "Na Affektacyą Niewiernego Leybusia Ząmblowicza Urząd Ninieyszy\n"
            "Oboyny Przysięgły Krasnicki kondescendował na Wizyą do domu\n"
            "Spalonego z kąd się Ogień naypierwey pokazał ktory pod przysięgą\n"
            "na Urząd Swoy to widzieli że Niewierny Herszko Leybusiowicz ale\n"
            "miawszy tego ukoronacie swoim wazył się tego w tak wasznym\n"
            "mieyscu alembik wlepić w kuchni przy samey scianie a muru nie\n"
            "było grubszego tylko na Cwierc Łokcia od Sciany drewnia\n"
            "ney Item widzieli wizyą znaczną szkodę że pomieniony Herszek\n"
            "zawalił od samych drzwi dolnego sklepu iusz po spaleniu szyię\n"
            "a to tego że z początkiem szyi do sklepu dolnego izbę zgorzało y\n"
            "zawaliło się dla mnieyszego kosztu uczynił szkody Aktorowi\n"
            "na kilkadziesiąt złotych na ktorą Wizyą kondescendowali Sławetni Mę\n"
            "zowie Adam Wilczynski Wawrzyniec Pilaszkiewicz Maciey\n"
            "Rurzynski Burmistrze teraznieysy Sław. Andrzey Zdybiowicz\n"
            "Ławnik\n"
            "Sub Eodem Actu\n"
            "Na Affektacyą Imci Pana Herwinga Porucznika JKM\n"
            "Layb Regimentu JKM y Rzeczy iest wysłuchana in\n"
            "kwizycya w Urzędzie Oboynym Przysięgłym Krasnickim ktorey\n"
            "inkwizycyi sequitur tenor talis\n"
            "1mus Testis Niewierny Abus Josowicz Złotnik Krasnicki tacto pectore\n"
            "hec Formalia recognovit Ze iusz temu lat dwie na trzeci prze\n"
            "iezdaiąc W. Im. Pan Generał Mir przez Krasnik zadney zai\n"
            "landyi czyli z kąd iakąd tego zapewne niewiem przysłał po mnie\n"
            "Officier po dwa razy za drugim razem przyszedłem do niego y py"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "802",
        "pagina": "fol. 394r",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Abus Josowicz / 1mus Testis], [Herwing / Imci Pana Herwinga], [Pinkwas / Pinkwasa], [Majer Moszkowicz / Niewierny Majer Moskowicz Sendyk Krasnicki], [Lednicki / Ichmść Xiądz Lednicki Promotor Bracki], [Stanisław Kilianek / Stanisławem Kiliankiem], [Adam Tokarczyk / Adamem Tokarczykiem], [Wilgocki / P. Wilgockiego]",
        "kategoria": "Inkwizycja / Dylacja",
        "opis_sprawy": "Dokończenie zeznań złotnika Abusa Josowicza oraz zeznanie syndyka Majera Moszkowicza na instancję porucznika Herwinga (dorabianie srebrnego nagłówka, podogonia i podpiersienia, wypytywanie o skradziony u Pinkwasa rzędzik); dylacja w sprawie księdza Lednickiego promotora brackiego przeciw Stanisławowi Kiliankowi i Adamowi Tokarczykowi o 10 zł pieniędzy brackich.",
        "kwoty_i_podatki": "10 zł (pieniądze brackie)",
        "transkrypcja": (
            "tał się mnie coś ty za Żyd odpowiedziałem ze iestem Złotnik czy\n"
            "znasz ty Imci Pana Herwinga Tenże Officier tak rzekł\n"
            "ze czemu niemasz znac kiedyś z nim mieszkał tyś przerobił\n"
            "ten Rzędzik co go ukradli u Pinkwasa iam tak odpowiedział\n"
            "zem żadnego Rzędzika Jemu nieprzerabiał tylkom Jemu dał\n"
            "z mego Własnego Srebra nagłuwek y podogonie a podpiersien\n"
            "tom dorobił iak przyszedł Woz Jego ze Spisza tom spalił ka\n"
            "wałki galonow przy nim y z tegom dorobił y począt się na mnie\n"
            "gniewać to mu powiedziawszy On potym posłał po starszych wię\n"
            "cey niedozkaiąc dalszey expedycyi poszedłem\n"
            "2dus Testis Niewierny Majer Moskowicz Sendyk Krasnicki tacto pe\n"
            "ctore hec Formalia recognovit Iż po starszych przysłał Officier Starsi\n"
            "mnie posłali ia przyszedłszy do niego pytał się mnie ze miał zgi\n"
            "nąc u Pinkwasa iakis rzędzik com mu odpowiedział Imieniem\n"
            "Starszych że zaden rzędzik niezginął u Pinkwasa y tośmy sły\n"
            "szeli ze Złotnik Panu Herwingowi przydał ze Swego Srebra tylko\n"
            "mu podpiersien przerobił\n"
            "Actum Coram Officio Composito Jurato Crasnicensi\n"
            "Feria 4ta Ipso Festo Conversionis S. Pauli Apo. 1730\n"
            "W sprawie y Akcyi między Jchmścią Xiędzem Lednickim Promoto\n"
            "rem Brackim Aktorem a Pozwanemi Ucciwemi Stanisławem\n"
            "Kiliankiem y Adamem Tokarczykiem ato ratione Złotych\n"
            "N. 10 ktore miał pożyczyc Stanisław Kilianek będąc Brackim\n"
            "Podskarbim na ten czas Adamowi Tokarczykowi za Consensem\n"
            "Wielm. Xiędza Proboszcza na ktore Złotych N. 10 karta była\n"
            "pisana ręką P. Wilgockiego ktorą powiada Stanis. Kilianek\n"
            "że żołnierz podarł a Jegomosc Xiądz Lednicki powiada że\n"
            "te Złotych N. 10 są w Regestrach Na Recessach Opisane\n"
            "W tey Sprawie daie dylacyi do Piątku blisko przyszłego\n"
            "aby Jako Jegomosc Xiądz Lednicki dokumenta alias Rege\n"
            "stra przynosił tak y pozwani pod temi terminami bez pozwow\n"
            "aby stawali"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "803",
        "pagina": "fol. 394v",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Lednicki / Imcią Xydzem Lednickim Promotorem Brackim], [Stanisław Kilianek / Stanisławem Kiliankiem], [Adam Tokarczyk / Adamem Tokarczykiem]",
        "kategoria": "Dekret",
        "opis_sprawy": "Dekret w sprawie księdza Lednickiego promotora brackiego przeciw Stanisławowi Kiliankowi i Adamowi Tokarczykowi o 10 zł z regestrów brackich — nakaz wykonania przysięgi przez obu pozwanych, po której mają być wolni od impetycji.",
        "kwoty_i_podatki": "10 zł",
        "transkrypcja": (
            "Actum Coram Officio Composito Jurato Crasnicensi\n"
            "Feria 6ta post Festum Sancti Pauli Apost. 1730 Ao.\n"
            "W sprawie y Akcyi z dyllacyi toczącey się między Imcią Xydzem Le\n"
            "dnickim Promotorem Brackim Aktorem a Pozwanemi U\n"
            "ciwemi Stanisławem Kiliankiem y Adamem Tokarczykiem\n"
            "ato ratione Złotych N. 10 poniewasz się na recessach pokazało\n"
            "ze Złotych dziesięc miały się zostać przy Stanisławie Kilianku\n"
            "y miał Ich dac na kartę Adamowi Tokarczykowi ktorych Stro\n"
            "ni negują Sąd Ninieyszy Sprawy między Stronami wyrozumia\n"
            "wszy y One strutynowawszy nakazuie Pozwanym aby Jurament\n"
            "wykonali naprzod Stanisław Kilianek ma nato Jurament wy\n"
            "konać iako niedawał Złotych N. 10 Tokarczykowi y karty\n"
            "iako wziął na ładunki żołnierz Adam zas Tokarczyk\n"
            "ma nato Jurament wykonać iako Zł. N. 10 nieodbierał od\n"
            "Stanisława Kilianka po wykonanym Juramencie maią byc Wolni\n"
            "od Impetycyi Strony pomienionych Złotych 10"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "804",
        "pagina": "fol. 395r",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Dawid Herwing / Imci Panu Dawidowi Herwingowi Porucznikowi Layb Regimentu], [Abus Abramowicz / Niewiernego Abusia Abramowicza Złotnika], [Gorecki / Imci Pana Goreckiego w Szczecinie], [Mir / Imci Pana Mira Generała Majora]",
        "kategoria": "Testimonium / Świadectwo",
        "opis_sprawy": "Urzędowe świadectwo (testimonium sub sigillo civitatis) wójta i burmistrzów Kraśnika dla porucznika Dawida Herwinga z Lejb Regimentu JKM, potwierdzające nieobecność złotnika Abusia Abramowicza pracującego w Szczecinie u Pana Goreckiego oraz brak gróźb ze strony oficerów generała majora Mira.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "Wuyt z Burmistrzami Miasta Krasnika\n"
            "Daiemy Testimonium Imci Panu Dawidowi Herwin\n"
            "gowi Porucznikowi Layb Regimentu J.K.M.\n"
            "ktoren pomieniony Jegomosc niezastawszy Niewierne\n"
            "go Abusia Abramowicza Złotnika tuteyszego\n"
            "Obywatela ktoren na ten czas niebył przytomny\n"
            "ale u Imci Pana Goreckiego w Szczecinie ro\n"
            "botę robiąc tam się zostawał Ponieważ\n"
            "Imc Pan Porucznik Jego niezastał Jego\n"
            "w domu Więc przeciwko tego aby z tak prz\n"
            "ko przyszedł aby Jurament wykonał w Bo\n"
            "znicy według Roty w Saxonie Opisanej nato\n"
            "iako żaden Officier od Layb Regimen\n"
            "tu co pod Komendą Imci Pana Mira\n"
            "Generała Majora iest (nie przysłał po niego\n"
            "żeby się miał pytać o iaki Rzęd ktoren\n"
            "by miał przerabiać) A Osobliwie na to ieżeli\n"
            "przed Panem Porucznikiem Herwingiem nie\n"
            "mowił iak Im. Generał Mir ządąc do dna no\n"
            "cował w Miescie Krasniku Ze Officier ktory\n"
            "z Generałem przyjechał przysłał po niego y iak\n"
            "przyszedł przed nich pytając się Jego czyli\n"
            "iakis ty rzęd przerobił Panu Herwingowi\n"
            "y iako Jemu niegrozili kijmi iako przyznać nie\n"
            "chciał Czego przyznac niemógł poniewasz nieprze\n"
            "rabiał żadnego Rzędzika Za naypierwszą zas in\n"
            "kwizycyą Imci Pana Herwinga powinni będzie\n"
            "my Odesłać Sub Sigillo Civitatis"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "805",
        "pagina": "fol. 395v",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Jan Sadowski / Imci Pana Jana Sadowskiego Gubernatora Starostwa Urzędowskiego], [Kasper Frankiewicz / Kasper Frankiewicz Woyt], [Adam Wilczyński / Adam Wilczynski], [Wawrzyniec Pilaszkiewicz / Wawrzyniec Pilaszkiewicz], [Maciej Rurzyński / Maciey Rurzynski Burmistrze], [Andrzej Zdybiowicz / Andrzey Zdybiowicz Ławnik], [Andrzej Sadowski / Andrzey Sadowski], [Szymon Szankiewicz / Szymon Szankiewicz Radca dawny], [Szapsa Lewkowicz / Szapsą Lewkowiczem], [Semia Izraelowa / Semią Izraelową], [Jan Marek / Pracowitym Janem Markiem Poddanym ze wsi Dzierzkowic], [Gawlik / z Gawlikiem], [Krupka / War. Krupka Szwagier], [Pinkwas / do Pinkwasa]",
        "kategoria": "Dekret / Kryminał",
        "opis_sprawy": "Uroczysta sesja 27 I 1730 r. przy gubernatorze starostwa urzędowskiego Janie Sadowskim: początek dekretu w sprawie Szapsy Lewkowicza i Semii Izraelowej przeciw poddanemu z Dzierzkowic Janowi Markowi o wykradzenie kramnicy na 176 zł i znalezienie przy nim złotego sznurka.",
        "kwoty_i_podatki": "176 zł (szkoda z kramnicy)",
        "transkrypcja": (
            "Działo się w Krasniku d. 27 Stycznia Roku Ninieyszego 1730\n"
            "przy Prezencyi Imci Pana Jana Sadowskiego Gubernato\n"
            "ra Starostwa Urzędowskiego Tudziesz y Całego Urzędu\n"
            "Oboynego Przysięgłego Krasnickiego Kasper Frankiewicz\n"
            "Woyt Krasnicki Adam Wilczynski Wawrzyniec Pila\n"
            "szkiewicz Maciey Rurzynski Burmistrze Andrze\n"
            "ja Zdybiowicza Ławnika Andrzeia Sadowskiego Depu\n"
            "tata Naywyzszych Sądow Trybunału Zamoyskiego\n"
            "Szymona Szankiewicza Radcy dawnego\n"
            "W sprawie y Akcyi między Niewiernym Szapsą Lewkowiczem\n"
            "y Semią Izraelową Małzonkami y Obywatelami Kra\n"
            "snickiemi Aktorami a Obwinionym Pracowitym Ja\n"
            "nem Markiem Poddanym ze wsi Dzierzkowic ato ra\n"
            "tione wykradzenia kramnicy y rzeczy w niey będących do\n"
            "bie Aktorowie pretenduią sobie szkody na Zł. N. 176\n"
            "do ktorey szkody Obwiniony nie zna się byc Aktorom\n"
            "Sąd Ninieyszy między Stronami Skargi przesłuchawszy\n"
            "y One strutynowawszy tudziesz y Inkwizycye przeczytaw\n"
            "Poniewasz się przy Obwinionym lice nalazło ale Obwiniony\n"
            "tym się zbraniał y wymawiał ze niewiem z kąd mi się\n"
            "ten sznurek w kieszeni wziął gdyżem ani go kupił ani mi\n"
            "kto dał schowac Ani też Aktorowie lub z Strony Akto\n"
            "row nikt go nieuznał ani złapał na ten czas kiedy kra\n"
            "mnica wykradziona była y tym się wymawiał ze ia lubo\n"
            "byłem u tych Żydow gdzie była kramnica wykradziona\n"
            "y piłem z Gawlikiem Piwo y wnetki od ktory poszedłem\n"
            "do Koni dozrec swoich potym mnie zaraz War. Krupka Szwagier\n"
            "moy prosił do Pinkwasa na gorzałkę y tamem bawił się\n"
            "ię więcey iak godzinę na co War. Krupka Jurament"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "806",
        "pagina": "fol. 396r",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Jan Marek / Obwinionego], [Jeziorkowski / Imci Pana Jeziorkowskiego Administratora Strużeckiego], [Stanisław Kilianek / Sta. Kilianek], [Józef Jardzyk / Ucciwemu Jozefowi Jardzykowi], [Lednicki / Imcią Xiędzem Lednickim Promotorem Brackim]",
        "kategoria": "Dekret / Apelacja / Protestacja",
        "opis_sprawy": "Dokończenie dekretu Szapsy Lewkowicza przeciw Janowi Markowi (nakaz przysięgi z 6 świadkami w kościele w Dzierzkowicach, apelacja strony do administratora strużyckiego Pana Jeziorkowskiego); protestacja Stanisława Kilianka przeciw Józefowi Jardzykowi w sprawie pieniędzy brackich przed księdzem Lednickim.",
        "kwoty_i_podatki": "30 grzywien (zakład)",
        "transkrypcja": (
            "wykonał ze tak iest prawda a nie inaczej po wysłuchanych Kontra\n"
            "wersyach Stron Obudwoch Sąd Ninieyszy Ordyi Obwinionego\n"
            "aby Jurament wykonał in instanti Ktory ma wykonać in hanc Juramenti\n"
            "iako będący w Krasniku w Dzien SSS. Trzech Krolow na Ja\n"
            "rmarku w Krasniku byłem Obwiniony o wykradzenie kramnicy\n"
            "od Biqua Żydowskiego do czego ia się nieznaię gdyz ia tey\n"
            "kramnicy nie odrywałem anim odbijał anim rzeczy co brał\n"
            "swemi rękami ani wiem ostatek ktoryby co brał z tey kramnicy\n"
            "także y nato przysięgam ze ten sznurek ktorym go sam wyiął\n"
            "ze Swey Kieszeni Swemi rękami tego niewiem iakim sposobem\n"
            "wziął mi się do Kieszeni Item na to przysięgam ze ia nie swoim pomy\n"
            "słem ani swoią chęcią chciałem Żydowkę godzić ale miał\n"
            "1mo z Żydow Dzierzkowskich po wykonanym zas Juramencie\n"
            "ma byc Wolnym w swym prawie Assistenties zas Jego ktorzy by\n"
            "ad presentes przy Juramencie maią na to Jurament wykonać\n"
            "że Pryncypał szczerze y prawdziwie przysiągł na ktorego nie\n"
            "przed tym niesłychano było y do tych czas niesłycha aby się\n"
            "kradzieżą bawił Koszta zas iakiekolwiek między Obiema\n"
            "Stronami są te się umarzaią Vadia na potym ktora by Stro\n"
            "na Stronie zadać miała albo się mścić ta Strona ma dać\n"
            "Grzywien nieodpuszczonych Trzydzieści per medium parti y na Za\n"
            "mek Deprekacyą zas publiczną aby sobie uczyniły Obiedwie\n"
            "Strony co instanti Adversa pars tym Dekretem niekontento\n"
            "wała się ale sobie Apellowała do Imci Pana Jeziorkowskiego\n"
            "Administratora Struzeckiego\n"
            "Actum Crasnicii Coram Officio Composito\n"
            "Jurato Crasnicensi die Sabbatho post Festum Con\n"
            "San: Pauli Apostoli 1730\n"
            "Przed tymże Urzędem personaliter Stanąwszy Solennie protesto\n"
            "wał przeciw Ucciwemu Jozefowi Jardzykowi że niesłusznie u\n"
            "dał protestanta przed Imcią Xiędzem Lednickim Promotorem\n"
            "Brackim ato ratione Brackich pieniędzy ze się miały zo\n"
            "stac u protestanta Sta. Kilianek"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "807",
        "pagina": "fol. 396v",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Symel Kopłowicz / Niewierny Symbel Kopłowicz?], [Herszek Lejbusiowicz / Herszkowi Leybusiowiczowi], [Lachman Szlomowicz / Niewierny Lachman Szlomowicz], [Resia Lendrówna / Resia Lendrowna Małzonkowie], [Jan Barankowicz / Jan Barankowicz], [Anna Kafarówna / Anna Kafarowna Małzonkowie]",
        "kategoria": "Manifestacja / Ugoda",
        "opis_sprawy": "Manifestacja Symela Kopłowicza z 8 III 1730 r. przeciw Herszkowi Lejbusiowiczowi, który uciekł spod aresztu do Zamościa; ugoda Lachmana Szlomowicza i Resi Lendrówny z Janem Barankowiczem i Anną Kafarówną o spłatę 27 zł zamiast przysięgi w bożnicy na rodał w sprawie długu 60 zł 6 gr 2 szel.",
        "kwoty_i_podatki": "60 zł 6 gr 2 szel. (dług pierwotny); 27 zł (do spłaty po jarmarku kwietniowym)",
        "transkrypcja": (
            "Działo się 8 Osmego Marca przy Urzędzie\n"
            "Oboynym Przysięgłym Krasnickim Roku 1730\n"
            "Przed tenże Urząd personaliter Stanąwszy Niewierny Symbel\n"
            "Kopłowicz Solennie się manifestował przeciw Herszkowi\n"
            "Leybusiowiczowi Obywatelowi Krasnickiemu Ktorego manife\n"
            "stant na godzinę iedną przyaresztował ktoren aresztu\n"
            "przyjąc niechciał ani pozwu y spod Aresztu teyże mi\n"
            "nuty pojechał mowiąc że gdzie kolwiek mnie pozwie Odda\n"
            "ia iadę do Zamościa to się y w Zamościu Sprawię Sta\n"
            "mego mażę żony Oycowskiego y moie pieniądze maiąc te\n"
            "się rozliczyć żeby mnie uszczerbku na Ctery tysiące nie\n"
            "zostawił u Oyca Żony moiey\n"
            "Actum Coram Officio Composito Feria 6ta ante Festum\n"
            "Sancti Josephi 1730 Anno\n"
            "Przed tenże Urząd personaliter Stanąwszy Niewierny Lachman\n"
            "Szlomowicz y Resia Lendrowna Małzonkowie Także Sław.\n"
            "Jan Barankowicz y Anna Kafarowna Małzonkowie Maiąc\n"
            "dług pomieniony Lachman y z Małzonką Swoią u pomienio\n"
            "nego Jana Barankowicza y Anny Małzonkow o ktory dług\n"
            "sądzili się w Urzędzie między ktorą Stronami wyzey pomie\n"
            "nionemi stanął Dekret Sub Actu Feria 3tia post Festum\n"
            "SSS. Trium Regum 1730 Ao aby pomieniony Lachman\n"
            "y z Małzonką Swoią przysięgli w Boznicy na Rodale ia\n"
            "ko im winni Pomienieni Barankowiczowie Złotych N.\n"
            "60 gr 6 Szelągow dwa Więc pomienieni Lachman y Resia\n"
            "Małzonkowie stanąwszy do Juramentu ktorym Jan Baran\n"
            "kowicz y Anna Małzonkowie niedopuszczając Ich do Jura\n"
            "mentu zgodzili się z niemi Obiecuiąc Im Oddac długu przy\n"
            "znanego Złotych Dwadziescia y Siedm nazaiutrz po Jarmar\n"
            "ku Kwietnim Krasnickim 1730 na resztę zas Summy dekla\n"
            "rowali między sobą ludzi na Ugode wysadzić ieżeli co"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "808",
        "pagina": "fol. 397r",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Lachman Szlomowicz / pomienionemu Lachmanowi], [Resia Lendrówna / Resi Małzonkom], [Jan Barankowicz / Jan Barankowicz], [Ozya Moszkowicz / Niewierny Ozyia Moskowicz], [Lejzor Dawidowicz / Leyzorowi Dawidowiczowi], [Michał Zminda / Nieboszczyka Michała Zmendy], [Jan Czelej / Pozwanym Janem Czeleiem]",
        "kategoria": "Ugoda / Manifestacja / Zeznanie / Dekret",
        "opis_sprawy": "Dokończenie ugody Lachmana Szlomowicza z Janem Barankowiczem; manifestacja Ozyi Moszkowicza przeciw Lejzorowi Dawidowiczowi o niestawienie się na rozprawę; zeznanie Jana Barankowicza o majątku i długach nieboszczyka Michała Zmindy; dekret Lachmana Szlomowicza z Janem Czelejem o 24 zł długu po Zmindzie.",
        "kwoty_i_podatki": "27 zł (ugoda Barankowicza); 24 zł (dług Zmindy u Czeleja)",
        "transkrypcja": (
            "kolwiek pomienionemu Lachmanowi y Resi Małzonkom przyydzie\n"
            "dać to będą powinni Oddać To zas sobie Obwarowali pomieniony\n"
            "Lachman y Resia że inquantum by nie Oddali przyznanego\n"
            "długu Zł. 27 po Kwietnim Jarmarku to przy Urzędzie we\n"
            "dług Dekretu dawno ferowanego wszystkiey summy bez Juramentu\n"
            "będzie zapłacic Jan Barankowicz\n"
            "Actum Crasnicii Coram Officio Composito Feria 6ta\n"
            "ante Festum Sancti Josephi 1730\n"
            "Niewierny Ozyia Moskowicz solennie się manifestował przeciw Leyzorowi\n"
            "Dawidowiczowi Iż On Manifestanta ani obnaymiał ani znać dawał\n"
            "aby był gotow do sprawy z dokumentami na samym wyieździe\n"
            "na Jarmark iusz na Rynku woz stoiąc pozwy Manifestanta\n"
            "obstał\n"
            "Actum Coram Officio Composito Jurato Crasnicensi\n"
            "Feria 4ta post Festum Sancti Josephi 1730\n"
            "Przed tenże Urząd personaliter Stanąwszy Sławetny Jan Baran\n"
            "kowicz Sub bona Conscientia zeznał Iż będąc go w domu\n"
            "długow Nieboszczyka Michała Zmendy na ktorego dług\n"
            "Resia płaciła trzema młockom przez dwa dni iak nie\n"
            "wiem siła omłocili tak niewiem siła Jey Oddał na dług\n"
            "y siła Jey został winien ieszcze tenże przyznał ze y na żni\n"
            "wa dawała trunku y pieniędzy\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Niewiernym Lachmanem Szlomo\n"
            "wiczem y Resią Lendrowną Małzonkami Aktorami a Pozwa\n"
            "nym Janem Czeleiem ratione długu złotych N. 24 na ktory\n"
            "dług Aktorowie nic niewzięli y karta ich Opiewa aby był\n"
            "ten dług Oddany na raty bez Edekacyi Sąd Ninieyszy\n"
            "wyrozumiawszy Sprawy nakazuie aby Aktorowie w Piątek bli\n"
            "sko przyszły Jurament wykonali w Boznicy na Rodale iako"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "809",
        "pagina": "fol. 397v",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Jan Czelej / Ucciwy Jan Czeley], [Michał Zminda / Nieboszczyka Zmindy], [Szymon Marszałek / Pana Szymona Marszałka], [Wawrzyniec Pilaszkiewicz / Wawrzyniec Pilaszkiewicz], [Kasper Frankiewicz / Sławetny Kasper Frankiewicz Woyt Krasnicki], [Wojciech Pilaszkiewicz / Synowi Woyciechowi], [Stanisław Pilaszkiewicz / Stanisławowi], [Dominik Pilaszkiewicz / Dominikowi], [Grzegorz Pilaszkiewicz / Grzegorza Pilaszkiewicza]",
        "kategoria": "Dekret / Testament / Manifestacja",
        "opis_sprawy": "Dokończenie dekretu z Janem Czelejem (użytkującym grunt Zmindy); dyspozycja majątkowa wójta Wawrzyńca Pilaszkiewicza przed burmistrzem Kasprem Frankiewiczem i zięciem Szymonem Marszałkiem (podział domostwa, niwki Bębniańskiej, niwki za sadami i ogrodu Kozowskiego między synów Wojciecha, Stanisława, Dominika oraz zięcia Szymona); manifestacja Szymona Marszałka przeciw dłużnikom teścia.",
        "kwoty_i_podatki": "brak (podział domostwa, niwek i obsianego pola)",
        "transkrypcja": (
            "na tę kartę którą maią od Nieboszczyka Zmindy nic niewzięli\n"
            "po wykonanym zas Juramencie Ponieważ inszego sposobu\n"
            "niemasz do zapłacenia Aktorom ktoren dług aby zapłacił\n"
            "Ucciwy Jan Czeley ponieważ Jego Gruntu Nieboszczykowskie\n"
            "go zażywa\n"
            "Sub Eodem Actu\n"
            "Będąc Uproszoni od Pana Szymona Marszałka Widząc\n"
            "Oyca Żony Swoiey w słabości ciężkiey ktory będąc\n"
            "przy Wszelkiey dyspozycyi, takową dyspozycyą uczy\n"
            "nił naprzod Zacny Sławetny Kaspor Frankiewicz\n"
            "Woyt Krasnicki przy tych Osobach wyzey Wymienio\n"
            "nych Naprzod Synowi Woyciechowi Domostwo z Sto\n"
            "dołą y z Ogrodem, Stanisławowi y Dominikowi Ni\n"
            "wkę Bębniańską wedle miedzy Grzegorza Pilaszkiewicza\n"
            "z drugą Stronę miedzy Niwki Swierczynskiey. Panu\n"
            "Szymonowi Marszałkowi Zięciowi Swemu dekla\n"
            "rował Niwkę za Sadami y Ogrod Kozowski naprzeciw\n"
            "Domostwa, Statkow polnych żadnych się niezostało\n"
            "Domowemi iako to beczkami et id genus innemi Statka\n"
            "mi aby się podzielili, Pułłanek zas Pola zasianego\n"
            "wsieci maią wraz y wraz zasiewac aredowane ktory go\n"
            "będzie zasiewał powinien będzie płacic co się będzie\n"
            "należało iako do Skarbu tako do Miasta Osimina\n"
            "na długi, co się zostanie od długow to na Mszę Swiętą dac\n"
            "Sub Eodem Actu Wawrzyniec Pilaszkiewicz\n"
            "Przed tenże Urząd personaliter Stanąwszy Szymon Marszałek\n"
            "manifestował się przeciw tym dłużnikom ktorzy za Ży\n"
            "wota Oyca Żony Jego nieupominali się o długi ktorem in\n"
            "quantum by się upominali według rozkazu nieboszczyka\n"
            "Pana Wuyta a niemieli pewnych dokumentow to z niemi\n"
            "przez prawo puyść krom tych ktorym przyznał ten dług\n"
            "aby Onym zapłacono było"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "810",
        "pagina": "fol. 398r",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Lachman Szlomowicz / Niewierny Lachman Szlomowicz], [Resia Lendrówna / Resia Lendrowna Małzonkowie], [Michał Zminda / Nieboszczyka Michała Zmindy], [Jan Czelej / Ucciwy Jan Czeley Wuyt z Przedmiescia Piaski], [Maciej Rurzyński / Macieiu Rurzynskim Burmistrzu], [Andrzej Zdybiowicz / Andrzeiu Zdybiowiczu Ławniku], [Andrzej Sadowski / Andrzeiu Sadowskim], [Benedykt Strzałkowski / Benedykt Strzałkowski], [Antoni Brzostowicz / Antoni Prostopowicz?], [Jan Dąbrowski / Jana Dąbrowskiego], [Jan Sadowski / S. Jan Sadowski]",
        "kategoria": "Przysięga / Zastaw / Kwitacja",
        "opis_sprawy": "Wykonanie przysięgi na rodał w bożnicy 27 III 1730 r. przez Lachmana Szlomowicza i Resię Lendrównę oraz przejęcie przez wójta z Piasków Jana Czeleja 24 zł długu po Zmindzie (łącznie 42 zł na niwce Szafrankowskiej obok Benedykta Strzałkowskiego); kwitacja z ugody Antoniego Brzostowicza/Prostopowicza pobitego na jarmarku przez towarzysza Jana Dąbrowskiego przy świadku Janie Sadowskim.",
        "kwoty_i_podatki": "24 zł + 15 zł = 42 zł (dług na niwce Szafrankowskiej)",
        "transkrypcja": (
            "Działo się przy Urzędzie Oboynym Przysięgłym Krasnickim Dnia\n"
            "27 Marca 1730 Roku Iż maiąc dług Niewierny Lachman Szlo\n"
            "mowicz y Resia Lendrowna Małzonkowie Obywatele Krasniccy\n"
            "u Nieboszczyka Michała Zmindy Złotych N. 24 ktoren dług\n"
            "podiął się płacić Ucciwy Jan Czeley Wuyt z Przedmiescia Piaski\n"
            "z Dekretu naznaczonego Sub Actu Feria 4ta post Festum San\n"
            "cti Josephi 1730 iednak z taką Kondycyą aby pomienioni Lach\n"
            "man y Resia na tę kartę przysięgli że iako nic niewzięli od Nie\n"
            "boszczyka Zmindy a Jan Czeley aby iako Karta Opiewa ten\n"
            "dług zapłacił y takowe raty iakie maią między sobą Ci pomienio\n"
            "ni Małzonkowie wykonali Jurament w Boznicy na Rodale tegoż dnia iako wyżey\n"
            "ten Jurament wykonali przy Sław. Mężach Macieiu\n"
            "Rurzynskim Burmistrzu Andrzeiu Zdybiowiczu Ławniku\n"
            "Andrzeiu Sadowskim D.T.Z. Janie Czeleiu Woycie\n"
            "Przedmiescia Piaski W ktorym długu puscilismy pomienione\n"
            "mu Janowi Czeleiowi Niwkę Szafrankowską na ktorey ma dług\n"
            "także także u Nieboszczyka Michała Zmindy Złotych N. 15\n"
            "co czyni z Lachmanowym długiem Summy Złotych N. 42 na kto\n"
            "rey Niwce trzyma w długu Staie Niwki Benedykt Strzałkowski\n"
            "pierwsze od Rowow Tenże pomieniony Jan Czeley ma trzymac\n"
            "do tąd poki Summa Jego Oddana niebędzie\n"
            "Actum Coram Officio Composito Jurato\n"
            "Crasnicensi Feria 4ta ante Festo Solennis\n"
            "Resurrectionis Christi 1730 Ano\n"
            "Ia niżej na podpisie Wyrazony kładę tym Skryptem moim że\n"
            "będąc na Jarmarku w Krasniku po swiętnicy Niedzieli uwiodł\n"
            "się z Aktorem pobitym Imieniem nazwanego Jana Dąbrowskiego\n"
            "Towarzysza Konnego Junierskiego ktoren mu dał iak na Cyrulika\n"
            "tak y na Jego Cierpliwośc przed ktorym Urzędem strony so\n"
            "bie wymowili iako żaden do żadnego niema nic teraz y napo\n"
            "tym Więcey się nieupominając tylko takowey Ugody Stanęła\n"
            "na co się podpisuię Antoni [Brzostowicz / Prostopowicz?]\n"
            "[dopisek:] Świadek S. Jan Sadowski"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "811",
        "pagina": "fol. 398v",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Jędrzej Pąkowicz / Ucciwego Jędrzeia Pankowicza], [Szłoma Iziowicz / Niewierny Szłoma Iziowicz?], [Awner Kopłowicz / Niewiernemu Awnerowi Kopłowiczowi], [Michla / Michli], [Boruch Abramowicz / Boruchowi Abramowiczowi], [Małka / Małce Małzonkom], [Wawrzyniec Pilaszkiewicz / Wawrzyniec Pilaszkiewicz Prezydent], [Adam Wilczyński / Adam Wilczynski Burmistrz], [Andrzej Sadowski / Andrzey Sadowski], [Wojciech Pełka / Opatrznego Woyciecha Pełkę Woznego Mieyskiego], [Icek Jarosławski / Icka Jarosławskiego], [Szapsa Lewkowicz / Niewiernego Szapsę Lewkowicza]",
        "kategoria": "Intromisja / Wizja",
        "opis_sprawy": "Intromisja domu przy furtce (obok Jędrzeja Pąkowicza) sprzedanego przez Szłomę Iziowicza Awnerowi Kopłowiczowi z Michlą oraz Boruchowi Abramowiczowi z Małką za 260 zł (przez woźnego Wojciecha Pełkę pod zieloną rózgą); wizja zapadłej piwnicy na placu Icka Jarosławskiego po wykopaniu dołu przez Szapsę Lewkowicza.",
        "kwoty_i_podatki": "260 zł (cena domu przy furtce)",
        "transkrypcja": (
            "Actum Coram Officio Composito Jurato Crasnicen\n"
            "si Feria 2da ante Festum Solennis Resurrectio\n"
            "nis Christi 1730 Ao\n"
            "Intromissya Domu w tyłach przy Furtce leżącego z iedney\n"
            "Strony Drogi z drugiey Strony Ucciwego Jędrzeia Pankowicza\n"
            "ktoren Dom przedał Niewierny Szłoma [Iziowicz?] Niewier\n"
            "nemu Awnerowi Kopłowiczowi y Michli Żonie Jego\n"
            "y Boruchowi Abramowiczowi y Małce Małzonkom\n"
            "y Ich Sukcessorom za Summę Zł. 260 dat\n"
            "rował y wiecznemi Czasy rezygnował Oraz była Intromis\n"
            "sya tego Kawałka ktory przykupit u Jędrzeia Pankowi\n"
            "cza na ktorey Intromissyi byli Sław. Mężowie Wawrzyniec\n"
            "Pilaszkiewicz Prezydent na ten czas Adam Wilczynski\n"
            "Burmistrz Andrzey Sadowski D.T.Z. Ktorzy po trzy\n"
            "kroć Obwoławszy przez Opatrznego Woyciecha Pełkę\n"
            "Woznego Mieyskiego pod Zieloną rozgą Oddali\n"
            "Sub Eodem Actu\n"
            "Wizya placu Icka Jarosławskiego na ktorym placu zna\n"
            "czną szkodę widzieli Sław. Mężowie Wawrzyniec Pila\n"
            "szkiewicz y Adam Wilczynski Burmistrze ktorą ma\n"
            "przez Niewiernego Szapsę Lewkowicza dla dołu ktory\n"
            "kazał wybrać przez ktory dół piwnica się wali Icka\n"
            "Jarosławskiego"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "812",
        "pagina": "fol. 399r",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Moszek Lejzorowicz / Niewierny Moszek Leyzorowicz], [Epcia Pinkwasowa / Niewierney Epciowey Pinkwasowey], [Łukowski / Panem Łukowskim? Administratorem Struży], [Szłoma Lewkowicz / Niewierny Szłoma Lewkowicz Arendarz ze wsi Słodkowa], [Maryasz Jamiołkowski / Maryaszowi Jamiołkowi?]",
        "kategoria": "Protestacja",
        "opis_sprawy": "Protestacja Moszka Lejzorowicza przeciw Epci Pinkwasowej o zelżenie, rzucanie kamieniami i błotem oraz wyrwanie włosów z głowy i brody podczas wymierzania ulic przed administratorem i urzędem; początek protestacji Szłomy Lewkowicza arendarza ze Słodkowa o nocne pobicie na gościńcu przez Maryasza ze wsi Wilkołaza.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "Actum Crasnicii Coram Officio Composito Jurato\n"
            "Crasnicensi Feria 6ta post Festum Inventionis S. Cru\n"
            "cis Anno 1730\n"
            "Przed tenże Urząd personaliter Stanąwszy Niewierny Moszek Ley\n"
            "zorowicz Obywatel Krasnicki z wielkim Zalem Solennie się\n"
            "protestował przeciw Niewierney Epciowey Pinkwasowey ktora\n"
            "przyszedłszy z Mężem Swoim y Matką Swoią Pinkwasową do wy\n"
            "mierzania Ulic y placu z rozkazu J.W. Imci Pana Ordynata\n"
            "Pana y Dobrodzieja Naszego ktory to Ulicę wymierzał Im.\n"
            "P. [Łukowski?] Administrator Struży y Cały Urząd ten\n"
            "że pomieniona Pinkwasowa słowami nie Ucciwemi\n"
            "naprzod łajała y Matkę Jego ty kuro Czarownico y inne\n"
            "nie Ucciwe słowa mowiąc na protestanta ze cię kat zabi\n"
            "na fanty z torem zapłacić będę Co się iusz do woli nagadawszy\n"
            "słow nie Ucciwych nawziąwszy kamieni po kilka razy błotem\n"
            "a Ręce cisnąc na protestanta potym skoczyła do protestanta\n"
            "uchwyciwszy za włosy y zabrodę kilka razy w gębę protestantowi\n"
            "dała y Włosow iak z głowy tak z brody narwała ktore zaraz\n"
            "okazował przed Imcią Panem Administratorem y przed Urzędem\n"
            "ktory to Chałas y bicie protestantowi stał się przy prezencyi\n"
            "iak Imci Pana Administratora tako y przy Urzędzie któremi\n"
            "protestant to wszystko widzące y słyszące Oświadczył\n"
            "Actum Crasnicii Coram Officio Composito Jura\n"
            "to Crasnicensi Feria 2da ante Festum Ascen\n"
            "sionis Christi 1730 Anno\n"
            "Przed tenże Urząd personaliter Stanąwszy Niewierny Szło\n"
            "ma Lewkowicz Arendarz ze Wsi Słodkowa ktory bę\n"
            "dąc uderzony w nocy na widuk na gościńcu do Kraśnika\n"
            "idącemu y dużo z ranionemu na policzkach kłonicami\n"
            "na Łopatkach y na bokach z budow było razow\n"
            "Cztery Siniach y krwi zaszych ktoremu pobiciu daie"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "813",
        "pagina": "fol. 399v",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Maryasz Jamiołkowski / Maryaszowi Jamiołkowi ze Wsi Wilkołaza], [Kacper Sywoniowski / Ucciwy Kacper Sywoniowski?], [Jan Boguta / Janowi Bogucie], [Krzysztof Gzymek / Krzysztofowi Gzymkowi], [Józef Jardzyk / Jardzyka Jozefa syna], [Berek Oczyka / Berka Oczyki], [Berek Moszkowicz / Niewierny Berek Moskowicz], [Rochla Fajwelówna / Rochla Fajwelowna Małzonkowie], [Moszek Abramowicz / Niewiernemu Moskowi Abramowiczowi], [Wawrzyniec Pilaszkiewicz / Sław. Wawrzyniec Pilaszkiewicz], [Adam Wilczyński / Adam Wilczynski], [Andrzej Sadowski / Andrzey Sadowski]",
        "kategoria": "Protestacja / Intromisja",
        "opis_sprawy": "Dokończenie protestacji Szłomy Lewkowicza przeciw Maryaszowi ze wsi Wilkołaza; protestacja Kacpra Sywoniowskiego/Łykowskiego przeciw Janowi Bogucie, Krzysztofowi Gzymkowi, Jardzykowi i synowi Józefa o pobicie; intromisja domu w tyle Berka Oczyki (obok szkoły i ścieżki do furtki) sprzedanego przez Berka Moszkowicza i Rochlę Fajwelównę Moszkowi Abramowiczowi za 400 zł.",
        "kwoty_i_podatki": "400 zł (cena domu w tyle Berka Oczyki)",
        "transkrypcja": (
            "winę Maryaszowi [Jamiołkowi?] ze Wsi Wilkołaza co na\n"
            "padszy w Miescie bił co się mu podobało\n"
            "Sub Actu Feria 2da ante Festum\n"
            "in Caelum Ascensionis D. Jesu Christi\n"
            "Proxima 1730 Ao\n"
            "Przed tenże Urząd personaliter Stanąwszy Ucciwy Kacper [Sywoniowski?]\n"
            "z Wielkim Zalem protestował będąc okrwawio\n"
            "nym na Twarzy y zbitym po plecach nie wie nie\n"
            "będąc Winien Tudziesz y Wawrzynca Zasadnie\n"
            "go przy nim dostało się Jemu po głowie y po\n"
            "plecach na co wszystko Swiadectwo będzie kto\n"
            "rym zas daie Winę do pobicia Janowi Bogucie\n"
            "Krzysztofowi Gzymkowi Jardzyka Jozefa\n"
            "Syna\n"
            "Sub Eodem Actu\n"
            "Intromissya Domu w tyle Berka Oczyki wedle drogi publi\n"
            "czney z iedney strony Szkoły y Scieszki do Furtki z drugiey\n"
            "strony placow pustych ktoren Dom przedał Niewierny\n"
            "Berek Moskowicz y Rochla Faywelowna Małzonkowie\n"
            "Niewiernemu Moskowi Abramowiczowi z żoną y karczemkoce swoiey\n"
            "y Ich Sukcessorom za Summę Złotych Czterysta dali da\n"
            "rowali y wiecznemi Czasy przedali na ktorey Intromissyi\n"
            "byli Sław. Wawrzyniec Pilaszkiewicz Adam Wilczynski\n"
            "Andrzey Sadowski D.T.Z."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "814",
        "pagina": "fol. 400r",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Wojciech Tokarz / Ucciwy Woyciech Tokarz], [Mikołaj Nowaczek / Ucciwemu Mikołaiowi Nowaczkowi], [Samuel Wierzbowski / Wielmoznego Imci Pana Samuela Wierzbowskiego Ekonoma Generalnego], [Piotr Rodzenek / Ucciwego Piotra Rodzenka], [Szymon Wiatrek / Ucciwi Szymon Wiatrek], [Bartosz Rządkowski / Bartosz Rządkowski], [Stanisław Kilianek / Ucciwemu Stanisławowi Kiliankowi]",
        "kategoria": "Protestacja / Apelacja / Wizja",
        "opis_sprawy": "Protestacja i apelacja do Trybunału Wojciecha Tokarza przeciw Mikołajowi Nowaczkowi (zarzut niedotrzymania komplanacji na 30 zł według skryptu ekonoma generalnego Samuela Wierzbowskiego oraz sfałszowania ksiąg); wizja szkody w życie na 2 kopy na gruncie Piotra Rodzenka uczynionej przez bydło Stanisława Kilianka (taksatorzy Szymon Wiatrek i Bartosz Rządkowski) oraz skarga o zajechanie drogi.",
        "kwoty_i_podatki": "30 zł (komplanacja); 2 kopy żyta (szkoda)",
        "transkrypcja": (
            "Actum Crasnicii Coram Officio Consulari\n"
            "Feria 4ta post Pentecostes 1730\n"
            "Przed tenże Urząd personaliter Stanąwszy Ucciwy Woyciech To\n"
            "karz solennie się protestował naprzeciw Ucciwemu Mikołaio\n"
            "wi Nowaczkowi że protestant według Skryptu Wielmoznego\n"
            "Imci Pana Samuela Wierzbowskiego Ekonoma Generalnego\n"
            "Ordynacyi Zamoyskiey chcąc się zgodzić zaprosił do sie\n"
            "bie Ludzi tudziesz y ludzie będące z Strony Nowa\n"
            "czkowey ktorzy uwazyli aby dali protestantowi Mikołay\n"
            "Nowaczek Złotych Trzydzieści ktorey Komplanacyi prote\n"
            "stant nie kontentował się że Nowaczek iako Księgi także\n"
            "y Zapisy fałszywe ma co sobie dla prezentowania\n"
            "protestant Zapisow swoich Apellował do Trybuna\n"
            "łu\n"
            "Actum Crasnicii Coram Officio Consula\n"
            "ri Feria 3tia ante Festum Sancti Joannis\n"
            "Baptistae Proxa 1730\n"
            "Na Instancyą Ucciwego Piotra Rodzenka będąc Uproszeni\n"
            "Ucciwi Szymon Wiatrek Bartosz Rządkowski Ignacy Ro\n"
            "dzenek na Wizyą Żyta popasionego ktorzy uwazyli szko\n"
            "dy w tym Życie Kop dwie ktoremu popasieniu y szkodzie\n"
            "daie Winę Ucciwemu Stanisławowi Kiliankowi przy tym\n"
            "tenże pomieniony Piotr Rodzenek żalił się że będąc dru\n"
            "gą spółno na zażytku ku drodze publiczney pomieniony\n"
            "Piotr Rodzenek iadąc tą drogą zastąpił Kilianek na tey\n"
            "ze drodze chciał mu kłota rąbać mowiąc że iak więcey tą\n"
            "drogą będziesz ieździł to w tobie siekierę utopię Tenże Kilia\n"
            "nek na Gruncie Piotra Rodzenka zdzieraiąc to ich uysiąwszy\n"
            "w Jeremią krowy nagnaiąc rest powrzucał y w niwecz Ziemie\n"
            "żerdziami po Obracał"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "815",
        "pagina": "fol. 400v",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Katarzyna Nowacka / Ucciwa Katarzyna Nowacka], [Antonowa Skibska / Antonowey S...skiey?], [Wojciech Tokarz / Sław. Woyciech Tokarz], [Mikołaj Nowaczek / Ucciwego Mikołaia Nowaczka], [Wawrzyniec Pilaszkiewicz / Wawrzyniec Pilaszkiewicz Bur.], [Andrzej Zdybiowicz / Andrzey Zdybiowicz Ławnik], [Andrzej Sadowski / A. Sadowski], [Wojciech Pełka / Opatrznego Woyciecha Pełkę], [Jakub Łysko / Sław. Jakub Łysko], [Stanisław Kilianek / Stanisław Kilianek]",
        "kategoria": "Protestacja / Obdukcja / Intromisja",
        "opis_sprawy": "Protestacja i obdukcja ran Katarzyny Nowackiej przeciw Antonowej S...skiej o pobicie na drodze publicznej; intromisja z wigilii św. Piotra i Pawła 1730 r. po komplanacji przed ekonomem między Wojciechem Tokarzem a Mikołajem Nowaczkiem o dawne grunty i 4 ławki.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "Sub Eodem Actu\n"
            "Przed tenże Urząd personaliter Stanąwszy Ucciwa\n"
            "Katarzyna Nowacka z wielkim żalem będąc prawie\n"
            "iako Wdową lubo Męża maiąca Solennie się prote\n"
            "stowała y Obdukcyą uczyniła przeciw Antonowey [S...skiey?]\n"
            "ktora zapomniawszy Boiazni Imienia P.\n"
            "y Miłości Bliźniego na drodze publiczney pro\n"
            "testantce zastąpiwszy nie maiąc do niey żadney pre\n"
            "tensyi długu ani Vrazy protestantkę słowy nie\n"
            "Ucciwemi zbeształa krwawe razy pozadawała\n"
            "Twarz Obitą od ktorego pobicia opuchła y z Nosa\n"
            "krew protestantki Ciekła z ktoremi razami\n"
            "y twarzą skrwawioną przyszedłszy niewinnosc swo\n"
            "ią y pobicia swego pokazała\n"
            "Actum Cra. Coram Officio Consulari Prou\n"
            "ona 1730 Ano Die vero in Vigilia San. Petri\n"
            "et Pauli\n"
            "Intromissya Tokinaktory miał zapisy dawne od Lat\n"
            "100 y dwoch z dwoch Cekarz, nie maiąc Łaski Ucciwy\n"
            "Mikołay Nowaczek w tę łaskę w part się że pod swoią\n"
            "Cztere ławki nie miał ktory się skarżyli tak przed\n"
            "Wielmożnym Imcią Panem Ekonomem tak y przed\n"
            "Urzędem między Stronami stanęła Complanacya z wo\n"
            "li W. Imci Pana Ekonoma aby się pogodzili Więc\n"
            "Obiedwie Strony pogodziły się według Complanacyi y do\n"
            "Intromissyi Sław. Woyciech Tokarz Ucciwego Mikołaia\n"
            "przypuścił na ktorey Intromissyi byli Sław. Mężowie\n"
            "Wawrzyniec Pilaszkiewicz Bur. Stan: Andrzey Zdy\n"
            "biowicz Ławnik A. Sadowski D.T.Z. ktorzy pod zie\n"
            "loną rozgą według Prawa Maydeburskiego po trzy\n"
            "kroć obwoławszy przez Opatrznego Woyciecha Pełkę te ławki\n"
            "oddali przy ktorey Intromissyi byli Sła: Jakub Łysko\n"
            "Stanisław Kilianek y inni sąsiedzi"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "816",
        "pagina": "fol. 401r",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Andrzej Jacyniak / Andrzey Jacyniak], [Łukasz Chudy / Łukasz Chudy], [Wojciech Polak / u Woyciecha Polaka], [Wawrzyniec Kort / Ucciwego Wawrzynca Korta], [Jan Boguta / Ucciwemu Janowi Bogucie], [Józef Godowski / Jozef Godowski], [Marcinowa Grotkowa / Marcinowa Grotkowa]",
        "kategoria": "Rewers / Taksa",
        "opis_sprawy": "Rewers z 26 VI 1730 r. podpisany krzyżami przez Andrzeja Jacyniaka i Łukasza Chudego o odebraniu skradzionego wołu odnalezionego w lesie u Wojciecha Polaka; taksa wieprzków Wawrzyńca Korta (10 zł) na pokrycie 10-letniego długu 13 zł 15 gr u Jana Boguty (taksatorzy Józef Godowski i Marcinowa Grotkowa).",
        "kwoty_i_podatki": "13 zł 15 gr (dług); 10 zł (taksa wieprzków)",
        "transkrypcja": (
            "My niżey na podpisach Naszych Wyrażoni Ze my Odebrali w\n"
            "Miescie Krasniku Swego Woła prawdziwego ktory zginął był\n"
            "nam dnia Wczorayszego to iest od wieczora ktorego to Woła ukradli\n"
            "Złodziey ale się z ludźmi potykał od ktorych ony ślad poigli tego\n"
            "zas Woła do Lassa zaprowadził ten Złodziey zaprowadził ktorego\n"
            "Woła znawszy Złodzieia tego ktory go ukradł był y na niegos\n"
            "my porozumienie mieli Ten Złodziey znać musiał go z po\n"
            "wroza spuścił tego Woła bieżącego z Lassa znalazł u Woyciecha\n"
            "Polaka ktorego oddał ktory ten zas iest takowey maści był\n"
            "głowy łysey w lecieck sredni na co się iako pisać nie u\n"
            "miejący Swemi rękami Własnemi kładziemy Znaki Krzy\n"
            "ża Swiętego inquantum by się zas miał kto inszy Odezwac\n"
            "albo wopnoc w tego Woła to my powinni rozsądzić będziemy\n"
            "gdziekolwiek iako nasz prawdziwy iest Datt w Krasni\n"
            "ku d. 26 Junii 1730 Ao\n"
            "Andrzey Jacyniak +\n"
            "Łukasz Chudy +\n"
            "Mieszczanie Urzędowscy\n"
            "Działo się w Urzędzie Burmistrzowskim\n"
            "Dnia Wtorkowego przed Swiętym Przemienie\n"
            "nia Panskiego 1730 Roku\n"
            "Taxa Wieprzkow Ucciwego Wawrzynca Korta ktoren będąc Winien\n"
            "Ucciwemu Janowi Bogucie od Lat dziesięciu Złotych Trzynascie y\n"
            "groszy piętnascie Ktore Wieprzki własne oddał Ucciwemu Janowi\n"
            "Bogucie niemogąc Odebrać pomieniony Jan Boguta Swego długu\n"
            "przez tak długi czas upominaiąc się y odsyłaiąc Jego Ludzmi\n"
            "aby mu Oddał pomieniony dług nie oddawał ktore Wieprzki\n"
            "Otaxowano Złotych dziesięc na ktorey taxie byli Sław. [Ignacy?]\n"
            "[Kępiński?] Jozef Godowski Marcinowa Grotkowa"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "817",
        "pagina": "fol. 401v",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Janowa Barankowiczowa / Sław. Janowa Barankowiczowa], [Kazimierz Barankowicz / Kazimirzowi Barankowiczowi], [Maryasz Nagórski / Ucciwego Maryasza Nagorskiego], [Michał Grymuza / Michała Grymuzy], [Jan Barankowicz / Sław. Jan Barankowicz], [Andrzej Sadowski / Andrzey Sadowski], [Łukasz Wójcik / Ucciwy Łukasz Woycik], [Jan Małborski / Jan Małborski], [Kazimierz Pilaszkiewicz / Kazimirzowi], [Sebastyan Pilaszkiewicz / Sebastyanowi Synowcowi Jego]",
        "kategoria": "Protestacja / Wizja / Rozmierzenie",
        "opis_sprawy": "Protestacja Janowej Barankowiczowej przeciw Kazimierzowi Barankowiczowi o rozcięcie ucha, głowy i palca kamieniem przy zabieraniu chust; wizja 50 snopów szkody w jęczmieniu Maryasza Nagórskiego (20 sn.) i Michała Grymuzy (30 sn.) przez gęsi Jana Małborskiego i młynarki podmiejskiej; początek rozmierzenia ogródka za młynem grzebiennym (86 łokci dla Kazimierza i synowca Sebastyana).",
        "kwoty_i_podatki": "50 snopów jęczmienia (20 + 30); 86 łokci (11 zagonów)",
        "transkrypcja": (
            "Actum Crasnicii Coram Officio Consulari Feria\n"
            "4ta ante Festum Transfigurationis Domini 1730\n"
            "Przed tymże Urzędem personaliter stanąwszy Sław. Janowa Barankowiczowa\n"
            "z wielkim Zalem będąc skrwawioną y Ucho Prawe odłonka kamieniem\n"
            "obcięte y głowa stłuczona y palec u lewey ręki na samym członku u pazno\n"
            "kcia kamieniem przecięty Solennie się protestowała przeciw Kazimirzowi\n"
            "Barankowiczowi ktory wlazłszy prawie złodzieyskim sposobem Chusty po zabierawszy protestan\n"
            "tka mowiła co ty robisz za co ty bierzesz po złodzieysku On się rozgnie\n"
            "wawszy kamieniem cisnął y poraził protestantkę upadłszy na Ziemie zamro\n"
            "czona On wpadłszy do Izby wziął poduszki\n"
            "Actum Crasnicii Coram Officio Consulari\n"
            "Feria 5ta post Festum Assumptionis\n"
            "Beatissimae Virginis Mariae 1730 Ao\n"
            "Wizya szkody w Jęczmieniu na Szorach Ucciwego Marya\n"
            "sza Nagorskiego y Michała Grymuzy w ktorym Jęczmieniu\n"
            "uznali Ludzie szkody na Snopow N. 50 u Maryasza\n"
            "Nagorskiego sn. N. 20 u Michała Grymuzy sn. N. 30\n"
            "na ktorey Uwadze byli Sław. Jan Barankowicz An\n"
            "drzey Sadowski Ucciwy Łukasz Woycik ktory szkodę\n"
            "poczynili Jan Małborski y Młynarka Podmiej\n"
            "ska Gęsiami swemi ktorych po stadzie chowali\n"
            "Actum Crasnicii Coram Officio Consulari Feria 2da ante Festo\n"
            "Sancti Bartholomaei 1730 Ano\n"
            "Rozmierzanie Ogrodka za Młynem Grzebiennym leżącego\n"
            "ktory Ogrodek trzymał przez kilkanascie Lat do Młyna\n"
            "do Młyna a ten Ogrodek należy się ab antiquo Bartosz\n"
            "Kazimirzowi y Sebastyanowi Synowcowi Jego ktorego Ogroda\n"
            "wymierzyło Ludzi łokci Osmdziesiąt y Sześć na tymże grun\n"
            "cie było z pierwienia zagonow Jedenascie ktorym termi\n"
            "na ten Rok 1730 aby się Bartoszowie podzielili iako roz"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "818",
        "pagina": "fol. 402r",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Kazimierz Jeziorkowski / Imci Pana Kazimirza Jeziorkowskiego Administratora Strużego], [Andrzej Sadowski / Andrzey Sadowski], [Andrzej Zdybiowicz / Andrzey Zdybiowicz], [Jakub Łysko / Jakub Łysko Ławnicy], [Jan Czelej / Ucciwy Jan Czeley Wuyt z Przedmiescia Piaski], [Walanna Lubrzycka / Ucciwa Walanna Lubrzycka], [Łusielski / Magistrowi Łusielskiemu?], [Wigdor / u Wigdora], [Jan Małborski / Ucciwy Jan Małborski], [Jakub Troyczak / Ucciwemu Jakubowi Troyczakowi], [Maryasz / Maryaszowi Straznikowi], [Mikołaj Gzymek / Ucciwy Mikołay Gzymek]",
        "kategoria": "Rozmierzenie / Obdukcja / Protestacja",
        "opis_sprawy": "Dokończenie rozmierzenia ogródka po 43 łokcie z rozkazu administratora Kazimierza Jeziorkowskiego; obdukcja pobitej Walanny Lubrzyckiej przez magistra Łusielskiego budującego u Wigdora; protestacja Jana Małborskiego przeciw Jakubowi Troyczakowi i Maryaszowi strażnikowi o pobicie na paszy w nocy; początek obdukcji ran Mikołaja Gzymka.",
        "kwoty_i_podatki": "43 łokcie (połowa ogródka)",
        "transkrypcja": (
            "kaz Imci Pana Kazimirza Jeziorkowskiego Administratora Stru\n"
            "żego na przyszłe zas czasy aby per medium tego Ogrodka ma\n"
            "ią między się rozebrac po łokci Czterdziesci y trzy na ktorym\n"
            "rozmierzaniu byli Sław. Mężowie Andrzey Sadowski D.T.Z.\n"
            "Andrzey Zdybiowicz Jakub Łysko Ławnicy Ucciwy Jan Czeley\n"
            "Wuyt z Przedmiescia Piaski\n"
            "Sub Eodem Actu\n"
            "Przed tenże Urząd personaliter stanąwszy Ucciwa Walanna Lubrzy\n"
            "cka będąc ciężko pobitą y pokaliczoną naprzod Głowa kijem pobita\n"
            "na ręce prawey raz kijem przecięty na samym Stawie y kosci za\n"
            "puszczona na pułtora członka na tey ręce rany kijem stłuczone raz\n"
            "sini na dłoni w poprzek a wzdłuż na pułtora palca na łopatce\n"
            "prawey także raz to trzeci członek nad łokciem wzdłuż\n"
            "w ręce raz szeroki od łoni na nodze lewey nad kolanem\n"
            "na myszkow w tyle raz o dwie dłoni Oko lewe podbite te Wszy\n"
            "stkie razy krom przeciętego na ręce sinie spuchłe y krwią zaszłe\n"
            "ktoremu pobiciu daie Winę Magistrowi [Łusielskiemu?] co buduje\n"
            "u Wigdora nawed dziewięciu Jey kolano o ziemię uderzywszy\n"
            "skurę zbił\n"
            "Actum Crasnicii Coram Officio Consulari Feria 4ta\n"
            "in Vigilia Sancti Bartholomaei 1730 Ao\n"
            "Przed tenże Urząd personaliter stanąwszy Ucciwy Jan Małborski z wielkim\n"
            "zalem Solennie protestował przeciw Ucciwemu Jakubowi Troyczakowi\n"
            "y Maryaszowi Straznikowi na paszy w nocy protestanta niewin\n"
            "nego kłonicami zbili co protestant pokazał y rękę ktora spuchła\n"
            "sina y skora zbita y na biodry narzekał protestant asz protestant\n"
            "musiał od swoich koni uciec y gdyby był nie uciekł to by\n"
            "ię protestantowi mogło więcey było dostac nawed y postawie y przy\n"
            "krycie z sobą zabrali y Uzdy\n"
            "Actum Crasnicii Coram Officio Consulari in\n"
            "Crastino Sancti Augustini 1730 Ao\n"
            "Przed tenże Urząd personaliter stanąwszy Ucciwy Mikołay"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "819",
        "pagina": "fol. 402v",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Mikołaj Gzymek / Gzymek], [Wojciech Frankiewicz / Woyciechowi Frankiewiczowi młodzianowi], [Wojciech Mich / Ucciwy Woyciech Mich], [Jędrzejowa Gzymkowa / Ucciwey Jędrzeiowey Gzymkowey Marce Żony Swoiey], [Andrzej Sadowski / Andrzey Sadowski], [Andrzej Zdybiowicz / Andrzey Zdybiowicz Ławnik], [Jakub Troyczak / Ucciwy Jakub Troyczak], [Jędrzej Boguta / Ucciwy Jędrzey Boguta], [Lednicki / Imci Xiędzu Lednickiemu]",
        "kategoria": "Obdukcja / Protestacja",
        "opis_sprawy": "Dokończenie obdukcji ran Mikołaja Gzymka zadanych przez młodziana Wojciecha Frankiewicza; protestacja Wojciecha Micha przeciw teściowej Jędrzejowej Gzymkowej o zabieranie lepszego żyta z miotłą (wizja Andrzeja Sadowskiego, Andrzeja Zdybiowicza i Jakuba Troyczaka); obdukcja ran Jędrzeja Boguty pobitego przez księdza Lednickiego.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "Gzymek z wielkim Zalem będąc poranionym w kilku mieyscach\n"
            "y krwią oblanym ktory takowe pokazał rany na prawym\n"
            "rogu Głowy rana wzdłuż na Członek na Czole ran\n"
            "trzy Kamieniem poprzecinanych y po licu podrapany\n"
            "y pobity przez co Obducent wielkie ma Omieszkanie w ro\n"
            "botach swoich gdyż ani kosic ani inney roboty robić\n"
            "może dla pozadawanych rąn ktoremu dał Winę Woyciecho\n"
            "wi Frankiewiczowi młodzianowi\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem personaliter Stanąwszy Ucciwy Woyciech\n"
            "Mich z wielkim zalem protestował się przeciw Ucciwey\n"
            "Jędrzeiowey Gzymkowey Marce Żony Swoiey ktora nie uwa\n"
            "żając na krew swą przed roznemi Ludzmi udata y na\n"
            "konią iakoby miał protestant Jey Żyto pozabierać gorsze\n"
            "a lepsze dac ktorego to protestanta Żyto w polu zostat\n"
            "Stoiąc wywodził do Swego Żyta y do Jey ktorzy Żyto\n"
            "Ludzie widzieli że iest Jey lepsze a Jego Gorsze\n"
            "Żyto z miotlicą a Jey bez Miotlicy ktore snopy prezen\n"
            "tować będzie przed Sądem Jey ieden a swoy drugi na\n"
            "tey Wizyi byli Starsi Mężowie Andrzey Sadowski D.T.Z.\n"
            "Andrzey Zdybiowicz Ławnik Ucciwy Jakub Troyczak\n"
            "Actum Crasnicii Coram Officio Consulari\n"
            "Feria 6ta post Festum Sanctae Crucis 1730\n"
            "Przed tenże Urząd personaliter Stanąwszy Ucciwy Jędrzey Boguta będąc\n"
            "dużo pobitym po gębie takowe pokazał rany na prawey ręce\n"
            "łokieć sinie zapuchły y krwią zaszły na Ramieniu raz sini y dużo\n"
            "ze skory oczłonek y nabok dużo utyskował co ktorzemu\n"
            "pobiciu twoiem uderzony podiera daie Winę Imci Xiędzu\n"
            "Lednickiemu ktoremu nie winien nic"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "820",
        "pagina": "fol. 403r",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Wawrzyniec Lednicki / Admodum Rndus Dnus Laurentius Lednicki], [Marcin Pawłowski / Martino Pawłowski], [Andrzej Boguta / Hon. Andream Boguta], [Jan Szydłowski / Nobili Joanni Szydłowski]",
        "kategoria": "Protestacja (łac.)",
        "opis_sprawy": "Łacińska protestacja księdza Wawrzyńca Lednickiego (w asyście kanonika regularnego Marcina Pawłowskiego) przeciw Andrzejowi Bogucie o wywołanie skandalu i hałasów w kaplicy we wsi Rzeczyca Księża oraz w folwarku wobec administratora Jana Szydłowskiego i o pokątną próbę sprzedaży dworskiego zwierzęcia.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "Sub Eodem Actu et Feria\n"
            "Personaliter Veniens Admod. Rndus Dnus Lednicki associa\n"
            "to Sibi Rdndo Martino Pawłowski utroque Veniente Ca\n"
            "niconis Lateranensibus Canon. Cra. testibus publice Coram\n"
            "Eodem Officio Advocatiali et Scabinali Crasnicensi\n"
            "idem principaliter veniens solenniter protestatus est\n"
            "in et Contra Hon. Andr. Boguta Ante Oppidanum\n"
            "Crasnicensem quia ille non attenta Ecclesiasticarum\n"
            "Legum Observantia imo non attento timore Dei\n"
            "Sanctitatem in Ecclesia Sua observare Jubentis —\n"
            "Ausus est Circa Fas et Decorum in Capella\n"
            "Dedicata Villae Rzeczyca Vulgo Xięża dicta\n"
            "Clamores publice cum Scandalo devotorum tem\n"
            "pore Solennitatis excitare, Nec in hoc temerario\n"
            "Ausu persistens neque rogatus neque Vocatus Veniens\n"
            "ad Curiam Rzeczycensem Varia Media ad Jurgia\n"
            "et rixas proponebat Nobili Joanni Szydłowski\n"
            "Eiusdem Curiae Bonorum Administratori Quin i\n"
            "mo pacificam Visitationem Confraternitatis perver\n"
            "tendo Ausus est Casum Domesticum inscio Do\n"
            "mino ex praedio ejusdem Curiae privatim Oblatus\n"
            "Supradicto A.R.D. Laurentio Lednicki Promotori\n"
            "Confraternitatis SS. Rosarii Vendere sub Titulo et\n"
            "Conditione proposita ab Eodem Venditore Emptionis\n"
            "illo Mussi. Et quoniam Supradictus A.R.D."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "821",
        "pagina": "fol. 403v",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Wawrzyniec Lednicki / Laurentius Lednicki], [Andrzej Boguta / Andream Boguta], [Szymon Marszałek / Ucciwemu Szymonowi Marszałkowi], [Adam Wilczyński / Sławetnemu Adamowi Wilczynskiemu], [Łukasz Wójcik / Łukasz Wuycik], [Stanisław Boryk / Stanisław Boryk], [Maryasz Rudkowski / Maryasz Rudkowski]",
        "kategoria": "Protestacja (łac.) / Wizja",
        "opis_sprawy": "Dokończenie łacińskiej protestacji księdza Wawrzyńca Lednickiego przeciw Andrzejowi Bogucie o znieważenie; wizja szkody wyrządzonej przez świnie w tatarce Szymona Marszałka (5 kóp) i Adama Wilczyńskiego (1,5 kopy), oszacowana przez Łukasza Wójcika, Stanisława Boryka i Maryasza Rudkowskiego.",
        "kwoty_i_podatki": "5 kóp tatarki (Marszałek); 1,5 kopy tatarki (Wilczyński)",
        "transkrypcja": (
            "Laurentius Lednicki attendens Casum esse domesticum\n"
            "ex Curia Rzeczycensi dixerat eidem Supradicto An\n"
            "dreae Boguta uti proprio Dno Sibi esse reddendum\n"
            "Ideoque immediate Citatus et specificatus Andreas Bogu\n"
            "ta Variis Verbis injuriosis Contumeliosis scomma\n"
            "ticis Honorem Famamque perpetuam diminuendo\n"
            "in praesentia multorum Fide et Hne Dignorum\n"
            "dehonestavit. Quae Scandalosa Verba cum\n"
            "sint maxime Scandalosa ideo ad Privatam Inquisi\n"
            "tionem Testium Ejusmodi Verborum auditorum\n"
            "Conserventur. Circa Vero Eandem Contumeliam\n"
            "Sibi Verbaliter Irrogatam A.R.D. Laurentius\n"
            "Lednicki contra Supra dictum Andream Boguta\n"
            "iterum atque iterum Solenniter protestatur Quod\n"
            "Actis praesentibus insertum susceptum est\n"
            "Actum Coram Officio Consulari Crasnicensi Feria 2da\n"
            "ante Festum Sancti Michaelis 1730 Ano\n"
            "Wizya szkody poczynioney Swiniami w tatarce Ucciwemu\n"
            "Szymonowi Marszałkowi na Niwce tudziesz y Sławe\n"
            "tnemu Adamowi Wilczynskiemu ktorey szkody\n"
            "uznali Ucciwi Mężowie Łukasz Wuycik Stanisław\n"
            "Boryk Maryasz Rudkowski ktorzy pod sumieniem\n"
            "takową szkodę uznali naprzod tatarki przyirzali że\n"
            "szkody było Ucciwemu Szymonowi Marszałkowi kop pięc\n"
            "Panu Wilczynskiemu pułtory kopy co przy samey Chatcie\n"
            "a co zas w polu daley nie trzeba y Oka pokazywać kto\n"
            "tey szkodzie daią winę co są y mieszkaią blisko tey tatarki"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "822",
        "pagina": "fol. 404r",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Adam Wilczyński / Sławetny Pan Wilczynski Prezydent], [Kasper Frankiewicz / Nieboszczyka Sławetnego Kaspra Frankiewicza Woyta], [Wojciech Frankiewicz / Woyciechowi], [Stanisław Frankiewicz / Stanisławowi], [Andrzej Zdybiowicz / Sław. Andrzey Zdybiowicz], [Maciej Rurzyński / Sław. Panu Macieiowi Rurzynskiemu], [Józef Koza / Jozef Koza]",
        "kategoria": "Protestacja / Urząd / Obdukcja",
        "opis_sprawy": "Protestacja prezydenta Adama Wilczyńskiego przeciw synom nieboszczyka wójta Kaspra Frankiewicza (Wojciechowi i Stanisławowi) o najście rezydencji i pobicie pięściami; przekazanie przez burmistrza Adama Wilczyńskiego prezydencji Maciejowi Rurzyńskiemu na ćwierć roku wraz z pieniędzmi; obdukcja ran Józefa Kozy (odcięty mały palec prawej ręki, rany głowy).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "Actum Crasnicii Coram Officio Consulari Feria\n"
            "3tia ante Festum Sancti Michaelis 1730 Ano\n"
            "Będąc na ten czas Sławetny Pan Wilczynski Prezydentem\n"
            "Krasnickim protestował się Iz nie będąc Winien Nieboszczyka\n"
            "Sławetnego Kaspra Frankiewicza Woyta Synom Woyciechowi y Stanisławowi\n"
            "ktorzy protestanta zaszedszy na Rezydencyi wziąwszy za łeb\n"
            "Woyciech y pięściami bił y gdyby nie byli przy tym Sław. Andrzey\n"
            "Zdybiowicz y Straznik Mieyski to by protestanta mogli byli\n"
            "lepiej dobic albo y zabic\n"
            "Actum Crasnicii Coram Officio Advocatiali\n"
            "Consulari et Scabinali Jurato Crasnicensi\n"
            "Feria 4ta ante Festum Sancti Michaelis\n"
            "1730 Ano\n"
            "Przed tymże Urzędem Sławetny Pan Adam Wilczyn\n"
            "ski Burmistrz Oddał Prezydencyą Sław. Panu Macie\n"
            "iowi Rurzynskiemu na Cwierc Roku y wszystek porzą\n"
            "dek zdał z Siebie pomienionemu Panu Rurzynskiemu\n"
            "Actum Crasnicii Coram Officio Consulari Feria\n"
            "4ta Ipso Festo Sancti Francisci Confessoris\n"
            "1730 Ano\n"
            "Obductio Vulnerum pobitych Kozow Braci rodzonych\n"
            "y innych naprzod Jozef Koza pokazał takowe razy na prawey\n"
            "ręce palec mały ktory się nazywa Upowey do połowy członek\n"
            "cięty członek przecięty przy pięści na wylot ktory palec\n"
            "wisiał y Kaliką iusz na ten palec będzie gdyz żyły\n"
            "zwierzchnie pocięte y Kostka tenże ranow trzy podawał\n"
            "rany ze ręce Od ktorych razow ręka opuchła y od tego\n"
            "palca obciętego od pięści aż do Łokcia tenże na głowie\n"
            "nad prawym uchem rasy pokazał na członek dwa wzdłuż aż\n"
            "do kości Item tenże nad lewym uchem ranę pokazał podłuż"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "823",
        "pagina": "fol. 404v",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Józef Koza / Brat Jego młodszy], [Wojciech Koza / Trzeci Brat Woyciech], [Mikołaj Gzymek / Mikołay Gzymek], [Józef Bawiśłowicz / Jozefa Bawisłowicza], [Wojciech Raczyński / Pocztowy Woyciech Raczynski]",
        "kategoria": "Obdukcja",
        "opis_sprawy": "Dokończenie obdukcji ran braci Kozów (młodszego brata i trzeciego brata Wojciecha) oraz Mikołaja Gzymka (rana od kamienia na czole); oględziny na afektację rotmistrza Skarbu Solnego JKM pobitego towarzysza Józefa Bawiśłowicza i pocztowego Wojciecha Raczyńskiego.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "na trzy Członki tylko że nie bardzo szkodliwą alias wcale\n"
            "nie bardzo głęboką pod szyją Supan przecięty na członek\n"
            "podszewka cała tylko raz na paznogcie stłuczony y krwią\n"
            "zaszły Sub Eodem Actu\n"
            "Brat Jego młodszy takowe razy pokazał prawą rękę\n"
            "ze od samey pięści aż niemal do samego ramienia\n"
            "opuchła iako poduszka y krwią zaszła na samym Ło\n"
            "kciu Trzeci Brat Woyciech takowy pokazał raz na\n"
            "ramieniu Łokciu samym przecięty niebardzo szkodliwie\n"
            "na członek Sukmana nowa Czarna y koszula przecię\n"
            "ta Sub Eodem Actu\n"
            "Mikołay Gzymek pokazał raz przecięty Kamieniem na\n"
            "samym Czole wzdłuż o członek tylko tym niewie od kogo\n"
            "Sub Eodem Actu\n"
            "Na Affektacyą Imci Pana Rotmistrza Skarbu Solnego JKM\n"
            "Kondescendował Urząd na Oglądanie Towarzysza Jozefa Bawisłowicza pobite\n"
            "go y Pocztowego Naprzod Towarzysz takowe pokazał razy\n"
            "na głowie nad prawym Uchem raz o członek wzdłuż do\n"
            "kości przecięte ręka lewa we dwoch mieyscach sinia\n"
            "a na pięści spuchła od Łokcia do pięści Pocztowy\n"
            "Woyciech Raczynski takowe pokazał nad Uchem pra\n"
            "wym raz wzdłuż na pułtora Członka przecięty raz\n"
            "aż do kości y kosc widać było ręka prawa od pobicia\n"
            "od samey pięści aż do ramienia iako poduszka spuchła\n"
            "lewa ręka opuchła od pięści po łokieć na ramieniu\n"
            "kamieniem stłuczona y skora zbita na plecy utyskuiąc\n"
            "y na dwie członki ze bardzo zbity"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "824",
        "pagina": "fol. 405r",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Franciszek Kosidło / Franciszek Kosidło], [Stanisław Kidacki / Ucciwi Stanisław Kidacki], [Maryasz Koszykowicz / Maryasz Koszykowicz], [Jan Chordejowski / Sław. Chordejowskiemu], [Grzegorz Kępa / Grzegorz Kępa], [Sebastyan Świtkowski / Ucciwym Sebastyanem Switkowskim], [Piotr Połokowicz / Ucciwym Piotrem Połokowiczem]",
        "kategoria": "Obdukcja / Protestacja / Dekret",
        "opis_sprawy": "Obdukcja ran Franciszka Kosidły; protestacja Stanisława Kidackiego i Maryasza Koszykowicza przeciw Chordejowskiemu o ciskanie kamieniami w domy i w winiarnię, gdzie mieszka Grzegorz Kępa, oraz o znieważenie Kidackiego; początek sprawy Sebastyana Świtkowskiego przeciw Piotrowi Połokowiczowi o pacierze warte 8 zł.",
        "kwoty_i_podatki": "8 zł (wartość pacierzy)",
        "transkrypcja": (
            "Sub Eodem Actu\n"
            "Franciszek Kosidło stawał przyszedłszy iż pokazał czuprynę\n"
            "we dwoch mieyscach przeciętą baranoka na ręce obiedwie uty\n"
            "skował że był pobity lubo znakow nie było sinich a to tak\n"
            "powiedział tenże Obducent zem gotow nato Sumieniem\n"
            "poprawic iakom był pobity a żadney Okazyi nie dałem\n"
            "nikomu\n"
            "Sub Eodem Actu\n"
            "Actum Crasnicii Coram Officio Consulari Feria 2da\n"
            "ante Festum Sancti Simonis et Judae 1730 Ano\n"
            "Przed tymże Urzędem personaliter stanąwszy Ucciwi Stani\n"
            "sław Kidacki y Maryasz Koszykowicz Solennie się pro\n"
            "testował przeciw Sław. Chordejowskiemu Iż On na protestan\n"
            "tow Ich domy kamieniami ciskał y bił Kamieniami Mat\n"
            "kę Koszykowicza kamieniem w bok uderzył Item Stanisław\n"
            "Kidacki protestował się że na niego wołał ty Chłopie Chamie\n"
            "Jakom Stat ranny aby swoiey Matce szyię Uciął takie y to\n"
            "bie uczynię y naszedłszy z młodszemi bez konsensu Panów Bur\n"
            "mistrzow y kazał młodszym do Więzienia brać nie będąc o to\n"
            "nic winni Item w nocy niemal przez całą noc do winiarni\n"
            "gdzie mieszka Grzegorz Kępa tenże pomieniony Chordejowski\n"
            "kamieniami ciskał we drzwi y publicznemi słowy bezcest\n"
            "wołał na co protestanci Swiadkow maią\n"
            "Actum Crasnicii Coram Officio Consulari Jurato Crasnicensi\n"
            "Feria 4ta ante Festum Sanctorum Simonis et Judae 1730\n"
            "W sprawie y Akcyi między Ucciwym Sebastyanem Switkowskim\n"
            "Aktorem a Pozwanym Ucciwym Piotrem Połokowiczem y Mał\n"
            "zonką Jego ato ratione Pacierzy ktore sobie Aktorowie preten\n"
            "duią złotych Osm ktorych pacierzy przyznała Aktorka Ma\n"
            "łzonka pozwanego Pozwana zas się wymawia że ia przycho\n"
            "dzę do koscioła położyłam na stole ktore pacierze wzięły"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "825",
        "pagina": "fol. 405v",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Sebastyan Świtkowski / Aktor], [Piotr Połokowicz / pozwani], [Maciej Koszykowicz / Ucciwym Matyaszem Koszykowiczem], [Mikołaj Wolak / Mikołaiem Wolakami], [Piotr Wolak / Piotrem Wolakami Bracią rodzonemi], [Mikołaj Okuń / Sławetny Mikołay Okun Cechmistrz Kunsztu Szewskiego], [Jan Chordejowski / Sław. Janowi Chordejowskiemu]",
        "kategoria": "Dekret / Długi / Protestacja",
        "opis_sprawy": "Dokończenie dekretu Sebastyana Świtkowskiego z Piotrem Połokowiczem o pacierze (nakaz przysięgi aktora i jego żony, zakład 12 grzywien); dekret Macieja Koszykowicza przeciw braciom Mikołajowi i Piotrowi Wolakom o 8 zł długu w dwóch ratach po 4 zł; protestacja cechmistrza szewskiego Mikołaja Okunia przeciw Janowi Chordejowskiemu o publiczne obelgi wobec szewców.",
        "kwoty_i_podatki": "12 grzywien (zakład w sprawie pacierzy); 8 zł (2 raty po 4 zł długu Wolaków)",
        "transkrypcja": (
            "y onemi się upuca bawiły ale się pozwana wymawia że te pacier\n"
            "nie wiem gdzie się podziały Sąd Ninieyszy Sprawy Między\n"
            "Stronami Strutynowawszy nakazuie aby Aktor iako Jura\n"
            "mentem zeznał y z Swoią Małzonką iako niewidzieli tych\n"
            "pacierzy ani Ich od dzieci odbierali ani niewiedzą gdzie\n"
            "by się podziały y na to maią Juramentem poprawic Siłę te\n"
            "pacierze mogły Warty byc Ktory Jurament maią wykonać\n"
            "da Bog w przyszły Piątek po wykonanym zas Juramencie\n"
            "maią pozwani zapłacic na co przysięgą Między Stronami\n"
            "zas Vadia ktora by napotym Strona Stronie miała dac Okazyą\n"
            "albo iakie Złodzieystwo zadac względem tych pacierzy\n"
            "ta Strona ma dac Grzywien nie Odpuszczonych N. 12 per\n"
            "medium parti et Judicio y Więzienia Niedziel dwie siedzieć\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Ucciwym Matyaszem Koszykowiczem\n"
            "Aktorem a Pozwanemi Mikołaiem y Piotrem Wolakami bracią rodzonemi ato ra\n"
            "tione długu Aktorowego resztę Złotych Osmiu ktore Złotych\n"
            "Osm Sąd Ninieyszy nakazuie aby dwiema ratami wypłacili\n"
            "pierwsza rata na Swięty Marcin Złotych 4 druga zas Złotych\n"
            "N. 4 na S. Trzech Krolow w Roku 1731 bez żadnych prawnych\n"
            "terminow a inquantum by nie oddali według rat to iak Wol\n"
            "będzie zagrabić lub do więzienia wsadzić z ktorego niewyni\n"
            "dzie poki nie uspokoi Aktora\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem Solennie się protestowali Sławetny Mikołay\n"
            "Okun Cechmistrz Kunsztu Szewskiego y z Bracią Swoią przeciw\n"
            "Sław. Janowi Chordejowskiemu y Wołał publicznie na\n"
            "głos ze co szewc to y pies y żydowskie prawo maią"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "826",
        "pagina": "fol. 406r",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Maryasz Pasierb Wilczyński / Ucciwego Maryasza Pasierba Wilczynskiego], [Tomasz Młynarczyk / Ucciwy Tomasz Młynarczyk], [Józef Zdyb / Jozef Zdyb], [Jędrzej Peronek / Jędrzeiem Peronkiem?], [Jan Posoniak / Ucciwy Jan Posoniak], [Słupa / Słupa?]",
        "kategoria": "Inkwizycja / Dekret",
        "opis_sprawy": "Inkwizycja na instancję Maryasza Pasierba Wilczyńskiego (zeznania Tomasza Młynarczyka i Jana Posoniaka) w sprawie pobicia świni przez Józefa Zdyba, który gnał stado z Jędrzejem Peronkiem i Słupą, wskutek czego stara samica zdechła trzeciego dnia; początek dekretu przeciw Józefowi Zdybowi.",
        "kwoty_i_podatki": "brak (wzmianka o 10 świniach i zdechłej starej samicy)",
        "transkrypcja": (
            "Actum Crasnicii Coram Officio Consu\n"
            "Jurato Crasnicensi Feria 6ta post Festum\n"
            "Sanctorum Omnium 1730 Ano\n"
            "Na Instancyą Ucciwego Maryasza Pasierba Wilczynskiego wysłu\n"
            "chana iest Inkwizycya ktorey Inkwizycyi sequitur tenor talis\n"
            "1mus Testis Ucciwy Tomasz Młynarczyk tacto pectore hec\n"
            "Formalia recognovit Że ia idąc od koscioła w dzień Niedzielny tom widział że\n"
            "Jozef Zdyb gnał swini kilkoro ktorych nie rachowałem a\n"
            "nim sobie uważał iakie swinie y czyie gnał a na ten czas\n"
            "szedłem z Jędrzeiem Peronkiem y idący rzekł do niego że tak\n"
            "w czas swinie gonisz a on odpowiedział bom wczas wygnał\n"
            "y w las ten\n"
            "Sub Eodem Actu\n"
            "2dus Testis Ucciwy Jan Posoniak hec Formalia recognovit\n"
            "że od dziewki słyszał Maryasza Pasierba Wilczynskiego że ta\n"
            "dziewka to słyszała od kaczynego chłopca ze Młynarczyk\n"
            "y Peronek widzieli kiedy swinie gnał Jozef Zdyb y Słupa\n"
            "im że tam swinie bardzo kwiczały z ktorych Swini N. 9\n"
            "nalazło się a stara samica między niemi dziesiąta zginęła\n"
            "była ktorą po małey Chwili nalezli ale bardzo stłuczona\n"
            "była co w 3 dnia zdechła\n"
            "Actum Die Sabbathi post Festum Sanctorum\n"
            "Omnium 1730 Ano\n"
            "W sprawie y Akcyi między Ucciwym Maryaszem Pasierbem\n"
            "Wilczynskiego Aktorem a Pozwanem Ucciwym Jozefem\n"
            "Zdybem ato ratione Swini rosłey którą pozwany z innemi\n"
            "Swiniami do siebie zaiął był y tam u siebie tę swinię zbił\n"
            "że aż trzeciego dnia zdechła iako się z Inkwizycyi"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "827",
        "pagina": "fol. 406v",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Józef Zdyb / pozwanemu], [Maryasz Pasierb Wilczyński / Maryaszowi], [Antoni Nowacki / Ucciwy Antoni Nowacki], [Stanisław Janczyk / Stanisław Janczyk Mularz], [Michał Smychar / Michał Smychar], [Maryasz Nagórski / Maryasz Nagorski]",
        "kategoria": "Dekret / Obdukcja",
        "opis_sprawy": "Dokończenie dekretu Maryasza Pasierba Wilczyńskiego z Józefem Zdybem (taksa świni 8 zł, nakaz przysięgi pozwanego z bratem i żoną w poniedziałek); obdukcja ran Antoniego Nowackiego i jego małżonki, pobitych kijem dębowym i pięściami przez mularza Stanisława Janczyka, Michała Smychara i Maryasza Nagórskiego.",
        "kwoty_i_podatki": "8 zł (taksa świni); 1 grzywna (kontumacja)",
        "transkrypcja": (
            "pokazało ktorą swinię otaxowano Złotych Osm a pozwany się za\n"
            "pierał ze nie bił ani zaymował Sąd Ninieyszy Sprawy\n"
            "między Stronami przesłuchawszy nakazuie pozwanemu aby\n"
            "da Bog w poniedziałek przysiągł in hanc Juramenti iako\n"
            "tey swini ani zaymował ani iey bił ktorą przysięgę ma\n"
            "wykonać samo trzec z bratem swym y z Żoną a inquan\n"
            "tum by zas nie przysiągł to powinien będzie uspokoic dac A\n"
            "ktorowi Złotych Osm iako iest otaxowana y koszta pra\n"
            "wne wszystkie y omieszkania nagrodzic za nieposłuszen\n"
            "stwo zas że na czas naznaczony według terminu niesta\n"
            "nął ma Contumacyą dac po Grzywnie N. iedney per medium parti et\n"
            "Judicio y Więzienia dzień siedzieć\n"
            "Actum Coram Officio Consulari Feria 3tia\n"
            "ante Festum Sancti Martini Epis\n"
            "pi 1730 Ano\n"
            "Przed tenże Urząd personaliter Stanąwszy Ucciwy An\n"
            "toni Nowacki y z Małzonką Swoią Solennie ma\n"
            "nifestowali y Swą Obdukcyą zapisali ktory Obdukcyi sequi\n"
            "tur tenor talis naprzod u Obducenta rana w ty\n"
            "le głowy kościem dębowym krawędzią przecięta do sa\n"
            "mey kosci prawie przecięta wzdłuż na pułtora Członka\n"
            "tegoż Obducenta bili Stanisław Janczyk Mularz y\n"
            "Michał Smychar to pięściami za każdą Stanisław a\n"
            "Michał bity kijem po plecach Kontusz na pułkach poro\n"
            "rywano y rękaw niemal do połowy rozerwano Małzonkę\n"
            "Obducenta także zbili ktorzy policzki wyszczypował\n"
            "Maryasz Nagorski a Stanisław y Michał bili że Obdu\n"
            "centkę rozczupili y razow trzy na rękach sinich zadali\n"
            "powtore przyszedłszy Obducent policzek ciężki wyiął y\n"
            "Maryasz Nagorski Obducentowi bez dania żadney"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "828",
        "pagina": "fol. 407r",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Antoni Nowacki / Obducenci], [Wojciechowski / Woyciechowskiemu?], [Jan Rodzenek / Rodzenkowi Janowi], [Jan Boguta / Janowi Bogucie], [Szymon Truśkawka / Szymonowi Truskawkom], [Mikołaj Truśkawka / Mikołaiowi Truskawkom Braciom rodzonym], [Jakub Troyczak / Jakubowi Troyczakowi], [Kazimierz Kacimierski / Ucciwym Kazimirzem Kacimierskim], [Kazimierzowa Pilaszkiewiczowa / Pozwaną Kazimirzową Pilaszkiewiczową]",
        "kategoria": "Obdukcja / Pozwy / Dekret",
        "opis_sprawy": "Dokończenie obdukcji Antoniego Nowackiego; wykaz pozwów od niewiernej Maryanki dla Wojciechowskiego, Jana Rodzenka, Jana Boguty, braci Szymona i Mikołaja Truśkawków oraz Jakuba Troyczaka; dekret Kazimierza Kacimierskiego z małżonką przeciw Kazimierzowej Pilaszkiewiczowej za najście domu, pobicie i zadanie złodziejstwa (deprekacja, 2 dni więzienia, grzywna i zakład 10 grzywien).",
        "kwoty_i_podatki": "1 grzywna sądowi + zakład 10 grzywien (Pilaszkiewiczowa)",
        "transkrypcja": (
            "Okazyi y na rynku publice Modryg za co do...\n"
            "na co Swiadectwo Obducenci maią\n"
            "Z Strony Niewierney Maryanki pozwy wydane Ucciwy\n"
            "Woyciechowskiemu Rodzenkowi Janowi za Żydem Janowi\n"
            "Bogucie Szymonowi y Mikołaiowi Truskawkom Braciom\n"
            "rodzonym y Jakubowi Troyczakowi pierwsze pozwy\n"
            "Actum Crasnicii Coram Officio Consulari Feria 6ta an\n"
            "te Festum Sancti Martini Episcopi 1730 Ano\n"
            "W sprawie y Akcyi między Ucciwym Kazimirzem Kacimierskim\n"
            "y Małzonką Jego Aktorami a Pozwaną Kazimirzową Pilaszke\n"
            "wiczową ato ratione pobicia słow nie Ucciwych zadawania zło\n"
            "dzieystwa Aktorom do ktorego Złodzieystwa Aktorowie bie\n"
            "winnemi nieczuią się Sąd Ninieyszy Sprawy między Stro\n"
            "nami przesłuchawszy nakazuie pozwaney aby za naście domu\n"
            "Aktorow y pobicie Aktorki na Jey własnym podworzu publiczną w olo\n"
            "niu Jey deprekacyą uczyniła dwiema Sąsiadami y dwiema\n"
            "Sąsiadkami Koszta prawne aby wrociła Aktorom to zas więzienie\n"
            "nie pozwana siedziała to za nieposłuszeństwo ze za pozwami stan\n"
            "ąc niechciała teraz zas za te nie Ucciwe słowa wołanie y bicie\n"
            "Aktorki y Corki Swoiey aby więzienie siedziała dwa dni\n"
            "Sądowi Grzywnę iedną aby dała Vadia na potym ktora by\n"
            "Strona Stronie Okazyą dac miała ma dac Grzywien nie\n"
            "Odpuszczonych N. 10 po połowie Stronie y Sądowi y Więzienia\n"
            "za kłodką Niedziel dwie siedziec"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "829",
        "pagina": "fol. 407v",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Antoni Nowacki / Ucciwego Antoniego Nowackiego], [Szymon Tokarski / Ucciwy Szymon Tokarski], [Boruchowa / do Boruchowey], [Maryasz Nagórski / Magistrem Matyaszem Nagorskim], [Michał Smychar / Michał], [Stanisław Janczyk / Stanisławem Janczykiem]",
        "kategoria": "Inkwizycja / Dekret",
        "opis_sprawy": "Zeznanie Szymona Tokarskiego w inkwizycji Antoniego Nowackiego o kłótni u Boruchowej z magistrem Maryaszem Nagórskim o 20 groszy oraz pobiciu przez Stanisława Janczyka i Michała; dekret przyznający Antoniemu Nowackiemu z małżonką 4 grzywny od Nagórskiego, opłacenie cyrulika, grzywnę sądowi i deprekację pod zakładem 10 grzywien.",
        "kwoty_i_podatki": "20 gr (spór o dług); 4 grzywny aktorowi + 1 grzywna sądowi + cyrulik + zakład 10 grzywien",
        "transkrypcja": (
            "[Actum Crasnicii Coram Officio Consulari ...]\n"
            "post Festum Sancti Martini Episcopi 1730\n"
            "Na instancyą Ucciwego Antoniego Nowackiego wysłuchana iest\n"
            "Inkwizycya ktorey Inkwizycyi sequitur tenor talis\n"
            "1mus Testis Ucciwy Szymon Tokarski tacto pectore hec For\n"
            "malia recognovit Iż przyszedłszy do dobrey Żydowki Antoni Nowa\n"
            "cki y rzekł Magister do niego pocos przyszedł oglądać roboty cze\n"
            "ladzi Jey nierobiłes y począł się Nowacki upominać o swoy dług\n"
            "Magistrowi Magister powiedział że ci to podobno uciekac po tym poszli\n"
            "my do Boruchowey y prosił Magister Antoniego z sobą do Bo\n"
            "ruchowey co z nami poszedł tam się poczęli kłócić między sobą z iak\n"
            "iey Strony tych N. 20 groszy redozak Nowacki Magistrowi dał po\n"
            "węzły po tym iak obaczyli Michał y Stanisław tak że Magister\n"
            "się między sobą drapali y bili za Magistrem tylkom tego niewie\n"
            "kto okaleczył w głowę Nowackiego y to Magister mowił zem\n"
            "za szesc groszy odbił u Magistra a Nowacki powiedział ze by\n"
            "go nikt niedoczekał za szesc gr robić\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi z dylacyi toczącey się między Ucciwym Antoni\n"
            "Nowackim y Małzonką Jego Aktorami a pozwanemi Ucciwemi Ma\n"
            "gisterem Matyaszem Nagorskim y Stanisławem Janczykiem ato ratione pobicia Akto\n"
            "row y o głowę okaleczenia y Sukni podarcia iako Obducenta Swiad.\n"
            "Sąd Ninieyszy Sprawy między Stronami wyrozumiawszy y Inkwizy\n"
            "przeczytawszy nakazuie aby pozwany Magister Matyasz Nagorski\n"
            "dał Aktorowi za cierpliwosc y Omieszkanie grzywien Cztery y ko\n"
            "szta prawne aby mu wrocił Sądowi Grzywnę iedną y Cyrulika\n"
            "zagodził Strony zas Obiedwie aby się przy godnych ludziach\n"
            "przeprosili Vadia na potym ktora by Strona Stronie Okazyą dała\n"
            "ta Strona ma dac Grzywien nie odpuszczonych N. 10 y Więzienia\n"
            "za kłodką ma strzec"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "830",
        "pagina": "fol. 408r",
        "data_rok": "1730",
        "osoby_i_podmioty": "[Mikołaj Gzymek / Ucciwego Mikołaja Gzymka], [Wojciech Kawka / Woyciechowi Kawce], [Jakub Troyczak / Jakubowi Troyczakowi], [Maryasz / Maryaszowi Straznikowi], [Krzysztof Gzymek / Bratu Swemu Krzysztofowi Gzymkowi], [Herszkowa Woroniczowa / Niewierney Herszkowey Woroniczowey?], [Bartłomiej Biegański / Bartłomiey Bieganski]",
        "kategoria": "Obdukcja / Zeznanie",
        "opis_sprawy": "Obdukcja ran Mikołaja Gzymka (głowa, gardło, koszula podarta), któremu rany zadali Wojciech Kawka, Jakub Troyczak, Maryasz strażnik i brat Krzysztof Gzymek; zeznanie Bartłomieja Biegańskiego na instancję Herszkowej Woroniczowej o podróży z nią i jej synem z Rozwadowa oraz napadzie pięciu chłopów na dwa worki powierzone furmanowi.",
        "kwoty_i_podatki": "brak (karta nadpalona u góry)",
        "transkrypcja": (
            "[Actum Crasnicii ... Feria ... ante ...]\n"
            "Festum [S. Catharinae] 1730\n"
            "Obductio Ucciwego Mikołaja Gzymka naprzod na głowie\n"
            "raz przecięty o drug piędzi uderzony y skrwawiony na po\n"
            "liczku lewym raz paznokciem przedrapany na trzy\n"
            "członki wzdłuż gardło od Ushów Obudwa zdrapane\n"
            "y skrwawione Koszula na nim w statku podarta ręka\n"
            "prawa także zbita którego Zbicia daie Obducent Wi\n"
            "nę Woyciechowi Kawce Jakubowi Troyczakowi Marya\n"
            "szowi Straznikowi y Bratu Swemu Krzysztofowi Gzym\n"
            "kowi\n"
            "Actum Crasnicii Coram Officio Consula\n"
            "ri Feria 6ta ante Festum Sanctae Ca\n"
            "tharinae Virginis et Martiris 1730\n"
            "Na Instancyą Niewierney Herszkowey [Woroniczowey?]\n"
            "Obywatelki Krasnickiey ktora będąc w drodze\n"
            "w Miescie Rozwadowie z Synem Swoim z Uni\n"
            "od ktory pomieniony Żydowce Stała się szkoda\n"
            "w poscieli że ią Oddała do rąk Furmana Swego\n"
            "Syna Swoiego Co Imieniem nazwany Bartłomiey\n"
            "Bieganski będąc przy tym presens y widział swemi\n"
            "Oczy na iako wziął do Swego Wozu z rąk pomienio\n"
            "ney Żydowki gdyz pomieniony Bieganski chciał\n"
            "wziąc te dwa Worki niewiedząc co w nich było\n"
            "quorum Testis pomieniony Bieganski Sub bona Con\n"
            "scientia tacto pectore zeznał zem słyszał\n"
            "od Żydowki że niemiał na okuię y grosza jednego\n"
            "niż o tym to mowił zem sie miał y wypił gorzałkę\n"
            "a ućent byli 5 Chłopów w domu"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "831",
        "pagina": "fol. 409r",
        "data_rok": "1791",
        "osoby_i_podmioty": "[Leonard Kiełczewski / Leonardus Kielczewski], [Józef Zapalski / Josephus Zapalski], [Ewa Chobrzyńska / Evam Gertrudem Mariannam Theresiam Josepham], [Michał Chobrzyński / Michaelis Chobrzyński Subdapiferi Inovlodiensis], [Józefa Czempińska / Josepha Czempińska], [Ludwik Przanowski / Ludovicus de Przanowice Przanowski], [Józef Wodzicki / Josephi Wodzicki], [Maryanna Józefa Kośmińska / Marianna Josepha Lubicz de Kośmińskie], [Antoni Słoń Sierawski / Antonii de Sierow Słoń Sierawski], [Jakub Latkiewicz / Jacobus Latkiewicz]",
        "kategoria": "Ekstrakt metryki (łac.)",
        "opis_sprawy": "Wszyty ekstrakt metryki chrztu z 26 I 1791 r. z ksiąg kościoła archiprezbiterialnego NMP w Krakowie (wystawiony przez archiprezbitera Leonarda Kiełczewskiego i podpisany przez Jakuba Latkiewicza): chrzest z 24 I 1791 r. Ewy Gertrudy Marianny Teresy Józefy, córki podczaszego inowłodzkiego Michała Chobrzyńskiego i Józefy z Czempińskich (chrzestni: Ludwik Przanowski i Maryanna Józefa z Kośmińskich Sierawska).",
        "kwoty_i_podatki": "brak (ekstrakt metrykalny z Krakowa)",
        "transkrypcja": (
            "Leonardus Kielczewski U.J.D. Ecclesiarum\n"
            "Cathedralis Cracoviensis Canonicus\n"
            "Parochialis Beatae Virginis Mariae\n"
            "in Circulo Crac. Archi-Presbyter\n"
            "Infulatus 1791.\n"
            "Universis et singulis Quorum interest, aut interesse poterit, vel ad\n"
            "Quos de Jure spectare videtur, notum facimus praesentibus Literis\n"
            "Nostris, reperiri in Libris Metrices Baptisatorum Ecclesiae Archi-Presby\n"
            "teralis Beatae Virginis Mariae in Circulo Cracoviensi sitae, Testimonii\n"
            "tenores sequentes = Anno Domini Millesimo Septingentesimo\n"
            "Nonagesimo Primo. Die vigesima quarta Mensis Januarii\n"
            "Admodum Reverendus Josephus Zapalski, Poenitentiari\n"
            "us et hujus Ecclesiae Vicarius, omissis Caeremoniis, Baptisa\n"
            "vit Infantem Nomine Evam, Gertrudem, Mariannam,\n"
            "Theresiam, Josepham, idque in Facie Ecclesiae; Praecedente\n"
            "autem die vigesima tertia, hora undecima nocturna, in\n"
            "nostra Parochia natam, Magnificorum Michaelis\n"
            "Chobrzyński, Subdapiferi Inovlodiensis et Josephae\n"
            "Czempińska, Conjugum Legitimorum Filiam. Patrini\n"
            "fuere Illustris Magnificus Ludovicus de Przanowice\n"
            "Przanowski, Regiminis Pedestris Illustris Magnifici\n"
            "Josephi Wodzicki Generalis Majoris Capitaneus, ex Di\n"
            "strictu Cracoviensi Civilico-Bellicus Commissarius, et\n"
            "Marianna Josepha Lubicz de Kośmińskie, Mci Anto\n"
            "nii de Sierow Słoń Sierawski, Notarii Publici Curialis\n"
            "Causarum Procuratoris Consors. In quorum fidem prae\n"
            "sens Testimonium ex Libris Metrices extraditum, ac\n"
            "per Admodum Reverendum Seniorem Vicarium, subscri\n"
            "ptum, sub Sigillo Ecclesiae Nostrae extradi permisi\n"
            "mus. Datum Cracoviae Die vigesima sexta Mensis\n"
            "Januarii. Anno Dni Millesimo Septingentesimo Nonagesimo Primo.\n"
            "Jacobus Latkiewicz Senior\n"
            "Vicariorum Ecclesiae B.V.Mae.\n"
            "mpp."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "832",
        "pagina": "fol. 410r",
        "data_rok": "1730–1737",
        "osoby_i_podmioty": "[Wojciech Wolf / IMci Panu Woyciech. Wolfowi Towarzyszowi Pancernego Znaku]",
        "kategoria": "Adres / Korespondencja luźna",
        "opis_sprawy": "Wszyta mała kartka adresowa (ok. poł. XVIII w.) z drobnymi notatkami rachunkowymi i adresem do towarzysza znaku pancernego Wojciecha Wolfa w Kobiernicach.",
        "kwoty_i_podatki": "drobne obliczenia cyfrowe na lewym marginesie",
        "transkrypcja": (
            "[strona adresowa]\n"
            "Memu wielce\n"
            "Mc Panu\n"
            "IMci Panu\n"
            "Woyciech. Wolfowi\n"
            "Towarzyszowi\n"
            "Pancernego Znaku\n"
            "JW IMci Pana Staro\n"
            "sty Lwowskiego a\n"
            "Dobrodziejowi memu\n"
            "pilnie\n"
            "w Kobiernicach\n"
            "[na lewym marginesie zatarte notatki rachunkowe i dopisek do góry nogami]"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "833",
        "pagina": "fol. 410v",
        "data_rok": "1730–1737",
        "osoby_i_podmioty": "[Wojciech Wolf / WMPanu Dobrodziejowi]",
        "kategoria": "Korespondencja luźna",
        "opis_sprawy": "Odwrocie wszytej karteczki (fol. 410v) z tekstem listu gospodarczego w sprawie koni, siana, klaczy i sprawunków dla adresata (Wojciecha Wolfa).",
        "kwoty_i_podatki": "5 par koni / klacz (wzmianki w liście)",
        "transkrypcja": (
            "niechay z strony koni moich\n"
            "WMPana Dobrodzieja uspokoie\n"
            "jutro wysle miecia byc koni\n"
            "do ogrodu w Imię Pana Dobrodzieja\n"
            "ze koni nie ma gwałtu nic\n"
            "potrzeba o Siana y zanicach\n"
            "Pani do Drzewa także y ludzi\n"
            "do pobijania ichmciow\n"
            "ani koniecznie kto będzie\n"
            "nie po ma co ia Panie przyna\n"
            "niema na tego iść pilna\n"
            "potrzeba koniecznie trzeba par 5\n"
            "a koni par 5 sko i korzy klacz\n"
            "par 5 tego wszystkiego potrzeba\n"
            "zguli teraz ieszcze\n"
            "15mo WMPana Dobrodzieja"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "834",
        "pagina": "fol. 411v",
        "data_rok": "1791",
        "osoby_i_podmioty": "[Ewa Chobrzyńska / Mca Eva Chobrzyńska]",
        "kategoria": "Ekstrakt metryki (łac.)",
        "opis_sprawy": "Odwrocie wszytej metryki krakowskiej z 26 I 1791 r. z tytułem dokumentu chrztu Ewy Chobrzyńskiej i sygnaturą archiwalną.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "Litera Metrices\n"
            "Ortus Legitimi Mca\n"
            "Eva Chobrzyńska, ex\n"
            "Libro Metrices Bapti\n"
            "satorum Ecclesiae Archi\n"
            "Presbyteralis B. V. Mariae\n"
            "in Circulo Cracoviensi sitae\n"
            "Deprompta\n"
            "Die 26. Mens. Januarii\n"
            "1791.\n"
            "A"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "835",
        "pagina": "Okładka końcowa mikrofilmu",
        "data_rok": "1959",
        "osoby_i_podmioty": "",
        "kategoria": "Metryka końcowa",
        "opis_sprawy": "Karta końcowa mikrofilmu Wojewódzkiego Archiwum Państwowego w Lublinie (Akta Miasta Kraśnika, tom 13, mikrofilm 110405, wykonano 3 XI 1959 r.).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "WOJEWÓDZKIE\n"
            "ARCHIWUM PAŃSTWOWE\n"
            "LUBLIN\n"
            "AKTA MIASTA: KRAŚNIKA\n"
            "NR TOMU 13\n"
            "NR MIKROFILMU 110405\n"
            "LAB. MIKROFILM. ARCH. DOKUM. MECHANICZNEJ\n"
            "Koniec\n"
            "DN. 3 M-C 11 ROK 1959 r."
        ),
        "link_swa": LINK_SWA,
    },
]

assert len(new_records) == 35, f"Oczekiwano 35 nowych skanów, jest {len(new_records)}"
data.extend(new_records)
assert len(data) == 835, f"Oczekiwano 835 skanów, jest {len(data)}"

with open("/home/ubuntu/workspace/Gen/main_data_j26_part33.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j26_part33.json: łącznie {len(data)} skanów (dodano {len(new_records)} nowych).")
