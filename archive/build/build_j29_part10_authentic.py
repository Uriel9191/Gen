#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 10 Jednostki 29 (skany #226-#250 z 318, fol. 110v-121r, 1732-1740).
Wczytuje main_data_j29_part9.json (225 rekordów) i dopisuje 25 pełnych transkrypcji -> main_data_j29_part10.json (250 rekordów).
"""
import json

SWA_LINK = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990239"

with open('/home/ubuntu/workspace/Gen/main_data_j29_part9.json', encoding='utf-8') as f:
    records = json.load(f)

assert len(records) == 225, f"Oczekiwano 225 rekordów z Partii 9, jest {len(records)}"

part10_records = [
    {
        "nr_skanu": 226,
        "obraz": "35_40_0_1_29_226_2069143.jpg",
        "pagina_folio": "fol. 110v",
        "data_rok": "1734",
        "osoby_i_podmioty": "Agnieszka Woytowiczka Tyrawska; Andrzej Sadowski (zięć); Helena Tyrawianka (żona Andrzeja Sadowskiego); Jan Barankowicz; Wawrzyniec Paździoch [? / Pazdyta]; Wojciech Piasecki (niegdyś); Kazimierz Barankowicz; Stanisław Tyszowski (nieboszczyk); Tomasz Tyrawski; Boruchowa (Żydówka); Stanisław Myśliwiec; Anna Myśliwcowa",
        "kategoria": "Rezygnacja / Sprzedaż ogrodu",
        "opis_sprawy": "Dokończenie aktu z 1734 r. w sprawie zaległego podymnego (po 10 zł na wyprawę pachołków w woj. lubelskim): Agnieszka Tyrawska z zięciem Andrzejem Sadowskim i córką Heleną Tyrawianką sprzedają ogród Foxowski (między ogrodami Jana Barankowicza, Wawrzyńca Paździocha [?] i dawniej Wojciecha Piaseckiego, aż po niwkę Koszykowską), wcześniej zastawiony u Kazimierza Barankowicza w 37 zł po nieboszczyku Stanisławie Tyszowskim, Stanisławowi i Annie Myśliwcom.",
        "kwoty_i_podatki": "10 zł (podymne); 37 zł / 30 zł / 9 zł / 3 zł (zastaw i dług na ogrodzie)",
        "transkrypcja": """na Wyprawę pachołków w Woiewództwie Lubelskim którego
to podymnego według uchwały po złotych No 10 z kwiertu [?]
ci czyli z siedziamey czyli z Pustey a choć y z pu-
stey wybierano Tasz pomieniona Tyrawska z stawe-
tnym Andrzeiem Sadowskim y Cheleną Tyrawian-
ką Małżonkami nie maiąc z kąd innego Sposobu
podymne Oddać przy ciężkiey exekucyi, przedali
Ogród nazwany Foxowski leżący między miedza-
mi z iedney Strony Ogroda Sław: Jana Barankowi-
cza z drugiey Strony U. Wawrzyńca Paździocha [? / Pazdyta] a quon-
dam Woyciecha Piaseckiego który to Ogród ciągnie
się wzdłuż od drogi publiczney na podlesie idącey aż po
Niwkę Koszykowską. Tenże Ogród przedali zastawionym
będąc w Złotych Trzydzieści Siedmiu u Kazimierza
Barankowicza od Nieboszczyka Stanisława Tyszowskie-
go był zastawiony w złotych No 30 a Tomasz Tyra-
wski wziął zło: No 9 na swoię potrzebę okrom
złotych trzech które sobie pretendował iako by Tyra-
wski miał wziąć u Kazimierza Barankowicza na Za-
płatę miodu u Boruchowey. Więc ciż Wyżey Wyra-
żeni ten Ogród przedali przy Wolney Intromissyey y
Spokoyney possessyey Ucciwemu Stanisławowi Mysliwco-
wi y Annie Małżonkom y Ich Sukcesso-
rom""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 227,
        "obraz": "35_40_0_1_29_227_2068850.jpg",
        "pagina_folio": "fol. 111r",
        "data_rok": "1734",
        "osoby_i_podmioty": "Kazimierz Barankowicz; Andrzej Zdybiowicz (prezydent); Szymon Frankiewicz (burmistrz); Wojciech Tokarz (ławnik); Mikołaj Okun (ławnik); Józef Laszkowicz (ławnik); Franciszek Kosidło (ławnik); Andrzej Gawlik (woźny miejski); Żydówka Jaskowa",
        "kategoria": "Intromisja / Kronika pożaru Kraśnika",
        "opis_sprawy": "Zakończenie intromisji ogrodu Foxowskiego za 70 zł i 10 kóp (z oddaniem zastawu Barankowiczowi) w obecności prezydenta Andrzeja Zdybiowicza, burmistrza Szymona Frankiewicza i ławników (Wojciecha Tokarza, Mikołaja Okuna, Józefa Laszkowicza, Franciszka Kosidły) przez woźnego Andrzeja Gawlika. Poniżej wstrząsająca relacja kronikarska z wielkiego pożaru Kraśnika w dniu 3 czerwca 1734 r., który wybuchł od Żydówki Jaskowej i spalił doszczętnie kościół farny z klasztorem (gdzie zachodnia facjata zawaliła sklepienia).",
        "kwoty_i_podatki": "70 zł i 10 kóp (cena ogrodu Foxowskiego)",
        "transkrypcja": """za Summę złotych Polskich y z kopami Siedmdziesiąt
tu dzież z Oddaniem Barankowiczowi co w Zastawie trzy-
mali których to pomienionych Kupców swoich pomienieni
przedawcy Czasy wiecznemi kwituią y Wolnemi Czynią od
wszelakiey Impetycyey że iako ani Ony przedawcy ani Suk-
cessorowie Nasi pomienionym Kupcom nie będą powin-
ni czynić. Na którey to Intromissyey byli Sławetni Mężo-
wie Andrzej Zdybiowicz na ten Czas Prezydent Szy-
mon Frankiewicz Burmistrz, Woyciech Tokarz, Mi-
kołay Okun, Józef Laszkowicz, Franciszek Kosidło
Ławnicy którzy według Prawa Maydeburskiego po
trzy kroć Obwoławszy przez Opatrznego Andrzeia
Gawlika Woźnego Mieyskiego pod Zieloną ruzgą
Oddali Quod Actis praesentibus Connotatum
W Roku jako Wyżey Dnia 3ciego Czerwca stał się
Casus nieszczęśliwy że W ten Dzień Ogień Wszczął
się Od Żydówki Jaskowey Naprzód Kościołów dwa
Jeden Farny pod dachówką Gdańską w Karwacyi [?] robioną
od Fundacyey tegoż Kościoła po kilka razy przez tak
niemały Czas długo lotny, Miasto Ogniowymi pożarami
kilka razy Wypalało się y Przedmieścia a Kościołowi ani
Klasztorowi nie szkodził. A tego Dnia funditus prawie
zgorzał y Klasztor W tymże Kościele Facjata od Zachodu
Słońca upadłszy na Sklepienia dwoie iak długa tak się
y Sklepienia pod nią zawaliły. A co było w Klasztorze""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 228,
        "obraz": "35_40_0_1_29_228_2068854.jpg",
        "pagina_folio": "fol. 111v",
        "data_rok": "1734–1735",
        "osoby_i_podmioty": "Pułk Moskiewski Nowotroiecki Dragonii Konnej; Konwent Świętego Augustyna (księża); Wigdor Markowicz (starozakonny)",
        "kategoria": "Kronika pożaru / Zapis żydowski",
        "opis_sprawy": "Dalszy ciąg kroniki pożaru z 3 VI 1734 r.: spłonęły depozyty szlacheckie, miejskie i chłopskie, stopiły się 3 dzwony i zegar sygnarki, spalił się także drugi kościół Matki Najświętszej Loretańskiej na Podzamczu wraz z parkanem oraz 77 domów katolickich i żydowskich; przybyły Pułk Nowotroiecki dragonii moskiewskiej rabował sklepy i rozniecał ogień, zginął jeden ksiądz z zakonu św. Augustyna. Poniżej akt z 1735 r. (przed Przemienieniem Pańskim): zeznanie starozakonnego Wigdora Markowicza w sprawie zapisu placu dla dzieci.",
        "kwoty_i_podatki": "77 spalonych domów; 3 stopione dzwony i zegar",
        "transkrypcja": """Depozytów iak Szlacheckich tak Mieyskich Przedmieyskich
y Chłopskich ze Wsiów te Wszystkie w perzynę poszły Dzwony
trzy, Zegar Sygnarka y te się potopiły. Kościół Drugi na
Podzamczu Założenia Matki Nayświętszey Loreckiey y ten
spalił się funditus y Parkan Około niego. Domów na ten
Czas zgorzało Katolickich w Mieście y za Miastem z Żydo-
wskiemi Siedmdziesiąt Siedm. W ten Czas Stoiał Pułk Mo-
skiewski nazwany Nowotroiecki Dragonii Konney ci du-
żo Szkody przyczynili gdyż niektórzy y ratowali a nie
którzy przez rabunek Sklepy Odbijając Ognie do Sklepów
Zapuszczali które funditus powygarzały z Towarami y depo-
zytami. Owo zgoła że tak ciężki Ogień był że mało ta-
kich który by co Wyratował Chociaż podczas Dnia ogodzi-
ni[e] to przed Południem a gdyby podczas Nocy to Pan Bóg
wie co by mogło było Ludu zgorzeć jako z Ich Mciów Xięży
Konwentu Świętego Augustyna Jeden Xiądz zgorzał, Niebo-
szczyk w Dzień Środni przyjechał a trzeciego Dnia w Piątek
zgorzał. Co tey Szkody nie można Obrachować która się
w ten Czas stanęła.
Actum Crasnicii Coram Officio Consulari Jurato
Crasnicensi Feria Tertia ante Festum Transfigu-
rationis Domini Proxima 1735 Anno
Przed tymże Urzędem przysięgłym Krasnickim Osobiście Sta-
nąwszy Starozakonny Wigdor Markowicz który lubo w du-
żey Starości będąc iednak Czerstwym na Umyśle y Wymowie
nieprzymuszony ani żadnym błędem Uwiedziony ale iawnie
jaśnie y dobrowolnie zeznał y Słowy Wyraźliwemi Wyznał. Iż
lubo on Uczynił zapis w Urzędzie Krasnickim na Plac pu-
sty""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 229,
        "obraz": "35_40_0_1_29_229_2069151.jpg",
        "pagina_folio": "fol. 112r",
        "data_rok": "1735",
        "osoby_i_podmioty": "Wigdor Markowicz (starozakonny); Szarra Wigdorówna (córka, zmarła); Samuel Wierzbowski (ekonom generalny Ordynacji Zamoyskiej); Szmul Wigdorowicz (syn); Mosiek Karcznik [? / Karczmarz]",
        "kategoria": "Kasacja zapisu i donacja synowi",
        "opis_sprawy": "Dokończenie oświadczenia sędziwego Wigdora Markowicza (1735): wcześniej w 1730 r. zapisał plac córce Szarze, kupiwszy wcześniej domostwo od Mośka Karcznika [?]; ponieważ córka zmarła przed nim, a na dom spadł upadek, kasuje dawny zapis córce i zapisuje całą część placu synowi Szmulowi z obowiązkiem wybudowania izdebki i utrzymania ojca do śmierci.",
        "kwoty_i_podatki": "Brak kwot (zapis placu i obowiązek alimentacji)",
        "transkrypcja": """był na ten Czas będący Córce Swoiey Szarze w Roku 1730 w Dzień
Środni przed Świętem Przemienienia Pańskiego na którym się
pobudowała Córka. A tem się kondycyą zapisał gdyż nie
wiedział dobrze O Konsensie Od Wielmożnego IMci Pana
Samuela Wierzbowskiego Ekonoma Generalnego Ordynacyey
Zamoysciey danym Szmulowi Synowi memu na tenże
Plac jako był bliższym y którego Ninieyszym Zapisem
z podpisem ręki moiey Własney Czynię Sukcessorem Czasem Wie-
cznemi z Jogo Sukcessorami teraz y napotym będącemi. I dla
tegom kazał dołożyć w Przeszłym Concessym Zapisie że
to nie ia kupił to Domostwo od Moska Karcznika [? / Karczmarza] ale
Córka Sama dla lepszego Obwarowania iey Zapisu com
to uczynił z Miłosierdzia jako Ojciec Kochający ią. A do
tego mniemający że będzie w Kraśniku mieszkać iakoż nie
mieszkała. I mnie przecię w mey Starości iaką kolwiek po-
mocą będzie. Co się Odmieniło gdyż ią Pan Bóg z tego Świa-
ta pierwey powołał aniżeli mnie, Niewiedząc ia Zgonu Życia
mego y czyli będę się miał Czym Sustentować w Starości do Wie-
ku mego, a Osobliwie przy Teraźniejszym upadku że nie mam
gdzie głowy skłonić na moię Starość ale poniewiera się mu-
szę w Winiarni y to od Miasta Odległey co mi nie podobna
y wyniść dla Złey drogi, A do tego że Zima blisko nadchodzi.
Więc niemając iuż w nikim nadziei tylko naprzód w Bogu
Naywyższym y w Synie Szmulu któremu dwie Części Placu
Zapisuię Czasy Wiecznemi y Sukcessorom iego. A sam ten Zapis
Córki Nieboszczki Kassuię. Obliguiąc Szmula Syna mego aby
iako nayprędzey Starał się o Wybudowanie Izdebki iaką pręd-
tym bywać, y około mnie miał Staranie do Wieku mego""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 230,
        "obraz": "35_40_0_1_29_230_2069127.jpg",
        "pagina_folio": "fol. 112v",
        "data_rok": "1735",
        "osoby_i_podmioty": "Wigdor Markowicz; Szmul Wigdorowicz; Szymon Frankiewicz (burmistrz); Adam Wilczyński (burmistrz); Szymon Marszałek (burmistrz); Andrzej Zdybiowicz (burmistrz); Maryanna Zoruchowa (wdowa); Dawid Zoruchowicz (syn); Herek Żyd (sąsiad); Lewko Eliaszowicz; Majer Eliaszowicz; Mirlla Markówna (żona Lewka); Cypra Anchelowiczówna (żona Majera)",
        "kategoria": "Rezygnacja placu / Transakcja żydowska",
        "opis_sprawy": "Zakończenie zapisu Wigdora Markowicza (podpis w obecności burmistrzów Szymona Frankiewicza, Adama Wilczyńskiego, Szymona Marszałka i Andrzeja Zdybiowicza). Poniżej akt z 1735 r. (po św. Łucji): Maryanna Zoruchowa wdowa z synem Dawidem Zoruchowiczem i dwiema córkami sprzedają swój plac pusty z nadgniłymi dylami w ul. Lubelskiej przy Bramie Lubelskiej (między Herkiem Żydem a ul. Zatyłną) braciom Lewkowi i Majerowi Eliaszowiczom oraz ich żonom Mirlli Markównie i Cyprze Anchelowiczównie za 800 złp.",
        "kwoty_i_podatki": "800 złp (cena placu przy Bramie Lubelskiej)",
        "transkrypcja": """i Dzieciom zaś Córki mey Obwarowawszy że dwie Części Placu
aby Szmul Syn móy według Taxy zapłacił. Na co dla lepszej Wi-
gi y Wiary dania temu Zapisowi Swą rękę Własną na Extrakcie
podpisał się Die et Anno ut Supra Ten Zapis iest per Oblatam
wydany y Zwykłą Mieyską Pieczęcią Stwierdzony Przy które-
go Zapisu daniu byli praesentes Szymon Frankiewicz Adam Wil-
czyński Szymon Marszałek i Andrzej Zdybiowicz Burmistrze
Krasniccy
Actum Crasnicii Coram Officio Composito Jurato Crasnicen-
si Feria Quarta post Festum Sanctae Luciae Virginis
et Martiris Proxima Millesimo Septingentesimo Tri-
gesimo Quinto Anno
Przed tymże Urzędem y Aktami Ninieyszemi Radzieckiemi przysięgłe-
mi Krasnickiemi Oblicznie Stanąwszy Starozakonna Maryam Zoru-
chowa Wdowa Wespół z Synem Swym Dawidem Zoruchowiczem y Cór-
kami dwiema Jedną za Mężną a drugą Panną Zdrowa będąc na Ciele
y Umyśle nieprzymuszona ani żadnym błędem uwiedziona iaśnie
jawnie y dobrowolnie zeznała y wyznała. Iż Plac Swój Własny Pusty
y Czteroma Sciany w słupy dylami zabudowanemi iuż dużo nadgnitemi
W Ulicy Lubelskiey przy Bramie Lubelskiey leżący Z iedney Strony
Niewiernego Hercka Żyda Z drugiey Strony Ulicę Zatyłną Ze Wszys-
tkim Prawem y Dziedzictwem tak jako Ona trzymała, przedała
dała darowała y Wiecznemi Czasy rezygnowała Starozakonnym
Lewkowi y Majerowi Eliaszowiczom Braci Rodzonym Obywate-
lom Krasnickim Tudzież Mirlli Markównie y Cyprze An-
chelowiczównie Małżonkom y Ich Sukcessorom Za Summę Zło-
tych Polskich Ośmset z kosztami Monety y liczby w Koronie
idącey w każdy Złoty rachując po gr No 30 gotowych Odliczonych
y Odebranych pieniędzy Z których Odebrania y rzetelnego Odlicze-
nia pomienionych Kupców swoich Małżonków y Ich Sukcesso-
rów kwituie y Wolnemi Czyni Wiecznemi Czasy nic Sobie Prawa
ani Własności ani Sukcessorom Swoim do Pomienionego Placu
y Spustoszałego pobudynku nie zostawuiąc Ale na pomienionych
Kupców Swoich y Ich Sukcessorów Wlewając w który to Plac za uyście""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 231,
        "obraz": "35_40_0_1_29_231_2068866.jpg",
        "pagina_folio": "fol. 113r",
        "data_rok": "1735",
        "osoby_i_podmioty": "Lewko Eliaszowicz; Majer Eliaszowicz; Juda Zoruchowicz (syn sprzedającej); Szymon Frankiewicz (burmistrz); Andrzej Zdybiowicz (burmistrz); Mikołaj Okun (ławnik); Józef Laszkowicz (ławnik); Franciszek Kosidło (ławnik); Andrzej Sadowski (pisarz); Andrzej Gawlik (sługa miejski)",
        "kategoria": "Intromisja i oblata konsensu",
        "opis_sprawy": "Dokończenie intromisji placu przy Bramie Lubelskiej dla braci Lewka i Majera Eliaszowiczów (z zastrzeżeniem zaspokojenia ewentualnych roszczeń nieobecnego syna sprzedającej Judy) oraz poszerzeniem placu przez radę miejską o 3 łokcie od ulicy (do 19 łokci szerokości). Pod aktem oblata konsensu pańskiego z piątku po Niepokalanym Poczęciu NMP 1735 r.",
        "kwoty_i_podatki": "Brak kwot (wymiar placu: 19 łokci szerokości)",
        "transkrypcja": """napisaniu przedawczyna za każdego Własnego przed tym dopuszcza ex nunc re-
alney Urzędowey Intromissyey y Spokoyney Possessyey którego Placu Wyżey
napisani Kupcowie Małżonkowie y Ich Sukcessorowie mocni będą jako
Swego Własnego Zażywać przedać dać darować y na Swój pożytek
iaki będą rozumieli naylepszy Obrócić bez żadney przeszkody ró-
żnych Osób tak poblizszych a Osobliwie submittowała się pomienio-
na przedawczyna pomienionych Kupców Swoich bronić zastępować y
Oswobadzać Od Impetycyey iakiey kolwiek to iest inquantum by Juda
Syn przedawczyney miał się upominać o Swą Część którego przy
Zapisie Obecnego nie było iako Ona z tego wziętku powinna
będzie Zadosyć Onemuż uczynić. A ponieważ się pokaza-
ło że inne Place w teyże Ulicy leżące Są Szersze Łokci Sześcią
od tegoż Placu Kupionego gdyż go tylko iest łokci wszerz Szesna-
ście y na Wzdłuż krótszy dla zakrętu drogi w Ulicę Co U-
rząd Radziecki Wespół z Ławicą Czyniąc Zadosyć Woli Pań-
skiey iż pomienieni Kupcowie maiąc Konsens ażeby mieli przy-
puszczonych od Ulicy do Łokci Szesnastu łokci Trzy które to
Trzy łokcie przy Intromissyey Są od Ulicy odcięte a do Placu
przydane ażeby Placu było Wszerz łokci Dziewiętnaście
na wzdłuż zaś do drogi Zatyłniey Na którey to Intromissyey
byli Sławetni Mężowie Szymon Frankiewicz i Andrzej Zdybio-
wicz Burmistrze Mikołay Okun Józef Laszkowicz Fran-
ciszek Kosidło Ławnicy Andrzej Sadowski Pisarz którzy
Według Prawa Maydeburskiego po trzy kroć Obwoławszy przez
Opatrznego Andrzeia Gawlika Sługę Mieyskiego pod Zieloną
ruzgą Oddali Co iest do Akt Ninieyszych Zapisano
Sub Eodem Actu
Oblata Konsensu Pańskiego
Ponieważ z Urzędowney Radzieckiey Krasnickiey Niżey Dnia One-
gdayszego to iest Feria Sexta post Festum Immaculatae Conceptio-
nis Gloriosissimae Mariae Virginis Anno Dni 1735to""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 232,
        "obraz": "35_40_0_1_29_232_2068853.jpg",
        "pagina_folio": "fol. 113v",
        "data_rok": "1735",
        "osoby_i_podmioty": "Lewko Eliaszowicz; Zoruchowa (starozakonna); Samuel Wierzbowski (ekonom generalny); Józef Guzowski (wdowiec); Agnieszka Soleczanka [Solecka] (zmarła żona)",
        "kategoria": "Oblata konsensu / Rezygnacja niwki",
        "opis_sprawy": "Tekst konsensu Samuela Wierzbowskiego (dat. w Janowie 11 XII 1735) dla Lewka Eliaszowicza na zabudowę placu po Zoruchowej przy Bramie Lubelskiej (z korektą wymiarów z 16x48 łokci na 19x42 łokcie dla zachowania drogi Zatyłnej). Poniżej akt z soboty przed Obrzezaniem Pańskim 1735 r.: wdowiec Józef Guzowski zeznaje, że po ciężkiej chorobie i śmierci żony Agnieszki Soleczanki, w czasach głodu i ruiny, musi sprzedać jej zastawioną niwkę Solecką.",
        "kwoty_i_podatki": "kilkanaście złotych (dług żony na niwce Soleckiej)",
        "transkrypcja": """(na którey się Wyraża) Wyprowadzony pokazuje iż Lubo od Starozakon-
ney Zoruchowey Starozakonny Lewko Eliaszowicz Obywatel Krasnicki
kupił Sobie Plac w Krasniku nie daleko Bramy Lubelskiey leżący Wszerz
łokci Szesnaście w Sobie A wzdłuż łokci Czterdzieści Ośm maiący
iednak z podaney Wizyey zważając Iż dla Zawadów w tylniey Ulicy
ten Plac tylko łokci Czterdzieści y dwa mieć w Sobie powinien więc
w Nadgrodę Skrócenia Placu z Ulicy podłużoney, którey przejazd
w tyły dobry być może łokci trzy do łokci Szesnastu na szerokość
aby pomieniony Eliaszowicz miał łokci Dziewiętnaście pozwala się
na którym to Placu takowym Sposobem Według Wizyi Wymierzonym
aby Sobie pomieniony Lewko Eliaszowicz bespiecznie bez Impetycyey
Wszelkiey Dom Wystawił y Onego Spokoynie używał powagą Wielmożne-
go IMCi Dobrodzieia Pana Dziedzicznego Deklaruie się Datt.
w Janowie die 11 Xbris Ano 1735to
Samuel Wierzbowski
Actum Crasnicii Coram Officio Consulari Die Sabbathi
ante Festum Circumcisionis Jesu Christi Domini Proxi-
ma Millesimo Septingentesimo Trigesimo Quinto Anno
Przed Urzędem y Aktami Radzieckiemi przysięgłemi Krasnickiemi per-
sonaliter Stanąwszy Ucciwy Józef Guzowski Zdrowy będąc na Ciele
y Umyśle nieprzymuszony ani żadnym błędem Uwiedziony iaśnie
jawnie dobrowolnie Zeznał y Wyraźliwemi Słowy Wyznał Iż On bę-
dąc Ciężkim Ubóstwem ściśniony y Chorobą złożonemi przez Czas
długi z Małżonką Swoią Agnieszką Soleczanką [de gene Solecką] która za Żywota Swe-
go nie maiąc z kąd y ratować się czym w Chorobie swey ciężkiey y Mał-
żonka Swego pomienionego Józefa Guzowskiego a do tego pod Czas Ciężkich
Ruin y Czasów głodnych. Taż pomieniona Guzowska za Żywota Swego
Zaciągnęła była Złotych kilkanaście na Niwkę Solecką nazwaną
przedaynym Sposobem. Taż Guzowska przetrawiwszy w Chorobie te
pieniądze Z tym Światem rozstała się na którey pogrzeb nie zo-
stało y grosza Tenże pomieniony Józef Guzowski niemaiąc innego""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 233,
        "obraz": "35_40_0_1_29_233_2069156.jpg",
        "pagina_folio": "fol. 114r",
        "data_rok": "1735",
        "osoby_i_podmioty": "Józef Guzowski; Agnieszka Soleczanka [Solecka]; Marcin Gwicki; Józef Laszkowicz; Agnieszka z Biogajów (żona Józefa Laszkowicza); Szymon Frankiewicz (burmistrz); Szymon Marszałek (burmistrz); Andrzej Zdybiowicz (burmistrz); Franciszek Kosidło (ławnik); Andrzej Sadowski (pisarz); Andrzej Gawlik (sługa miejski)",
        "kategoria": "Sprzedaż i intromisja niwki",
        "opis_sprawy": "Dokończenie aktu Józefa Guzowskiego (1735): nie mogąc pochować żony i spłacić jej długu (4 bitych talarów), sprzedaje niwkę Solecką na przedmieściu Podlesie (między Marcinem Gwickim a niwką Siszyńską [?]) Józefowi Laszkowiczowi i Agnieszce z Biogajów małżonkom za 45 złp; intromisja z udziałem burmistrzów Szymona Frankiewicza, Szymona Marszałka i Andrzeja Zdybiowicza, ławnika Franciszka Kosidły, pisarza Andrzeja Sadowskiego i woźnego Andrzeja Gawlika.",
        "kwoty_i_podatki": "45 złp (cena niwki Soleckiej); 4 bite talary (dług zmarłej żony)",
        "transkrypcja": """Sposobu do pochowania Żony Swoiey tudzież przy Oblężeniu po śmierci grze-
sznego Ciała funditus zniszczonemu będąc Imieniem Żony Swoiey za Żywo-
ta zezwalaiącey iako Onaż chciała za Żywota przedać tęż Niwkę
tylko rzetelnego Kupca na ten Czas dostać niemogła gdyż trudno na ten
Czas o grosz było przy którym targowaniu teyże Niwki przed Śmiercią
Jey było tak Wielu ludzi Wiary godnych którzy nie dawano tylko
Talerów bitych Cztery y to po trosze aby wypłacone były. Co widząc
pomieniony Józef Guzowski w tym krzywdę a do tego pilną potrzebę
że na Odwłoki Miały być te Cztery bite Talary wypłacone postarał
się o Innego Kupca Tęż Niwkę pomienioną Solecką leżącą na Przed-
mieściu Podlesiu między miedzami z iedney Ucciwego Marci-
na Gwickiego Z drugiey Strony Niwki Siszyńskiey [?] poczynaiącą się od dro-
gi publiczney Ciągnącą się Trzema Staykami po ścieżkę przez Ni-
wki idącą. Ze Wszyskim Prawem Państwem y Dziedzictwem tak jako
y Nieboszczka Za Zażywota Swego przedawała, przedał dał darował
y Wiecznemi Czasy rezygnował Sławetnemu Józefowi Laszkowiczowi
y Agnieszce de gente Biogajównie Małżonkom y Ich Sukcesso-
rom a to za Summę Złotych Polskich y z kosztem Czterdzieści y
pięć monety y liczby w Koronie idącey w każdy Złoty rachując po gro-
szy Trzydzieści gotowych y rzetelnie Odliczonych pieniędzy Z któ-
rych Odebranych y rzetelnie Odliczonych pieniędzy Kwituie pomienio-
nych Kupców swoich Małżonków y Ich Sukcessorów Swym y Imieniem Żony
Swoiey za Żywota na przedanie zezwalaiącey y Wolnemi Czyni Wie-
cznemi Czasy. Nic Sobie Prawa do tey Niwki ani Sukcessorom
Żony Swey niezostawuiąc ale na pomienionych Kupców Swoich Mał-
żonków y ich Sukcessorów Wlewaiąc Zaraz im ex nunc realney In-
tromissyey y Spokoyney Possessyey pozwalaiąc Którey to Niwki Mocni bę-
dą przerzeczeni Kupcy Małżonkowie y ich Sukcessorowie zażywać
przedać dać darować y na Swój pożytek iaki będą chcieli Obracać
bez żadney przeszkody różnych Osób tak poblizszych iako y Odle-
głych Na którey Intromissyey Kondescendowali Sław: Mężowie Szymon
Frankiewicz Szymon Marszałek Andrzej Zdybiowicz Bur: Kra: Franciszek
Kosidło Ławnik Andrzej Sadowski Pisarz którzy Według Prawa Maydebur-
skiego po trzy kroć Obwoławszy przez Opatrznego Andrzeia Gawlika Sługę
Mieyskiego pod Zieloną ruzgą Oddali Co iest do Akt Ninieyszych Zapi-
sano""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 234,
        "obraz": "35_40_0_1_29_234_2068899.jpg",
        "pagina_folio": "fol. 114v",
        "data_rok": "1736",
        "osoby_i_podmioty": "Majer Eliaszowicz; Cypra Hendzlowna (żona Majera); Lewko Eliaszowicz (brat Majera); Mirlla Markówna (żona Lewka); Maryanna Zoruchowa; Dawid Zoruchowicz",
        "kategoria": "Kwitacja z wkładu na plac",
        "opis_sprawy": "Akt z wtorku przed Wszystkimi Świętymi 1736 r.: Majer Eliaszowicz i Cypra Hendzlowna małżonkowie (wcześniej współkupujący plac pusty Boszkowski po Zoruchowej za 800 zł wraz z bratem Lewkiem i Mirllą Markówną) kwitują Lewka i Mirllę z odbioru zwrotu swojej części sumy co do grosza, ponieważ trafiło im się kupić gotowe domostwo, zrzekając się wszelkich praw do placu Boszkowskiego.",
        "kwoty_i_podatki": "800 zł (wcześniejsza suma wspólnego kupna placu Boszkowskiego)",
        "transkrypcja": """Actum Crasnicii Coram Officio Consulari
Jurato Crasnicensi Feria Tertia ante
Festum Omnium Sanctorum Proxima
1736 Anno
Przed tymże Urzędem Radzieckim przysięgłym Krasnickim y Akta-
mi przysięgłemi Krasnickiemi personaliter Stanąwszy Niewier-
ny Majer Eliaszowicz Obywatel Krasnicki y Cypras Hendzlo-
wna Małżonka iego Zdrowi będąc na Ciele y Umyśle nieprzy-
muszeni ani żadnym błędem uwiedzeni ale iaśnie jawnie
y dobrowolnie Małżonek Sam przez się Małżonka zaś z przy-
tomnością Małżonka Swego jako Opiekuna dożywotniego Oboie
jednostaynemi Głosy zeznali y wyznali Iż Oni Kupiwszy Plac
pusty nazwany Boszkowski wespół z Bratem Swym Lewkiem
Eliaszowiczem y Mirllą Markówną Małżonką iego od Nie-
wierney Zoruchowey Wdowy y Dawida Zoruchowicza Syna
iey za Summę Złotych Ośmset jako ich Zapis Świadczy Sub
Actu Feria Quarta post Festum Sanctae Luciae Virginis
et Martiris 1735to Anno. A że zaś Tymże pomienio-
nym Majerowi Eliaszowiczowi y Cyprze Małżonkom trafi-
ło się Domostwo gotowe Kupić. Więc Odbierają Swą Własną
Summę od Niewiernego Lewka Eliaszowicza Brata Swe-
go Rodzonego y Mirlli Małżonki iego którą dali byli
na Wespół Kupienie Placu Boszkowskiego z którey Odebra-
nia Swey Sumy co do grosza Ciż Majerowie Małżon-
kowie Kwituią Czasy Wiecznemi pomienionego Lewka Elia-
szowicza y Mirllę Małżonkę iego y ich Sukcessorów jako
iuż niemaią żadney pretensyey do tego Domostwa ani Pla-
cu Boszkowskiego Ciż Majerowie Małżonkowie ani ich
Sukcessorowie lubo Są wraz wpisani w Zapisie na tenże Plac
Boszkowski którym ten Zapis nie służy pomienionym Maie-
rom Małżonkom y ich Sukcessorom. Która Kwitacya iest
do Akt Ninieyszych Zapisana""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 235,
        "obraz": "35_40_0_1_29_235_2069097.jpg",
        "pagina_folio": "fol. 115r",
        "data_rok": "1736",
        "osoby_i_podmioty": "Zelman Herckowicz; Dawid Herckowicz (brat); Dobra Herckowiczówna (siostra); Sulka Herckowiczówna (siostra); Cypra Herckowiczówna (siostra); Eliasz Pinkwasowicz (cyrulik, sąsiad); Lewko Eliaszowicz (sąsiad); Majer Eliaszowicz; Cypra Hendzlowna",
        "kategoria": "Sprzedaż domostwa żydowskiego",
        "opis_sprawy": "Pod tym samym aktem (1736): Zelman Herckowicz z bratem Dawidem i trzema siostrami Dobrą, Sulką i Cyprą sprzedają domostwo po rodzicach z placem w tył niezabudowanym w ul. Lubelskiej blisko Bramy (między Eliaszem Pinkwasowiczem cyrulikiem a Lewkiem Eliaszowiczem) Majerowi Eliaszowiczowi i Cyprze Hendzlownej za 500 zł gotówki i przejęcie długów w kwocie 381 zł 15 gr (łącznie 881 zł 15 gr).",
        "kwoty_i_podatki": "500 zł (gotówka) + 381 zł 15 gr (przejęte długi) = 881 zł 15 gr (cena łączna)",
        "transkrypcja": """Sub Eodem Actu
Przed tymże Urzędem Radzieckim przysięgłym Krasnickim y Akta-
mi Ninieyszemi przysięgłemi Krasnickiemi Oblicznie Stanąwszy
Niewierny Zelman Herckowicz z Dawidem Bratem Swym
y z Siostrami Swemi Trzema jako to Dobrą, Sulką, y Cyprą
nie przymuszeni ani żadnym błędem Uwiedzeni iaśnie
jawnie y dobrowolnie zeznali y Wyznali Iż Oni Swe Własne
Domostwo naturalnym Sposobem po ich Rodzicach należące
y z kawałkami Placu iak w tyle tak y wedle Domostwa
na Sieni niezabudowanemi w Ulicy Lubelskiey blisko Bra-
my Leżący między Domami Z iedney Niewiernego Eliasza
Pinkwasowicza Cyrulika Z drugiey Strony Niewiernego Lewka
Eliaszowicza ze Wszystkim Prawem y Dziedzictwem tak jako
Oni trzymali, przedali dali darowali y Wiecznemi Czasy re-
zygnowali Niewiernemu Majerowi Eliaszowiczowi y Cyprze
Hendzlownie Małżonce iego y ich Sukcessorom Za Summę
Złotych Polskich Pięćset gotowych pieniędzy Krom długów któ-
rych iest rożnym do Wypłacenia Skomputowanych Złotych
Trzysta Ośmdziesiąt y Jeden y groszy No 15 facit Summy
Wszystkiey Złotych Ośmset Ośmdziesiąt Jeden y groszy
piętnaście Monety y liczby w Koronie idącey w każdy Złoty
rachując po groszy No 30 Gotowych y dłużnikom Odliczo-
nych y odebranych Z których Odebrania y rzetelnego Odliczenia pomie-
nionych Kupców Swoich Małżonków y ich Sukcessorów kwi-
tuią y Wolnemi Czynią Wiecznemi Czasy nic Sobie Prawa
ani Własności ani Sukcessorom Swoim do pomienionego Do-
mostwa ani Placu nie zostawuiąc Ale na pomienionych Ku-
pców Swoich y Ich Sukcessorów Wlewaiąc w które Domostwo y z te-
mi Placu Kawałkami wyżey napisani przedawcy dopuszczaią
realney Urzędowey Intromissyey y Spokoyney Possessyey które""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 236,
        "obraz": "35_40_0_1_29_236_2069120.jpg",
        "pagina_folio": "fol. 115v",
        "data_rok": "1736 / 1732",
        "osoby_i_podmioty": "Majer Eliaszowicz; Cypra Hendzlowna; Szymon Frankiewicz (burmistrz); Szymon Marszałek (burmistrz); Andrzej Zdybiowicz (burmistrz); Franciszek Kosidło (ławnik); Józef Laszkowicz (ławnik); Andrzej Sadowski (pisarz); Andrzej Gawlik (woźny miejski)",
        "kategoria": "Intromisja / Kopia decyzji dziesięcinnej",
        "opis_sprawy": "Dokończenie intromisji domostwa dla Majera Eliaszowicza i Cypry Hendzlownej (burmistrzowie Szymon Frankiewicz, Szymon Marszałek, Andrzej Zdybiowicz; ławnicy Franciszek Kosidło, Józef Laszkowicz; pisarz Andrzej Sadowski; woźny Andrzej Gawlik). Poniżej wpisana kopia decyzji Ordynata (z 1732 r.) o dziesięcinie pieniężnej 600 zł rocznie dla Scholasterii Sandomierskiej z dóbr klucza kraśnickiego (Kraśnik, Stróża, Słodków, Suchynia, Wyżnica, Wyżnianka).",
        "kwoty_i_podatki": "600 zł (roczna dziesięcina pieniężna dla Scholasterii Sandomierskiej)",
        "transkrypcja": """go Domostwa wyżey napisani Kupcowie Małżonkowie y ich Suk-
cessorowie mocni będą jako Swego Własnego Zażywać przedać
dać darować y na Swóy pożytek iaki będą rozumieli nayle-
pszy Obrócić bez żadney przeszkody różnych Osób tak pobliz-
szych iako y Odległych Submittowali się też pomienieni prze-
dawcy Kupców Swoich od Wszelakich Impetycyey różnych Osób
Zastępować y Oswobodzać ile tego potrzeba będzie Według
Prawa Maydeburskiego. Na którą Intromissyą Kondescen-
dowali Zacnie Sławetni Mężowie Szymon Frankiewicz
Szymon Marszałek Andrzej Zdybiowicz Burmistrze
Krasniccy Franciszek Kosidło, Józef Laszkowicz Ławni-
cy Andrzej Sadowski Pisarz którzy Według Prawa
Maydeburskiego po Trzy Kroć Obwoławszy przez Opa-
trznego Andrzeia Gawlika Woźnego Mieyskiego pod
Zieloną ruzgę Oddali Co iest do Akt Ninieyszych
Zapisano
Kopia Decyzyey Pieniężney do Scholasteryey San-
domirskiey z Klucza Krasnickiego należącey
Ponieważ o Dziesięcinę tak Pieniężną iako y Wytyczną do
Scholasteryey Sandomirskiey od kilkuset Lat Vigore Ere-
ctionis należącą Zaszła w tym Roku perpetuis tempo-
ribus Kompozycya Według którey z Dóbr moich Mia-
sta Krasnika z Przedmieściami Stróży y Słodkowa z Su-
chyni Wyżnice y Wyżnianki co Rocznie do teyże Schola-
steryey Summę Złotych Sześćset do Zapłacenia nazna-
czona, Zaczem tę Summę Według Dyspartymentu niżey
Wyrażonego aby pro Vigesima Praesentis Mensis Xbris
Roku Ninieyszego 1732giego z tych Dóbr Communitates""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 237,
        "obraz": "35_40_0_1_29_237_2068885.jpg",
        "pagina_folio": "fol. 116r",
        "data_rok": "1732",
        "osoby_i_podmioty": "Tomasz Zamoyski (ordynat)",
        "kategoria": "Dyspartyment dziesięciny",
        "opis_sprawy": "Szczegółowy dyspartyment 600 zł dziesięciny pieniężnej dla Scholasterii Sandomierskiej z dnia 10 grudnia 1732 r. w Stróży (podpis T. Zamoyski): Miasto Kraśnik z Podlesiem (10 łanów = 50 zł), Przedmieścia Piasek i Zarzecze (24 łany = 120 zł), Stróża i Słodków (36 łanów = 180 zł), Suchynia (6 łanów = 30 zł), Wyżnica i Wyżnianka (24 łany = 120 zł) oraz 100 zł ze Skarbu pańskiego z Niwy Wyżnickiej za Drogą Rzeczycką — łącznie 600 zł pod rygorem surowej egzekucji.",
        "kwoty_i_podatki": "50 zł (Kraśnik); 120 zł (Piasek i Zarzecze); 180 zł (Stróża i Słodków); 30 zł (Suchynia); 120 zł (Wyżnica i Wyżnianka); 100 zł (Skarb) = 600 zł",
        "transkrypcja": """Wypłacały Serio przykazuie
Miasto Krasnik z Podlesiem z Łanów 10 zł 50
Przedmieścia Piasek y Zarzecze z Łanów 24 zł 120
z Stróży y Słodkowa z Łanów 36 zł 180
z Suchyni z Łanów 6 zł 30
z Wyżnice y Wyżnianki z Łanów 24 zł 120
z Niwy zaś Wyżnickiey za Drogą Rzeczycką [? / Rzecznicką]
deklaruie z Skarbu mojego [100]
Summa facit Zł 600
Aby te Summę na Czas naznaczony nie odwłocznie z
Miasta y Wsi złożono pod Surową Exekucyą pilno
przykazuie Datt. w Stróży d. 10 Xbris A° 1732do
T. Zamoyski""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 238,
        "obraz": "35_40_0_1_29_238_2068876.jpg",
        "pagina_folio": "fol. 116v",
        "data_rok": "1737",
        "osoby_i_podmioty": "Szymon Marszałek (burmistrz); Małgorzata z Frankiewiczów (żona Szymona Marszałka); Szymon Frankiewicz (burmistrz); Maryanna z Piaseckich (żona Szymona Frankiewicza)",
        "kategoria": "Rezygnacja / Sprzedaż niwki",
        "opis_sprawy": "Nowy Rok 1737 (środa przed niedzielą Oculi): burmistrz Szymon Marszałek i Małgorzata z Frankiewiczów małżonkowie sprzedają kawałek swej niwki Buczyńskiej (2 staje długości od niwki Piaseckiego po bez i śliwinę) burmistrzowi Szymonowi Frankiewiczowi i Maryannie z Piaseckich za 24 złp, z intromisją pod zieloną rózgą przez przysięgłego sługę miejskiego.",
        "kwoty_i_podatki": "24 złp (cena kawałka niwki Buczyńskiej)",
        "transkrypcja": """NOWY ROK 1737
Actum Crasnicii Coram Officio Consulari
Jurato Crasnicensi Feria Quarta ante
Dominicam Oculi Proxima 1737mo Anno
Między Sławetnym Szymonem Frankiewiczem Burmistrzem
Krasnickim y Maryanną de gente Piasecką z iedney Strony
a Sławetnym Szymonem Marszałkiem Burmistrzem Krasnickim
y Małgorzatą de gente Frankiewiczową Małżonkami z drugiey
Strony Stał się pewny y nieodmienny targ y wiecznie trwaiące ku-
pno w niżey Opisany sposób Iż pomienieni Marszałkowie Mał-
żonkowie przedaią z Swey Własney Niwki nazwaney Buczyń-
skiey po Rodzicach Swoich naturalnym Sposobem należącey
Zagonów Osm na długość ciągnących się dwoygi stay na sze-
rokość od Niwki Piaseckiego po bez y śliwinę pomienionym
Frankiewiczom Małżonkom y ich Sukcessorom Czasy Wiecznemi
nikomu niezawiedzione za pewną Summę to iest Złotych Dwa-
dzieścia y Cztery okrom Kosztów w każdy Złoty rachuiąc po
groszy 30 Która to Summę Złotych 24 Polskich ciż Przeda-
wcy od Kupców swoich pomienionych Małżonków rzetelnie do
rąk swoich y Skutecznie Odebrałszy pomienionych Kupców Swo-
ich Małżonków y ich Sukcessorów Czasy Wiecznemi z Odebrania
Kwituią y Wolnemi Czynią Pozwalaiąc oraz tymże tymże Ku-
pcom Swoim w pomieniony Kawałek Gruntu tak przez się prze-
dany rzetelney Intromissyey y Spokoyney Possessyey alias infor-
ma Intromissionis et Resignationis quam plenissima Które
to Kupno iest Litkupem potwierdzone y pod Rozgą Zieloną
Oddane także przez Sługę przysięgłego Mieyskiego in foro pu-
blico Obwołane Quod Actis praesentibus Connotatum""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 239,
        "obraz": "35_40_0_1_29_239_2069115.jpg",
        "pagina_folio": "fol. 116v (dublet mikrofilmowy)",
        "data_rok": "1737",
        "osoby_i_podmioty": "Szymon Marszałek; Małgorzata z Frankiewiczów; Szymon Frankiewicz; Maryanna z Piaseckich",
        "kategoria": "Dublet mikrofilmowy",
        "opis_sprawy": "Powtórna klatka mikrofilmowa (dublet) strony fol. 116v ze skanu #238 (sprzedaż części niwki Buczyńskiej przez Szymona i Małgorzatę Marszałków dla Szymona i Maryanny Frankiewiczów za 24 złp, 1737 r.).",
        "kwoty_i_podatki": "24 złp (dublet zapisu ze skanu #238)",
        "transkrypcja": """[DUBLET MIKROFILMOWY KARTY fol. 116v — pełna transkrypcja jak w skanie #238]
NOWY ROK 1737
Actum Crasnicii Coram Officio Consulari Jurato Crasnicensi Feria Quarta ante Dominicam Oculi Proxima 1737mo Anno
Między Sławetnym Szymonem Frankiewiczem Burmistrzem Krasnickim y Maryanną de gente Piasecką... a Sławetnym Szymonem Marszałkiem Burmistrzem Krasnickim y Małgorzatą de gente Frankiewiczową Małżonkami... przedaią z Swey Własney Niwki nazwaney Buczyńskiey... Zagonów Osm... za pewną Summę to iest Złotych Dwadzieścia y Cztery...""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 240,
        "obraz": "35_40_0_1_29_240_2069028.jpg",
        "pagina_folio": "fol. 117r",
        "data_rok": "1737 / 1722",
        "osoby_i_podmioty": "Jan Fijałkowicz (przedmieszczanin kraśnicki); Szymon Frankiewicz; Maryanna z Piaseckich; Lachman Słomowicz (starozakonny); Michał Żmija [? / Łmienia]",
        "kategoria": "Kwitacja z zastawu niwki",
        "opis_sprawy": "Akt z czwartku przed niedzielą Oculi 1737 r.: przedmieszczanin Jan Fijałkowicz zeznaje, że na niwce Piaseckiego przy gościńcu Sandomierskim (między niwką Buczyńską a niwką Piaseckiego) miał zastaw 60 zł (spłaconych przez ojca jego 14 IV 1722 r. Lachmanowi Słomowiczowi za nieboszczyka Michała Żmiję [?]); obecnie Szymon Frankiewicz i Maryanna z Piaseckich jako bliżsi sukcesorowie oddali mu owe 60 zł, z których ich kwituje.",
        "kwoty_i_podatki": "60 zł (zwrot sumy zastawnej z 1722 r.)",
        "transkrypcja": """Actum Crasnicii Coram Officio Consu-
lari Jurato Crasnicensi Feria Quin-
ta ante Dominicam Oculi Proxima
1737 Anno
Honestus Joannes Fijałkowicz Famatum Simonem Frankiewicz
Quietat
Przed tymże Urzędem Radzieckim przysięgłym Krasnickim
y Aktami Ninieyszemi przysięgłemi Krasnickiemi personaliter
Stanąwszy Ucciwy Jan Fijałkowicz Przedmieszczanin Kra-
snicki Zdrowy będąc na Ciele y Umyśle nieprzymuszony ani
żadnym błędem Uwiedziony iaśnie jawnie dobrowolnie y sto-
wy Nieskażonemi zeznał Iż On trzymaiąc Niwkę nazwaną
Piaseckiego leżącą wedle Gościńca Sandomirskiego Między
Miedzami z iedney Strony Niwki Buczyńskiey z drugiey Stro-
ny Niwki quondam Piaseckiego Zastawnym Sposobem na któ-
rą to Niwkę dał był Złotych Sześćdziesiąt Które Niebo-
szczyk pomienionego Jana Fijałkowicza Niewiernemu Lachma-
nowi Słomowiczowi a ten dług był płacony Za Nieboszczy-
ka Michała Żmiję [? / Łmienię] iako Karta na tęż Summę Świadczy
że Są te Złotych 60 Oddane temuż Lachmanowi Słomowiczo-
wi Sub Data Dnia 14 Miesiąca Kwietnia Roku Pańskie-
go 1722 Którey tedy pomienioney Piaseckiey Niwki nie będąc
bliższych Sukcessorów iako Sławetny Szymon Frankiewicz
y Maryanna de gente Piasecka Małżonkowie Więc
Ciż pomienieni Frankiewiczowie Małżonkowie Oddali po-
mienioną Summę Złotych 60 pomienionemu Janowi Fijałko-
wiczowi Z których Odebrania y rzetelnego Wyliczenia po-
mienionych Frankiewiczów Małżonków y ich Sukcessorów
Czasy Wiecznemi Kwituie oraz y tę Kartę którą miał na""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 241,
        "obraz": "35_40_0_1_29_241_2068961.jpg",
        "pagina_folio": "fol. 117v",
        "data_rok": "1737 / 1719",
        "osoby_i_podmioty": "Jan Fijałkowicz; Szymon Frankiewicz; Wulw Herszkowicz (rabin kraśnicki); Starsi Synagogi Kraśnickiej; Leyba Herszkowicz (czapnik); Jakub Kozak (mieszczanin urzędowski); Herszek Moszkowicz (ojciec Leyby); ks. Józef Pałkowski [? / Palkowski] (przeor i promotor Różańca)",
        "kategoria": "Kwitacja / Kopia dekretu rabinackiego",
        "opis_sprawy": "Zakończenie kwitacji Jana Fijałkowicza (z krzyżykiem). Poniżej akt z wtorku przed św. Mikołajem 1737 r.: kopia dekretu ferowanego po hebrajsku 27 XII 1737 r. w domu rabina kraśnickiego Wulwa Herszkowicza przez rabina i Starszych Synagogi przeciwko Leybie Herszkowiczowi Czapnikowi w sporze z ks. Józefem Pałkowskim przeorem i promotorem Różańca o wyderkaf od sumy 90 zł zaciągniętej w 1719 r. przez ojca jego Herszka Moszkowicza od mieszczanina urzędowskiego Jakuba Kozaka.",
        "kwoty_i_podatki": "90 zł (kapitał wyderkafowy z 1719 r.)",
        "transkrypcja": """tę Niwkę przy Urzędzie Oddał Obliguiąc się iako żadney preten-
syey do tey Niwki niepowiadaią ani mieć ani Sukcessorowie moi a-
ni też nikt z moich Krewnych gdyż mi się iuż stało zado-
syć od pomienionych Frankiewiczów Małżonków Na co iako
pisać nie Umiejący Znak Krzyża Świętego Kładę
Jan Fijałkowicz +
Actum Crasnicii Coram Officio Consula-
ri Jurato Crasnicensi Feria Tertia ante
Festum Sancti Nicolai Episcopi Proxima
1737mo Anno
Kopia Dekretu przez Rabina y Starszych
Synagogi Krasnickiey ferowanego przeciwko
niewiernemu Leybie Herszkowiczowi de Verbo
ad Verbum Wypisanego y rękami Właszemi
tak Rabina iako y Starszych Synagogi Kra-
snickiey po Hebraysku podpisanego
Stało się w Domu Starozakonnego Pana Wulwa Herszkowi-
cza Rabina Krasnickiego y Starszych Synagogi Krasnickiey
na tenże Dekret zasiadaiących Dnia 27mego Grudnia w
Roku Ninieyszym 1737mym takie postanowienie w niżey
Opisany sposób. Będąc pozwany Leyba Herszkowicz
Czapnik y Obywatel Krasnicki o Wyderkauff od Summy
Wziętey od Sławetnego Jakuba Kozaka Mieszczanina
Urzędowskiego przez Herszka Moszkowicza Obywatela
Krasnickiego a Oyca pomienionego Leyby zapisanego w
Aktach Mieyskich Krasnickich in Anno 1719mo O nie
Oddawanie Wyderkauffu przez Wiele Lat od pomie-
nioney Summy przez IMci Xięża Józefa Pałkowskie-
go Przeora y Promotora Różańca Nayświętszey Panny w Krasni-""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 242,
        "obraz": "35_40_0_1_29_242_2068999.jpg",
        "pagina_folio": "fol. 118r",
        "data_rok": "1737",
        "osoby_i_podmioty": "Wulw Herszkowicz (rabin); Starsi Synagogi Kraśnickiej; Leyba Herszkowicz (czapnik); Samuel Wierzbowski (ekonom generalny); Bractwo Różańcowe",
        "kategoria": "Dekret rabina i Starszych Synagogi",
        "opis_sprawy": "Dokończenie dekretu rabina i Starszych Synagogi (1737): mimo tłumaczeń Leyby Herszkowicza, jakoby zapis ojcowski był wymuszony i ekonom Samuel Wierzbowski nie kazał płacić, przyznano, że płacił przez blisko 12 lat; sąd rabinacki nakazuje Leybie przysiąc w bóżnicy na Rodał, zapłacić za 2 lata zaległe 6 zł 10 gr, a dalej płacić 3 zł 5 gr rocznie (lub 6 zł 10 gr po zabudowaniu placu Czapnikowskiego) albo oddać 90 zł kapitału do Skarbu Brackiego.",
        "kwoty_i_podatki": "6 zł 10 gr (za 2 lata / pełny wyderkaf); 3 zł 5 gr (wyderkaf z pustego placu); 90 zł (kapitał do Skarbu Brackiego)",
        "transkrypcja": """ku y Starszych Tegoż Bractwa Który to pomieniony Ley-
ba Herszkowicz Czapnik nieprzyznawał się iż ten pod-
pis Oycowski przymuszony był a do tego że Świętey Pamię-
ci W. IMć Pan Samuel Wierzbowski Ekonom Generalny
Całey Ordynacyey Zamoyskiey nie przykazał płacić tedyż
On iednak przyznawał że płacił przez Lat blisko Dwu-
naście. My zaś Rabin z Starszemi Synagogi Krasnickiey
zważywszy między Stronami Kontrowersye nakazuiemy
Sądem Naszym aby pomieniony Leyba Herszkowicz za
te punkta Wyżey Wyrażone przysiągł w Boźnicy na Ro-
dał a z tym Wszystkim powinien Zapłacić za Dwa
Roki przeszłe per medium Wyderkauffu Złotych Sześć
y groszy Dziesięć na dalszy Czas powinien będzie lub
iego Sukcessorowie lub też ktokolwiek będzie bez Za-
dney exkuzy póki się nie Wybuduie to płacić powinien
Wyderkauff per medium co Rocznie po Złotych Trzy
y groszy Pięć. A iako się kto kolwiek Wybuduie na
tymże Placu Czapnikowskim to powinien będzie Cały
wyderkauff płacić po Złotych Sześć y groszy Dziesięć
Ten zaś co się będzie budował powinien się rozsądzić
z pomienionym Leybą Herszkowiczem o tenże Wyder-
kauff u Starszych Synagogi Krasnickiey aby Wyder-
kauff był punktualnie płacony nieprzywodząc Strony
Aktorowey do żadnych Kosztów. Co powtórnie Ni-
nieyszym Dekretem naszym nakazuiemy że inquan-
tum nie będą chcieli płacić Wyderkauffu aby Summę
Złotych Dziewięćdziesiąt do Skarbu Brackiego Odda-
li Który Dekret nasz dla lepszej Wiary y Wagi rękami
naszemi podpisuiemy Dnia y Roku iako Wyżey Quod
Actis praesentibus Connotatum""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 243,
        "obraz": "35_40_0_1_29_243_2069012.jpg",
        "pagina_folio": "fol. 118r (dublet mikrofilmowy)",
        "data_rok": "1737",
        "osoby_i_podmioty": "Wulw Herszkowicz; Starsi Synagogi Kraśnickiej; Leyba Herszkowicz; Samuel Wierzbowski",
        "kategoria": "Dublet mikrofilmowy",
        "opis_sprawy": "Powtórna klatka mikrofilmowa (dublet) strony fol. 118r ze skanu #242 (dokończenie dekretu rabina i Starszych Synagogi przeciwko Leybie Herszkowiczowi Czapnikowi z 1737 r.).",
        "kwoty_i_podatki": "6 zł 10 gr; 3 zł 5 gr; 90 zł (dublet ze skanu #242)",
        "transkrypcja": """[DUBLET MIKROFILMOWY KARTY fol. 118r — pełna transkrypcja jak w skanie #242]
ku y Starszych Tegoż Bractwa Który to pomieniony Leyba Herszkowicz Czapnik... nakazuiemy Sądem Naszym aby pomieniony Leyba Herszkowicz... przysiągł w Boźnicy na Rodał... zapłacić za Dwa Roki przeszłe per medium Wyderkauffu Złotych Sześć y groszy Dziesięć...""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 244,
        "obraz": "35_40_0_1_29_244_2068917.jpg",
        "pagina_folio": "fol. 118v",
        "data_rok": "1737",
        "osoby_i_podmioty": "Mikołaj Biegaj; Bartłomiej Zdyb; Marcin Zdyb; Józef Zdyb; Tomasz Kopiec (nieboszczyk); Jan Barankowicz (przeor bracki); Stefan Czostek (podskarbi bracki); Antoni Wilgocki (pisarz bracki); Stanisław Biegaj (nieboszczyk ojciec); Tomasz Zdyb (nieboszczyk ojciec)",
        "kategoria": "Zapis czynszowy / Wyderkaf bracki",
        "opis_sprawy": "Akt ze środy przed św. Mikołajem 1737 r.: Mikołaj Biegaj oraz bracia Bartłomiej, Marcin i Józef Zdybiowie zeznają przejęcie po ojcach długu 50 zł Bractwa Różańcowego po nieboszczyku Tomaszu Kopcu (25 zł zapisał Stanisław Biegaj na kwaterze Pyzikowskiej i stodole, 25 zł Tomasz Zdyb na półłanku na Górach). Zobowiązują się do rocznego wyderkafu: po 26 gr 1 szelągu z obu ćwierci Zdybiów oraz...",
        "kwoty_i_podatki": "50 zł (kapitał: 25 zł Biegaj + 25 zł Zdyb); po 26 gr 1 szelągu (czynsz z ćwierci Zdybiów)",
        "transkrypcja": """Actum Crasnicii Coram Officio Consulari Jurato
Crasnicensi Feria Quarta ante Festum
Sancti Nicolai Episcopi Proxima 1737 Anno
Przed tymże Urzędem Radzieckim y Aktami przysięgłemi Kra-
snickiemi personaliter Stanąwszy Ucciwi Mikołay Biegay y
Bartłomiey Marcin Józef Zdybiowie Bracia rodzeni któ-
rzy ciż Wyżey pomienieni będąc Zdrowi na Ciele y Umyśle
nieprzymuszeni ani żadnym błędem Uwiedzeni ale iaśnie
jawnie dobrowolnie zeznali y Wyrazliwemi Słowy Wy-
znali Iż Świętey pamięci Nieboszczykowie tychże pomienio-
nych Oycowie dług Złotych Pięćdziesiąt Legowanych do
Bractwa N. P. Różańcowej przy Kościele Farnym Krasni-
ckim po Nieboszczyku Tomaszu Kopcu zaciągnęli poręcz-
nym Sposobem do Oddania od Sław. PP Jana Baranko-
wicza Przeora na ten Czas Brackiego Stefana Czostkowi
oraz Podskarbiego Brackiego Antoniego Wilgockiego Pisarza
Brackiego z których to pomienionych pieniędzy Wziął móy
Nieboszczyk Ociec Stanisław Biegay Złotych Dwadzieścia
Pięć które Testamentem zapisał na Kwaterze Roli nazwanej
Pyzikowska y na Stodole na teyże Kwaterze stoiącey. Dru-
gie zaś Złotych Dwadzieścia Pięć wziął nasz Nieboszczyk
Ociec Tomasz Zdyb y zapisał ich Testamentem na Półłan-
ku Roli na Gurach leżącym od których No 25 Złotych
Obligował Synów Swych pomieniony Tomasz Zdyb aby Bar-
tłomiey płacił z Marcinem Bratem Swym co Rocznie Wy-
derkauffu z Ćwierci iedney po groszy Dwadzieścia y Sześć
Szeląg ieden z drugiey Ćwierci Józef Zdyb groszy 26 Sze-
ląg ieden. Mikołay Biegay albo kto inny który będzie
Sukcessorem lub używał tey Kwatery Pyzikowskiey ma""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 245,
        "obraz": "35_40_0_1_29_245_2069078.jpg",
        "pagina_folio": "fol. 119r",
        "data_rok": "1737",
        "osoby_i_podmioty": "Mikołaj Biegaj; Marcin Zdyb; Józef Zdyb; Bartłomiej Zdyb; ks. Józef Pałkowski (przeor i promotor bractwa)",
        "kategoria": "Zapis bracki / Waga miedzi / Sprawa o kominy",
        "opis_sprawy": "Dokończenie zapisu Biegaja i Zdybiów (Mikołaj Biegaj płaci 1 zł 22 gr 2 szelągi, co z 2 x 26 gr 1 szel. Zdybiów daje łącznie 3 zł 15 gr rocznie na Boże Ciało od 50 zł kapitału; obecny ks. Józef Pałkowski, podpisy krzyżykami). Poniżej dwa wpisy z 1737 r.: 1) rejestracja wagi z 29 IX 1737 r. miedzi i cyny gorzałczanej przywiezionej z Wilkołaza (76 funtów 2 ćwierci miedzi, 3 funty 3 ćwierci cyny, wywiezione 3 gary z czapkami i 9 rur = 64 [?] funty); 2) początek wyroku przeciwko Żydom o niewyprowadzenie kominów nad dachy dla ochrony przed pożarem.",
        "kwoty_i_podatki": "1 zł 22 gr 2 szel. + 2 x 26 gr 1 szel. = 3 zł 15 gr (wyderkaf od 50 zł)",
        "transkrypcja": """płacić po Złotym Jednym y po groszy 22 Szelągów dwa który
Wyderkauff Obliguiemy się lub Sukcessorowie nasi co Ro-
cznie y punktualnie płacić y Składać się na Złotych Trzy
y groszy 15 na Święto Bożego Ciała bez żadney Odwłoki
y Wymówki póko tych pieniędzy nie oddamy Złotych Pię-
ćdziesiąt Summy Kapitalney należącey do Bractwa
N. P. Różańcowej co iest zapisano na którym Zeznaniu
przy bytności IMci Xięża Józefa Pałkowskiego Przeora
y Promotora tegoż Bractwa y Starszych iako pisać nie
umiejętni Swemi rękami Znaki Krzyża Świętego położyli
Marcin Zdyb +    Mikołay Biegay +
Józef Zdyb +     Bartłomiey Zdyb +
W Roku 1737 Dnia 29 7bris Przywieziono ze
Wsi Wilkołaza do Wagi Starey Miedzi Gorzałcza-
nych Garów Dwa z Pokrywami Dwiema y Rur Sześć
Ktorey Miedzi Ważyło Funtów Siedmdziesiąt Sześć
y Ćwierci Dwie Cyny Ważyło Funtów Trzy Ćwierci Trzy
Tamże do Wilkołaza wzięli Ban [Pan?] Gorzałczanych Trzy z
Czapkami Trzema y Rur dziewięć Ważyło ta Miedź Funtów 64 [?]
W sprawie przeciwko Żydom Regestrem rewizyey Mieyskim
podanym a przezemnie podpisanym a o nieposłuszeństwo
Uniwersałowi Jasnie Wielmożnego IMci Dobrodzieja
Którym nakazano, ażeby Wszyscy Generalnie Żydzi
Mieszkający w Mieście dla Uwarowania się pożaru""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 246,
        "obraz": "35_40_0_1_29_246_2069059.jpg",
        "pagina_folio": "fol. 119r (dublet mikrofilmowy)",
        "data_rok": "1737",
        "osoby_i_podmioty": "Mikołaj Biegaj; Marcin Zdyb; Józef Zdyb; Bartłomiej Zdyb; ks. Józef Pałkowski",
        "kategoria": "Dublet mikrofilmowy",
        "opis_sprawy": "Powtórna klatka mikrofilmowa (dublet) strony fol. 119r ze skanu #245 (zakończenie zapisu Biegaja i Zdybiów dla Bractwa Różańcowego, waga miedzi z Wilkołaza z 29 IX 1737 r. oraz początek sprawy przeciwko Żydom o kominy).",
        "kwoty_i_podatki": "3 zł 15 gr (dublet ze skanu #245)",
        "transkrypcja": """[DUBLET MIKROFILMOWY KARTY fol. 119r — pełna transkrypcja jak w skanie #245]
płacić po Złotym Jednym y po groszy 22 Szelągów dwa... Marcin Zdyb +, Mikołay Biegay +, Józef Zdyb +, Bartłomiey Zdyb +... W Roku 1737 Dnia 29 7bris Przywieziono ze Wsi Wilkołaza... W sprawie przeciwko Żydom Regestrem rewizyey Mieyskim podanym...""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 247,
        "obraz": "35_40_0_1_29_247_2068955.jpg",
        "pagina_folio": "fol. 119v",
        "data_rok": "1738",
        "osoby_i_podmioty": "Stary Izrael; Jankiel Krawiec; Litman Megioga [?]; Herszko Rzezanko [?]; Juda Berkowicz; Złotniczka (wdowa); Stefan Roman Sawicz (komisarz/sędzia)",
        "kategoria": "Dekret przeciwpożarowy (kominy)",
        "opis_sprawy": "Dokończenie dekretu z 3 sierpnia 1738 r. w Stróży (podpis Stefan Roman Sawicz) w sprawie przeciwko Żydom nieposłusznym uniwersałowi o wyprowadzeniu kominów nad dachy oraz trzymaniu wody i osęków przeciwpożarowych: ukaranie Starego Izraela i innych z rewizji grzywną 5 grzywien na Skarb Pański i 10 grzywien dla sądu (z wyjątkiem nowo budujących się: Jankiela Krawca, Litmana Megiogi [?], Herszka Rzezanki [?], Judy Berkowicza i Złotniczki Wdowy), pod rygorem 50 plag za zwłokę powyżej 2 niedziel.",
        "kwoty_i_podatki": "5 grzywien (dla Skarbu Pańskiego) + 10 grzywien (dla sądu); 50 plag (kara cielesna za zwłokę)",
        "transkrypcja": """Ogniowego jako też y Katolicy Kominy nad Dachy porządnie
wyprowadzali y Wszelką Opatrzność w Domach y przed Do-
mami mieli jako to Wody, Osęki, Więc że się pokazało
z Rewizyey jako to Stary Izrael y inni Regestrem poda-
ni przez nieposłuszeństwo Uniwersału, Dom nowo bu-
dujących się Kuminów nie wyprowadzali dotąd lubo
o toż upominani byli przez co zasłużyli Karę, którą
zawszą Każdy z siebie jako iest Wyrażony na Regestrze
Rewizyey maią Każdy z Osobna Oddać Winy Grzywien
Pięć na Skarb Pański. Sądowi zaś Swemu z Osobna
Wszyscy Regestrem podani zapłacą Grzywien Dziesięć
excepto iednak tych którzy się dopiero buduią jako
to Jankiel Krawiec Litman Megioga [?] Herszko Rze-
zanko [?], Juda Berkowicz, Złotniczka Wdowa, których
się Ostrzega ażeby uchodząc Winy Kominy porządnie
nad Dach wyprowadzali, inquantum by zaś w którym
Domu Regestrem Rewizyey podanym za Niedziel dwie
od Dnia Dzisieyszego nie było kumina Wyprowadzo-
nego takowy Gospodarz Domu iuż nie Grzywnami ale Ka-
rą Pięćdziesiąt Plag Karany będzie co się ma rozu-
mieć o Osękach y Wodzie który Każdy Gospodarz przy
Swym Domu mieć powinien Magistrat zaś Krasnicki
ażeby uszedł winy ma tego dozreć żeby zadosyć Stało
się temu Dekretowi nakazuie Datt. w Stróży d. 3tia 6bris [Augusti]
Anno 1738   Stefan Roman Sawicz m.p.""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 248,
        "obraz": "35_40_0_1_29_248_2068937.jpg",
        "pagina_folio": "fol. 120r",
        "data_rok": "1739 / 1735",
        "osoby_i_podmioty": "Reyza z Jakubowiczów Moskowiczowa (wdowa po Mośku Rubinku); Mosiek Rubinek (niegdyś zmarły); Srynia Moskowicz (syn); Freyga z Noskowiczów [Nuskowiczów?] (żona Srynia); Leybuś Zymblowicz (zięć)",
        "kategoria": "Rozliczenie i sprzedaż po pożarze",
        "opis_sprawy": "Akt z czwartku po Wszystkich Świętych 1739 r.: Reyza z Jakubowiczów (wdowa po Mośku Rubinku) oraz jej syn Srynia Moskowicz z żoną Freygą z Noskowiczów zeznają, że po pożarze w 1735 r. pożyczyli 400 zł od zięcia Leybusia Zymblowicza na odbudowę domostwa na 3 lata pod rygorem ustąpienia z domu; nie mogąc spłacić do 1739 r., Sryń dopiera od Leybusia jeszcze 13 czerwonych złotych (łącznie 640 zł z kosztami) i sprzedaje mu domostwo.",
        "kwoty_i_podatki": "400 zł (pożyczka z 1735 r.) + 13 czerwonych złotych = 640 zł z kosztami",
        "transkrypcja": """Actum Crasnicii Coram Officio Con-
sulari Jurato Crasnicensi Feria Quinta post
Festum Omnium Sanctorum Proxima 1739 Anno
Przed tymże Urzędem y Aktami Ninieyszemi przysięgłemi
staiąc personaliter Stanąwszy Niewierna Reyza Moskowiczo-
wa Wdowa z Niewiernym Sryniem Moskowiczem Synem Swoim
y Freygą de gente Noskowiczową Niewiastą Swoią Obywa-
tele Krasniccy Zdrowi będąc na Ciele y Umyśle nieprzymuszeni
ani żadnym błędem Uwiedzeni ale iaśnie jawnie y do-
browolnie zeznali y Wyraźliwemi Słowy Wyznali
Iż pomieniona Reyza de gente Jakubowiczówna niegdy Zmarłe-
go Moska Rubinka Małżonka z Sryniem Moskowiczem
Synem Swym zaciągnęli byli długu na Wybudowanie Do-
mostwa po Ogniu w Roku 1735tym u Niewiernego Leybu-
sia Zymblowicza Zięcia Swego Złotych Czterech Set przy
znanych rzetelnie odliczonych y przez się Odebranych
y w Aktach Mieyskich przysięgłych teraz Zapisanych
którey Sumy Złotych 400 mieli Oddać według Za-
pisu temuż Leybusiowi Zymblowiczowi za Lat Trzy
lub z Domostwa ustąpić. W którym Domostwie mie-
szkał pomieniony Sryń Moskowicz do Dnia y Ro-
ku Ninieyszego 1739, Którey Sumy Zł 400
nie maiąc Sposobu Sryń Moskowicz ażeby mógł od-
dać Leybusiowi Zymblowiczowi, Od tegoż więce Leybu-
sia Zymblowicza tenże pomieniony Sryń Moskowicz
do tychże Złotych 400 wziął Czerwonych Zło-
tych Trzynaście co Uczyni Summy rzetelnie Wy-
liczonej y przez się Odebraney Złotych Sześć-
set Czterdzieści y z kosztami Z którego Ode-""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 249,
        "obraz": "35_40_0_1_29_249_2069044.jpg",
        "pagina_folio": "fol. 120v",
        "data_rok": "1739",
        "osoby_i_podmioty": "Srynia Moskowicz; Freyga z Noskowiczów; Reyza z Jakubowiczów; Leybuś Zymblowicz; Chaja Moskowiczówna (żona Leybusia); Motuś Abramowicz (sąsiad); Sachaj Moskowicz (sąsiad); Leybuś Chaimowicz",
        "kategoria": "Rezygnacja domostwa w Rynku",
        "opis_sprawy": "Dokończenie aktu z 1739 r.: Sryń Moskowicz i Freyga za zgodą matki Reyzy oddają Leybusiowi Zymblowiczowi i Chai Moskowiczównie domostwo z kramem w Rynku Kraśnickim (między Motusiem Abramowiczem a Sachajem Moskowiczem — izdebka, dwie komory, piwnica murowana i plac w tyle), z przejęciem przez nabywcę długu wyderkafowego 100 zł do Synagogi (wspomniany Leybuś Chaimowicz).",
        "kwoty_i_podatki": "100 zł (dług wyderkafowy Synagogi obciążający dom)",
        "transkrypcja": """brania y rzetelnego Odliczenia pomieniony Sryń Moskowicz
y Freyga Małżonka iego pomienionego Leybusia Zym-
blowicza y Sukcessorów iego Czasy Wiecznemi Kwituią
Za którą Summą wyżey wyrażoną pomieniony Sryń Mosko-
wicz y Freyga Małżonka iego z przytomnością Matki
Swej y na to przedanie zezwalaiącey puszczaią Domo-
stwo tu w Krasniku w Rynku z Kramem między Domami Nie-
wiernego Motusia Abramowicza z drugiey Strony Nie-
wiernego Sachay Moskowicza w którym Domostwie te
Nowe pobudynki Są Izdebka, Komórek Dwie Piwnica
murowana także y Plac w tyle niezabudowany ciągną-
cy się wzdłuż iako inne place. Dopuszczaiąc pomienieni
przedawcy Kupcom Swoim Własney Urzędowey Intro-
missyey y Spokoyney Possessyey Którego Domostwa wzywszy po-
mieniony Leybuś Zymblowicz y Chaia Moskowiczówna
y ich Sukcessorowie iako Swego Własnego mocni bę-
dą zażywać y na Swóy pożytek y Swoich Sukcessorów
iaki będą chcieli naylepszy Obracać bez żadney prze-
szkody różnych Osób Submittuiąc się też pomienieni
przedawcy Kupców Swoich od Wszelkiey Impetycyey ró-
żnych Osób tak poblizszych iako y Odległych według
Prawa ile tego potrzeba będzie bronić oswobodzać y za-
stępować. Długi także które kolwiek by się miały poka-
zać na tymże Domostwie te Wszystkie powinni będą po-
mienieni przedawcy Wypłacać. Krom długu Kasowego kto-
rego iest na całym Domostwie Złotych Sto od którey Sum-
my na Wyderkauff powinni będą się Składać pomie-
niony Leybuś Zymblowicz z Leybusiem Chaimowiczem
Co iest do Akt Ninieyszych Zapisano""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 250,
        "obraz": "35_40_0_1_29_250_2069077.jpg",
        "pagina_folio": "fol. 121r",
        "data_rok": "1740",
        "osoby_i_podmioty": "Nosyn Moskowicz; Abram Moskowicz; Lea z Pinkwasów (żona Abrama); Mosiek Eliaszowicz (sąsiad); Berek Majerowicz; Sara Moskowiczówna (żona Berka); Józef Godowski (sąsiad); Nochym Jołowic [? / Jochimowicz]; Ica Abramowiczówna (żona Nochyma)",
        "kategoria": "Darowizna i rozdział majątku",
        "opis_sprawy": "Akt ze środy przed Zielonymi Świątkami 1740 r.: Nosyn Moskowicz rozdziela i darowuje swoje trzy nieruchomości: 1) plac pusty zwany Grymuziński w ul. Lubelskiej w tyłach domów żydowskich — Abramowi Moskowiczowi i Lei z Pinkwasów; 2) domostwo w ul. Lubelskiej z piwnicą, browarnią i komorami (między placem Grymuzińskim a Mośkiem Eliaszowiczem) — Berkowi Majerowiczowi i Sarze Moskowiczównie; 3) winiarnię z placem pustym, studnią, browarem i chlewem (między chałupą Józefa Godowskiego a łąką Pilaszkiewiczowską) — Nochymowi Jołowicowi [?] i Icy Abramowiczównie.",
        "kwoty_i_podatki": "Brak kwot (rozdział 3 nieruchomości rodzinnych)",
        "transkrypcja": """Actum Crasnicii Coram Officio Composito Jurato Crasni-
censi Feria Quarta ante Pentecostes Proxima Anno
Domini Millesimo Septingentesimo Quadragesimo
Przed tymże Urzędem y Aktami Ninieyszemi Wójtowskiemi
y Ławniczemi przysięgłemi Krasnickiemi Osobiście staną-
wszy Niewierny Nosyn Moskowicz Zdrowy będąc na Ciele
y Umyśle nieprzymuszonym ani żadnym błędem zawiedzio-
nym ale iaśnie jawnie dobrowolnie zeznał y Wyrazliwemi sło-
wy wyznał Iż On naprzód Plac Pusty quondam na-
zwany Grymuziński w tyłach Domów Żydowskich leżą-
cy w Ulicy Lubelskiey Niewiernemu Abramowi Mosko-
wiczowi y Lei de gente Pinkwasównie Małżonkom y Ich
Sukcessorom. Item tenże Nosyn Moskowicz Domostwo
w Ulicy Lubelskiey z iedney Strony wyżey Wyrażonego
Placu pustego Grymuzińskiego z piwnicą Browarnią
Komorami y z Placem na którym Domostwo stoi z drugiey
Strony Domostwa Niewiernego Mośka Eliaszowicza, Nie-
wiernemu Berkowi Majerowiczowi y Sarze Moskowiczo-
wnie Małżonce iego y ich Sukcessorom. Item tenże
Nosyn Moskowicz Winiarnię ze Wszystkiemi pobudyn-
kami które są przy teyże Winiarni, z Studnią, z Kawałkiem
Placu pustego przy teyże Winiarni, y z tym Placem co Winiar-
nia na nim stoi z Browarem y Chlewem z iedney Strony
Chałupy Ucciwego Józefa Godowskiego z drugiey Strony
Łąki Pilaszkiewiczowskiey Niewiernemu Nochymowi
Jołowicowi [? / Jochimowiczowi] y Icie Abramowiczównie Małżonce iego y Ich
Sukcessorom""",
        "link_swa": SWA_LINK
    },
]

records.extend(part10_records)
assert len(records) == 250, f"Błąd: łączna liczba rekordów wynosi {len(records)}, oczekiwano 250"

with open('/home/ubuntu/workspace/Gen/main_data_j29_part10.json', 'w', encoding='utf-8') as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(records)} rekordow do main_data_j29_part10.json")
