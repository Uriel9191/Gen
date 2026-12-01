import json

with open('/home/ubuntu/workspace/Gen/main_data_j21_part20.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

data = [r for r in data if r['nr_skanu'] <= 500]

SWA_LINK = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6989934"

new_records = [
    {
        "nr_skanu": 501,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 252v",
        "data_rok": "1684",
        "data_szczegolowa": "7 VIII 1684",
        "kategoria": "Spór Burmistrza z Rajcą / Protestacje",
        "osoby_i_podmioty": "Stanisław Nawrocki (rajca), Maciej Pilaszkowic (burmistrz)",
        "kwoty_podatki": "1012 złp [1812 złp?] (wzmianka)",
        "opis_pozycji": "1) Koniec wpisu z 7 VIII 1684 r. o rękojemcy; 2) Wzajemne protestacje Stanisława Nawrockiego i Macieja Pilaszkowica (o czynienie pryncypałem od rękojemców oraz o wygnanie z miasta); 3) Obszerna kontrowersja o 1012 złp [1812 złp?], spustoszenie domu i arendę gruntów.",
        "transkrypcja": """252v

pozwany Rękoymia, Sąd tedy uznawszy do blisko przyszłey środy y tam koniec ma bydź uczyniony. Co iest do Akt przyięto.

Protestat Stanislaus Nawrocki contra Famat. Pilaszkowic.
A to o zadanie że go Princypałem czyni od wszystkich Rękoymiów.

Famatus Pilaszkowic contra Stanislaum Nawrocki.
A to o zadanie że go z miasta wygnał na to się solenniter przy tym Sądzie protestował.

Inter Stanislaum Nawrocki et Fam. Pilaszkowic Citatum.
W Sprawie Między Stronami tążey osobno przez Aktora Nawrockiego Pozwanemu Fam. Pilaszkowicowi a to o zadanie Aktorowi iakoby miał Mieyskich Pieniędzy fl 1012 [1812?] być zbiegłym z Miasta wyszedł był także O Spustoszenie Domu Aktorowego y Gruntów zaś zrywania Onegoż w Arendowaniu przez to Zniszczenia iako wyżey Aktor proponował y skargę niemaiąc intentowaney. Na dzisieyszym terminie po tak wielu Dekretach y tak długich Dylatiach przypadaiącey y kończącey się. Sąd ninieyszy Woytowsko-Ławniczy z spólną Jurysdykcią Radziecką przesłuchawszy pełney tey Skargi Aktora iako odpowiedzi pozwanego aby już koniec wszelkiemu zakażeniu uczynić to aby kiedyż kolwiek sprawa koniec wzięła. Nakazuie aby Pozwany Fam. Pilaszkowic naprzód obiekcyą zadaney sławie o zabraniu pieniędzy Mieyskich Aktorowi dowodził także z drugiey Strony o Spustoszenie Domu a by się zgodził y Rachunek z administrowania Dóbr tegoż Aktora które miał z Urzędu opinuiąc y Dozorce. Aby dostatecznie uczynił A to do dnia trzeciego bez dalszey Dylatiey. Naznaczaiąc termin Stronom obiemu Zawity teraz to iest do środy Na który termin z gotowością maią stanąć. A zaś się odwoływa P. Pilaszkowic Sąd niebo pozwolił.""",
        "uwagi": "Kontynuacja z #500; liczba '1012 [1812?]' w wierszu 10.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 502,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 253r",
        "data_rok": "1684",
        "data_szczegolowa": "9 VIII 1684",
        "kategoria": "Sprawy Sądowe / Rękojemcy Grudniewicza",
        "osoby_i_podmioty": "Wymiarkowa [Wymiarka Markowa], Aleksander Martemberg, Maciej Wolak, Koczanowski, Stanisław Nawrocki, Maciej Pilaszkowic, Paweł Konkowski (podwójci), Boszkowic [Roszkowic?] (młynarz miejski), Kominkowic (młynarczyk), Wymiar, Chudzik, Jan Grudniewicz, Bartłomiej Grudniewicz",
        "kwoty_podatki": "-",
        "opis_pozycji": "1) Wymiarkowa vs żona młynarza; 2) Aleksander Martemberg vs Maciej Wolak (dylacja na inkwizycję); 3) Sesja z 9 VIII 1684 r. (wigilia św. Wawrzyńca): odroczenie sprawy Nawrockiego z Pilaszkowicem; 4) Pozew Macieja Pilaszkowica przeciw rękojemcom Jana Grudniewicza (Paweł Konkowski, Stanisław Nawrocki, Boszkowic młynarz miejski, Kominkowic młynarczyk, Wymiar, Chudzik) o sfałszowanie cyrografu.",
        "transkrypcja": """253

Inter Wymiarka Markowa et Molendinatoris Consortis.
Sąd Dylatiey pozwolił do Dnia trzeciego pod zawitym terminem.

Inter Alexander Martemberg Actorem et Matiam Wolak Citatum.
Pozwolona iest Dylatia do blisko przyszłey środy na inkwizycyą gdzie ma Aktor pokazać ogrodzenie. Zniewagi tego dnia się y zabić przyobiecał Citatus ma z obu stron pokazać.

Inter Koczanowski Actorem et... [wyblakłe / urwane].

Actum Feria Quarta in Vigilia Festi S. Laurentii pxa 1684 [9 VIII 1684].

Inter Stanislaum Nawrocki Actorem et Matiam Pilaszkowic Citatum.
W Sprawie Między Stronami wyżey napisanemi toczącey się Na dzisieyszym terminie z ostatniey Dylatiey stronie pozwoloney przypadaiącey Luboby Dekret cale stanąć miał iednak iż Sessia Urzędni bydź nie mogła y czasy słuszne. Druga że ta sprawa pilnego y wielkiego rozsądku potrzebuie Sąd Deliberuie Do dnia trzeciego Na Nadzieję Stronom obiema Termin Zawity żeby byli z gotowością.

Inter Fam. Pilaszkowic Actorem et Fideiussores Grudniewicza: P. Podwóyci, P. Nawrocki, P. Boszkowic Młynarz Mieyski, Kominkowic Młynarczyk, Wymiar, Chudzik.
W sprawie o rękoiemstwo Jana Grudniewicza z więzienia o sfałszowanie Cyrografu pewnego y zabranie summy na rzecz danego Sławetnym Pawłowi Konkowskiemu Stanisławowi Nawrockiemu Woyciechowi Boszkowicowi [Roszkowicowi?] Woyciechowi Kominkowicowi Młynarczykowi Jakubowi Potynowczykowi Woyciechowi Chudzikowi y Innym Mieszczanom Kraś. Którzy pomienionego Grudniewicza z więzienia od ręki odłożyli Sławetnego Macieia Pilaszkowica Raycy Kraś. intentowaney...""",
        "uwagi": "Początek dekretu przeciw rękojemcom Grudniewicza dokończonego na #503.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 503,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 253v",
        "data_rok": "1684",
        "data_szczegolowa": "9 VIII 1684",
        "kategoria": "Dekret o Rękojemstwo / Sfałszowany Cyrograf",
        "osoby_i_podmioty": "Maciej Pilaszkowic, Jan Grudniewicz, Bartłomiej Grudniewicz, Stanisław Nawrocki, Wojciech Boszkowic [Roszkowic?], Wojciech Kominkowic, Jakub Młynarczyk, Wojciech Chudzik",
        "kwoty_podatki": "-",
        "opis_pozycji": "Obszerny dekret z 9 VIII 1684 r. nakazujący rękojemcom Jana Grudniewicza spłatę sumy Maciejowi Pilaszkowicowi z prawem regresu do Jana i Bartłomieja Grudniewiczów oraz podający nieobecnych rękojemców (Jakuba Młynarczyka i Wojciecha Chudzika) w kontumację.",
        "transkrypcja": """253v

z takowey Dylatiey na dzisieyszym terminie po ostatnim terminie na tychże Rękoymiach przypadaiącey. Sąd ninieyszy Urzędu Oboyga Kraś. przesłuchawszy Stron obodwoch Kontrowersyi y pilnie tę sprawę zważywszy Ponieważ to iasna y oczewista iest że Pozwani ręczyli Urzędownie za więźnia Jana Grudniewicza Osądzony przez Aktora do więzienia dany o sfałszowanie Cyrografu pewnego y o onego postępku... y Summy zabrania pokonanego y w więzieniu osadzonego y lub pozwani maiąc przez czas długi Dobrodzieystwa Prawnego y Dylatie sobie pozwolone na szukanie Jana Grudniewicza albo od niego należytey summy rekuperowania do tego czasu nie stawili Ani stawiaią. Aktor zaś Pilaszkowic od Princypała swego Zdankowica któremu ta summa należy prawem przyciśniony że mu ią płacić... Stosuiąc się do słuszności samey aby pomienieni Pozwani Rękoymiowie Sławetny P. Stanisław Nawrocki Woyciech Boszkowic [Roszkowic?] Woyciech Kominkowic Summę tę o którą sprawa iest którą Grudniewicz zaciągnął do rąk Aktora Zapłacili. A sobie zaś na Grudniewiczu tak na osobie iako y Dóbr iego lubo też na Oycu iego Bartłomieiu Grudniewiczu y Dóbrach iego zabić kolwiek będą gdziekolwiek na którego osobie y Asekuratiey spisanego zapisali A teraz także za przysięgą za synem wyszedł. A tey summy którą teraz płacić będą z wszelkich szkód utrat dochodzili prawnie y na inszych osobach któreby complices in iis z Grudniewiczem byli z Aktorem wszytko zdrowe prawo in quo ius subsydium każdej nieyszy Sąd ninieyszy zachowuie od nakładów iednak ciż rękoymiowie których się Aktor upomina wolni bydź maią.

A że nie wszyscy Rękoymiowie stanęli osobliwie Jakub Młynarczyk y Woyciech Chudzik y teraz za otrzymaniem pierwszey kontumacyey nie stanęli tedy ci iako prawu nieposłuszni in poenam Contumaciae w więzieniu banitią są podani... Co iest od stron przyjęto y zapisano.""",
        "uwagi": "Przełomowy dekret obciążający solidarnych rękojemców za dług Jana Grudniewicza.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 504,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 254r",
        "data_rok": "1684",
        "data_szczegolowa": "11 VIII 1684",
        "kategoria": "Sprawy Sądowe / Szkody w Ogrodzie / Żyd Fersik Kopel",
        "osoby_i_podmioty": "Aleksander Martemberg, Maciej Wolak, Fersik Kopel [Ferszko Kopel?] (Żyd), Marcin Sitarski",
        "kwoty_podatki": "15 złp [?] / 5 łokci",
        "opis_pozycji": "1) Odroczenie wizji w sprawie Martemberg vs Wolak; 2) Sesja z 11 VIII 1684 r. (piątek po św. Wawrzyńcu): skarga Niewiernego Fersika Kopla [Ferszki Kopla?] Żyda na Marcina Sitarskiego (dylacja do św. Bartłomieja); 3) Wyrok w sprawie Aleksandra Martemberga przeciw Maciejowi Wolakowi o szkodę w ogrodzie i rozebranie płotu.",
        "transkrypcja": """254

Inter Alexander Martemberg et Matiam Wolak Citatum.
Że się Aktor zabiera na Wizyą tego iakoby miał z wielką szkodą Sąd ninieyszy pozwala aby wizya wyszła y inkwizycia zaraz maią przywieść dylatiey okazyey y tę szkodę maią oszacować y na blisko piątek maią bez pozwu stanąć.

Actum Fri. 6ta post Festum S. Laurentii pxa 1684 [11 VIII 1684].

Inter perfid. Judaeum Fersik Kopel [Ferszko Kopel?] Actorem et Fam. Sitarski Citatum.
Na dzisieyszym terminie skarżył się Żyd Fersik Kopel na pozwanego O sfałszowanie [?] długu łokci pięciu y o złotych 15 y o pół łyżki sukna srebrney. Sąd tedy wysłuchawszy obu stron że Aktor Żyd nie pokazuie żadnego dokumentu a Citatus alleguie nie nieguie Sąd tedy daie Dylatiey do Piątku po S. Bartłomieiu aby Aktor pokazał dokumenta y termin zawity aby stanęli bez pozwu.

Inter Alexander Martemberg Actorem et Matiam Wolak Citatum.
Skarżył się Aktor o czynienie szkody w Ogrodzie od wieprza sąsiada y pobicia dawno... że Citatus moią szkodę od Aktora w Ogrodzie gdzie ma szkodę.
Sąd ninieyszy przesłuchawszy pilnie Kontrowersyey obudwu stron y widząc że ten ogród iest od sąsiadów pokrzywdzony z sąsiedzkey kupy na Gród... że więc że Pozwany ma Wolak wielką szkodę która słuszna w ogrodzie bydź... Sąd tedy nakazuie Dekretem aby Aktor pozwanemu szkodę według Uznania Dwóch Osób z Urzędu y Dwóch Sąsiadów którzy dziś maią znieść y o szkodzie na... Pozwany Wolak położywszy... [kustosz: na przysięgę]""",
        "uwagi": "Dokończenie dekretu Martemberg vs Wolak na #505.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 505,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 254v",
        "data_rok": "1684",
        "data_szczegolowa": "11 VIII 1684",
        "kategoria": "Przysięga Cielesna / Uwolnienie Sitarskiego",
        "osoby_i_podmioty": "Aleksander Martemberg, Maciej Wolak, Stanisław Nawrocki, Maciej Pilaszkowic, Marcin Sitarski (sławetny), Ablik (Żyd kraśnicki), Piotr Poniatowski (wójt urzędowski)",
        "kwoty_podatki": "40 złp",
        "opis_pozycji": "1) Koniec dekretu Martemberg vs Wolak; 2) Odroczenie sprawy Nawrockiego z Pilaszkowicem do poniedziałku; 3) Złożenie przysięgi cielesnej przez Marcina Sitarskiego na krucyfiksie przeciw Ablikowi Żydowi o 40 złp za woły Piotra Poniatowskiego (wójta urzędowskiego) i uwolnienie Sitarskiego.",
        "transkrypcja": """254v

na przysięgę Juramentum uczynił. Co się zaś tycze Płota zagrody aby płot wedle osób tych co szacowali uczynił in facie Judicii. Co się tycze zagrody powinien Citatus zaraz wedle Uznania Sławetnych Panów powinien wedle naszego zezwolenia zagrodzić y Aktor aby Nakłady oddał pozwanemu.

Inter Stanislaum Nawrocki et Matiam Pilaszkowic Citatum.
W Sprawie Między P. Nawrockim a P. Pilaszkowicem Sądowa... z którey to długiey iest rzeczy przedłożony i w... w tymże sprawie z której sobie Sąd brał na Deliberatią do dnia dzisieyszego że dla pilnych spraw Dobra pospolitego nie mogło się dnia dzisieyszego sądzić tego Sąd do poniedziałku blisko przyszłego odłożywszy z tey sprawy do Poniedziałku blisko przyszłego naznaczaiąc termin zawity do Poniedziałku blisko przyszłego.

Famatus Martinus Sitarski Juramentum praestitit.
Na terminie dzisieyszym stanąwszy oblicze przed Sądem Martinus Sitarski wykonał wedle Dekretu Sądu ninieyszego Przysięgę na Crucifix klęczący a to przeciwko Niewiernemu Ablikowi Żydowi Kraśnickiemu w te Juramenti Rotę Iż pieniędzy Złotych Czterdziestu za Woły P. Piotrowi Poniatowskiemu Woytowi Urzędowskiemu należących od Ablika Żyda nigdy nie odbierał ani on sam ani żona iego żadnych pieniędzy od Ablika nie oddawał. Który gdy przed Sądem oblicze stoiąc Ablik wysłuchał. Tedy wykonawszy pomieniony Sitarski wolnym iest od Impeticiey Ablika Żyda Aktora od Sądu ninieyszego deklarowany co iest do Akt ninieyszych zapisano.""",
        "uwagi": "Na #514 znajduje się wszyta oryginalna karteczka (cedula) z brudnopisem tejże roty przysięgi Marcina Sitarskiego!",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 506,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 255r",
        "data_rok": "1684",
        "data_szczegolowa": "11–18 VIII 1684",
        "kategoria": "Limitacja Żniwna / Obdukcja Ran",
        "osoby_i_podmioty": "Jan Dębnicki (woźny), Jan Grudniewicz, Bartłomiej Grudniewicz, Mikołaj Rączkowic [Ręczkowic?], Marcin Sitarski (sławetny)",
        "kwoty_podatki": "2 złp (zaginione przy pobiciu)",
        "opis_pozycji": "1) Limitacja sądów na czas żniw aż do św. Bartłomieja (24 VIII 1684); 2) Relacja woźnego Jana Dębnickiego z położenia pozwu na domu Jana i Bartłomieja Grudniewiczów; 3) Obdukcja ciężkich ran Mikołaja Rączkowica [Ręczkowica?] zadanych przez Sławetnego Marcina Sitarskiego.",
        "transkrypcja": """255

Limitatio Causarum ex brabio [?] Famat.
Z Deklaracyey Sądu Ninieyszego Sprawy wszystkie zaciągnięte Gościnnie albo zaszłe przygodnie limitowane są względem robót Polnych od Dnia Dzisieyszego do przeszłego przyszłego S. Bartłomieja y przez sługę obwołane Co do Akt iest zapisano.

Sub Eodem Actu Rellatio Fideiussores contra Grudniewicow.
Providus Joannes Debnicki Bedellus Juratus Judicii Advocat. Crasn. Personaliter comparens Coram Actis praesentibus fecit Rellationem Sub Juramento super officium suum praestito se citationem literalem ex Instantia Famat. Fideiussorum super Domum Grudniewicow Civium Crasnicen. ad Feriam Sextam post Festum S. Laurentii pxam in Anno Currenti posuisse eandemque Citationem praedictis Joanni Grudniewic et Bartholomeo Parenti Grudniewicz in Domum posuisse ac denunciasse Quae Rellatio Actis praesentibus inserta et connotata est.

Obductio Vulnerum Nikolai Rączkowic [Ręczkowic?] Contra Fam. Sitarski.
Do Urzędu y Akt ninieyszych Woytowskich Ławniczych Kraś. przyszedłszy Uczciwy Rączkowic [Ręczkowic?] brocząc się y iako mógł naylepiey Protestował się przeciwko Sław. Sitarskiemu że bez dania przyczyny takowe razy zadał. Naprzód:
Raz przecięty w głąb do samej kości na lewey stronie ucha skroń wszytka zbita Od samey piędzi wzdłuż y wszerz o członkach półtora spuchła krwią zaszła pod prawym okiem Jagoda zbita krwią zaszła. Spuchła o członek wszerz y wzdłuż Oko podbite sinością zaszło Na prawey ręce łokieć zbity y zaszła krwią zaszła od tego razu pięść cała wszytka spuchła Plecy y krzyż sinością zaszły plecy spuchłe wszytkie Na Głowie wszytki kołtun która spuchła koszula po krwawiona podartą prezentował Na lewey ręce palec od serdecznego drugi paznogieć sinością zaszedł Na piersi kołtun bardzo mięsię tego z kolanami pogniótł w tych razach dwie winy P. Sitarskiemu w tym razie złotych dwa niewiem gdzie się podziały boty mi z nóg zdjął y pas biały wziął.""",
        "uwagi": "Niezwykle szczegółowa obdukcja ran (Mikołaj Rączkowic vs Marcin Sitarski).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 507,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 255v",
        "data_rok": "1684",
        "data_szczegolowa": "18–21 VIII 1684",
        "kategoria": "Sprawy Sądowe / Protestacja Żyda / Kwitacja",
        "osoby_i_podmioty": "Jan Majowski [Majowik?] (cieśla), Moszkowicz Lejba (Żyd), Grzegorz Cucha [Guch?] (sługa), Felix Juda (Żyd), Jan Grudniewicz, Bartłomiej Grudniewicz, Jan Dębnicki (woźny), Stanisław Rożeński, Elżbieta Rożeńska, Agnieszka Rożeńska",
        "kwoty_podatki": "-",
        "opis_pozycji": "Sesja z 18 VIII 1684 r.: 1) Areszt na Jana Majowskiego [Majowika?] cieślę z instancji Moszkowicza Lejby Żyda przez sługę Grzegorza Cuchę; 2) Protestacja Felixa Judy Żyda przeciw Janowi Majowskiemu o podlanie syna smołą; 3) Relacja woźnego o 2. pozwie Grudniewiczów; 4) Sesja z 21 VIII 1684 r.: kwitacja Stanisława i Elżbiety Rożeńskich dla brata stryjecznego Stanisława i Agnieszki Rożeńskich.",
        "transkrypcja": """255v Actum Feria Sexta Die 18 Augusti proxa 1684.

Iż Jan Maiowski [Maiowik?] Cieśla niestawał przed Sąd Woytowski Kraśnicki Będąc względem roboty że wedle kontraktu zadosyć nie czynił u robocia u Niewiernego Żyda Moszkowica Leyby iest tedy Aresztem założony y przez sługę opowiedziany P. Grzegorzowi Cuchowi [Guchowi?] bo in quantum by prawa nie dostał tedy P. Grzegorz Cucha [Guch?] ma zadosyć opowiedać pomienionemu Moszkowicowi Leybie.

Felix Judha Protestat Contra Joannem Maiowski.
A to że Odpowieda syna iego smołą podlawszy zabić nito się solenną Protestatią zanosi.

Contumax Joannes Grudniewic et Bartolomeus Grudniewic ex Instantia Fideiussores.
Relatio Bedelli.
Opatrzny Jan Dębnicki Sługa Sądów Woytowskich uczynił Relatią położenia Pozwu drugiego na Domu Grudniewicow na Instantią Sław. PP. Rękoymiow.

Actum Feria Secunda post Festum S. Hiacinti Confessoris proxa Ao 1684 [21 VIII 1684].
Stanislaus Rozenski Et Elżbieta Consors eius Quietant Stanislaum Rozenski et Fratrem Patruelem eius et Agnetam Consortem eius.
Do Urzędu y Akt ninieyszych Woytowskich stanąwszy Uczciwy Stanisław Rozenski spólnie z Elżbietą Małżonką swoią Jasnie Jawnie y Dobrowolnie... [ciąg dalszy na #508]""",
        "uwagi": "Wpisy z 18 i 21 VIII 1684 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 508,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 256r",
        "data_rok": "1684",
        "data_szczegolowa": "21 VIII 1684",
        "kategoria": "Kwitacja z Ogrodu / Kradzież Żyta",
        "osoby_i_podmioty": "Stanisław Rożeński, Elżbieta Rożeńska, Agnieszka Rożeńska, Abraham Lebeniowic [Lebeniewic?] (Żyd), Stanisław Mazur (z Budzynia), Jan Smoczek (przedmieszczanin), Szymon Chmielarczyk",
        "kwoty_podatki": "60 złp (sad i ogród)",
        "opis_pozycji": "1) Koniec kwitacji Stanisława i Elżbiety Rożeńskich dla brata stryjecznego Stanisława i Agnieszki Rożeńskich z 60 złp za sad i ogród; 2) Abraham Lebeniowic Żyd vs Stanisław Mazur z Budzynia o konia; 3) Wyrok w sprawie Jana Smoczka przeciw Szymonowi Chmielarczykowi o zabranie żyta do kopy.",
        "transkrypcja": """256

Słowy wyraźnemi z tey posessyi słowy wyraźnemi zeznali Iż się im dosyć stało za Sad y Ogród według Kontraktu y przedaży w Aktach Ninieyszych zapisaney Od Uczciwego Stanisława Rozenskiego Brata swego stryiecznego y Agnieszki Małżonki iego w Summie Złotych 60 Za którą Summę pomieniony Sad y Ogród przedali pomienionemu Stan. Rozenskiemu Bratu swemu stryiecznemu Za którą summę przedały iako szerzey zapis w Aktach świadczy że tedy pomienioną summę zł 60 słusznie odliczyli y odebrali tedy z pomienionego Stan. Rozen. Brata swego y małżonki iego y ich Sukcesorów Czasy wiecznemi kwituią wolnemi czynią żadney pretensiey ani należytości do pomienionego gruntu Ani sobie Ani Sukcessorom nie zostawuiąc Alias Quietatio in forma foret quod est connotatum.

Inter perfidum Judeum Abraham Lebeniewic [Lebeniowic?] Actorem et Stan. Mazur Citatum de Villa Budzin.
W Sprawie intentowaney Odesłanie Sprawy Dworskiey y pokaleczenia konia których nie pokazał Sąd tedy wysłuchawszy z obu stron pilnie Kontrowersyey Dylatiey do Piątku na Inquisitią z obu stron.

Inter Joannem Smoczek anteoppidanum Crasniciensem Actorem et Simonem Chmielarczyk Citatum.
Skarżył się Aktor z zarzucania przyprowadził O żyto do kopy swoiey poznosił które Żyto szlachta Dwóch Sąsiad zeznali że Aktorowe żyto y stać do iego kopy było Sąd tedy uznał że aby mu żyto odniósł na iegoż pole ślad 50 kary aby odniósł y do kuni aby był wsadzony y snopki aby nad niem zawieszone były iakby się baczeł ziemia.""",
        "uwagi": "Wpis z 21 VIII 1684 r. (kara kuny i zawieszenia snopków nad skazanym za kradzież żyta).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 509,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 256v",
        "data_rok": "1684",
        "data_szczegolowa": "21 VIII 1684",
        "kategoria": "Komplanacja i Ugoda Burmistrza z Rajcą",
        "osoby_i_podmioty": "Stanisław Nawrocki (rajca), Maciej Pilaszkowic (burmistrz)",
        "kwoty_podatki": "30 złp + 5 złp (wypłata dla Nawrockiego), 1200 złp (umorzony zarzut), 50 grzywien (vadium)",
        "opis_pozycji": "Wielka komplanacja (ugoda) między Stanisławem Nawrockim a burmistrzem Maciejem Pilaszkowicem: zwrot 30 złp czynszów z arendy, odbiór stodoły, 5 złp nakładów za spustoszenie domu, umorzenie na wieczne czasy zarzutu o 1200 złp na miasto oraz nakaz przeproszenia pod vadium 50 grzywien.",
        "transkrypcja": """256v

Inductio Compromissi int. Famatum Stan. Nawrocki et Matiam Pilaszkowic Consulem Crasnicen.
W Sprawie Między Sławetnym Panem Stanisławem Nawrockim a Matiaszem Pilaszkowicem Burmistrzem A to ratione spustoszenia Domu o Arendę Czynszów z Gruntów Aktorowych także o Zadania przed Sądem tutejszym po długich i niemałych Kontrowersyach takowa stanęła Przyjacielska Complanatia.
W Pierwszem Punkcie ratione Czynszów y Arendy z Gruntów Sławet. Nawrockiego ponieważ z Rachunku zostaie przy P. Pilaszkowicu fl 30 to fl 30 ma oddać P. Pilaszkowic Za Zezwoleniem Urzędu Oboyga tak Woytowskiego iako y Radzieckiego P. Nawrockiemu iednak Reszty które zostaią którzy trzymali grunta aby sobie P. Pilaszkowic requirował wyiąwszy Stodołkę do którey się Pilaszkowic nie interesował ale P. Nawrocki ma odebrać.
W Drugiem Punkcie O spustoszenie Domu który miał przysiąc P. Pilaszkowic tę przysięgę odpuścił P. Nawrocki tedy wolny zostaie od tey impeticiey tedy nie ma mu P. Nawrocki spominać A Pan Pilaszkowic względem nakładów ma mu dać fl 5 Co się tycze Zadania P. Nawrockiemu względem Miasta iakoby miał P. Nawrocki fl 1200 Miastu winien tedy to zadanie bardziej pochodziło z gniewu y popędliwości y postępku wzajemnego y teraz karney że wiele ludzi tak na P. Nawrockiego może to z rewizyi dowodzić tudzież iż P. Pilaszkowic od tego superseduię Ani też Miasto tego bez ten wszytek Czas nie popiera tedy to zadanie Sąd Umarza Czasem wiecznym A P. Pilaszkowic Ma Przeprosić P. Nawrockiego y wzajemnie się obadwa przeprosili y w pokoju żyć obiecali y nie ma ieden drugiemu zadawać ani wspominać sub Vadio Grzywien 50 Których połowica ma się obracać Sądowi Trybunalskiemu A połowica na Morz [więzienia] ta tedy Complanatia stała się przy Urzędzie oboyga tak Woytowskim iako y Radzieckim Powagą Urzędu iest Approbowana y do Akt zapisana co Strony obiedwie przyjęły.""",
        "uwagi": "Kluczowa ugoda kończąca wielomiesięczny proces elit kraśnickich (Pilaszkowic vs Nawrocki).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 510,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 257v",
        "data_rok": "1684",
        "data_szczegolowa": "23–28 VIII 1684",
        "kategoria": "Relacje Woźnego / Obdukcja Ran",
        "osoby_i_podmioty": "Jan Dębnicki (woźny), Jan Grudniewicz, Bartłomiej Grudniewicz, Wojciech Kielion [Kilian?], Feliks Wawrzyńczuk [Wawrzyńczyk?]",
        "kwoty_podatki": "-",
        "opis_pozycji": "1) Relacje woźnego Jana Dębnickiego z położenia 3. i 4. pozwu na domu Grudniewiczów i ich kolejne kontumacje (23, 25 i 28 VIII 1684); 2) Obdukcja sinych guzów na plecach Wojciecha Kieliona [Kiliana?] zadanych kijem przez Feliksa Wawrzyńczuka.",
        "transkrypcja": """257v

Actum Feria Quarta in Vigilia S. Bartholomei proxa Ao 1684 coram offo Advocati Crasn. [23 VIII 1684].
Rellatio Bedelli ex Parte Fideiussores.
Opatrzny Jan Dębnicki Woźny Sądów Woytowskich uczynił Rellatią położenia Pozwu trzeciego na Domu Grudniewicow na Instantią Sławetnych P. Panów Rękoymiow.
Contumax Joannes Grudniewic et Bartholomeus Grudniewic.

Actum Feria Sexta post Festum S. Bartholomei proxima Ao 1684 d. 25 Augusti.
Contumax Joannes Grudniewic et Bartholomeus Grudniewic ex Instantia Fideiussores.
Rellatio B.

Actum Feria Secunda ipso die Festi S. Augustini proxa Ao 1684 Die 28 Augusti.
Rellatio Bedelli ex Parte Fideiussores.
Opatrzny Jan Dębnicki Woźny Sądów Woytowskich uczynił Rellatią położenia Pozwu Czwartego do Contumatiey na Domu położonym y głosie iego opowiedział na Instantią Sławetnych PP. Rękoymiow.

Obductio Vulnerum Alberti Kielion [Kilian?].
Przyszedłszy Uczciwy Woyciech Kielion [Kilian?] do Sądu Woytowskiego Kraś. oświadczył się że żadnych razów nie pokazywało tylko lutował na plecach y prezentował różne kawałki iakoby tym bićem go bił Co na Płótnie solenniter protestował winię dał Felixowi Wawrzyńczukowi [Wawrzyńczykowi?].""",
        "uwagi": "Na skanie zapisano '257v' (pominięto 257r, a kolejny skan #511 powtarza numer '257v').",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 511,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 257v bis",
        "data_rok": "1684",
        "data_szczegolowa": "28 VIII 1684",
        "kategoria": "Obdukcje Ran (Bójki Sąsiedzkie)",
        "osoby_i_podmioty": "Potocki, Aleksander Składacz [?], Świetkowa (wdowa), Dorota Bartoszkowa, Bartoszek, Kasprowa (wdowa)",
        "kwoty_podatki": "-",
        "opis_pozycji": "Trzy obdukcje ran z 28 VIII 1684 r.: 1) Potocki przeciw Oleksowi Składaczowi [?] i Potockiej; 2) Świetkowa i jej pasierbica przeciw Bartoszkowej i jej córce; 3) Dorota Bartoszkowa i sam Bartoszek przeciw Kasprowej wdowie i jej córce.",
        "transkrypcja": """257v

Obductio Vulnerum Potockiij [Potockiego] contra Potocką [Consortes Potockis].
Na Lewey ręce od Ramienia aż do samego łokcia ręka spuchła krwią zaszła sina ta y rez przecięty o dłoń ku mięsiu z łokciem na prawey ręce na łokciu zbiły siny Na głowie kołtun ma mięsie że iey dał w głowę biciem A co reszta straciła zębią [zęby] tego załabił pomieniony Potocki gęby bicie.

Sub Eodem Actu. Obductio Vulnerum Swietkowey y Córki iey Pasierbice.
Razy takowe: Pasierbice:
Raz na Policzku Lewem siny krwią zaszedł pod lewem okiem raz siny krwawy na lewey stronie ręki raz siny krwią zaszedł po wszytkich plecach na plecach znaków trzy sine raz wedle wargi Na Nodze odtąd siny raz krwią zaszedł.
A ieś tedy raz z Swietkowey wdowy takowe razy dają winę Bartoszkowey y Córce iey. Raz na nodze krwawy siny krwią zaszedł.

Sub Eodem Actu. Obductio Vulnerum Bartoszkowey Dorothei.
Razy takowe:
Oko lewe podbite sinością zaszło Na ramieniu lewem y łopatce spuchłe sinością zaszło od tey także na drugiey ręce prawey łopatka spuchła Na głowie kołtun mięsię że ią w głowę byli ale razów nie pokazują na głowie.
Bartoszka samego.
Między łopatkami zbite w tych razach dają winę Kasprowey wdowie y Córce iey.""",
        "uwagi": "Powtórzony numer karty '257v' w rękopisie; początek głośnej bójki sąsiedzkiej Bartoszków ze Świetkową / Kasprową.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 512,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 258r",
        "data_rok": "1684",
        "data_szczegolowa": "30 VIII 1684",
        "kategoria": "Świadkowie w Bójce / Kradzież Zboża przez Żołnierzy",
        "osoby_i_podmioty": "Zofia Młynarzonka, Kasprowna, Bartoszkowa, Świetkowa (wdowa), Adam Bartoszek, Stanisław Babiarczyk, Szymon Koseński [Kosiński?], Jan Tokarz, Maciej Wójt, Tomasz Starybrat, Bielus [Bielak?]",
        "kwoty_podatki": "-",
        "opis_pozycji": "Sesja z 30 VIII 1684 r.: 1) Zeznanie Zofii Młynarzonki na rzecz wdowy Świetkowej o bójce Bartoszkowej z Kasprowną i udziale Babiarczyka; 2) Dylacja Świetkowej ze służącą i protestacja przeciw Stanisławowi Babiarczykowi; 3) Początek zeznania Jana Tokarza dla Szymona Koseńskiego o zabraniu żyta przez czeladź żołnierską z Bielusem.",
        "transkrypcja": """258

Actum Feria Quarta Ante Festum S. [Nativitatis B.M.V.] proxa Ao 1684 [30 VIII 1684].

Testimonium pro Parte Swietkowey Wdowy y Córki iey.
Zofia Młynarzonka pod przysięgą do Sądu Ninieyszego Woytowskiego y Ławniczego Kraśnickiego z Instantią przyszedłszy zeznawa: przyszła Kasprowna po wodę A Bartoszkowa siedziała na spuście z Zeszkową [Świetkową?] Zaraz Bartoszkowa powstała mówiąc ty taka siaka y porwała ią za koszulę y poczęła ią bić A ona się prosiła potargała iey włosy na głowie by tam dziewka Bartoszkowey przybiegłszy zaraz poczęła ią bić Adam Bartoszek rozmaczał żeby hałasu nie było A w tym idąc przybiegłszy Babiarczyk bił ią w tłok po grobli tę Kasprownę quod sub Peccurali Juramento praestitit.

Secundus Testis ex Parte Swietkowey y Córki iey.
Inter Viduam Swietkowa et Famulam ipsius.
Ponieważ Sąd się nie może informować y Aktorka nie zna się do tych słów które zadała pozwaney iako by mi miała zięcia Bartoszka zakłuć czary tedy się zabierali obiedwie strony na inkwizycyą iem iest dana Dilatia blisko przyszłego Piątku.

Protestatur Vidua Swietkowa Contra Stanislaum Babiarczyk ratione że mię na Dobrowolney Drodze zastąpiwszy bił.

Testimonium ex Parte Simoni Kosciński [Koseński].
Jan Tokarz to pod sumieniem zeznał że na ten czas kiedy Deputaci stali na Przedmieściu u Macieja Woyta z Janem y Tomasz Starego Brata na któreśmy szli z P. Smoczanowskim pozwoliły po snopki pod wóz aby oni ciężkości nie mieli skoro tedy schowali Jan Jakub swoich kop pilnował Bielus tedy wyszedł piechotą... [kustosz: z czeladzią]""",
        "uwagi": "Zeznanie Jana Tokarza dokończone na #513.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 513,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 258v",
        "data_rok": "1684",
        "data_szczegolowa": "30 VIII – 1 IX 1684",
        "kategoria": "Kradzież Zboża / Chałupa Martemberga / Świadkowie Bartoszka",
        "osoby_i_podmioty": "Jan Tokarz, Szymon Koseński [Kosiński?], Bielus [Bielak?], Tomasz Starybrat, Aleksander Martemberg, Wojciech Łysko, Bartoszek, Dorota Bartoszkowa, Świetkowa, Stanisław Babiarczyk",
        "kwoty_podatki": "-",
        "opis_pozycji": "1) Koniec zeznania Jana Tokarza o żołnierzach i Bielusie zabierających snopy żyta Staregobrata; 2) Oświadczenie Aleksandra Martemberga o kupionej chałupie; 3) Sesja z 1 IX 1684 r.: zeznanie Wojciecha Łyski dla Bartoszka o bójce ze Świetkową i Babiarczykiem.",
        "transkrypcja": """258v

z czeladzią żołnierską samo czwart z tym Bielusem żem był z czeladzią żołnierską sąsiedzką gdyż iuto na wozie żołnierze na kopy kładli świadczę tobą ieżeli kopaczka konia za nią abyś o tem wiedział w tym Starybracik rzekł bo też iedny dały drugiey nie dały y poszli ku Młynowi y przynieśli piechotą kilka snopków żyta potem niewidząc skąd przybiegli też wrócili na koniu iechali poprosili polić Alem nie widział żeby Starybrat z niemi iechał y widziałem zaś że drogą wieźli żołnierze na koniach żyto w snopach przyiechawszy do Starego Brata y pytał ich gdzieście to żyto brali na którego sąsiada pole A oni tak powiedzieli żeśmy tam brali gdzie Figura.
Datur Dilatio ad Feriam Sextam pro recollictione.

Alexander Martemberg.
Do Urzędu y Akt ninieyszych Woytowskich Ławniczych przybiegłszy przed się rzetelnie złożył oświadczenie przeciwko Obcym... się kazał z chałupy rugować którą u niego P. Alexander Martemberg kupił et meo przeciwko Oświadczenie.

Actum Feria Sexta Die 1ma Septembris proxa Ao 1684 [1 IX 1684].
Testimonium Ex Parte Bartoszka Antiq. Oppidan. Crasnicen.
Primus Testis Woyciech Łysko to pod sumieniem zeznał żem idąc ku wsi swoiey z boku widziałem w spuście Bartoszkową z Świetkową na którą przemawiały się słyszałem że Świetkowa zechciała Bartoszkową w słowa uiać teraz że ślepa suko czarownico A Bartoszkowa mówiła zgadnij pokażesz... tylko o usterku przyszła o biedach sobie pomagały bić Bartoszkową y znowu się biła o ziemię padła ale nie wiem kto ią zepchnął bom się dalej nie przypatrował wybiegi Babiarczyk że matkę biią zabiegł... A nie idźcież iey bronić... [ciąg dalszy na #515]""",
        "uwagi": "Na skanie #514 wszyto luźną karteczkę (cedulę) 259, stąd kontynuacja zeznania Wojciecha Łyski znajduje się na #515 (fol. 260r).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 514,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "k. 259 (wszyta cedula)",
        "data_rok": "1684",
        "data_szczegolowa": "VIII 1684",
        "kategoria": "Cedula / Rota Przysięgi Marcina Sitarskiego",
        "osoby_i_podmioty": "Marcin Sitarski, Piotr Poniatowski, Ablik (Żyd)",
        "kwoty_podatki": "-",
        "opis_pozycji": "Wszyta w księgę mała oryginalna karteczka (cedula k. 259) z zapisaną rotą przysięgi Marcina Sitarskiego w sprawie z Ablikiem Żydem o woły Piotra Poniatowskiego (por. #505).",
        "transkrypcja": """259 [wszyta cedula]

Ja Marcin Przysięgam... co...
za woły P. Piotra Poniatowskiego do...
Żyda należące iakomał... zlecenie od...
nie odbierał y nie wiem o tem nigdy...
na b... tak mi...""",
        "uwagi": "Oryginalna wszyta karteczka (brudnopis roty przysięgi Marcina Sitarskiego, wykonanej na #505 dnia 11 VIII 1684 r.).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 515,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 260r",
        "data_rok": "1684",
        "data_szczegolowa": "4–6 IX 1684",
        "kategoria": "Świadkowie / Kondemnaty (Fersik Kopel i Pilaszkowic)",
        "osoby_i_podmioty": "Wojciech Łysko, Bartoszek, Stanisław Babiarczyk, Jan Dębnicki (woźny), Jan Grudniewicz, Bartłomiej Grudniewicz, Marcin Sitarski, Fersik Kopel (Żyd), Wojciech Dziewanowski, Maciej Pilaszkowic",
        "kwoty_podatki": "20 złp (Fersik Kopel vs Sitarski), 23 złp (Pilaszkowic vs Dziewanowski)",
        "opis_pozycji": "1) Koniec zeznania Wojciecha Łyski dla Bartoszka (ze skanu #513); 2) Relacja woźnego Jana Dębnickiego z 4 IX 1684 r. o 4. pozwie Grudniewiczów; 3) Sesja z 6 IX 1684 r.: kondemnata na Marcina Sitarskiego o 20 złp dla Żyda Fersika Kopla oraz na Wojciecha Dziewanowskiego o 23 złp dla Macieja Pilaszkowica.",
        "transkrypcja": """260

w tem Babiarczyk z Bartoszkiem poszedł y rozwadzał się z Świetkową przybiegłszy Bartoszkową raz uderzył potem go Bartoszek gonił Ale wielki Aktor Babiarczyka obaczywszy że ią bije Bartoszkowa w tłoku przybiegł na ratunek miał palcat w ręku y zaciął któregos tam palcatem Ale go iakoby tak że się usięły między się nie mógł iem radzić aż musiał od nich puścić bo mu się nie dały.

Actum Feria Secunda Die 4 Septembris proxa Ao 1684.
Rellatio Bedelli ex Parte Fideiussor.
Opatrzny Jan Dębnicki Woźny Sądów Woytowskich Ławniczych Przysięgłych uczynił Rellatią położenia Pozwu Czwartego na Domu Grudniewicow na Instantią Sławetnych PP. Rękoymiow.

Actum Feria Quarta Ante Festum S. [Nativitatis B.M.V.] proxa Ao 1684 Die 6 Septembris.
Contumax Famatus Martinus Sitarski ex instantia Fersik Kopel [Ferseni Kopłowicz?] pro... et Fidelem.
Pozwany F. Martinus Sitarski de solutione 20 florenorum. Aktor iako upornie nie stawaiącego in poenis Contumaciae ex sententia Judicii Condemnavit.

Contumax Albertus Dziewanowski ex instantia Famati Pilaszkowicz Consulis Crasn. de solutione 23 florenorum.
Aktor Pozwanego iako upornego y niestawaiącego in poenis Contumaciae ex sententia Judicii Condemnavit.""",
        "uwagi": "Wpisy z 1, 4 i 6 IX 1684 r.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 516,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 260v",
        "data_rok": "1684",
        "data_szczegolowa": "11 IX 1684",
        "kategoria": "Obdukcja Ran i Świadek (Kłopotek vs Peonik)",
        "osoby_i_podmioty": "Wojciech Bartoszek, Jan Kłopotek, Maciej Peonik [Pionik / Pienik?], Wawrzyńcowa Dudkowa",
        "kwoty_podatki": "-",
        "opis_pozycji": "1) Oświadczenie Wojciecha Bartoszka o niestawiennictwie aktorki; 2) Obdukcja ciężkich ran Jana Kłopotka zadanych na drodze przez Macieja Peonika [Pionika?]; 3) Sesja z 11 IX 1684 r.: zeznanie pierwszego świadka (Wawrzyńcowej Dudkowej) o pobiciu Kłopotka przez Peonika.",
        "transkrypcja": """260v

Albertus Bartoszek do Urzędu y Akt ninieyszych Woytowskich Ławniczych przyszedłszy oświadczył się solennissime że Aktorka iest podła sprawie swey dlatego że nie stawa.

Obductio Joanni Kłopotek.
Do Urzędu Ninieyszego Woytowskiego y Ławniczego Kraśnickiego przyszedłszy z płaczem y żalem wielkiem oskarżał się y prosił o wizyą aby zadane razy oglądali które takowe są Naprzód:
Łopatki obtłuczone zbyte spuchłe plecy na lewey stronie spuchła ręka lewa od ramienia spuchła o piędzi też ręka lewa od łokcia spuchła o piędzi kloto nikita sinością zaszło na lewey ręce między palcami raz krwawy zdrasniony o głowie pod lewem okiem z tamą kością krwią zaszło na ręce wszytkie kołtun kto vagić daią winę Matiaszowi Peonikowi [Pionikowi?] że na Dobrowolney drodze zastąpiwszy takiemi razami zadał Na Co się solennissime Com... [Protestował].

Actum Feria Secunda post Festum S. [Nativitatis] B.M. Virginis proxa Ao 1684 die 11 Sept.
Testimonium pro parte Joannis Kłopotek Antioppidan.
Przed Urzędem y Aktami Woytowskiemi Ławniczemi przyszedłszy pod sumieniem w słowach zeznała Wawrzyńcowa Dudkowa żem niewiasto przybiegła alem obaczyła że Peonik Matiasz Jana Kłopotka gołą ręką na ziemi bił który prezentował przed Sądem w krzyżu tego był a tem idąc że go nikt nie ratuie przybiegłam go ratować y Peonikowi kij który prezentował odjęłam gdyby sąsiedzi nie byli to człek byłby zabity y z tego razu w łeb ledwiem go ohamowała a do tego że pijany był to pod sumieniem zeznała.
Visio pro Parte Joannis Kłopotek.""",
        "uwagi": "Ciąg dalszy świadków w sprawie Kłopotek vs Peonik na #517.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 517,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 261r",
        "data_rok": "1684",
        "data_szczegolowa": "11–13 IX 1684",
        "kategoria": "Świadkowie / Dekret Kontumacyjny (Fersik Kopel vs Sitarski)",
        "osoby_i_podmioty": "Jan Dębnicki (woźny), Tomasz Jardzik [Jajczyk?], Jan Kłopotek, Maciej Peonik [Pionik?], Jan Grymuza, Izaak Beruch (Żyd), Pawłowa Kłopotkowa, Dudkowa, Fersik Kopel (Żyd), Marcin Sitarski",
        "kwoty_podatki": "6 złp (Grymuza vs Izaak Beruch), 15 złp + 1 łokieć falandryszu + pół łyżki srebrnej (Fersik Kopel vs Sitarski)",
        "opis_pozycji": "1) Relacja woźnego Jana Dębnickiego jako 2. świadka Kłopotka; 2) Dekret Jan Grymuza vs Izaak Beruch Żyd o 6 złp; 3) Sesja z 13 IX 1684 r.: zeznanie 3. świadka (Pawłowej Kłopotkowej) dla Jana Kłopotka; 4) Początek dekretu kontumacyjnego Niewiernego Fersika Kopla przeciw Marcinowi Sitarskiemu o 15 złp, sukno i srebrną łyżkę.",
        "transkrypcja": """261

Secundus Testis.
Uczciwy woźny Dębnicki Sądów Woytowskich Ławniczych uczynił Relatią przed Sądem ninieyszym od córki służebnicy Tomasza Jardzika [Jajczyka?] A to w ten sposób żem ten czas siedział do Miasta y słyszałem że Peonik Matiasz był Kłopotka gołą ręką alem się bał do niego przystąpić.

Decretum Inter Joannem Grimuza et perfidum Izaak Beruch.
Skarżył się Aktor o fl 6 które sąd porachował y dał zachod słońca aby Citatus zapłacił in quantum by nie oddał tedy in duplo powinien Citatus zapłacić.

Datur Dilatio parti Citati że sobie brał stronę na blisko przyszłą środę na co Sąd ninieyszy pozwolił aby z gotowością wszelką stanęli obie strony.

Actum Fria 4ta Ante Festum S. Crucis proxa 1684 die 13 Septembris.
Tertius Testis ex Instantia Joanni Kłopotek.
Pawłowa Kłopotkowa to pod sumieniem zeznała żem godzina przed... ią za łajem szedł po południu z miasta kiedy obacz gnała krowy Kłopotkowa Peonik za nią obaczywszy Jan Kłopotek rzucił się puścił tego bydła do iego wrot on biegał dać mu pokój kijem go bił bez głowę ręce plecy odstęp aż Dudkowa nie była donieść rozwadzać pobiegła ale ią jego już do woli nie było nim Dudkowa przyszła. Koniec.

Decretum ex Contumatia perfidi Fersik Kopel.
Perfidus Judeus Kopel Ferseni Mieszczanin Kraśnicki stanąwszy oblicze przed Sądem ninieyszym opowiedział pilno Juris iż z Dekretu Sądu Ninieyszego na termin Dzisieyszy zawity naznaczony z Sławetnym Marcinem Sitarskim stanął na pomieniony termin gotowy będąc do rozprawy z pomienionym Sław. Marcinem Sitarskim w sprawie sobie intentowaney A to względem długu fl 15 y łokcia falandryskiey y Pół łyżki srebrney nie zapłacenia... [kustosz: przeto]""",
        "uwagi": "Dokończenie dekretu kontumacyjnego przeciw Marcinowi Sitarskiemu na #518.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 518,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 261v",
        "data_rok": "1684",
        "data_szczegolowa": "13 IX 1684",
        "kategoria": "Dekret Kontumacyjny / Świadek w Bójce",
        "osoby_i_podmioty": "Marcin Sitarski, Fersik Kopel (Żyd), Świetkowa (wdowa), Bartoszkowa, Adam Bartoszek, Stanisław Babiarczyk",
        "kwoty_podatki": "15 złp + 20 grzywien (kara na ratusz/szpital)",
        "opis_pozycji": "1) Koniec wyroku kontumacyjnego przeciw Marcinowi Sitarskiemu na rzecz Fersika Kopla Żyda (zapłata długu, 20 grzywien i areszt); 2) Zeznanie 2. świadka (młynarki grzebiennej) dla wdowy Świetkowej o bójce na grobli młyna z Bartoszkową, Bartoszkiem i Babiarczykiem.",
        "transkrypcja": """261v

Decret in Contumatiam.
Iż tedy pomieniony pozwany Marcin Sitarski o terminie Zawitym nie stawa y dziś po trzy kroć przywoływany bez Woźnego Ani sam przez się ani przez żadnego Plenipotenta nie stanął tedy z Dekretu Sądu ninieyszego na affektatią Aktora pozwany iest in poenam Contumaciae podany y aby Aktorowi za falandrysz łokci 5 zapłacił y fl 15 aby oddał y pół łyżki srebrney y Koszty podięte Aktorowi aby Nagrodził A że pod bokiem Sądu y lekkie poważenie że nie stawa y proces prawny sobie lekceważy tedy Grzywien 20 na Miasto nieodpuszczone szpitalowi grzywien sześć aby in Instanti oddał y Niedziel dwie na Skarbnicy aby więzienia zasiadł A ieżeliby temu Dekretowi Dosyć nie uczynił iako Banitus ma bydź do więzienia wzięty y nie wypuszczony aż dosyć uczyni Co iest do Akt przyjęto y Zapisano.

Testimonium pro parte Swietkowey Wdowy.
Secundus testis Młynarka Grzebienna to pod sumieniem zeznała przyszła córka Bartoszkowey po ogień y poczęłam iey mówić że zazdrościcie mi tego wdowieć by ortodzienia wieczornego sobie prosić Matki aby mi nie zamieszała w tem z tym facetką na groblę wyszła Bartoszkowa obaczywszy Świetkową przybiegła do niey na groblę y poczęła iey mówić... Bartoszkowa na co ty mię z ludźmi wadzisz Córka Świetkowey mówiła Bartoszkowey żeś mówiła że w piecu była... ale do Bartoszkowey w ten Bartoszkowa Świetkową wzięła za łeb y poczęła ią bić y wydeptała ią o policzek... w tym Bartoszek przybiegł z kijem naypierwey Świetkową bił a potem Świetkowna Bartoszkową pchnęła z góry Babiarczyk obaczywszy przybiegł z kijem uderzeł ią kijem który się złamał potem ią pięścią bił Basterka w tem przybiegła rozwadziła Babiarczyka dawszy pokój Świetkowey począł Basterkę bić pięścią Basterka te słowa mówiła pamiętay cież będziesz płacić kono... [kustosz: pie]""",
        "uwagi": "Surowy wyrok kontumacyjny przeciw dawnemu rajcy Marcinowi Sitarskiemu (aż do banicji i więzienia na skarbnicy).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 519,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 262r",
        "data_rok": "1684",
        "data_szczegolowa": "15 IX 1684",
        "kategoria": "Śledztwo o Podpalenie Młyna / Dekret (Pilaszkowic vs Dziewanowski)",
        "osoby_i_podmioty": "Katarzyna Szadzikówna [Sadzikówna?], Świetkowa, Wojciech Rzepka, Konopacikowa (wdowa), Adam Konopacik [Jadom Konopacik], Maciej Pilaszkowic (burmistrz), Wojciech Dziewanowski, Stanisław Nawrocki, Wawrzyniec Dudek",
        "kwoty_podatki": "23 złp / 29 złp",
        "opis_pozycji": "1) Koniec zeznania młynarki i 3. świadek Katarzyna Szadzikówna [Sadzikówna?]; 2) Inkwizycja w sprawie podpalenia młyna grzebiennego (zeznanie Wojciecha Rzepki i wzmianka Adama Konopacika); 3) Sesja z 15 IX 1684 r.: wyrok Maciej Pilaszkowic vs Wojciech Dziewanowski o 29 złp z gruntów Nawrockiego oraz dylacja dla Wawrzyńca Dudka.",
        "transkrypcja": """262

pieście podkonbiem nabrali kradzionym sposobem y w browar wzięliś.
Tertius Testis pro Parte Swietkowey.
Katarzyna Szadzikówna [Sadzikówna?] też zeznała w też słowa iako y młynarka pod sumieniem.

Inquisitia Strony Zapalenia Młyna Grzebiennego Naprzód.
Primus Testis Woyciech Rzepka to pod przysięgą na Crucifix zeznał Na ten Czas miałem we Młynie Grzebiennem z soboty na Niedzielę y Miałem Chłopca z sobą Konopacikowey wdowy który pierwey ogień obaczeł y począł wołać na mnie że gory wtem wybiegłem na pogrodki y obaczyłem że się pali na Rogu komory założyli y cały zły człowiek zatoczył nieumyślnie bo mi pilnie było gwałtu ratować.
Secundus Jadom Konopacik [Adam Konopacik].

Actum Feria Quinta post Festum S. Crucis proxa 1684 die 15 Septembris.
Decretum Inter Matthiam Pilaszkowic Actorem Consulem Crasn. et Albertum Dziewanowski Citatum.
Na terminie dzisieyszym stanąwszy pozwany przed Sąd Ninieyszy skarżył się Aktor o nie zapłacenie fl 23 Sąd tedy ninieyszy uznawszy aby Citatus do niedziel dwóch Aktorowi Pilaszkowicowi Zapłacił summę fl 29 z gruntów Nawrockiego który trzymał bez lat y z P. Nawrockim salwum actione skutek zostawia Co obie Strony kontentowały.

Inter Matiam Pilaszkowic Actorem Consulem et Laurentium Dudek Citatum.
Dana iest Dilatio do Poniedziałku Strony pozwaney która się zabierała do Nawrockiego iakoby mi Nawrocki miał odpuścić te fl 20 Sąd ninieyszy pozwolił dylatiey.""",
        "uwagi": "Cenna inkwizycja o podpalenie młyna grzebiennego oraz rozliczenia gruntów Nawrockiego przez Pilaszkowica.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 520,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 262v",
        "data_rok": "1684",
        "data_szczegolowa": "15–18 IX 1684",
        "kategoria": "Dekret w Bójce Sąsiedzkiej / Sprawa Buszkowskiej",
        "osoby_i_podmioty": "Jan Kłopotek, Maciej Peonik, Bartoszek, Świetkowa (wdowa), Buszkowska [Buczkowska?] (wdowa), Mikołaj Mauckrowicz [Muckrowic?]",
        "kwoty_podatki": "-",
        "opis_pozycji": "1) Dylacja w sprawie Kłopotek vs Peonik; 2) Dekret kończący bójkę sąsiedzką Bartoszka i Świetkowej (areszt dla Bartoszka, więzienie na 2 niedziele dla winnych plotek oraz dla Świetkowej i jej córki); 3) Sesja z 18 IX 1684 r.: wdowa Buszkowska [Buczkowska?] vs Mikołaj Mauckrowicz [Muckrowic?] i jego żona.",
        "transkrypcja": """262v

Inter Joannem Kłopotek Actorem et Mathiam Peonik Citatum.
Zabiera się Citatus na Świadectwo do blisko przyszłego Poniedziałku Na inquisitią Sąd Ninieyszy pozwolił Dylatiey Aby z gotowością stanęli obie strony bez pozwu.

Sub Eodem Actu Decretum.
Między Stronami tak Aktora Bartoszka iako Świetkowey z obu stron o poswarek y O pobicie że to ku sobie takie swadectwo bardziej Bartoszka winnem czyni Sąd tedy Ninieyszy wysłuchawszy obu stron pilnie kontrowersyey y Aktora winnem uznawszy Sąd ninieyszy nakazuie Aby Bartoszek dał na słowami przesłuchanie [?] oraz na razy kto ie z Obdukciey przełży po karały to iest y w więzieniu nie wyszedł na skarbnicy aby za radą zaraz obydwóch Sądzie przeprosili się y która kolwiek by strona te plotki albo poswarki wszczęła tedy więzienia co nieodpuścić na skarbnik więzienia dwie niedzielni także nie odpuszczone nakłady z obudwu stron Sąd omawia. Świetkowey wdowie że okaziey Córka iey dała powinna na drugie więzienia pójść.

Actum Feria Secunda post Festum S. [Crucis?] proxa Ao 1684 [18 IX 1684].
Inter Viduam Buszkowska [Buczkowska?] Actricem et Mikolaium Muckrowic [Mauckrowicz?] Citatum et Consortem eius.
Między stronami z obudwu stron o zadanie niepoczciwe iakoby z chłopkiem miała Aktorka dopuścić się w spichlerzu w żadney gancyi [?] przed kościołem klasztornem Pozwana tedy negat zaczem Aktorka się zabierała na Inquisitią Sąd tedy uznawszy dał na Inquisitią na blisko przyszłą środę aby obie strony z gotowością stanęły.""",
        "uwagi": "Kontynuacja zeznań w sprawie Buszkowskiej [Baszkowskiej] na #521.",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 521,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 263r",
        "data_rok": "1684",
        "data_szczegolowa": "20 IX 1684",
        "kategoria": "Protestacja Żydów o Zdemolowanie Bóżnicy / Świadkowie",
        "osoby_i_podmioty": "Pochwata [Pochwatka?], Piotr, Kebesza [Kebedzyna?], Majer (Żyd), Stoma [Słoma?] (Żyd), Stanisław Kafarski, Marcin Jezierski [Jeziorski / Joziorski?], Buszkowska [Baszkowska?]",
        "kwoty_podatki": "-",
        "opis_pozycji": "1) Protestacja Żydów kraśnickich z płaczem przeciw Pochwacie [Pochwatce?], Piotrowi i Kebeszy [Kebedzynie?] z pomocnikami o nocne wtargnięcie do bóżnicy, pobicie wielkiej świecy, trzech lichtarzy, obrusa i zrabowanie przedmiotów; 2) Sesja z 20 IX 1684 r.: protestacja przeciw Żydom Majerowi i Stomie [Słomie?] o szarpanie pod kościołem; 3) Zeznania Stanisława Kafarskiego i Marcina Jezierskiego dla Buszkowskiej [Baszkowskiej].",
        "transkrypcja": """263

Protestatio Judeorum.
Do Urzędu y Akt ninieyszych Woytowskich Ławniczych przysięgłych Kraśnickich przyszedłszy z wielkiem żalem wielkiem y Płaczem Oświadczali się przeciwko Pochwatce [Pochwacie?] Piotra y Kebeszey [Kebedzyny?] z pomocnikami którzy z niemi byli A to o czynienie Gwałtu Nocnym sposobem w szkole albo Bóżnicy zepsuli y pobili w szkole świecę wielką trzy Lichtarze Obrus y inszych rzeczy które z Bożego przykazania pobrali y szkody w bóżnicy narobili lichtarz połamali na Co się Solennissime Cum Lacrimis protestowali.

Actum Feria Quarta In Vigilia Festi S. Mathei Apostoli proxa 1684 Die 20 Sept.
Protestatio Contra perfid. Judeos Maier et Stoma [Słoma?].
Do Urzędu y Akt Woytowskich Ławniczych Kraśnickich przyszedłszy Solenniter protestowali się Naprzeciwko szkolników którzy violento modo pod kościołem Szarpali y byli kłótniami w rękach sługów którzy go do więzienia prowadzili bom ia tylko się dziwować poszedł nie na żadne insze rzeczy.

Testimonium pro Parte Baszkowskiy [Buszkowskiej?].
Stanisław Kafarski to pod sumieniem zeznał na ten czas z P. Smoczanowskim spisując po mieście szkody żołnierkie przyszli na ten czas a ona to iest Mutarka [Mularka?] łajała w domu swoiem ty kurwo palubo y insze słowa alem nie wiedział komu to łajała bom nie widział komu.
Secundus Testis.
Marcin Joziorski [Jezierski / Jeziorski?] to pod sumieniem zeznał przyszedłem z roboty do Domu Maistrowego gdzie sama poczęła łajać mówiąc testowa podobno do kuchni klasztorney zaglądasz a ia dla ciebie ieść gotuję albo też na żabki chodzisz do spichlerza do karimowej [?] więcey nie wiem.""",
        "uwagi": "Ważne źródło o gwałcie nocnym na bóżnicy kraśnickiej oraz zeznania rzemieślników dla Baszkowskiej [Buszkowskiej].",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 522,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 263v",
        "data_rok": "1684",
        "data_szczegolowa": "22 IX 1684",
        "kategoria": "Intromisja w Dobra Grudniewiczów / Wyroki",
        "osoby_i_podmioty": "Jan Grudniewicz, Bartłomiej Grudniewicz, Maciej Pilaszkowic (burmistrz), Wawrzyniec Dudkowic [Dudek?], Stanisław Nawrocki, Maciej Peonik, Stanisław Rożeński",
        "kwoty_podatki": "5 złp (Pilaszkowic vs Dudkowic), 4 złp (Peonik vs Rożeński)",
        "opis_pozycji": "1) Przysądzenie rękojemcom intromisji i posesji w dobrach Jana i Bartłomieja Grudniewiczów (dom i pola); 2) Sesja z 22 IX 1684 r.: nakaz zapłaty 5 złp przez Wawrzyńca Dudkowica [Dudka] Maciejowi Pilaszkowicowi z gruntów Nawrockiego oraz 4 złp przez Stanisława Rożeńskiego Maciejowi Peonikowi za sad.",
        "transkrypcja": """263v

Intromissio datur Fideiussores in Bona Joanni et Bartholomei Grudniewicow.
Władzą Urzędu y mocą Sądu Zagaionego Woytowskiego y Ławniczego Kraśnickiego przysądzona iest Intromissia y spokoyna possesia w Domu y w polu y gdziekolwiek Jana y Bartosza Grudniewicow Mieszczanów Kraśnickich Rękoymiom Mieszczanom y Przedmieszczanom Kraśnickim O sfałszowanie Cyrografu y niedosic uczynienie w długu złotych przez pomienionego Grudniewica winnego iako o tym Proces prawa na nich otrzymany świadczy A to z tych ratiy że pomienieni Jan y Bartosz Grudniewicowie będąc wielokroć przypozywani iako Rellatie sługi y woźnego świadczą do Exekutiey Dekretów stawać nie chcą y onym wielom przeciw sobie w Sądach Woytowskich iako y Radzieckich Kraśnickich ferowanemu dosyć czynić nie chcą y teraz...

Actum Feria Sexta post Festum S. Mathei Apostoli proxa 1684 Die 22 Septemb.
Inter Matiam Pielaszkowic Actorem et Laurentium Dudkowic [Dudek?] Citatum.
Citatus aby Citatus fl 5 oddał P. Pielaszkowicowi Burmistrzowi z gruntów P. Stanisława Nawrockiego do dnia trzeciego to iest fl 5 y koszty które się pokażą Co obie strony przyjęły.

Inter Matiam Peonik Actorem et Stanislaum Rozenski.
Skarżył się Aktor że Citatus nie oddał wedle Dekretu za Sad który trzymał Sąd Aktorowi Sąd uznawszy z Controwersyey aby Citatus do tygodnia oddał fl 4 Co obie strony się Contentowały.""",
        "uwagi": "Wpisy z 22 IX 1684 r. (finalizacja egzekucji na dobrach Grudniewiczów).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 523,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 264r",
        "data_rok": "1684",
        "data_szczegolowa": "22 IX 1684",
        "kategoria": "Protestacja / Świadkowie w Bójce Woźnego z Magierowskim",
        "osoby_i_podmioty": "Marcin Dziewanowski, Marcin Sitarski, Jan Dębnicki (woźny), Stanisław Sołecki [Sobiecki?], Maciej Pilaszkowic, Magierowski, Fendrowa, Stanisław Nawrocki, Karol Malisz [Malik?]",
        "kwoty_podatki": "-",
        "opis_pozycji": "1) Wtóra protestacja Marcina Dziewanowskiego przeciw Marcinowi Sitarskiemu; 2) Zeznania 3 świadków na rzecz woźnego Jana Dębnickiego przeciw Magierowskiemu o bójkę i zniewagi przed domem wójtowym (Stanisław Sołecki, Stanisław Nawrocki, Karol Malisz [Malik?]).",
        "transkrypcja": """264

Protestatio Secunda Contra Fam. Martin. Sitarski.
Do Urzędu y Akt ninieyszych Woytowskich Ławniczych Kraśnickich dziś regiestr przyszedłszy Marcin Dziewanowski Cum Summa Solennissima Protestatione powtórną zanosił Naprzeciwko P. Sitarskiemu że mu tego nigdy nie dowiedzie y z Małżonką swoią co to Sprawa świętokracka na Co się iterum atque iterum protestował.

Testimonium pro parte Bedelli Joannis Dębnicki.
Stanisław Sołecki [Sobiecki?] to pod sumieniem zeznał staliśmy przed P. Pielaszkowicem y obaczyliśmy że się Magierowski z sługą boksował y poszedł potem weszli do sieni Fendrowey Magierowski wziął sługę za pierś A sługa uderzył go toporzyskiem po sukni w tym córka obaczywszy wyszła a sługa z aleba Jan wziąwszy Magierowskiego rozwadziłem ich.

Secundus Testis pro Parte Bedelli Joannis Dębnicki.
Stanisław Nawrocki to pod sumieniem zeznał żem siedział za południem Obaczyłem że hałas wlazł z sieni się biią gdzieś obaczeł że Magierowski sam wyzywał sługę szelmą że go nie mogł na ręce mu przyjść aż P. Proboszcz z aleba rozwadzał y rozegnał ich słupki potem do sieni się zeszli w tym Magierowski leżał gwałt był a nie wiem Ci się bił.

Tertius Testis pro parte Bedelli Joannis Dębnicki.
Karol Malisz [Malik?] to pod sumieniem zeznał że bardzo szkalował sługę Magierowski ty złodzieiu szelmo z piekła y inne niepoczciwe słowa co z oczu mogło śliną do gęby plunąć A to się działo przed Domem Woytowym.""",
        "uwagi": "Zeznania świadków w bójce mieszczanina Magierowskiego z woźnym miejskim Janem Dębnickim (ciąg dalszy na #524).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 524,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 264v",
        "data_rok": "1684",
        "data_szczegolowa": "22–27 IX 1684",
        "kategoria": "Świadek Żydowski / Wyrok w Sprawie Magierowskiego",
        "osoby_i_podmioty": "Felix Juda (Żyd), Magierowski, Kieliankowa [?] (córka Magierowskiego), Jan Dębnicki (woźny), Fendrowa, Maciej Pilaszkowic, Wojciech Nogaj, Batykowicz [Małachowicz?] (plenipotent)",
        "kwoty_podatki": "20 grzywien + 5 grzywien (kary w wyroku)",
        "opis_pozycji": "1) Zeznanie Felixa Judy Żyda na rzecz Magierowskiego; 2) Wyrok w sprawie pobicia i zniewagi sługi miejskiego Jana Dębnickiego przez Magierowskiego i jego córkę (20 grzywien i 2 niedziele więzienia dla Magierowskiego, 5 grzywien i więzienie dla córki, przeproszenie sługi z 6 mężami); 3) Dylacja w sprawie Maciej Pilaszkowic vs Wojciech Nogaj (plenipotent Batykowicz).",
        "transkrypcja": """264v

Testimonium pro Parte Magierowski.
Perfidus Felix Juda to pod sumieniem zeznał żem w klatce stał Magierowski pijany był ty z Córką swoią to iest Kieliankową y posłał Magierowski wymierzać się z sługą koło ławki że ią zagrabił wsadził w okna rania Burmistrzu słowa niepoczciwe mówił z piekła... w tym sługa wstąpił do Fendrowey sieni Magierowski za niem do sieni poszedł y ia z niemi poszedłem z sobą w odsiecz alem daley odszedł, A le tom słyszał że sługa mówił Magierowskiemu zeźreć ci bydło będzie.

Decretum.
Skarżeł się Aktor sługa Mieyski na pozwanego o pobicie y zelżywość słów bicia y zniewagi z obu Inquisitią świadków z obu stron tak że y z Córką swoią były Sąd uznawszy z Kontrowersyey z obu stron przesłuchawszy słusznie y Magierowskiego pozwanego winnem uznawszy że on ważeł się w ulicy dobrowolney despectować y słowa niepoczciwe wołać publici w ninieyszey okoliczności tak wywodził... tedy na pozwanego... Grzywien 20 więzienia naznacza bez niedziele skargę ma... zapłacić że córka iego wtrącała się do tego powinna grzywien 5 y więzienia bez litości na Skarbnicy że się ważeła despectować równo z oycem Więzienie bez 6 Mężów przeprosić także y tego sługę ułożonego aby ukontentował nakazuią.

Inter Mat. Famatum Pielaszkowic Actorem et Albertum Nogay Citatum.
Sąd Ninieyszy pozwolił Dylatiey stronie iako ma pokazać księgami Dekret in quantum by nie pokazał to na ten czas Dekret stanie dana tedy Dylatia do Poniedziałku.
Plenipotent Famatus Batykowicz uproszony od P. Pielaszkowica.""",
        "uwagi": "Surowy wyrok w obronie sługi miejskiego (20 grzywien + 5 grzywien + przeprosiny w asyście 6 mężów).",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 525,
        "sygnatura_arch": "35/40/0/1/21",
        "pagina": "fol. 265r",
        "data_rok": "1684",
        "data_szczegolowa": "27 IX 1684",
        "kategoria": "Protestacja o 30 złp / Świadkowie Nogaja",
        "osoby_i_podmioty": "Wojciech Dziewanowski, Marcin Sitarski, Jan Dębnicki (woźny), Stanisław Nawrocki, Maciej Pilaszkowic, Wojciech Nogaj, Stanisław Grymuszka (burmistrz), Tomasz Nowak, Jan Grudniewicz",
        "kwoty_podatki": "30 złp (protestacja Nawrockiego)",
        "opis_pozycji": "Sesja z 27 IX 1684 r. (środa przed św. Michałem): 1) Kontumacja Wojciecha Dziewanowskiego z instancji Marcina Sitarskiego (relacja woźnego); 2) Protestacja Stanisława Nawrockiego przeciw Maciejowi Pilaszkowicowi o niedotrzymanie komplanacji i niezapłacenie 30 złp; 3) Zeznania burmistrza Stanisława Grymuzy i Tomasza Nowaka na rzecz Wojciecha Nogaja; 4) Dylacja w sprawie Pilaszkowica z rękojemcami.",
        "transkrypcja": """265

Actum Feria Quarta Ante Festum S. Michaelis Archangeli proxa 1684 Die 27 Septembris.

Contumax Albertus Dziewanowski ex instantia Famati Martini Sitarski.
Opatrzny Jan Debnicki Sądów Woytowskich Ławniczych Kraś. ku temu zeznał przed Sądem Ninieyszym Woytowskim Ławniczym przybiegłszy przed Sądem o pozew dał Dziewanowskiemu z rąk że nie stanął podany iest w Contumatią że za terminem trzecim niestawa.

Protestatio Contra Famatum Pielaszkowic ex ratione niedosć uczynienia względem Compromissu y Approbatiey Dekretu.
Oświadczył się przed Sądem Woytowskim Ławniczym Kraśnickim Sławetny P. Stanisław Nawrocki iż on będzie z zadośćuczynienia y nie zapłacenia fl 30.

Testimonium ex Parte Alberti Nogay.
Stanisław Grimuza Burmistrz Kraśnicki to zeznał pamiętam to kiedy Nogay Arendował ogród P. Nawrockiego Córka P. Nawrockiego nie dopuściła zorać że iest to tym Co y Nogay.
Secundus Testis.
Tomasz Nowak też zeznał słowo w słowo że córka P. Nawrockiego trzymała ogród trzeci rok Nogay.

Inter Matiam Pilaszkowic Consulem Crasniensem Actorem et Fideiussores.
Przychylaiąc się do Dekretu między Aktorem Sławetnym Pielaszkowicem Burmistrzem Kraśnickim w sprawie o nie zapłacenie z domu złp na Dekretu... dając Dylatią Rękoymiom do Niedziel dwóch Dylatiey do złożenia Dekretu że dziś nie złożyli.""",
        "uwagi": "Ostatni skan Partii 21 (27 IX 1684 r.); ciąg dalszy od #526 w Partii 22.",
        "link_swa": SWA_LINK
    }
]

data.extend(new_records)
with open('/home/ubuntu/workspace/Gen/main_data_j21_part21.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Zapisano main_data_j21_part21.json: {len(data)} skanow.")
