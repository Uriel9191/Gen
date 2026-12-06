import json

with open("main_data_j25_part3.json", "r", encoding="utf-8") as f:
    data = json.load(f)

SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990171"

new_scans = [
    {
        "nr_skanu": 76,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 34r (pag. 34)",
        "data_rok": "1689",
        "data_szczegolowa": "7 X 1689",
        "kategoria": "Dokończenie sprawy Stanisława Deraka z Andrzejem Jaskowiczem; sprawa Macieja Łyspiaka z Tomaszem Pezykiem; zeznanie Stanisława Rafalskiego na rzecz Macieja Kępy; sprawa Jana Tkaczyka z Andrzejem Jesionkiem, Janem Bączkiem, Andrzejem Nogajem i Agnieszką Wiatrkówną",
        "osoby_i_podmioty": "Stanisław Derak; Andrzej Jaskowicz; Maciej Łyspiak [Łyspik?]; Tomasz Pezyk; Stanisław Rafalski (świadek); Maciej Kępa; Jan Tkaczyk; Andrzej Jesionek [Jasieniec?]; Jan Bączek [Bączkowicz?]; Andrzej Nogaj [Nogay]; Agnieszka Wiatrkówna [Wiatrzanka?]",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Zakończenie sprawy Stanisława Deraka z Andrzejem Jaskowiczem o pobicie na przedmieściu. 2) Sprawa Macieja Łyspiaka przeciw Tomaszowi Pezykowi o wygon i szkodę w gruncie. 3) Zeznanie Stanisława Rafalskiego na rzecz Macieja Kępy o dwóch kopach i konopiach. 4) Wyrok w sprawie Jana Tkaczyka przeciw Andrzejowi Jesionkowi, Janowi Bączkowi, Andrzejowi Nogajowi i Agnieszce Wiatrkównie o zniewagę i pobicie parobka na ulicy (nakaz przysięgi oczyszczającej przez powoda).",
        "transkrypcja": (
            "[ciąg dalszy sprawy Derak vs Jaskowicz]: ...o to pobicie na przedmieściu... do następnego terminu...\n"
            "Inter H. Mathiam Łyspiak [Łyspik?] ct. H. Thomam Pezyk.\n"
            "Skarżył się aktor na pozwanego o grunt y szkodę...\n"
            "Testimonium ex parte H. Mathiae Kępa.\n"
            "H. Stanislaus Rafalski ad actum recognouit: widziałem dwie kopy y konopie...\n"
            "Inter H. Ioannem Tkaczyk Actorem ct. H. Andream Jesionek [Jasieniec?], Ioannem Bączek, Andream Nogay et Agnetem Wiatrkówna [Wiatrzanka?].\n"
            "Skarżył się aktor na pozwanych iż parobek idąc z laską... pobił...\n"
            "Sąd nakazuie przysięgę..."
        ),
        "uwagi": "Paginacja 34.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 77,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 34v",
        "data_rok": "1689",
        "data_szczegolowa": "7 X 1689",
        "kategoria": "Zeznanie Jana Opalskiego na rzecz Kępki; sprawa Adama Pezyka z Maciejem Kępą i jego córką; sprawa Aleksandra Jaszyńskiego przeciw Wojciechowi Nogajowi i Sebastianowi Skubiszowi o płaszcz",
        "osoby_i_podmioty": "Jan Opalski (świadek); Kępka; Kępianka; Adam Pezyk; Maciej Kępa; Aleksander Jaszyński [Jarzyński?]; Wojciech Nogaj; Sebastian Skubisz",
        "kwoty_podatki": "płaszcz z sukna błękitnego",
        "opis_pozycji": "1) Zeznanie Jana Opalskiego na rzecz Kępki o drodze z Lublina i kłótni Kępianki z Pezykiem. 2) Sprawa Adama Pezyka przeciw Maciejowi Kępie i jego córce o popasienie pszenicy i zwrot (odroczenie do poniedziałku). 3) Wyrok w sprawie Aleksandra Jaszyńskiego przeciw Wojciechowi Nogajowi i jego żonie oraz Sebastianowi Skubiszowi o pozostawiony w zastawie lub na przechowaniu płaszcz z sukna błękitnego (uwolnienie pozwanych od zarzutu zaboru).",
        "transkrypcja": (
            "Ex parte Kępka Testimonium: Ioannes Opalski...\n"
            "zeznał: jadąc z Lublina... Kępianka z Pezykiem...\n"
            "Inter H. Adamum Pezyk ct. H. Mathiam Kępa et Filiam eius.\n"
            "W sprawie dylacyi... do poniedziałku...\n"
            "Inter Alexandrum Jaszyński [Jarzyński?] Actorem ct. H. Albertum Nogay & Consortem eius et H. Sebastianum Skubisz.\n"
            "Skarżył się aktor na pozwanego Wojciecha Nogaja że on w jarmark... zostawił płaszcz... z sukna błękitnego... Sąd uważywszy uwolnił pozwanych..."
        ),
        "uwagi": "Wyrok w sprawie płaszcza błękitnego.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 78,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 35r (pag. 35)",
        "data_rok": "1689",
        "data_szczegolowa": "10 X 1689 (Feria Secunda ante Festum S. Hedvigis)",
        "kategoria": "Obdukcja ran Jana Grymużka z przedmieścia kraśnickiego; kontumacja Stanisława Rożenka z instancji Żyda Abla; sprawy Macieja Łyspiaka, Adama Pezyka z Maciejem Kępą oraz Jana Tkaczyka z Grzegorzem Biegajem",
        "osoby_i_podmioty": "Jan Grymużek [Grymuza?] (syn śp. Jana Grymuzy); Stanisław Skurzkiewicz (ławnik); Jan Biegaj [Wróbel?]; Krzysztof Janik; Tomasz Krawczyk; Stanisław Rożenek [Rożek?]; Abel (żyd); Maciej Łyspiak; Tomasz Pezyk; Adam Pezyk; Maciej Kępa; Sebastian Jadczyk; Jan Tkaczyk; Grzegorz Biegaj",
        "kwoty_podatki": "—",
        "opis_pozycji": "Sesja z 10 X 1689 r. (poniedziałek przed św. Jadwigą): 1) Obdukcja ran Jana Grymużka (syna śp. Jana Grymuzy, mieszczanina kraśnickiego) dokonana przez ławnika Stanisława Skurzkiewicza: dwie krwawe rany na lewej skroni i potłuczenia zadane przez Krzysztofa Janika i Tomasza Krawczyka. 2) Kontumacja Stanisława Rożenka z instancji Żyda Abla o pobicie. 3) Dylacja w sprawie Macieja Łyspiaka z Tomaszem Pezykiem. 4) Sprawa Adama Pezyka przeciw Maciejowi Kępie i jego córce (wspólnik Sebastian Jadczyk). 5) Sprawa Jana Tkaczyka przeciw Grzegorzowi Biegajowi o wypasienie potrawu i obelgę.",
        "transkrypcja": (
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Secunda ante Festum S. Hedvigis Viduae Electae 1689 [10 X 1689].\n"
            "Obductio Vulnerum H. Ioannis Grymużek [Grymuza?].\n"
            "Do Urzędu y Akt SS. uczciwy Jan Grymużek niegdyś sławetnego Jana Grymuzy mieszczanina kraśnickiego syn... Stanisław Skurzkiewicz ławnik przysięgły... widzieli rany na lewey skroni głowy... dał winę Krzysztofowi Janikowi y Tomaszowi Krawczykowi...\n"
            "H. Stanislaus Rożenek [Rożek?] ex instantia Infidelis Abel Judaei contumax...\n"
            "Inter Mathiam Łyspiak ct. Thomam Pezyk...\n"
            "Inter H. Adamum Pezyk ct. H. Mathiam Kępa et Filiam eius & H. Sebastianum Jadczyk...\n"
            "Inter Ioannem Tkaczyk ct. H. Gregorium Biegay..."
        ),
        "uwagi": "Paginacja 35.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 79,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 35v",
        "data_rok": "1689",
        "data_szczegolowa": "12 X 1689 (Feria Quarta ante Festum S. Hedvigis)",
        "kategoria": "Inkwizycja w sprawie Jana Tkaczyka (Szymon Madeyek, Szymon Świtek); inkwizycja z instancji Stanisława Deraka i Andrzeja Jesionka (Andrzej Feley, Maciej Szwed)",
        "osoby_i_podmioty": "Jan Tkaczyk; Szymon Madeyek (świadek); Szymon Świtek [Swiątek?] (świadek); Stanisław Derak; Andrzej Jesionek [Jasieniec?]; Andrzej Feley (świadek); Maciej Szwed [Szwiec?] (świadek)",
        "kwoty_podatki": "—",
        "opis_pozycji": "Sesja z 12 X 1689 r. (środa przed św. Jadwigą): 1) Zeznania na instancję Jana Tkaczyka: Szymon Madeyek (o kłótni w stodole i na błotach) oraz Szymon Świtek (o bójce między Tkaczykiem a Biegajem). 2) Zeznania w sprawie Stanisława Deraka i Andrzeja Jesionka: Andrzej Feley (o sporze o wóz na targowisku i zaszarpaniu w błocie) oraz Maciej Szwed (o wygonie wołów na jarmarku).",
        "transkrypcja": (
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Quarta ante Festum S. Hedvigis Viduae Electae 1689 [12 X 1689].\n"
            "Testimonium ex parte H. Ioannis Tkaczyk.\n"
            "H. Simon Madeyek... recognouit...\n"
            "H. Simon Świtek [Swiątek?]... recognouit...\n"
            "Testimonium ex parte Stanislai Derak et Andreae Jesionek.\n"
            "H. Andreas Feley ex utraque parte... recognouit...\n"
            "Ex parte Jesionek: H. Mathias Szwed [Szwiec?]... recognouit..."
        ),
        "uwagi": "Zeznania czterech świadków w dwóch sprawach sąsiedzkich.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 80,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 36r (pag. 36)",
        "data_rok": "1689",
        "data_szczegolowa": "12 X 1689",
        "kategoria": "Zeznanie Wojciecha Taraszka w sprawie Deraka z Jesionkiem; zeznanie Stanisława Rafalskiego na rzecz Tomasza Bębika (o bójce z Maciem Łyspiakiem); kontumacja Żyda Auzela z instancji Stanisława Rożenka",
        "osoby_i_podmioty": "Wojciech Taraszek (świadek); Stanisław Derak; Andrzej Jesionek; Stanisław Rafalski (świadek); Tomasz Bębik; Maciej Łyspiak; Auzel [Anzel?] (żyd); Stanisław Rożenek",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Zakończenie zeznania Macieja Szweda oraz zeznanie Wojciecha Taraszka w sprawie Deraka z Jesionkiem (o sporze w ogrodzie). 2) Zeznanie Stanisława Rafalskiego na instancję Tomasza Bębika o bójce na ulicy między Maciejem Łyspiakiem a Tomaszem Bębikiem (o szkodę i wyjście za pługiem). 3) Kontumacja Żyda Auzela przeciw Stanisławowi Rożenkowi.",
        "transkrypcja": (
            "[ciąg dalszy zeznania Szweda]: ...obadwa... przed domem...\n"
            "Ex utraque parte adcitatus Albertus Taraszek sub iuramento recognouit...\n"
            "Testimonium ex parte H. Thomae Bębik.\n"
            "H. Stanislaus Rafalski adcitatus ex instantia Thomae Bębik recognouit: W niedzielę... Łyspiak y Bębik...\n"
            "Inter Infidelem Auzel [Anzel?] ct. H. Stanislaum Rożenek..."
        ),
        "uwagi": "Paginacja 36.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 81,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 36v",
        "data_rok": "1689",
        "data_szczegolowa": "12 X 1689",
        "kategoria": "Wyrok w sprawie Grzegorza Guckiego przeciw Janowi Tkaczykowi i jego synowi; sprawa Stanisława Deraka przeciw Andrzejowi Jesionkowi o pobicie na jarmarku św. Franciszka",
        "osoby_i_podmioty": "Grzegorz Gucki (rajca); Jan Tkaczyk; syn Tkaczyka; Stanisław Derak; Andrzej Jesionek",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Zakończenie sprawy Auzela z Rożenkiem. 2) Wyrok w sprawie Grzegorza Guckiego przeciw Janowi Tkaczykowi i jego synowi o pobicie małego chłopca i szkodę w świniach (nakaz aresztu domowego na 3 dni i wynagrodzenia szkody). 3) Sprawa Stanisława Deraka przeciw Andrzejowi Jesionkowi o pobicie na jarmarku w dzień św. Franciszka na targowisku (odroczenie na świadków).",
        "transkrypcja": (
            "[ciąg dalszy Auzel vs Rożenek]: ...do poniedziałku...\n"
            "Inter H. Gregorium Gucki ct. H. Ioannem Tkaczyk & Filium eius.\n"
            "W sprawie między aktorem... a pozwanym Janem Tkaczykiem y synem iego... o pobicie małego chłopca... Sąd nakazuie areszt na trzy niedziele [dni?]...\n"
            "Inter H. Stanislaum Derak ct. H. Andream Jesionek.\n"
            "Skarżył się aktor na pozwanego iż go w dzień ś. Franciszka... pobił na targowisku..."
        ),
        "uwagi": "Wyrok sądu z października 1689 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 82,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 37r (pag. 37)",
        "data_rok": "1689",
        "data_szczegolowa": "12–13 X 1689",
        "kategoria": "Sprawa Macieja Łyspiaka z Tomaszem Bębikiem; protestacja ławnika Stanisława Skurzkiewicza przeciw burmistrzowi Stanisławowi Grymuzie i jego żonie o zniewagę przy poborze podatku; ugoda Macieja Kępy i Adama Bębika",
        "osoby_i_podmioty": "Maciej Łyspiak; Tomasz Bębik; Stanisław Skurzkiewicz (ławnik); Stanisław Grymuza (burmistrz); żona Stanisława Grymuzy; Maciej Kępa; Adam Bębik [Bebik?]",
        "kwoty_podatki": "pobór / podatek miejski",
        "opis_pozycji": "1) Sprawa Macieja Łyspiaka przeciw Tomaszowi Bębikowi i jego bratu o pobicie i szkodę w domu. 2) Gwałtowna protestacja ławnika przysięgłego Stanisława Skurzkiewicza przeciw burmistrzowi Stanisławowi Grymuzie i jego żonie o napaść słowną i poszarpanie przy pobieraniu podatku z domu ('kiedy się rozbierają do łaźni/skarbu?'). 3) Zapis ugody i wadium między Maciejem Kępą a Adamem Bębikiem w sprawie spornej miedzy i gruntu.",
        "transkrypcja": (
            "Inter H. Mathiam Łyspiak ct. H. Thomam Bębik et Fratrem eius...\n"
            "Famatus Stanislaus Skurzkiewicz con[tra] Fam. Stanislaum Grymuza et Consortem eius Protestatur.\n"
            "Sławetny Stanisław Skurzkiewicz Ławnik Przysięgły Kraśnicki z wielkim żalem protestował się przeciwko Sławetnemu Stanisławowi Grymuzie Burmistrzowi... do domu swego wszedłszy... o podatek...\n"
            "H. Mathias Kępa & H. Adamus Bębik mutuo sese Euadant.\n"
            "Stanąwszy przed Sądem ninieyszym uczciwy Matyasz Kępa y Adam Bębik... zakład na potomne czasy między niemi..."
        ),
        "uwagi": "Paginacja 37; ostry konflikt między ławnikiem Skurzkiewiczem a burmistrzem Grymuzą.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 83,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 37v",
        "data_rok": "1689",
        "data_szczegolowa": "13 X 1689 (Feria Quinta ante Festum S. Hedvigis)",
        "kategoria": "Sprzedaż zagrody zwanej Lubiechowska [Błażejowska?] za 150 zł przez wdowę Jadwigę Buśkową (po Wojciechu Buśku) rajcy Stanisławowi Grymuzie i jego żonie Annie",
        "osoby_i_podmioty": "Jadwiga Buśkowa [Butczyna?] (wdowa po Wojciechu Buśku); Wojciech Busiek [Butek?] (zm.); Matyasz Wolaczek (brat Jadwigi); Stanisław Grymuza (rajca); Anna Grymuzyna (żona Stanisława); Barankiewicz (rajca, sąsiad); Kupiec (sąsiad)",
        "kwoty_podatki": "150 zł (cena zagrody)",
        "opis_pozycji": "Sesja z 13 X 1689 r. (czwartek przed św. Jadwigą): uroczysta rezygnacja i sprzedaż zagrody zwanej Lubiechowska [Lubiszowska?] przez uczciwą wdowę Jadwigę Buśkową [Butczynę?] (po śp. Wojciechu Buśku), działającą z pomocą rodzonego brata Matyasza Wolaczka, na rzecz sławetnego rajcy Stanisława Grymuzy i jego żony Anny za sumę 150 zł (granice: między miedzami rajcy Barankiewicza i Kupca aż do gościńca sandomierskiego i granicy studzieńskiej).",
        "transkrypcja": (
            "Actum Crasnicii coram Officio Aduocatali et Scabinali praesen[tibus] Famatis Proconsule cum Consulibus Feria Quinta ante Festum Sanctae Hedvigis Viduae Electae 1689 [13 X 1689].\n"
            "H. Hedvigis Buśkowa [Butczyna?] olim H. Alberti Busiek [Butek?] Consors derelicta Vidua cum assis[tentia] H. Mathiae Wolaczek Fratris sui germani Famato Stanislao Grymuza Consuli Crasnicen[si] et Annae Consorti eius... Areolam dictam Lubiechowska [Lubiszowska?] pro summa florenorum Centum Quinquaginta vendit.\n"
            "Przed Urzędem SS. oblicznie stanąwszy uczciwa Jadwiga niegdyś uczciwego Wojciecha Buśka przedmieszczanina kraśnickiego pozostała małżonka wdowa z przytomnością brata swego rodzonego Matyasza Wolaczka... zagrodę swoię własną nazwaną Lubiechowską... między miedzami... Pana Barankiewicza Raycy Kraśnickiego a z drugiey strony Kupca... za summę złotych polskich sto pięćdziesiąt... zrezygnowała Panu Stanisławowi Grymuzie Raycy Kraśnickiemu y Annie małżonce iego..."
        ),
        "uwagi": "Na skanie #84 znajduje się dublet fotograficzny tej samej karty (fol. 37v).",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 84,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 37v (dublet fotograficzny skanu #83)",
        "data_rok": "1689",
        "data_szczegolowa": "13 X 1689",
        "kategoria": "Dublet mikrofilmowy karty fol. 37v: Sprzedaż zagrody Lubiechowskiej za 150 zł rajcy Stanisławowi Grymuzie",
        "osoby_i_podmioty": "Jadwiga Buśkowa; Matyasz Wolaczek; Stanisław Grymuza; Anna Grymuzyna",
        "kwoty_podatki": "150 zł",
        "opis_pozycji": "Druga klatka fotograficzna tej samej karty fol. 37v co skan #83 (dublet techniczny mikrofilmu nr 110406).",
        "transkrypcja": (
            "[Dublet fotograficzny karty fol. 37v — treść identyczna ze skanem #83]:\n"
            "Actum Feria Quinta ante Festum S. Hedvigis 1689 [13 X 1689]. H. Hedvigis Buśkowa... Famato Stanislao Grymuza Consuli et Annae Consorti eius Areolam dictam Lubiechowska pro florenis 150 vendit."
        ),
        "uwagi": "Klatka podwójna (dublet mikrofilmu) powtarzająca skan #83.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 85,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 38r (pag. 38)",
        "data_rok": "1689",
        "data_szczegolowa": "14 X 1689 (Feria Sexta in die Festi S. Hedvigis)",
        "kategoria": "Sprawy: Nogajowa z Kłodą; Maciej Kłoda z Janem Bębikiem; Jan Grymużek z Grzegorzem Zamoyskim; ks. Jan Kudlicki przeciw Bartłomiejowi Mrozkowi o 20 zł wyderkafu i kontumacje czynszowe; Sebastian Łopata z Wojciechem Łaszkiewiczem",
        "osoby_i_podmioty": "Kłoda (Kłodowski?); Nogajowa; Maciej Kłoda [Głowa?]; Jan Bębik; Jan Grymużek; Grzegorz Zamoyski; Tomasz Paszkowicz (fideiussor); Stanisław Skurzkiewicz (fideiussor); ks. Jan Kudlicki (prowizor czynszów Konwentu); Bartłomiej Mrozek [Mroźny?]; Grzegorz Sadzik; Adam Lis; Anna Kokowa; Sebastian Łopata; Wojciech Łaszkiewicz [Łaz?]",
        "kwoty_podatki": "1 zł 12 gr; 20 zł (wyderkaf Konwentu)",
        "opis_pozycji": "Sesja z 14 X 1689 r. (piątek w dzień św. Jadwigi): 1) Przysięga Nogajowej w sprawie przeciw Kłodzie. 2) Sprawa Macieja Kłody przeciw Janowi Bębikowi o szkodę w życie (1 zł 12 gr). 3) Sprawa Jana Grymużka przeciw Grzegorzowi Zamoyskiemu (poręczyciele ławnicy Tomasz Paszkowicz i Stanisław Skurzkiewicz). 4) Sprawa ks. Jana Kudlickiego (prowizora czynszów Konwentu Kraśnickiego) przeciw Bartłomiejowi Mrozkowi o 20 zł wyderkafu oraz kontumacje czynszowe Grzegorza Sadzika, Adama Lisa i Anny Kokowej. 5) Sprawa Sebastiana Łopaty przeciw Wojciechowi Łaszkiewiczowi o zapis długu.",
        "transkrypcja": (
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Sexta in die Festi S. Hedvigis Viduae Electae 1689 [14 X 1689].\n"
            "Inter Kłoda [Kłodowski?] et Nogajowa... iuramentum...\n"
            "Inter H. Mathiam Kłoda [Głowa?] ct. H. Ioannem Bębik... o zł 1 gr 12...\n"
            "Inter H. Ioannem Grymużek ct. H. Gregorium Zamoyski & Fideiussores FF. Thomam Paszkowicz & Stanislaum Skurzkiewicz...\n"
            "Inter Adm. Rndum Ioannem Kudlicki Provisorem Censuum Conuentus Crasnicen[sis] ct. H. Bartholomaeum Mrozek [Mroźny?]... o wyderkaff fl 20...\n"
            "H. Gregorius Sadzik, Adamus Lis, Anna Kokowa r[aci]one wyderkaffii contumaces...\n"
            "Inter H. Sebastianum Łopata ct. H. Albertum Łaszkiewicz [Łaz?]..."
        ),
        "uwagi": "Paginacja 38; występuje nowy prowizor czynszów Konwentu ks. Jan Kudlicki.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 86,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 38v",
        "data_rok": "1689",
        "data_szczegolowa": "17 X 1689 (Feria Secunda post Festum S. Hedvigis)",
        "kategoria": "Inkwizycja w sprawie bójki Jana Grymużka z Krzysztofem Janikiem i Tomaszem Krawczykiem (zeznania Marcina Bakałarczyka, Jana Orzechowskiego i Maryny Janowej Piszczkowej)",
        "osoby_i_podmioty": "Marcin Bakałarczyk (czeladnik rzemieślniczy, świadek); Jan Grymużek; Krzysztof Janik [Krawczyk?]; Jan Orzechowski (świadek); Tomasz Krawczyk; Maryna Janowa Piszczkowa [Pasiecka?] (świadek); Krzysztof Zamoyski",
        "kwoty_podatki": "—",
        "opis_pozycji": "Sesja z 17 X 1689 r. (poniedziałek po św. Jadwidze): zeznania świadków w głośnej bójce w domu i na ulicy w niedzielę wieczór między Janem Grymużkiem a krawcami Krzysztofem Janikiem, Tomaszem Krawczykiem i Krzysztofem Zamoyskim. Zeznają: 1. Marcin Bakałarczyk (czeladnik rzemieślniczy), 2. Jan Orzechowski (o wspólnym piciu piwa u Kaźmierzkowej i bójce przy drzwiach) oraz 3. Maryna żona Jana Piszczka (na instancję Krzysztofa Zamoyskiego o bójce w sieni z kijami).",
        "transkrypcja": (
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Secunda post Festum S. Hedvigis Viduae Electae 1689 [17 X 1689].\n"
            "Testimonium Ex parte H. Ioannis Grymużek.\n"
            "H. Martinus Bakałarczyk Rzemieślnik... sub iuramento recognouit: W niedzielę przeszłą... Grymużek z Krawczykiem...\n"
            "H. Ioannes Orzechowski... recognouit: W przeszłą niedzielę... u Kaźmierzkowej na piwie...\n"
            "Testimonium ex parte Christophori Zamoyski.\n"
            "H. Maryna H. Ioannis Piszczek [Pasiecka?]... recognouit..."
        ),
        "uwagi": "Wyczerpujące zeznania trzech świadków z bójki czeladników.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 87,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 39r (pag. 39)",
        "data_rok": "1689",
        "data_szczegolowa": "17 X 1689",
        "kategoria": "Sprawa Grymużka z Zamoyskim; zeznanie Barbary Kępianki na rzecz Jadwigi Butczyny; sprawa Tomasza Bębika z Wojciechem Grymkiem; sprawa Macieja Kępy z Adamem Pezykiem; sprawa ławnika Stanisława Soleckiego z Agnieszką Skarbecką o 18 zł",
        "osoby_i_podmioty": "Jan Grymużek; Krzysztof Zamoyski; Barbara Kępianka (świadek); Jadwiga Butczyna [Buśkowa?]; Tomasz Bębik; Wojciech Grymek; Andrzej Woszczapyński; Maciej Kępa; Adam Pezyk; Stanisław Solecki (ławnik); Agnieszka Skarbecka [Skarbnikowa?]",
        "kwoty_podatki": "18 zł (dług Agnieszki Skarbeckiej)",
        "opis_pozycji": "1) Odroczenie sprawy Jana Grymużka z Krzysztofem Zamoyskim. 2) Zeznanie Barbary Kępianki na rzecz Jadwigi Butczyny o kłótni na zagrodzie z sąsiadką. 3) Sprawa Tomasza Bębika przeciw Wojciechowi Grymkowi i Andrzejowi Woszczapyńskiemu o odmówienie dekretu. 4) Sprawa Macieja Kępy przeciw Adamowi Pezykowi o zagrodę. 5) Sprawa ławnika Stanisława Soleckiego przeciw Agnieszce Skarbeckiej o 18 zł długu z karty (odroczenie do niedzieli).",
        "transkrypcja": (
            "Inter H. Grymużek ct. Christophorum Zamoyski...\n"
            "Testimonium ex parte H. Butczyna: H. Barbara Kępianka recognouit...\n"
            "Inter H. Thomam Bębik ct. H. Grymek & Woszczapyński...\n"
            "Inter H. Mathiam Kępa ct. Adamum Pezyk...\n"
            "Inter Famatum Stanislaum Solecki ct. H. Agnetem Skarbecka [Skarbnikowa?].\n"
            "W sprawie o dług winny złotych ośmnaście... do niedziel dwóch..."
        ),
        "uwagi": "Paginacja 39.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 88,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 39v",
        "data_rok": "1689",
        "data_szczegolowa": "21 X 1689 (Feria Sexta ipso die Festi XI Millium Virginum)",
        "kategoria": "Zeznania o pożarze stajni po jarmarku w Urzędowie (zeznania młodego chłopca i Tomasza Ropczyka); sprawa Wojciecha Skatki z Tomaszem Bębikiem; zeznania w sprawie Tomasza Bębika (ks. Wawrzyniec z Łąk i inni)",
        "osoby_i_podmioty": "Tomasz Ropczyk [Róbczyk?] (świadek); Jan Siennicki [Siewnicki?]; Derak; Jakubowicz; Wojciech Skatka [Słomka?]; Tomasz Bębik; ks. Wawrzyniec Kraśnicki [?] (świadek); Matyasz (sługa)",
        "kwoty_podatki": "—",
        "opis_pozycji": "Sesja z 21 X 1689 r. (dzień 11 Tysięcy Dziewic): 1) Zeznania na instancję Siennickiego o pożarze i zamieszaniu w nocy po jarmarku w Urzędowie (zeznają 12-letni chłopiec i Tomasz Ropczyk). 2) Sprawa Wojciecha Skatki przeciw Tomaszowi Bębikowi o pobicie w gospodzie na Podlesiu. 3) Zeznania na rzecz Tomasza Bębika przeciw Biegajowi: ks. Wawrzyniec Kraśnicki [?] zeznaje o spotkaniu na drodze do Kraśnika z miodem i pobiciu w gospodzie przy szklance (ciąg dalszy na fol. 40r).",
        "transkrypcja": (
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Sexta ipso die Festi Undecim Millium Virginum 1689 [21 X 1689].\n"
            "Testimonium ex parte H. Siennicki [Siewnicki?].\n"
            "Chłopiec... lat 12 plus minus... zeznał...\n"
            "Ex parte eiusdem H. Thomas Ropczyk [Róbczyk?] recognouit...\n"
            "Inter H. Albertum Skatka [Słomka?] ct. Thomam Bębik...\n"
            "Testimonium ex parte Thomae Bębik: Rndus Laurentius... recognouit... poszedłem do Kraśnika... w drodze z Bębikiem y Skatką..."
        ),
        "uwagi": "Zeznanie księdza jako świadka w sprawie bójki w gospodzie.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 89,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 40r (pag. 40)",
        "data_rok": "1689",
        "data_szczegolowa": "21–26 X 1689 (Feria Quarta post Festum XI Millium Virginum)",
        "kategoria": "Dokończenie zeznania o bójce Tomasza Bębika ze Skatką; sprawa Butczyny z Kałanką; sprawa Wawrzyńca Tokarczyka z Maciejem Zbawielem o 44 zł za konie; kontumacja Wojciecha Kudrelika z instancji Żyda Ryzyka",
        "osoby_i_podmioty": "Tomasz Bębik; Wojciech Skatka; Jadwiga Butczyna; Kałanka [Kałaczyńska?]; Wawrzyniec Tokarczyk; Maciej Zbawiel [Zbawiciel?]; Wojciech Kudrelik [Kudrel?]; Ryzyk [Ryzko?] (żyd)",
        "kwoty_podatki": "44 zł (za konie, zapłacone 40 zł); 24 zł (kontumacja)",
        "opis_pozycji": "1) Zakończenie zeznania o bójce między Tomaszem Bębikiem a Skatką. 2) Sprawa Butczyny przeciw Kałance o zniewagę słowną (nakaz przeprosin). 3) Sprawa Wawrzyńca Tokarczyka przeciw Maciejowi Zbawielem o 44 zł długu z targu za konie (z czego 40 zł już oddane, nakaz spłaty reszty). 4) Sesja z 26 X 1689 r. (środa po 11 Tysiącach Dziewic): kontumacja Wojciecha Kudrelika z instancji Żyda Ryzyka o zaciągnięty dług.",
        "transkrypcja": (
            "[ciąg dalszy zeznania]: ...Skatka porwał się z ławy... Bębik... sąd daie dylacyą...\n"
            "Inter H. Butczyna ct. H. Kałanka [Kałaczyńska?]...\n"
            "Inter H. Laurentium Tokarczyk ct. Mathiam Zbawiel [Zbawiciel?]...\n"
            "Skarżył się aktor na pozwanego że stargowawszy u niego konia za złotych 44...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Quarta post Festum Undecim Millium Virginum 1689 [26 X 1689].\n"
            "H. Albertus Kudrelik [Kudrel?] ex instantia Infidelis Ryzyk [Ryzko?] contumax..."
        ),
        "uwagi": "Paginacja 40.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 90,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 40v",
        "data_rok": "1689",
        "data_szczegolowa": "26 X 1689",
        "kategoria": "Sprawa Stanisława Deraka z Andrzejem Jesionkiem; kontumacja Sebastiana Dudkowicza z instancji Żyda Ryzyka; sprawa Wojciecha Skatki z Tomaszem Bębikiem; sprawa Jadwigi Butczyny z Kałanką; wyrok w sprawie Wawrzyńca Tokarczyka z Maciejem Zbawielem (43 zł)",
        "osoby_i_podmioty": "Stanisław Derak; Andrzej Jesionek; Sebastian Dudkowicz; Ryzyk (żyd); Wojciech Skatka; Tomasz Bębik; Jadwiga Butczyna; Kałanka; Wawrzyniec Tokarczyk; Maciej Zbawiel",
        "kwoty_podatki": "43 zł (zapis w wyroku Zbawiela)",
        "opis_pozycji": "1) Sprawa Stanisława Deraka przeciw Andrzejowi Jesionkowi i ponowny pozew Jesionka przeciw Derakowi. 2) Kontumacja Sebastiana Dudkowicza z instancji Żyda Ryzyka. 3) Dylacja w sprawie Wojciecha Skatki przeciw Tomaszowi Bębikowi. 4) Dylacja w sprawie Jadwigi Butczyny przeciw Kałance. 5) Wyrok sądu w sprawie Wawrzyńca Tokarczyka przeciw Maciejowi Zbawielem o 44 zł (nakaz zapłaty 43 zł lub przysięgi).",
        "transkrypcja": (
            "H. Stanislaus Derak con[tra] H. Andream Jesionek...\n"
            "H. Sebastianus Dudkowicz ex instantia Infidelis Ryzyk contumax...\n"
            "Inter H. Andream Jesionek ct. H. Stanislaum Derak...\n"
            "Inter H. Albertum Skatka ct. H. Thomam Bębik...\n"
            "Inter H. Hedvigim Butczyna ct. H. Kałanka...\n"
            "Inter H. Laurentium [Tokarczyk] ct. Mathiam Zbawiel: W sprawie o zł 44... Sąd nakazuie zapłacić zł 43..."
        ),
        "uwagi": "Kontynuacja sesji z 26 X 1689 r.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 91,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 41r (pag. 41)",
        "data_rok": "1689",
        "data_szczegolowa": "31 X 1689 (Feria Secunda in Vigilia Festi Omnium Sanctorum)",
        "kategoria": "Inkwizycja na rzecz Tomasza Bębika (zeznanie Wojciecha Biegaja o bójce w gospodzie przy miodzie); zeznanie na rzecz Jadwigi Butczyny przeciw Kałance",
        "osoby_i_podmioty": "Wojciech Biegaj (świadek); Tomasz Bębik; Wojciech Skatka; Jakubek; Adamczyk; Magdalena N. [Kropaczówna?] (świadek); Jadwiga Butczyna; Kałanka",
        "kwoty_podatki": "garnec miodu; półgarca miodu",
        "opis_pozycji": "Sesja z 31 X 1689 r. (wigilia Wszystkich Świętych): 1) Obszerne zeznanie Wojciecha Biegaja na instancję Tomasza Bębika: szczegółowy opis bójki w gospodzie podczas picia miodu (kufel, szklanka, wypchnięcie na ulicę) między Skatką a Bębikiem. 2) Zeznanie świadka na rzecz Jadwigi Butczyny przeciw Kałance o wtargnięciu na podwórze i wyzywaniu.",
        "transkrypcja": (
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Secunda in Vigilia Festi Omnium Sanctorum 1689 [31 X 1689].\n"
            "Testimonium ex parte Bębik.\n"
            "H. Albertus Biegay ex instantia Thomae Bębik... recognouit: Jako ta zwada była... Bębik... Skatka... wypili miodu półgarca... Bębik uderzył...\n"
            "Testimonium ex parte Butczyna.\n"
            "H. Magdalena [?]... recognouit: Szłam sobie podle domu Butczyny... Kałanka..."
        ),
        "uwagi": "Paginacja 41.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 92,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 41v",
        "data_rok": "1689",
        "data_szczegolowa": "31 X 1689",
        "kategoria": "Kontumacja Wojciecha Skatki z instancji Tomasza Bębika; wyrok w sprawie Andrzeja Jesionka ze Stanisławem Derakiem (5 grzywien kary); sprawa Jana Smoczka z Janem Wójcikiem o gęsi; wyrok w sprawie Jadwigi Butczyny z Kałanką",
        "osoby_i_podmioty": "Wojciech Skatka; Tomasz Bębik; Andrzej Jesionek; Stanisław Derak; Jan Smoczek; Jan Wójcik; Jadwiga Butczyna; Kałanka",
        "kwoty_podatki": "5 grzywien kary (Jesionek vs Derak)",
        "opis_pozycji": "1) Kontumacja Wojciecha Skatki z instancji Tomasza Bębika. 2) Wyrok w sprawie Andrzeja Jesionka przeciw Stanisławowi Derakowi o napaść na gruntach lubelskich i pobicie: sąd skazuje pozwanego na 5 grzywien kary na urząd i naprawę szkody. 3) Sprawa Jana Smoczka przeciw Janowi Wójcikowi o dwie zabrane gęsi (nakaz zwrotu). 4) Wyrok w sprawie Jadwigi Butczyny przeciw Kałance o publiczną zniewagę (nakaz publicznych przeprosin pod karą więzienia lub chłosty).",
        "transkrypcja": (
            "H. Albertus Skatka ex instantia Thomae Bębik contumax...\n"
            "Inter H. Andream Jesionek ct. H. Stanislaum Derak.\n"
            "W sprawie po dylacyi daney... Sąd nakazuie... grzywien pięć... y szkodę...\n"
            "Inter H. Ioannem Smoczek ct. H. Ioannem Wójcik...\n"
            "W sprawie o zabranie dwóch gęsi... oddać...\n"
            "Inter H. Hedvigim Butczyna ct. H. Kałanka...\n"
            "Sąd nakazuie aby publicznie przeprosiła..."
        ),
        "uwagi": "Surowy wyrok 5 grzywien oraz nakaz publicznych przeprosin.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 93,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 42r (pag. 42)",
        "data_rok": "1689",
        "data_szczegolowa": "31 X 1689",
        "kategoria": "Sprawa Mużyka z Wojciechem Kudrelikiem; obdukcja ran Piotra Łakowskiego z Batorza; przysięga Pawła Kłocińskiego przeciw Żydowi Lejbie na 23 zł",
        "osoby_i_podmioty": "Mużyk [Myzyk?]; Wojciech Kudrelik; Maciej Kępa; Adam Pezyk; Piotr Łakowski (z Batorza); Paweł Słomkowski (ławnik); Stanisław Skurzkiewicz (ławnik); Józef Kasik [Krzik?]; Bartek Chłopek; Paweł Kłociński [Kłoczewski?]; Lejba [Trefa?] (żyd)",
        "kwoty_podatki": "15 gr; 23 zł (przysięga na krzyż)",
        "opis_pozycji": "1) Sprawa Mużyka przeciw Wojciechowi Kudrelikowi o 15 gr długu. 2) Odroczenie sprawy Macieja Kępy z Adamem Pezykiem. 3) Obdukcja ran pracowitego Piotra Łakowskiego z Batorza (przez ławników Pawła Słomkowskiego i Stanisława Skurzkiewicza): rany na głowie, ręce i piersiach zadane kijami przez Józefa Kasika i Bartka Chłopka na gościńcu. 4) Przysięga Pawła Kłocińskiego wykonana na krucyfiks w obecności Żyda Lejby na sumę 23 zł.",
        "transkrypcja": (
            "Inter... Mużyk [Myzyk?] ct. Albertum Kudrelik... o gr 15...\n"
            "Inter Mathiam Kępa ct. Adamum Pezyk...\n"
            "Obductio Vulnerum H. Petri Łakowski de Batorz.\n"
            "... Paweł Słomkowski, Stanisław Skurzkiewicz Ławnicy przysięgli... widzieli rany... dał winę Józefowi Kasikowi y Bartkowi Chłopkowi...\n"
            "Iuramentum H. Pauli Kłociński [Kłoczewski?].\n"
            "... wykonał przysięgę na krucyfiks... zł 23... w obecności Żyda..."
        ),
        "uwagi": "Paginacja 42.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 94,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 42v",
        "data_rok": "1689",
        "data_szczegolowa": "31 X 1689",
        "kategoria": "Sprawa Żyda Joachyma z Michałem Piotrowskim o 17 zł; kontumacja Tomasza Starobrata z instancji Zofii Butczyny; zeznania Żydów Moszka Jakubowicza i Wolfa Sobolka na rzecz Jana Puchatka o pobiciu przy bydle",
        "osoby_i_podmioty": "Joachym (żyd); Michał Piotrowski; Tomasz Starobrat; Zofia Butczyna [Jadwiga Butczyna?]; Moszek Jakubowicz (żyd, świadek); Wolf Sobolek (żyd, świadek); Jan Puchatek [Puchacz?]; Maziarz [Krawczyk?]; Kępina",
        "kwoty_podatki": "17 zł (dług Piotrowskiego)",
        "opis_pozycji": "1) Sprawa Żyda Joachyma przeciw Michałowi Piotrowskiemu o 17 zł z targu (nakaz spłaty). 2) Kontumacja Tomasza Starobrata syna z instancji Zofii Butczyny. 3) Zeznania dwóch Żydów kraśnickich — Moszka Jakubowicza i Wolfa Sobolka — na instancję Jana Puchatka w sprawie awantury przy wypędzaniu bydła z obory (podarcie sukni i obelgi słowne).",
        "transkrypcja": (
            "Inter Infidelem Joachym... ct. Michaelem Piotrowski...\n"
            "Skarżył się aktor... o zł 17...\n"
            "H. Thomas Starobrat Filius ex instantia H. Zophiae Butczyna contumax...\n"
            "Testimonium ex parte H. Ioannis Puchatek [Puchacz?].\n"
            "Infidelis Moszko Jakubowicz recognouit: byłem przy bydle...\n"
            "Infidelis Wolf Sobolek recognouit..."
        ),
        "uwagi": "Zeznania świadków żydowskich na rzecz mieszczanina Jana Puchatka.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 95,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 43r (pag. 43)",
        "data_rok": "1689",
        "data_szczegolowa": "2 XI 1689 (Feria Quarta in crastino Festi S. Simonis)",
        "kategoria": "Obdukcja ran Zofii wdowy po Marcinie Pietruszce pobitej przez Żydówkę Chaję; skarga Abrahama Jakubowicza przeciw Mojżeszowi Złotnikowi; wyrok Jakuba Sobóla z Maciejem Młynarczykiem; kontumacja Wojciecha Kudrelika z instancji Żyda Ryzyka",
        "osoby_i_podmioty": "Zofia Pietruszkowa (wdowa po Marcinie Pietruszce); Paweł Słomkowski (ławnik); Stanisław Skurzkiewicz (ławnik); Chaja (żydówka); Abraham Jakubowicz (żyd); Mojżesz (żyd złotnik); Jakub Soból; Maciej Młynarczyk; Ryzyk (żyd); Wojciech Kudrelik",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Obdukcja ran wdowy Zofii po śp. Marcinie Pietruszce przez ławników Pawła Słomkowskiego i Stanisława Skurzkiewicza: rana pod lewym okiem zadana przez Żydówkę Chaję. 2) Skarga Żyda Abrahama Jakubowicza przeciw kuśnierzowi/złotnikowi Mojżeszowi o pobicie w domu i krwotok z nosa w obecności Żydówki Szifry. 3) Sesja z 2 XI 1689 r. (środa po św. Szymonie): wyrok w sprawie Jakuba Sobóla przeciw Maciejowi Młynarczykowi o zwrot kosztów pogrzebowych. 4) Kontumacja Wojciecha Kudrelika z instancji Żyda Ryzyka o dług 12 zł.",
        "transkrypcja": (
            "Obductio Vulnerum H. Zophiae olim Martini Pietruszka Consortis.\n"
            "Wdowa Zofia pozostała Marcina Pietruszki... Paweł Słomkowski, Stanisław Skurzkiewicz Ławnicy... widzieli rany... dała winę Żydówce Chai...\n"
            "Infidelis Abraham Jakubowicz ct. Infidelem Mojżesz Złotnik...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Quarta in crastino Festi S. Simonis 1689 [2 XI 1689].\n"
            "Inter H. Iacobum Soból ct. H. Mathiam Młynarczyk...\n"
            "Inter Infidelem Ryzyk ct. H. Albertum Kudrelik..."
        ),
        "uwagi": "Paginacja 43.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 96,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 43v",
        "data_rok": "1689",
        "data_szczegolowa": "2 XI 1689",
        "kategoria": "Sprawa Marcina Kiermaszka z Janem Nowaczkiem o woły; sprawa Józefa Bębika z Jackiem Maziarzem i Pawłem Kłopotem; spór spadkowy Macieja Kępki z Adamem Pezykiem i wdową Anną po Jadwidze Kępiance",
        "osoby_i_podmioty": "Marcin Kiermaszek [Kiermasz?]; Jan Nowaczek; Józef Bębik; Jacek Maziarz; Paweł Kłopot; Maciej Kępka; Maryna (żona Macieja Kępki); Adam Pezyk; Jadwiga Kępianka (zm.); Anna (wdowa po Adamie Sobku?, córka Adama Pezyka)",
        "kwoty_podatki": "—",
        "opis_pozycji": "1) Sprawa Marcina Kiermaszka przeciw Janowi Nowaczkowi o oddanie wołów i rozliczenie po matce. 2) Sprawa Józefa Bębika przeciw Jackowi Maziarzowi i Pawłowi Kłopotowi o zabrane pieniądze i dylację na inkwizycję. 3) Sprawa Macieja Kępki z żoną Maryną przeciw Adamowi Pezykowi o sukcesję po zmarłej Jadwidze Kępiance (pierwszej żonie Adama Pezyka); w tym samym akcie wdowa Anna (córka Adama Pezyka i Jadwigi Kępianki) zrzeka się swojej części spadkowej po matce na rzecz Macieja Kępki.",
        "transkrypcja": (
            "Inter H. Martinum Kiermaszek [Kiermasz?] ct. H. Ioannem Nowaczek...\n"
            "Inter H. Iosephum Bębik ct. H. Hiacinthum Maziarz & Paulum Kłopot...\n"
            "Inter H. Mathiam Kępka et Marynam Consortem eius ct. H. Adamum Pezyk...\n"
            "Et incontinenti stanąwszy Vidua Anna filia Adami Pezyk & olim Hedvigis Kępianka zrzekła się sukcesyi swoiey na rzecz Macieja Kępki..."
        ),
        "uwagi": "Ważny zapis genealogiczny wyjaśniający pokrewieństwo Pezyków i Kępków.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 97,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 44r (pag. 44)",
        "data_rok": "1689",
        "data_szczegolowa": "7 XI 1689 (Feria Secunda post Festum Omnium Sanctorum)",
        "kategoria": "Sprawa Jana Malowskiego z Jakubem Wardęgą o 9 zł; plenipotencja Reginy Dąbrowskiej (wdowy po Tomaszu Dymowskim i Janie Klince) dla ławnika Stanisława Blachego o 18 zł od Agnieszki Karbcowej; sprawa Jana Smoczka z Tomaszem Bębikiem i Janem Wardęgą; sprawa Żyda Feliksa z Janem Bębikiem",
        "osoby_i_podmioty": "Jan Malowski [Makowski?]; Jakub Wardęga; Regina Dąbrowska [Dymowska?]; Tomasz Dymowski (zm., 1. mąż); Jan Klinka (zm., 2. mąż); Stanisław Blachy [Błachy?] (ławnik, plenipotent); Agnieszka Karbcowa [Karbowska?]; Jan Smoczek; Tomasz Bębik [Łazczyk?]; Jan Wardęga; Feliks (żyd); Jan Bębik",
        "kwoty_podatki": "9 zł (Malowski vs Wardęga); 18 zł (dług Agnieszki Karbcowej)",
        "opis_pozycji": "Sesja z 7 XI 1689 r. (poniedziałek po Wszystkich Świętych): 1) Sprawa Jana Malowskiego przeciw Jakubowi Wardędze o 9 zł pożyczki i wyzywanie. 2) Plenipotencja udzielona przez wdowę Reginę (po 1. mężu Tomaszu Dymowskim, 2. mężu Janie Klince) ławnikowi ziemi kraśnickiej Stanisławowi Blachemu do dochodzenia 18 zł długu od Agnieszki Karbcowej, pisarki lwowskiej [lubelskiej?]. 3) Sprawa Jana Smoczka przeciw Tomaszowi Bębikowi i Janowi Wardędze o skopanie koniem i szkodę. 4) Sprawa Żyda Feliksa przeciw Janowi Bębikowi o napaść nocną i wybicie okien kamieniami.",
        "transkrypcja": (
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Secunda post Festum Omnium Sanctorum 1689 [7 XI 1689].\n"
            "Inter H. Ioannem Malowski [Makowski?] Actorem ct. H. Iacobum Wardęga... o zł 9...\n"
            "Plenipotentia Stawetnemu Stanisławowi Blachemu.\n"
            "Wdowa Regina niegdyś sławetnego Tomasza Dymowskiego pierwszego a Jana Klinki drugiego małżeństwa pozostała wdowa... daie plenipotencyą sławetnemu Stanisławowi Blachemu Ławnikowi... na odebranie długu pewnego to iest zł 18 od Agnieszki Karbcowey [Karbowskiej?]...\n"
            "Inter H. Ioannem Smoczek ct. H. Thomam Bębik & Ioannem Wardęga...\n"
            "Inter Infidelem Felix ct. H. Ioannem Bębik..."
        ),
        "uwagi": "Paginacja 44; w akcie występuje ławnik ziemski/miejski Stanisław Blachy.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 98,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 44v",
        "data_rok": "1689",
        "data_szczegolowa": "7 XI 1689",
        "kategoria": "Głośny proces pracowitego Stanisława Latasa ze wsi Wilkołaza przeciw Janowi Sernikowi o kradzież 285 zł ze skrzyni przez byłego parobka",
        "osoby_i_podmioty": "Stanisław Latas (ze wsi Wilkołaza); Jan Sernik [Serwinek?] (były parobek z Wilkołaza); ks. Stanisław Kazimierz Baranowski (administrator dóbr wilkołaskich?); Andrzej Łataski [Latas?] (wójt wilkołaski?)",
        "kwoty_podatki": "285 zł (skradzione ze skrzyni)",
        "opis_pozycji": "Obszerny protokół procesu między pracowitym Stanisławem Latasem ze wsi Wilkołaza a jego byłym parobkiem Janem Sernikiem [Serwinkiem?], oskarżonym o wyłamanie skrzyni i kradzież 285 zł w Wilkołazie. W aktach powołano się na wyrok administratora dóbr wilkołaskich ks. Stanisława Kazimierza Baranowskiego. Pozwany Jan Sernik nie przyznał się do kradzieży (zeznając, że przed wójtem Łataskim zeznał pod przymusem), wobec czego sąd miejski w Kraśniku nakazuje mu przysięgę oczyszczającą na krucyfiks z dwiema osobami współprzysiężnymi.",
        "transkrypcja": (
            "Inter Laboriosum Stanislaum Latas de Villa Wilkołaz ct. Ioannem Sernik [Serwinek?] Famulum eius de Villa Wilkołaz Inculpatum.\n"
            "Z Remissy Imci Pana Stanisława Kazimierza Baranowskiego Administratora Dóbr Wilkołaskich... między Stanisławem Latasem a Janem Sernikiem o okradzenie 285 złotych ze skrzyni...\n"
            "Sąd ninieyszy... nakazuie... ażeby do odprzysiężenia niewinności swoiey... z dwiema godnymi ludźmi na Krucyfiks przysiągł..."
        ),
        "uwagi": "Bardzo ciekawa sprawa kryminalna przekazana z jurysdykcji dworskiej wsi Wilkołaza przed sąd miejski kraśnicki.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 99,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 45r (pag. 45)",
        "data_rok": "1689",
        "data_szczegolowa": "14 XI 1689 (Feria Secunda post Festum S. Martini Ep.)",
        "kategoria": "Kontumacja Wojciecha Kuleczki z instancji Żyda Abraama; sprawa Jana Malowskiego z Jakubem Wardęgą o 9 zł; dylacja Wojciecha Kuleczki; sprawa Michała Piotrowskiego z Agnieszką Skarbecką o szkodę w ogrodzie",
        "osoby_i_podmioty": "Wojciech Kuleczka [Kulka?]; Abraam (żyd); Jan Malowski; Jakub Wardęga; Paweł Banaszek; Morawski; Michał Piotrowski; Agnieszka Skarbecka [Skarbnikowa?]",
        "kwoty_podatki": "3 zł (Kuleczka); 9 zł (Malowski vs Wardęga)",
        "opis_pozycji": "1) Kontumacja Wojciecha Kuleczki z instancji Żyda Abraama o 3 zł. 2) Sesja z 14 XI 1689 r. (poniedziałek po św. Marcinie): sprawa Jana Malowskiego przeciw Jakubowi Wardędze o 9 zł długu (nakaz zapłaty w ciągu 2 tygodni). 3) Oświadczenie gotowości Wojciecha Kuleczki. 4) Kontumacja Pawła Banaszka z instancji Morawskiego. 5) Sprawa Michała Piotrowskiego z żoną przeciw Agnieszce Skarbeckiej o szkodę uczynioną przez świnie w ogrodzie (dylacja na świadków).",
        "transkrypcja": (
            "H. Albertus Kuleczka [Kulka?] ex instantia Infidelis Abraam contumax o zł 3...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Secunda post Festum S. Martini Ep[iscop]i 1689 [14 XI 1689].\n"
            "Inter H. Ioannem Malowski ct. H. Iacobum Wardęga... o zł 9... za niedziel dwie zapłacić...\n"
            "Diligentia ex parte H. Alberti Kuleczka...\n"
            "H. Paulus Banaszek ex instantia H. Morawski contumax...\n"
            "Inter H. Michaelem Piotrowski & Consortem eius ct. H. Agnetem Skarbecka..."
        ),
        "uwagi": "Paginacja 45.",
        "link_swa": SWA,
    },
    {
        "nr_skanu": 100,
        "sygnatura_arch": "35/40/0/1/25",
        "pagina": "fol. 45v",
        "data_rok": "1689",
        "data_szczegolowa": "16–18 XI 1689 (post S. Martini – ante Praesentationis BMV)",
        "kategoria": "Protestacja Maryny Krzcińskiej o pobicie w kościele; sprawa Piotra Kępki (w imieniu syna) przeciw Janowi Szymanowiczowi o 18 zł za naukę rzemiosła; sprawa Franciszka Sitarskiego z Jakubem Młynarczykiem; sprawa Żyda Abraama z Wojciechem Kuleczką",
        "osoby_i_podmioty": "Maryna Krzcińska [Kraszyńska?]; Tomasz Kraszyński (zm.); Piotr Kępka; syn Piotra Kępki; Jan Szymanowicz (mistrz rzemieślniczy); Franciszek Sitarski (C. R. C.); Jakub Młynarczyk; Abraam (żyd); Wojciech Kuleczka",
        "kwoty_podatki": "18 zł (za naukę rzemiosła); 1 zł 10 gr (Kuleczka)",
        "opis_pozycji": "1) Sesja z 16 XI 1689 r. (środa po św. Marcinie): protestacja Maryny Krzcińskiej (wdowy po śp. Tomaszu Kraszyńskim) o pobicie na progu domu i obdukcja ran. 2) Sesja z 18 XI 1689 r. (piątek przed Ofiarowaniem NMP): sprawa Piotra Kępki w imieniu syna przeciw majstrowi Janowi Szymanowiczowi o niedopełnienie umowy nauki rzemiosła i rozliczenie 18 zł (sąd zasądza spłatę 18 zł w ciągu dwóch tygodni). 3) Sprawa rajcy Franciszka Sitarskiego przeciw Jakubowi Młynarczykowi o zniewagę słowną. 4) Sprawa Żyda Abraama przeciw Wojciechowi Kuleczce o 1 zł 10 gr długu.",
        "transkrypcja": (
            "Actum Crasnicii coram Iudicio Aduocatali Feria Quarta post Festum S. Martini Ep[iscop]i 1689 [16 XI 1689].\n"
            "Protestatio H. Marynae Krzcińska [Kraszyńska?]...\n"
            "Actum Crasnicii coram Iudicio Aduocatali et Scabinali Feria Sexta ante Festum Presentationis Beatae Virginis Mariae 1689 [18 XI 1689].\n"
            "Inter H. Petrum Kępka Actorem no[min]e Filii sui ct. F. Ioannem Szymanowicz.\n"
            "Skarżył się aktor imieniem syna swego że u niego terminował... o zł 18... Sąd nakazuie oddać zł 18...\n"
            "Inter H. Franciscum Sitarski C. R. C. ct. Iacobum Młynarczyk...\n"
            "Inter Infidelem Abraam... ct. H. Albertum Kuleczka... o zł 1 gr 10..."
        ),
        "uwagi": "Ostatni skan Partii 4 J25; cenna wzmianka o nauce rzemiosła (terminowaniu).",
        "link_swa": SWA,
    },
]

assert len(new_scans) == 25, f"Oczekiwano 25 skanów, jest {len(new_scans)}"
assert [s["nr_skanu"] for s in new_scans] == list(range(76, 101))

data.extend(new_scans)
assert len(data) == 100, f"Oczekiwano 100 skanów, jest {len(data)}"

with open("main_data_j25_part4.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("Zapisano main_data_j25_part4.json:", len(data), "skanów.")
