#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 3 Jednostki 32 (skany 51-75 z 306, pag. 23v-35v, rok 1746).
Łączy rekordy Partii 1-2 (#1-#50) z nowymi rekordami (#51-#75) do main_data_j32_part3.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990281"

with open("/home/ubuntu/workspace/Gen/main_data_j32_part2.json", "r", encoding="utf-8") as f:
    part2 = json.load(f)

records_part3 = [
    {
        "nr_skanu": "51",
        "pagina": "pag. 23v",
        "data_rok": "1746 (wzm. 1745)",
        "osoby_i_podmioty": (
            "Szachna Moskowicz (Starozakonny, aktor); Antoni Maliszowski [Malikowski?] (Uczciwy, pozwany); Franciszek Potokowicz (pozwany); "
            "Saul Wigdorowicz (Starozakonny) z synem Józefem; Szymon Eliaszowicz (Starozakonny); Berek Abramowicz (Starozakonny); "
            "Mosko Lewkowicz (Starozakonny, instancyonujący); Wawrzyniec Wróbel (Uczciwy, 1mus Testis); Dawid Herszkowicz (kramarz kraśnicki, wzm.); Wulf Berkowicz (wzm.); "
            "Wojciech Koza (Uczciwy, aktor); Stanisław Wójcik (Uczciwy, pozwany)"
        ),
        "kategoria": "Dokończenie dekretu Szachny Moskowicza / Kwitacja Saula Wigdorowicza, Eliaszowicza i Berka Abramowicza / Inkwizycja Mośka Lewkowicza / Spór Kozy vs Wójcik",
        "opis_sprawy": (
            "1) Dokończenie dekretu Szachny Moskowicza vs Antoni Maliszowski i Franciszek Potokowicz (pozwani mają iść do więzienia do czasu zapłaty 19 zł). "
            "2) Kwitacja wzajemna Starozakonnych Saula Wigdorowicza z synem Józefem, Szymona Eliaszowicza i Berka Abramowicza ze wszelkich pretensji z roku przeszłego `1745` sądzonych w sądach komisarskich Zamku Zamoyskiego (`Feria Secunda ante Festum S. Agnetis 1746`, z podpisami hebrajskimi). "
            "3) Inkwizycja z instancji Starozakonnego Mośka Lewkowicza (`Feria Quarta ante Festum SS. Fabiani et Sebastiani 1746`): 1mus Testis Wawrzyniec Wróbel zeznał, że jego syn wywiózł Dawida Herszkowicza kramarza kraśnickiego z Wulfem Berkowiczem w drogę z poniedziałku na wtorek. "
            "4) Sprawa Uczciwego Wojciecha Kozy przeciw Uczciwemu Stanisławowi Wójcikowi o zasianie ośmiorga stajek na polu (dokończenie na #52)."
        ),
        "kwoty_i_podatki": "19 zł (Szachna Moskowicz)",
        "transkrypcja": (
            "23v\n"
            "by Pozwani poszli na więzienie z którego niewynidą poko się niezaręczą iako złote 19 oddane będą, za prowizyą zaś co sami obiecali trzewiki porobić y na to ma rękomia być iako oraz y z pieniędzmi oddane będą także y koszta prawne Aktorowi aby Pozwani wrócili.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda ante Festum Sanctae Agnetis Virginis et Martyris Proxima Anno Dni 1746\n"
            "Przed tymże Urzędem personaliter stanąwszy Starozakonni Saul Wigdorowicz z Józefem synem swoim Szymon Eliaszowicz y Berek Abramowicz obywatel kraśnicki to pomienieni o swe pretensye do siebie maiące które się stanowiły tak w Łaźni iako też y w Domu mieli Prawo w Sądach Kommissarskich Zamku Zamoyskiego w Roku Przeszłym teraz tedy wszystkie pretensye między sobą zakończywszy z których pretensyi kwituią się wiecznemi czasy iako iuż żaden do żadnego niema nic. Która kwitacya ma mieć taki walor iakoby była w Sądach Kommissarskich Zamku Zamoyskiego roborowana a inquantum by który z nich chciał napotym wyjść ze samych pretensyach Prawo wszczynać w żadnym Sądzie niema mieć żadnego waloru ani żadney mocy na co dla lepszey wagi tey kwitacyi rękami swemi podpisali się [podpisy hebrajskie]\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Festum Sanctorum Fabiani et Sebastiani Proxima Anno Dni 1746\n"
            "Na Instancyą Starozakonnego Mośka Lewkowicza wysłuchana iest Inkwizycya którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis Uczciwy Wawrzyniec Wróbel sub conscientia zeznał że moy syn wywiózł saniami z poniedziałku na wtorek w nocy w Łukawie Borowickim za wnyczyny swoy kramnicz złożył go tenże świadek zeznał że sąsiad Dawid Herszkowicz kramarz kraśnicki z Józefem [synem jego?]... w dzień wtorkowy z tymże Wulfem Berkowiczem w tęż samę drogę.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Wojciechem Kozą Aktorem a Pozwanym Uczciwym Stanisławem Wójcikiem oto ratione zasiania ośmiorga stajek na gruncie kaplanowskim którey Aktor w łokciowej possessyi trzymał y... powinien odbywać na których to stajkach Pozwany..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "52",
        "pagina": "pag. 24",
        "data_rok": "1746",
        "osoby_i_podmioty": (
            "Wojciech Koza (aktor); Stanisław Wójcik (pozwany); "
            "Nawtolin Leyzorowicz (Starozakonny, aktor); Kazimierz Młynarski (Uczciwy, pozwany); "
            "Francia Oszyina Moskowiczowa (Starozakonna, obywatelka kraśnicka, manifestantka); Kauffman (Niewierny, arendarz ze wsi Zelin); Imć Pan Rarański (dzierżawca dóbr); Imć Pan Wojewoda Wołyński (wzm.); Mosko (Niewierny, arendarz krasnostawski); Leybuś Moskowicz (brat Francyi, wzm.); Wulf Berkowicz (kupiec kraśnicki, świadek); Juda Lwowicz (kupiec kraśnicki, świadek); Jakub Leyzorowicz (kupiec kraśnicki, świadek)"
        ),
        "kategoria": "Dekret Kozy vs Wójcik / Dekret Nawtolina Leyzorowicza vs Kazimierz Młynarski (24 zł) / Manifestacja Francyi Moskowiczowej o wymuszenie skryptu",
        "opis_sprawy": (
            "1) Dokończenie dekretu Wojciecha Kozy vs Stanisław Wójcik (pozwany skopał 6 stajek, ma dać aktorowi 3 zł w poniedziałek, a zagon ma zostać przy pozwanym). "
            "2) Dekret w sprawie Starozakonnego Nawtolina Leyzorowicza przeciw Uczciwemu Kazimierzowi Młynarskiemu o `18 zł` długu, `4 zł` prowizji i `2 zł` za myto, razem `24 zł` (więzienie do zapłaty lub zaręczenia). "
            "3) Manifestacja Starozakonnej Francyi Oszyiny Moskowiczowej obywatelki kraśnickiej przeciw arendarzom Kauffmanowi ze wsi Zelin (dóbr Imć Pana Rarańskiego i Wojewody Wołyńskiego) i Mośkowi krasnostawskiemu o wymuszenie w drodze skryptu za długi jej brata Leybusia Moskowicza mieszkającego w Podgórzu (świadkowie kupcy kraśniccy: Wulf Berkowicz, Juda Lwowicz i Jakub Leyzorowicz)."
        ),
        "kwoty_i_podatki": "3 zł (Koza vs Wójcik); 24 zł (18 + 4 + 2 zł, Nawtolin vs Młynarski); kilkaset złotych (dług Leybusia Moskowicza)",
        "transkrypcja": (
            "24.\n"
            "siał trzy lata a Aktorowi przez te trzy lata nic niepłacił. Pozwany zaś powiada że skopał staiek sześcioro na co świadectwo stawił iako kopał Sąd tedy między stronami sprawy wyrozumiawszy nakazuie aby Pozwany dał Aktorowi złotych trzy w poniedziałek przyszły a co zaś na roli to Sąd wytrąca co Pozwany skopał.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Starozakonnym Nawtolinem Leyzorowiczem Aktorem a Pozwanym Uczciwym Kazimierzem Młynarskim oto ratione długu złotych ośmnaście item za prowizyą złotych cztery y za myto zło: dwa co uczyni zło: dwadzieścia cztery Pozwany na te zło: 18 nieprzyznaie tylko zło: 14 Sąd między stronami sprawy wyrozumiawszy ponieważ Pozwany iuż dawno ten dług winien y od złotych czterech przez ten czas narosło prowizyi in vim tey prowizyi Sąd nakazuie aby Pozwany oddał Aktorowi zło: 24 które przeczytaniu Dekretu ma pozwany iść na więzienie z którego niewynidzie aż się zaręczy iako te zło: 24 odda y na ten czas.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Starozakonna Francia Oszyina Moskowiczowa Obywatelka kraśnicka solennie manifestowała się przeciw Niewiernemu Kauffmanowi Arendarzowi ze Wsi Zelin W. Imci Pana Rarańskiego Dzierżawcy Dóbr W. Imci Pana Wojewody Wołyńskiego oraz y przeciw Niewiernemu Mośkowi Arendarzowi krasnostawskiemu którzy to pomienieni Arendarze w oczy Manifestantce powiedzieli że lubo w krasnymstawie Aresztu niechcę przyjść na ciebie ale my w drodze gdzie kolwiek twóy towar zabierzemy za Brata twego Leybusia Moskowicza który winien W. Imci Panu Rarańskiemu kilka set złotych. Taż Manifestantka obawiając się aby iey towar zabrany niebył iako ciż Arendarze grozili się zabrać, dała na siebie skrypt przymuszony, a nim ieszcze dała ten skrypt oświadczyła sobie kupcami kraśnickiemi którzy kupcy w Urzędzie naszym zeznali iako iest rzecz prawdziwa y żeśmy sądzie gdy będzie tego potrzeba powinni będziemy iak nam Sąd nakaże zeznać. Ciż kupcy imieniem y przezwiskiem nazywani Wulf Berkowicz Juda Lwowicz y Jakub Leyzorowicz. Taż Manifestantka iterum atque iterum manifestuie się iż ona lat ośm mieszkała w Kraśniku a Brat iey pomieniony Leybuś Moskowicz dopiero trzeci rok się wyprowadził w Podgórze ani o tym długu wiedziała ani za Brata swego pisała gdyż z nim żadnego handlu nieprowadziła."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "53",
        "pagina": "pag. 24v",
        "data_rok": "1746",
        "osoby_i_podmioty": (
            "Jan Szubartowski (Uczciwy, protestant); Grzegorz Jazdzyk (Uczciwy, obwiniony); Maciek (wzm.); "
            "Stanisław Wolak (Uczciwy, protestant); Wawrzyniec Les [Lisiak?] (protestant); Wojciech Tokarczyk (protestant); Maciej Łapka (protestant); Jakub Bielecki (protestant); Jan Szubartowski (obwiniony); Maciej Fruga (obwiniony); "
            "Wojciechowa Jazdzykowa Wdowa (Uczciwa, manifestantka); Józef Czapliński (obwiniony); Grzegorz Jazdzyk (wzm.)"
        ),
        "kategoria": "Protestacja Szubartowskiego vs Jazdzyk / Protestacja przedmieszczan o zaaresztowanie ślubu w kościele przez Szubartowskiego i Frugę",
        "opis_sprawy": (
            "1) Protestacja Uczciwego Jana Szubartowskiego przeciw Uczciwemu Grzegorzowi Jazdzykowi o wyzywanie na moście przy ludziach od złodziei kiełbas (`Feria Secunda ante Festum Conversionis S. Pauli 1746`). "
            "2) Zbiorowa protestacja Uczciwych przedmieszczan (Stanisława Wolaka, Wawrzyńca Lesia?, Wojciecha Tokarczyka, Macieja Łapki i Jakuba Bieleckiego) przeciw Janowi Szubartowskiemu i Maciejowi Frudze o złośliwe zaaresztowanie ślubu państwa młodych w kościele, wskutek czego zaproszeni goście siedzieli do ciemnej nocy i rozeszli się bez ślubu. "
            "3) Manifestacja Uczciwej Wojciechowej Jazdzykowej wdowy przeciw Józefowi Czaplińskiemu o zlekceważenie ślubu i straty na weselu."
        ),
        "kwoty_i_podatki": "Koszty weselne (goście rozeszli się bez ślubu)",
        "transkrypcja": (
            "24v\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda ante Festum Conversionis Sancti Pauli Apostoli Proxima Anno Dni 1746\n"
            "Przed Urzędem y Aktami ninieyszemi przysięgłemi kraśnickiemi osobiście stanąwszy Uczciwy Jan Szubartowski solennie z wielkim żalem protestował się przeciw Uczciwemu Grzegorzowi Jazdzykowi który protestantowi na moście przy ludziach zadał złodzieystwo mówiąc przy ludziach: a Maćkiem pokradliście za piecem kiełbasy dzisiey ieściecie Panami a iutro będziecie pastuchami y to nie li was przyimę na co protestant ma świadectwo.\n"
            "Sub Eodem Actu\n"
            "Przed Urzędem y Aktami ninieyszemi przysięgłemi kraśnickiemi solennie stanąwszy Uczciwi Stanisław Wolak, Wawrzyniec Les, Wojciech Tokarczyk Maciey Łapka Jakub Bielecki solennie się z wielkim żalem protestowali przeciw Uczciwemu Janowi Szubartowskiemu y Macieiowi Frudze iż protestanci będąc zaproszeni na akt weselny iako przyszedłszy do kościoła z Państwem młodym ciż pomienieni ślub zaaresztowali y protestanci siedzący w kościele do ciemney nocy ślubu niedano y musieli się porozchodzić o co się protestanci iterum atque iterum protestuią się że się niewinnie trudzili y do konfuzyi przyszli takoy do straty.\n"
            "Sub Eodem Actu\n"
            "Przed Urzędem osobiście stanąwszy Uczciwa Wojciechowa Jazdzykowa Wdowa z wielkim żalem manifestowała się przeciw Józefowi Czaplińskiemu iż on przyszedł w dzień młodziankowy w dom Manifestantki do którego rzekł Grzegorz Jazdzyk rzekł że się nie godzi w to święto chodzić a Czapliński odpowiedział że ia... idę przyszedłem, nierozmówiwszy się z Manifestantką ani z córką iey aby się miał z nią żenić, teraz innemu słowo dał matka tak y córka doszły y do kościoła poszedłszy do ślubu tenże Czapliński ślub zaaresztował y do kosztu iakiego Manifestantkę przyprowadził kiedy ludzi zaprosiwszy y dla nich nagotowano do iedzenia to wszystko popsowało się gdyż się lud porozchodził ani ludzie dwa razy schodzili się na to..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "54",
        "pagina": "pag. 25",
        "data_rok": "1746",
        "osoby_i_podmioty": (
            "Maciej Fruga (Uczciwy, manifestant); Mikołaj Biegay (Sławetny, obwiniony); Wojciech Tokarczyk (Uczciwy, obwiniony); Jakub Bielecki (obwiniony); Imć Ksiądz Kaznodzieja (wzm.); "
            "Michał Łysak (pracowity, protestant); Marcin Koza (obwiniony, dziad); "
            "Jona Szafrayna Lewkowiczowa (Niewierna, aktorka); Jędrzej Rzadkowski (Uczciwy, pozwany); "
            "Jan Szubartowski (Uczciwy); Przedmieszczanie (wzm.)"
        ),
        "kategoria": "Kontrmanifestacja Frugi o zaaresztowanie ślubu / Protestacja Michała Łysaka przeciw teściowi Marcinowi Kozie / Dekret Jony Lewkowiczowej vs Rzadkowski / Ugoda Szubartowskiego z przedmieszczanami",
        "opis_sprawy": (
            "1) Kontrmanifestacja Uczciwego Macieja Frugi przeciw Sławetnemu Mikołajowi Biegayowi, Uczciwemu Wojciechowi Tokarczykowi i Jakubowi Bieleckiemu o pomówienie go przed Imć Księdzem Kaznodzieją o zaaresztowanie ślubu i pogrzebu (jakoby powiedział księdzu 'dam dwa bite talary żeby to nieczynić'). "
            "2) Protestacja pracowitego Michała Łysaka przeciw ojcu żony swojej Marcinowi Kozie o uderzenie i zrzucenie z pieca wnuka chorego. "
            "3) Dekret w sprawie Niewiernej Jony Szafrayny Lewkowiczowej przeciw Uczciwemu Jędrzejowi Rzadkowskiemu o `10 zł` za ćwierć pszenicy ze słodu (`Feria Quarta post Festum Conversionis S. Pauli 1746` — pozwany skazany na 2 grzywny aktorowi, 2 grzywny sądowi, więzienie i przeprosiny). "
            "4) Początek ugody między Janem Szubartowskim a przedmieszczanami w sprawie ślubu (dokończenie na #55)."
        ),
        "kwoty_i_podatki": "2 bite talary (rzekoma oferta); 10 zł (Jona Lewkowiczowa vs Rzadkowski) + 2 grzywny + 2 grzywny",
        "transkrypcja": (
            "25.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Maciey Fruga solennie manifestował przeciw Sławetnemu Mikołaiowi Biegaiowi y przeciw Uczciwemu Wojciechowi Tokarczykowi y Jakubowi Bieleckiemu iż ci pomienieni powiedzieli na Manifestanta iako we wszystkim informuie Imć Księdza Kaznodzieię że bez Manifestanta niebędzie ani ślubu ani pogrzebu iako Manifestant mówił do Imć Księdza kaznodzieie że co to WM Pan czynisz dwa bite talary to by to nieczynić ieno ich brać z czego się Manifestant wymawia że się do tych słów nieczuie.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy pracowity Michał Łysak protestował się y swoie razy pokazał któremu Ociec Żony iego Marcin Koza pozadawał policzek zdrapany y nos stłuczony iako y zdrapany których drapów było kilkanaście y o to się protestant protestował że pomieniony Marcin Koza wnuka swego poniewierał na piecu w niełasce leżącego.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta post Festum Conversionis Sancti Pauli Proxima Anno Dni 1746\n"
            "W sprawie y Akcyi między Niewierną Joną Szafrayną Lewkowiczową Aktorką a Pozwanym Uczciwym Jędrzeiem Rzadkowskim oto ratione uczynienia Aktorce zniewagi z wozów y koszta niepotrzebnego ze tam się namagając z płacą słowami kępińskiej Aktorka iako y dał był złotych dziesięć zadatku na tęż ćwierć potym szkodę za przedażą na Aktorkę y... te zło: 10 odebrał a do tego według powieści Aktorki że iak mu kazał te zło: 10 od niey odebrać a to się na żadnego biegunka niepokazało aby iey miał mówić albo kazać te zło: 10 odbierać. Sąd między stronami sprawy wyrozumiawszy nakazuie Pozwanemu aby Aktorce dał za wóz... ią y koszt grzywien dwie y Sądowi grzywien dwie więzienia dzień y czapkę naprawić aby kazał Pozwany także Aktorkę przeprosił.\n"
            "Sub Eodem Actu\n"
            "Między Uczciwym Janem Szubartowskim y Uczciwemi Przedmieszczanami... stała się była..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "55",
        "pagina": "pag. 25v",
        "data_rok": "1746",
        "osoby_i_podmioty": (
            "Jan Szubartowski (młynarz); Przedmieszczanie (wzm.); "
            "Berek Markowicz (Starozakonny, manifestant); Maciej Fruga (Uczciwy, obwiniony); "
            "Szymon Kostka (sąsiad); Stanisław Kilianek (Uczciwy, zbywca) z Maryanną małżonką; Jędrzej Rzadkowski (Uczciwy, nabywca) z Jadwigą małżonką; "
            "Franciszek Potokowicz (Burmistrz); Mikołaj Okoń (ławnik); Andrzej Sadłowski (Pisarz); Wojciech Płaza (sługa miejski)"
        ),
        "kategoria": "Ugoda Szubartowskiego pod wadium 10 grzywien / Manifestacja Berka Markowicza vs Fruga / Intromisja Rzadkowskiego na Rokicinę (26 zł)",
        "opis_sprawy": (
            "1) Dokończenie ugody między Janem Szubartowskim a przedmieszczanami w sprawie zaaresztowania ślubu: wzajemne **wadium 10 grzywien** (połowa stronie, połowa sądowi) i tydzień więzienia za wznawianie sporu. "
            "2) Manifestacja Starozakonnego Berka Markowicza przeciw Uczciwemu Maciejowi Frudze o wyzwiska przy upominaniu się o dług ('niech mi weźmie co chce kiedy mnie w niwecz obrócił'). "
            "3) Intromisja Uczciwego Jędrzeja Rzadkowskiego i Jadwigi małżonki na sznur roli na *Rokicinie* (między miedzami Szymona Kostki i drugiego sznura Stanisława Kilianka), kupiony za `26 zł` od Stanisława Kilianka i Maryanny małżonki (`Feria Quinta post Festum Conversionis S. Pauli 1746`, przy burmistrzu F. Potokowiczu, ławniku M. Okoniu, pisarzu A. Sadłowskim i słudze W. Płazie)."
        ),
        "kwoty_i_podatki": "Wadium 10 grzywien (Szubartowski i przedmieszczanie); 26 zł (sznur roli na Rokicinie)",
        "transkrypcja": (
            "25v\n"
            "...o zaaresztowanie ślubu o tęż tedy zaaresztowanie przez przyjaciół dobrowolną zgodę uczynili z którey ugody Obiedwie Strony kontenty. Jednak obawiając się strony aby napotym strona stronie niewymawiała tedy zakładaią między sobą Vadium że inquantum by którykolwiek lub z Przedmieszczan lub Jan Szubartowski wymawiali sobie cokolwiek aby się tyczyło tey sprawy takowy ma dać grzywien dziesięć które się maią dostać połowę stronie drugą połowę sądowi y więzienia tydzień siedzieć.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Starozakonny Berek Markowicz solennie się manifestował przeciw Uczciwemu Macieiowi Frudze który będąc Manifestantowi winien któremu się Manifestant upominaiąc o dług zamiast długu oddania takowe słowa powiedział że niech mi weźmie co chce kiedy mnie w niwecz obrócił żonę swoię niemężczyznę tylko weźmę kupę y skarbową będę szukał takowey baby żeby zeznała... na które słowa Manifestant ma świadectwo.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quinta post Festum Conversionis Sancti Pauli Apostoli Proxima Anno Dni 1746\n"
            "Intromissya na sznur na Rokicinie między miedzami z iedney strony sznura Szymona Kostki z drugiey strony drugiego sznura Stanisława Kilianka któren z Maryanną małżonką swoią Uczciwemu Jędrzeiowi Rzadkowskiemu y Jadwidze małżonce iego y sukcessorom ich za summę złotych dwadzieścia sześć przedali dali darowali y wiecznemi czasy zrezygnowali na którey Intromissyi byli Sławetni Mężowie Franciszek Potokowicz Burmistrz Mikołay Okoń Ławnik Andrzej Sadłowski Pisarz którzy według Prawa Maydeburskiego po trzy kroć obwoławszy przez Opatrznego Wojciecha Płazę Sługę Mieyskiego pod zieloną rózgą oddali.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Conversionis Sancti Pauli Apostoli Proxima Anno Dni 1746"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "56",
        "pagina": "pag. 26",
        "data_rok": "1746 (wzm. 1729)",
        "osoby_i_podmioty": (
            "Jędrzej Rzadkowski (Uczciwy, aktor); Augustyn Piotrowczyk (Uczciwy, pozwany); "
            "Jona Szafrayna Lewkowiczowa (Niewierna, obywatelka kraśnicka, aktorka); Marcin Kępa (zaciągający dług w 1729 r.)"
        ),
        "kategoria": "Dekret Rzadkowskiego vs Piotrowczyk o dług Żydówce / Dekret Jony Lewkowiczowej vs Piotrowczyk o dług Marcina Kępy z 1729 r. (30 zł)",
        "opis_sprawy": (
            "1) Dekret w sprawie Uczciwego Jędrzeja Rzadkowskiego przeciw Uczciwemu Augustynowi Piotrowczykowi o koszty sądowe poniesione wobec Żydówki Jony (ponieważ Rzadkowski trzymał pole z woli dobrej pozwanego, sąd nakazał pozwanemu przyczynić się do kosztów i poczekać na ugorze na staju roli). "
            "2) Sprawa Niewiernej Jony Szafrayny Lewkowiczowej obywatelki kraśnickiej przeciw Uczciwemu Augustynowi Piotrowczykowi przedmieszczaninowi kraśnickiemu o `30 zł` długu z karty z `1729 r.` zaciągniętego przez Marcina Kępę (szwagra Piotrowczyka, który odszedł z Kraśnika z dziećmi, zostawiając półtory ćwierci roli w wianie); sąd nakazał Piotrowczykowi spłacić `30 zł` w 3 ratach po `10 zł` (dokończenie na #57)."
        ),
        "kwoty_i_podatki": "30 zł (dług Marcina Kępy z 1729 r. w 3 ratach po 10 zł)",
        "transkrypcja": (
            "26.\n"
            "W sprawie y Akcyi między Uczciwym Jędrzeiem Rzadkowskim Aktorem a Pozwanym Uczciwym Augustynem Piotrowczykiem oto ratione kosztów które wydał Aktor tak Żydówce Jonie iako też y na Sąd do których kosztów powiada Aktor że mnie przyprowadził Pozwany. Sąd między stronami sprawy wyrozumiawszy nakazuie Pozwanemu ażeby na ten koszt był przykładem Aktorowi a ponieważ Aktor pole trzyma z woli dobrey Pozwanego y ma zapisane trzymanie na dwa roki któren to pozwany płacić będzie Żydówce Jonie dług tedy uważaiąc na to Sąd że przykładać się Aktorowi Pozwanemu y dług płacić a pole kto inny trzyma y płacze iednak na ten koszt pomienionemu Aktorowi nieprzeszkadza tylko Bog doczekawszy na ugor ma paść na tymże polu staie roli z którego pola niepowinien mu opazić czynszu dać.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Niewierną Joną Szafrayną Lewkowiczową Obywatelką kraśnicką Aktorką sprawy a Pozwanym Uczciwym Augustynem Piotrowczykiem Przedmieszczaninem kraśnickim oto ratione długu złotych trzydziestu którey sumy zaciągnął u Aktorki w Roku 1729 Uczciwy Marcin Kępa iako tego dokumenta karty na siebie dane Aktorce świadczą taż Aktorka przed Sądem nieraz zeznawała iako na tę kartę nic a nic ani kapitału ani prowizyi od pomienionego Marcina Kępy Aktorka niewzięła y w każdym Sądzie Aktorka sprawiedliwie deklaruie iako na ten dług nic niebrała. A że zaś pomieniony Marcin Kępa z Kraśnika poszedł y z dziećmi swoiemi y półtory ćwierci roli zostało którey grunt dostał się temuż Marcinowi Kępie w wianie do których to półtory ćwierci Pozwany a szwagier Marcina Kępy ma interess na które ma dokumenta Urzędne zaczym przy tymże interessie Urzędnym iako od nieboszczyka Oyca żony tego Marcina to pole dane iest za urzędnym pozwoleniem do powrotu Marcina Kępy lub iego sukcessorów trzyma aby podatki y wszelkie powinności nieginęły. A ponieważ tenże Pozwany interessuie się do tegoż gruntu Sąd tedy wyrozumiawszy sprawy Pozwanemu nakazuie ażeby ten dług złotych trzydzieści Aktorce trzema ratami po złotych..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "57",
        "pagina": "pag. 26v",
        "data_rok": "1746 (wzm. 1729, 1737)",
        "osoby_i_podmioty": (
            "Jona Szafrayna Lewkowiczowa (aktorka); Augustyn Piotrowczyk (pozwany); Marcin Kępa (wzm. 1729); "
            "Stanisław Piotrowczyk (Uczciwy); Dawid Michałowicz (Niewierny); "
            "Jan Ćwik (Uczciwy, obdukcja) z synem; "
            "Mikołaj Biegay (Sławetny, taksator); Marcin Janicki [Janczorek?] (taksator); Kazimierz Łysak (taksator); Szymon Jastrzębek [Jastrząb?] (taksator)"
        ),
        "kategoria": "Dekret Jony Lewkowiczowej (c.d.) / Wadium Piotrowczyka z Dawidem Michałowiczem / Obdukcja Jana Ćwika / Taksa półtory ćwierci Olechowskiej (75 zł)",
        "opis_sprawy": (
            "1) Dokończenie dekretu Jony Lewkowiczowej vs Augustyn Piotrowczyk (raty po `10 zł` na św. Jana Chrzciciela i św. Michała, oraz pokwitowanie z odbioru pierwszych `10 zł`). "
            "2) Zapis wzajemnego **wadium 6 grzywien** między Uczciwym Stanisławem Piotrowczykiem a Niewiernym Dawidem Michałowiczem (`In Vigilia Purificationis BMV 1746`). "
            "3) Obdukcja Uczciwego Jana Ćwika (zraniona prawa skroń za uchem) oraz jego syna (rany na ręce lewej i plecach, sukmana przecięta w pięciu miejscach). "
            "4) Taksa półtory ćwierci pola *Olechowskich* na przedmieściu na `75 zł` (taksatorzy: Sławetny Mikołaj Biegay, Marcin Janicki, Kazimierz Łysak, Szymon Jastrzębek, `Feria Sexta post Festum Purificationis BMV 1746`) oraz początek procesu Jony Lewkowiczowej vs Augustyn Piotrowczyk o `30 zł` z `1729 r.` (dokończenie na #58)."
        ),
        "kwoty_i_podatki": "10 zł (pierwsza rata); wadium 6 grzywien; taksa półtory ćwierci Olechowskiej: 75 zł",
        "transkrypcja": (
            "26v\n"
            "dziesięć zapłacił pierwszą ratę po przeczytaniu tego Dekretu drugą ratę na Święty Jan Chrzciciel trzecią ratę na Święty Michał którą ratę powinien punktualnie wypłacić, do tychże półtory ćwierci Pozwany ma wziąć Urzędną Intromissyą iako tego gruntu mocen będzie zażywać z swoimi sukcessorami dotąd poko wszystko niebędzie oddane co ma Pozwany na tymże gruncie.\n"
            "Sub Eodem Actu\n"
            "Według tego Dekretu Pozwany Aktorce pomienioney Joni oddał złotych dziesięć których odebrania przy Urzędzie kwituię.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi in Vigilia Purificationis Beatissimae Mariae Virginis Proxima Anno Dni 1746\n"
            "Przed Urzędem osobiście stanąwszy Uczciwy Stanisław Piotrowczyk y Niewierny Dawid Michałowicz maiąc do siebie pretensye w które pretensye zgodę między niemi uczyniono na którą strony przystały iako zaś napotym o tęż samę pretensyą ieden drugiemu upominać się niebędzie tedy zapisuią dla pewności Vadium między sobą grzywien sześć które per medium parti et judicio dostać się maią.\n"
            "Sub Eodem Actu\n"
            "Obdukcya Uczciwego Jana Ćwika który takowe razy na prawey skroni na głowie za uchem zacięty raz na członek... na prawey stłuczony... syn tegoż Ćwika takowe pokazał razy na lewey ręce rana na członek raz ręka opuchła od łokcia do pięści na łopatce y na boku razów sinich pięć, sukmana iego szablami przecięta w pięciu mieyscach y pas we dwóch mieyscach.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Purificationis Beatissimae Mariae Virginis Proxima Anno 1746\n"
            "Taxa półtora ćwierci Pola Olechowskich na Przedmieściu leżących na którey taxie byli Sławetny Mikołay Biegay Marcin Janicki Kazimierz Łysak Szymon Jastrzębek Ciż szacowali złotych siedmdziesiąt pięć.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Niewierną Joną Szafrayną Lewkowiczową Obywatelką kraśnicką Aktorką sprawy a Pozwanym Uczciwym Augustynem Piotrowczykiem Przedmieszczaninem kraśnickim oto ratione zło: 30 Marcinowi Kępie pożyczanych iako iego karty dwie iedna na drugie druga na... w roku 1729 od tegoż Marcina Kępy dane..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "58",
        "pagina": "pag. 27",
        "data_rok": "1746 (wzm. 1737)",
        "osoby_i_podmioty": (
            "Jona Szafrayna Lewkowiczowa (aktorka); Augustyn Piotrowczyk (pozwany); Marcin Kępa (wzm. 1737) z synem Józefem; Marcin Zdyb (wzm. 1737); "
            "Antoni Petrykowski (Burmistrz); Grzegorz Pilaszkiewicz (Burmistrz); Mikołaj Biegay (Burmistrz); Mikołaj Okoń (Ławnik); Jan Morel (Ławnik); Maciej Latoszowicz (Ławnik); Wojciech Potokowicz (Ławnik); Andrzej Sadłowski (Pisarz); Wojciech Płaza (Sługa Miejski); "
            "Sapsza Lewkowicz (Niewierny, obywatel kraśnicki, protestant); Berko Saulowicz (Niewierny, obywatel zaklikowski, obwiniony); Szlachcic nieznajomy (wzm.); "
            "Wojciech Tokarczyk (Uczciwy, instancyonujący); Antoni Tokarczyk (Uczciwy, świadek); Maciej Łapka (Uczciwy, świadek); Barbara Tokarzowa (nieboszczka, matka Wojciecha); Walenty Tokarczyk (syn Barbary); Szymon Tokarczyk (syn Barbary); Agnieszka (córka najstarsza); Ludwika (wnuczka?)"
        ),
        "kategoria": "Dekret na półtory ćwierci Olechowskiej (123 zł 15 gr) / Napad szlachcica i Żyda zaklikowskiego na Sapszę Lewkowicza / Ostatnia wola Barbary Tokarzowej",
        "opis_sprawy": (
            "1) Dokończenie rozrachunku półtory ćwierci Olechowskiej (Augustyn Piotrowczyk przedstawił regestry z `1737 r.` przy świadectwie żony Marcina Zdyba, wykazując `83 zł 15 gr` i inne długi za kowalstwo i furmanki za Marcina Kępę — razem `123 zł 15 gr`, przewyższające taksę `75 zł`; sąd nakazał mu wypłacić `30 zł` aktorce i nadał intromisję w obecności pełnego magistratu). "
            "2) Protestacja Niewiernego Sapszy Lewkowicza obywatela kraśnickiego przeciw Niewiernemu Berkowi Saulowiczowi z Zaklikowa o zasadzkę z jednym szlachcicem z pistoletami i szablą w choinie na drodze janowskiej, zawiezienie do Zaklikowa i wymuszenie towaru na `500 zł`. "
            "3) Zeznanie Antoniego Tokarczyka i Macieja Łapki (`Feria Secunda post Dominicam Sexagesimam 1746`) o ostatniej woli umierającej Barbary Tokarzowej (matki Wojciecha Tokarczyka): podział gruntów (ćwierci Rybitwowskiej i Tokarzowskiej) między synów Walentego, Szymona i Wojciecha oraz dyspozycja prosiąt dla Agnieszki, Anny i wnuczki."
        ),
        "kwoty_i_podatki": "123 zł 15 gr (długi Kępy na półtory ćwierci za 75 zł); 30 zł (Jonie); 500 zł (wymuszony towar pod Zaklikowem)",
        "transkrypcja": (
            "27.\n"
            "to pomieniony dług Aktorka upomina się Pozwanemu z tey racyi że półtory ćwierci Olechowskiey zażywa które były w posagu dane za żoną M. Kępie od których to półtory ćwierci Marcin Kępa z dziećmi swemi poszedł w świat y po dziś dzień go niemasz. Do tych zaś półtory ćwierci Olechowskich Pozwany ma swoie pretensye iako iego protestacya iest uczyniona y zapisana oraz z świadectwem Małżonki Marcina Zdyba sub Actu Officii Compositi Feria Quinta ante Dominicam Laetare Proxima Anno 1737 z którego świadectwa pokazało się że ukradł Marcin Kępa z synem swoim Józefem żyta korcy 4 ięczmienia ćwierci... tatarki ćwierć iednę a na ten czas żyto korzec był po zło: 19 ięczmień y tatarka po zło: 15 skompensowawszy summę za to zboże uczyni zło: 83 y gr: 15. Okrom tego zboża pokazał Pozwany inne pretensye co mu Marcin Kępa potracit iako to furmankę rową drzewową... kowalskiey roboty kowalskiey zrabney poduszkę zbył pomienione rzeczy Marcin Kępa miał mu dać zło: 40 których nie dał. Sąd między stronami sprawy wyrozumiawszy a lubo te półtory ćwierci według taxy na pomienione pretensye niewystarczaią gdyż tylko otaxowane zło: 75 a wszystkich pretensyi iak Aktorki tak y Pozwanego skomputowawszy zło: 123 y gr: 15 iednak Sąd nakazuie Pozwanemu ażeby Aktorce oddał zło: 30 w tych zaś pretensyach innych długach swoich ma trzymać te półtory ćwierci do tąd poko Pozwanemu summy pomienioney niebędą oddane na które to półtory ćwierci temuż Pozwanemu Sąd oddaie przez Urzędną Intromissyą na którey byli Sławetni Mężowie Antoni Petrykowski Grzegorz Pilaszkiewicz Mikołay Biegay Burmistrze Mikołay Okoń Jan Morel Maciej Latoszowicz Wojciech Potokowicz Ławnicy Andrzej Sadłowski Pisarz którzy według Prawa Maydeburskiego po trzy kroć obwoławszy przez Opatrznego Wojciecha Płazę Sługę Mieyskiego pod zieloną rózgą oddali.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Niewierny Sapsza Lewkowicz Obywatel kraśnicki z wielkim żalem protestował się przeciw Niewiernemu Berkowi Saulowiczowi Obywatelowi zaklikowskiemu który to Berek Saulowicz zastąpiwszy protestantowi iadącemu z jarmarku z Janowa na gruncie janowskim z iednym szlachcicem y z dziesięcią chłopów iako iacy rozboynicy tenże szlachcic wypadł z choiny do protestanta z pistoletami y z szablą dobytą stoy skurwy synu trzeba... się protestant spytał czego chcesz odemnie obwieś się skurwy synu w tym zruciwszy z wozu protestanta y kazał go wziąć chłopom na swoie sanie a na wóz iego wsiadł szlachcic y zawieźli protestanta do Zaklikowa iako złoczyńcę tamże w Zaklikowie co miał pieniędzy utargowanych musiał dać Berkowi y towaru... na zło: 500 okrom gotowych pieniędzy...\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Secunda post Dominicam Sexagesimam Proxima Anno Dni 1746\n"
            "Na Instancyą Uczciwego Wojciecha Tokarczyka Przedmieszczanina kraśnickiego wysłuchane iest zeznanie Uczciwych Antoniego Tokarczyka y Macieia Łapki Przedmieszczan kraśnickich iż sub bona conscientia zeznali będąc iuż prawie na śmiertelney pościeli leżącą nieboszczkę Barbarę Tokarzową matkę pomienionego Wojciecha Tokarczyka która takową dyspozycyą swego dobra uczyniła y komu co legowała to iest gruntami Walentemu synowi starszemu kwaterę pola w półtoru ćwierciach Rybitwowskich drugą..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "59",
        "pagina": "pag. 27v",
        "data_rok": "1746",
        "osoby_i_podmioty": (
            "Barbara Tokarzowa (nieboszczka); Wojciech Tokarczyk (syn najmłodszy); Walenty Tokarczyk; Szymon Tokarczyk; Agnieszka (córka najstarsza); Anna (córka); "
            "Antoni Tokarczyk (świadek); Maciej Łapka (świadek); "
            "Adam Wilczyński (wzm. dług); Szachnowa Żydówka (wzm. dług); Borkowa Markowiczowa (wzm. dług); Czarna Żydówka (wzm. dług); Wojciech Wilczyński (wzm. dług); "
            "Mateusz Rymarczyk (Uczciwy, pozwany); Wałkowa Tokarczykowa Wdowa (pozwana); Szymonowa Tokarczykowa Wdowa (pozwana)"
        ),
        "kategoria": "Testament Barbary Tokarzowej (c.d.) / Konotacja długów i kosztów pogrzebu (40 zł) / Spór sukcesyjny Wojciecha Tokarczyka",
        "opis_sprawy": (
            "1) Dokończenie zeznania o testamencie Barbary Tokarzowej (ćwierć Tokarzowska siedliskowa z pobudynkami dla najmłodszego syna Wojciecha z obowiązkiem spłaty `10 zł` córce najstarszej Agnieszce; rozdział prosiąt; świadkowie Antoni Tokarczyk i Maciej Łapka). "
            "2) Konotacja długów matki zapłaconych przez Wojciecha Tokarczyka: do Bractwa `3 zł`, Adamowi Wilczyńskiemu `8 zł`, Żydówce Szachnowej `26 zł`, Borkowej Markowiczowej `9 zł 23 gr`, Czarnej Żydówce `20 gr`, Wojciechowi Wilczyńskiemu `12 zł`, oraz pogrzeb `40 zł` (i 7 niedziel leżenia matki w chorobie). "
            "3) Sprawa Uczciwego Wojciecha Tokarczyka przeciw Uczciwemu Mateuszowi Rymarczykowi oraz wdowom Wałkowej i Szymonowej Tokarczykowym o sukcesję po nieboszczce Mateuszowej Tokarzowej (dokończenie na #60)."
        ),
        "kwoty_i_podatki": "10 zł (spłata Agnieszce); długi: 3 zł + 8 zł + 26 zł + 9 zł 23 gr + 20 gr + 12 zł + 40 zł pogrzeb + 9 zł choroba",
        "transkrypcja": (
            "27v\n"
            "kwaterę Szymonowi z tegoż gruntu, trzecią kwaterę Annie córce która iest za Stanisławem Myśliwcem, ćwierć Tokarzowską siedliskową Wojciechowi synowi naymłodszemu z pobudynkami wszystkiemi na teyże ćwierci stojącemi z którey to ćwierci tenże Wojciech powinien spłacić złotemi dziesięcią Agnieszce córce naystarszey. Sprzętów zaś gospodarskich ani żadnego bydła niemam tylko dwie psczół y pie[niędzy] złotych dziewiętnaście y groszy dwadzieścia ieden, któremi to pszczołami takową dyspozycyą czynię, naprzód Agnieszce pniaków dwa pszczół, Wróblowi po Szymonie ieden pniak do wzrostu iego aby mu był dochowany, Annie co w da moia była dałam iey iednego dla córki a moiey wnuczki leguię ieden pniak do tamtych trzech to iest ten pniak nazwany Olbiyczak, pniaków zaś pięć zostawuię synowi Wojciechowi aby mnie pochował y długi które są y odezwą się po moiey śmierci aby ich zapłacił na dobrzyze [?] zeznania iakeśmy prawdziwie słyszeli iako pisać nieumieiętni swemi rękami własnemi Znaki Krzyża Świętego kładziemy Antoni Tokarczyk + Maciey Łapka +\n"
            "Sub Eodem Actu\n"
            "Connotacya pieniędzy którą wydał Uczciwy Wojciech Tokarczyk na długi za nieboszczkę Matkę swoię: Do Bractwa Różańca Świętego do Urzędowa długu Braczykowego złotych trzy, Adamowi Wilczyńskiemu długu dawnego temu przysądzonego złotych ośm, Żydówce Szachnowey złotych dwadzieścia sześć, Borkowey Markowiczowey złotych dziewięć y groszy 23, Czarney Żydówce gr 20. Przez niedziel siedm leżąc matka iey ustawnie wyexpensował swego grosza złotych dziewięć, pogrzeb ze wszystkim kosztował złotych czterdzieści, Wojciechowi Wilczyńskiemu złotych dwanaście.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta post Dominicam Sexagesimam Proxima Anno Dni 1746\n"
            "W sprawie y Akcyi między Uczciwym Wojciechem Tokarczykiem Aktorem a Pozwanemi Uczciwym Mateuszem Rymarczykiem Wałkową Tokarczykową Wdową Szymonową Tokarczykową Wdową..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "60",
        "pagina": "pag. 28",
        "data_rok": "1746",
        "osoby_i_podmioty": (
            "Wojciech Tokarczyk (przedmieszczanin, aktor); Mateusz Rymarczyk (pozwany); Maryanna Tokarczykowa (wdowa); Elżbieta Tokarczykowa (wdowa); "
            "Mosiek Dankowicz (Starozakonny, obywatel biłgorajski, manifestant); Wulf Berkowicz (Starozakonny, obywatel kraśnicki, obwiniony); Rabin Kraśnicki (wzm.)"
        ),
        "kategoria": "Dylacja sukcesyjna Tokarczyków / Manifestacja Mośka Dankowicza z Biłgoraja vs Wulf Berkowicz (135 zł) / Komplanacja Tokarczyków",
        "opis_sprawy": (
            "1) Dokończenie dylacji w sprawie sukcesyjnej po nieboszczce Mateuszowej Tokarzowej (wyznaczenie sąsiadów do pomiarkowania gruntów i ugody). "
            "2) Manifestacja Starozakonnego Mośka Dankowicza obywatela biłgorajskiego przeciw Starozakonnemu Wulfowi Berkowiczowi obywatelowi kraśnickiemu o niezapłacenie `135 zł` z membranu (gdy pozwany przed Rabinem i Starszymi uzyskał dekret o podział `54 zł` na dwie części między dłużnikami, a trzecia część przepadła). "
            "3) Początek komplanacji między Uczciwym Wojciechem Tokarczykiem a Mateuszem Rymarczykiem, Maryanną Tokarczykową i Elżbietą Tokarczykową o sukcesję po Barbarze Tokarzowej (`Feria Quinta post Dominicam Sexagesimam 1746`, dokończenie na #61–#62)."
        ),
        "kwoty_i_podatki": "135 zł (membran Mośka Dankowicza z Biłgoraja); 54 zł (decyzja Rabina)",
        "transkrypcja": (
            "28.\n"
            "Sukcessorami po nieboszczce Matyaszowey Tokarzowey oto ratione sukcessyi po teyże nieboszczce Matyaszowey Tokarzowey. A ponieważ pozwane strony biorą sobie na dyllacyą do dalszego czasu Sąd tedy przychylaiąc się do strony na dyllacyą zabieraiącey się daie dyllacyi do Piątku blisko przyszłego aby strony tak Aktorowa iako y Pozwana strony wzięły sobie ludzi których do swego umysłu przybrać sobie zechcą ci tedy ludzie aby między niemi pomiarkowawszy grunta y między niemi pretensye ugodę uczynili którzy to ludzie maią z strony do Sądu przyjść iaką ugodę uczynią między sobą.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem y Aktami ninieyszemi R. y Ł. przysięgłemi kraśnickiemi osobiście stanąwszy Starozakonny Mosiek Dankowicz Obywatel Biłgorayski solennie się z wielkim żalem manifestował przeciw Starozakonnemu Wulfowi Berkowiczowi Obywatelowi Kraśnickiemu iż będący winien tenże Wulf Berkowicz Manifestantowi złotych sto trzydzieści pięć iako tego membran Manifestantowi dany świadczy oddać niechce który to summę miał oddać po Nowym Roku Ninieyszym po który dług zjeżdżając po dwa razy tenże Wulf Berkowicz oddać niechce tylko do kosztów przyprowadza, któren to Wulf Berkowicz od Manifestanta będąc przypozwany do Rabina takową relacyą Manifestantowi uczynił Rabin iż takowa decyzya stanęła u Starszych iż żadnemu kiedy by dług naywiększy był winien był nieprzypadnie dać tylko złotych pięćdziesiąt cztery a y tych niemasz gotowych iak ich potrzeba między dłużnikami szukać dwie części a trzecia część przepadła o co iterum atque iterum Manifestant manifestuie się.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quinta post Dominicam Sexagesimam Proxima Anno Dni 1746\n"
            "Między Uczciwym Wojciechem Tokarczykiem Przedmieszczaninem kraśnickim y między Uczciwemi Mateuszem Rymarczykiem Maryanną Tokarczykową Elżbietą Tokarczykową Sukcessorami..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "61",
        "pagina": "pag. 28v",
        "data_rok": "1746",
        "osoby_i_podmioty": (
            "Wojciech Tokarczyk; Mateusz Rymarczyk (zięć Barbary, mąż Agnieszki); Agnieszka Rymarczykowa; "
            "Antoni Tokarczyk (przedmieszczanin, świadek); Maciej Łapka (przedmieszczanin, świadek); "
            "Walenty Tokarczyk (nieboszczyk) z Maryanną małżonką; Barbara Tokarzowa (nieboszczka)"
        ),
        "kategoria": "Komplanacja spadkowa po Barbarze Tokarzowej (część 1: rozliczenie długów i 48 zł 20 gr)",
        "opis_sprawy": (
            "Ciąg dalszy ugody spadkowej po nieboszczce Barbarze Tokarzowej: na podstawie zeznań Antoniego Tokarczyka i Macieja Łapki stwierdzono, że najmłodszy syn Wojciech Tokarczyk został przy domu i ćwierci siedliskowej, a kwaterę rybitwowską wziął w długu brata Walentego (`24 zł 9 gr`) z zezwoleniem żony Walentego Maryanny. Po śmierci Barbary zostały 5 pniaków pszczół (`40 zł`) oraz `48 zł 20 gr` wydanych przez Wojciecha na chorobę i pogrzeb matki, na co 5 spadkobierców ma złożyć się po `9 zł 22 gr`."
        ),
        "kwoty_i_podatki": "24 zł 9 gr (kwatera Rybitwowska); 40 zł (5 pniaków pszczół); 48 zł 20 gr (koszt choroby i pogrzebu: 5 części po 9 zł 22 gr)",
        "transkrypcja": (
            "28v\n"
            "...po sukcessyi po nieboszczce Barbarze Tokarzowey która za żywota swego lubo na ten czas w słabości zdrowia zostaiąca ale przy zdrowym umyśle będąca wyżey pomienionych sukcessorów swoich gruntem swoim y dobrem iakim miała podzieliła, przy którym uczynieniu podziału byli Uczciwi Antoni Tokarczyk y Maciey Łapka Przedmieszczanie kraśniccy którzy sub bona conscientia to rozporządzenie w Urzędzie Oboygim zeznali. A że zaś Uczciwy Wojciech Tokarczyk naymłodszy syn lubo został się przy chałupie domostwie y pobudynkach y ćwierci siedliskowey ale nieboszczka Matka według zeznania pomienionych Antoniego Tokarczyka y Macieia Łapki kazała spłacić z tey ćwierci siedliskowey kwaterę roli Agnieszce córce naystarszey a z teyże kwatery niespłacał gdyż ma dług tenże Wojciech Tokarczyk u niegdy zmarłego Walentego Brata swego rodzonego o którym długu pomieniona Maryanna żona tegoż Walentego wie y do tych czas tenże dług zeznała którego to Walentego sukcessorom oddała matka kwaterę Rybitwowską którą to kwaterę tenże Wojciech Tokarczyk w swoim długu z pozwoleniem Maryanny Tokarczykowey wziął to iest w złotych dwudziestu czterech gr 9 sz: 1 którą to kwaterę roli Rybitwowskiey in vim spłacenia z kwatery siedliskowey Agnieszce siostrze swoiey puścił Uczciwemu Mateuszowi Rymarczykowi zięciowi teyże Agnieszki. Także po tey nieboszczce Barbarze Tokarczykowey niezostało nic więcey dobra tylko pniaków pięć za które pniaki tenże Wojciech Tokarczyk swoich własnych pieniędzy wydał rachując pniak po zło: ośm złotych czterdzieści. Na długi tedy y na potrzeby matki leżącey w chorobie matki y na pogrzeb według specyfikacyi per extractum wyiętey y przyznaney wydał swoich własnych pieniędzy złotych czterdzieści ośm y groszy 20 na które to złotych czterdzieści ośm y groszy 20 powinni się składać ciż sukcessorowie po złotych dziewięć y groszy 22 iako to Wojciecha Tokarczyka część iedna złotych 9 gr 22, Mate-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "62",
        "pagina": "pag. 29",
        "data_rok": "1746",
        "osoby_i_podmioty": (
            "Mateusz Rymarczyk; Elżbieta Tokarczykowa; Maryanna Tokarczykowa; Anna Flisakowa (żona Stanisława Flisaka); Wojciech Tokarczyk; "
            "Jan Cielej (komplanator); Maciej Łapka (komplanator); Antoni Tokarczyk (komplanator); Maciej Jaraszkiewicz (komplanator)"
        ),
        "kategoria": "Komplanacja spadkowa po Barbarze Tokarzowej (zakończenie i podpisy komplanatorów)",
        "opis_sprawy": (
            "Zakończenie komplanacji spadkowej po Barbarze Tokarzowej: wyliczenie pięciu równych części po `9 zł 22 gr` (Wojciech, Mateusz Rymarczyk, Elżbieta Tokarczykowa, Maryanna Tokarczykowa, Anna żona Stanisława Flisaka). Komplanatorzy (Jan Cielej, Maciej Łapka, Antoni Tokarczyk, Maciej Jaraszkiewicz) postanowili, że kwaterę Rybitwowską ma zatrzymać Wojciech Tokarczyk w swoim długu `24 zł 9 gr`, a pozostałe rodzeństwo ma dopłacić mu po `4 zł 26 gr` (z wyjątkiem Anny, której przypada pniak pszczół po matce). Wszyscy podpisali znakami krzyża."
        ),
        "kwoty_i_podatki": "5 części po 9 zł 22 gr; dopłaty po 4 zł 26 gr dla Wojciecha Tokarczyka",
        "transkrypcja": (
            "29.\n"
            "...usza Rymarczyka druga część zło: dziewięć y gr: 22 trzecia część Elżbiety Tokarczykowey zło: dziewięć gr 22 czwarta część Maryanny Tokarczykowey zło: 9 y gr 22 piąta część Anny która za Stanisławem Flisakiem złotych dziewięć y gr 22. A że zaś o tych długach y o wydatku Wojciecha Tokarczyka pomienione strony siostry y bratowe niewiedząc tedy o naznaczone cząstki od matki upominały się temuż Wojciechowi Tokarczykowi, których to pomienionych sukcessorów przypozwał do Sądu kraśnickiego tedyż Sądzie stanął Dekret dillationis do czasu krótkiego aby sobie strony wzięli ludzi na komplanacyą aby ci ludzie iako wiadomi tychże gruntów wszelką ugodę między niemi uczynili. Ciż tedy ludzie niżey na podpisach wyrażeni takową uczynili ugodę iż tę kwaterę Rybitwowską która była oddana testamentem synowi Walentemu a tę kwaterę w długu odbierał swoiem Wojciech Tokarczyk w złotych 24 y gr 9 item swoiego długu per medium zło: dziewięciu y groszy 26 aby dopłaciła Maryanna Tokarczykowa zło: 4 y gr 26. Taż tedy Tokarczykowa niemaiąca czym płacić tak wielkiego długu a do tego taż kwatera będąc odległa y zarośta więc od tey kwatery czyni recess swoimi y swoich sukcessorów imieniem wiecznemi czasy y do wolney intromissyi do teyże kwatery Wojciecha Tokarczyka przypuszcza, także y inni sukcessorowie maią według teyże ugody tychże komplanatorów maią płacić temuż Wojciechowi Tokarczykowi y oddać po zło: cztery y po groszy 26 które strony dawszy ręce po dwa razy komplanatorom obiecały według ich ugody zadość uczynić także iako się mu kontentować Mateusz Rymarczyk z kwaterą Rybitwowską teraz pniaka temu co Matka nieboszczka naznaczyła Jaby oddane były na co tak strony iako komplanatorowie swoimi rękami iako pisać nieumieiętni Znaki Krzyża Świętego położyli: Jan Cielej + Maciey Łapka + Antoni Tokarczyk + Maciey Jaraszkiewicz + My zaś iako się tą komplanacyą kontentuiemy się także Znaki Krzyża Świętego kładziemy Mateusz Rymarczyk + Maryanna Tokarczykowa + Elżbieta Tokarczykowa + Wojciech Tokarczyk +"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "63",
        "pagina": "pag. 29v",
        "data_rok": "1746",
        "osoby_i_podmioty": (
            "Marcin Rataiec (pracowity ze wsi Wyżnicy, aktor); Jan Szubartowski (Uczciwy, pozwany); Parobek Marcina Ratajca (wzm.); Maciej Latoszowicz (wzm.)"
        ),
        "kategoria": "Wielki proces Marcina Ratajca ze wsi Wyżnicy przeciw Janowi Szubartowskiemu o sukmanę, żyto, wóz i zajeżdżone woły",
        "opis_sprawy": (
            "Obszerny spór pracowitego Marcina Ratajca ze wsi Wyżnicy przeciw Uczciwemu Janowi Szubartowskiemu o liczne wzajemne pretensje: 1) sukmana (`12 zł`) i korzec żyta (`7 zł`), 2) odbite komory i kradzież tatarki, 3) owies i zgubione pęta żelazne (`2 zł 15 gr`) z wozu prowadzonego od Macieja Latoszowicza, gdzie skradziono koło przednie (`4 zł`), 4) wół zamęczony podczas orania (`23 ćwierci` / `3 zł`) oraz młocka zboża (`6 zł`). Zestawienie rachunków i zeznań (dokończenie wyroku na #64)."
        ),
        "kwoty_i_podatki": "12 zł (sukmana) + 7 zł (żyto) = 19 zł; przeciwpretensje: 2 zł 15 gr (pęta), 4 zł (koło), 6 zł (młocka) — razem 29 zł 8 gr",
        "transkrypcja": (
            "29v\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta post Dominicam Sexagesimam Proxima Anno Dni 1746\n"
            "W sprawie y Akcyi między pracowitym Marcinem Rataiem ze wsi Wyżnicy Aktorem a Pozwanym Uczciwym Janem Szubartowskim ratione różnych pretensyi do siebie maiących Aktor pokazał swoich pretensyi do Pozwanego sukmanę y żyta korzec, Pozwany zaś do Aktora pokazał pretensye które się punktami wyrażaią 1mo iż nastawszy Aktor do Pozwanego przywiózł Aktor do niego swoią tatarkę którey to tatarki zginęło Aktorowi półkorca ta tatarka z brodzły zginęła za niey złotych dwa y gr 15. 2do poiechał był Pozwany w drogę złodzieia co go okradł szukać, Aktor odbitu komorę słodkę y nabrał tatarki czego Pozwany mówi że mógł nabrać y wynieść dosyć że się dowiedział o kradzieży bo iednak gdyż się taż sama przyznała że mu pita u Parobka u Marcina Rataia. 3tio wzięto owsa u Pozwanego owsa korzec targiw na ten czas był po złotych trzy tego owsa nie zapłacił gdyż miał mieć pretensye do niego iaką co mu zgubił pęto żelazne za które pozwany sobie pretenduie na mnie tynfów dwa y dwa szóstaki bite co od kołow iego zapłacił szewcowi 4to pożyczył był Pozwany Macieiowi Latoszowiczowi któren wóz iego z Latoszowicza odprowadził parobek y oddał go parobkowi na ten czas służącemu u Pozwanego tenże parobek przez lenistwo niewciągnął wozu do stodoły y ukradziono koło przednie wozowe za to koło złotych cztery. 5to Pozwany siał to mi słodki wrocit które to oranie lemiesz skruszył y w łokcie złożył sąd na dni których dni czyni jedenaście... miał Pozwany na wóz z staiu żyta półczwartey kopy których dał parobkowi kopę iednę... patrzciey kopy kazał pierwey omłócić tedyż omłóciwszy to żyto było go półtora korca, skoro swoie kopę omłócił namłócił kopy korzec ieden y miarek trzy. 7mo Pozwany żalił się że mu dwa woły zbił iednego frykiero aż długie chorągc musiał zdechnąć temu wołowi chorągc wydał zło: za trzy ćwierci drugiego cepami w łeb wyciął aż się bunt przegiął na koniec Inkwizycyi pokazało..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "64",
        "pagina": "pag. 30",
        "data_rok": "1746",
        "osoby_i_podmioty": (
            "Marcin Rataiec (ze wsi Wyżnicy, aktor); Jan Szubartowski (pozwany); "
            "Jędrzej Kępa (Uczciwy, aktor); Józef Godowski (Sławetny, pozwany); Kazimierz Tomkowski (Uczciwy, pozwany); "
            "Tomasz Antoni Ordynat Zamoyski (Wojewoda Lubelski, Płoskirowski i Tarnowski Starosta); "
            "Mordka Oryniowicz (Starozakonny, obywatel kraśnicki, pozwany) z małżonką Scandlą; Imć Ksiądz Andrzej Karpiński (Officyał Chełmski, Proboszcz Szczebrzeski)"
        ),
        "kategoria": "Wyrok Ratajca vs Szubartowski (10 zł 8 gr 1 szel.) / Sprawa Kępy vs Godowski i Tomkowski / Pozew Ordynata Zamoyskiego przeciw Mordce Oryniowiczowi (400 zł)",
        "opis_sprawy": (
            "1) Dokończenie wyroku Marcina Ratajca vs Jan Szubartowski: po zbilansowaniu `19 zł` należności aktora (sukmana `12 zł` + żyto `7 zł`) z `29 zł 8 gr` należności pozwanego (czynsz `2 zł 14 gr`, pęta `2 zł 15 gr`, naprawa szewcowi `25 gr`, koło `4 zł`, oranie `11 zł`, młocka `6 zł` itd.), aktor ma dopłacić Szubartowskiemu `10 zł 8 gr 1 szel.` i odebrać sukmankę. "
            "2) Dekret w sprawie Uczciwego Jędrzeja Kępy przeciw Sławetnemu Józefowi Godowskiemu i Uczciwemu Kazimierzowi Tomkowskiemu o `4 tynfy`, `2 szóstaki bite` i `20 zł` za robotę (nakaz zapłaty po jarmarku urzędowskim). "
            "3) Oblata pozwu sądów komisarskich **Tomasza Antoniego Ordynata Zamoyskiego** wydanego `19 lutego 1746 r.` w Zamościu przeciw Starozakonnemu Mordce Oryniowiczowi i małżonce jego Scandli o `400 zł` długu z prowizją od 18 lat na instancję ks. Andrzeja Karpińskiego Officyała Chełmskiego i Proboszcza Szczebrzeskiego (`Feria Tertia post Dominicam Quadragesimam 1746`, dokończenie na #65)."
        ),
        "kwoty_i_podatki": "19 zł vs 29 zł 8 gr -> dopłata 10 zł 8 gr 1 szel.; 4 tynfy + 2 szóstaki + 20 zł; 400 zł z prowizją od 18 lat",
        "transkrypcja": (
            "30.\n"
            "...wy wyrozumiawszy y ich pretensye zrektyfikowawszy Aktorowi Sąd za sukmanę rachuje złotych dwanaście za żyta korzec zło: siedm co uczyni summy złotych dziewiętnaście, Pozwanego zaś wszystkich pretensyi nierachuie tylko to samo słuszne każe y przyznane iako to za słod dołożył zło: trzy y gr 13 czynszu do skarbu oddał z dwoyga stay zło: dwa y gr 14 za pęto żelazne które zgubił zło: dwa y gr 15 od naprawy szewcowi gr 25 za ukradzione koło przednie przez iego rządców zło: 4 za dni orania jedenaście złotych jedenaście wytrąca iako podparobczemu powinien gospodarz orać a ośm Sąd rachuie y z tym co o gospodarskiey sprawie młócił swoie zboże przez niedziel dwie za które ani Sąd rachuie zło: sześćnaście co uczyni tego wszystkiego zło: dwadzieścia dziewięć y groszy ośm szel: 1 wytrąciwszy tedy złotych 19 za sukmanę y za żyto jeszcze powinien by dodać Aktor Pozwanemu zło: 10 gr 8 sz: 1 o które zło: 10 y gr 8 co ona pozwany rekwiruje u tegoż Imci Pana którego iest w poddaństwie, kłótni zaś y inne pretensye Sąd umarza.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Sancti Mathiae Apostoli Proxima Anno Dni 1746\n"
            "W sprawie y Akcyi między Uczciwym Jędrzeiem Kępą Aktorem a Pozwanemi Sławetnym Józefem Godowskim y Uczciwym Kazimierzem Tomkowskim oto ratione pożyczanych czterech tynfów y dwóch szóstaków bitych które pożyczył Aktor Tomkowskiemu któren nieprzyznaie tylko zło: dwa y groszy cztery, item Aktor dał za robotę zło: 20 która była spolna na te odebrał złotych 18 Sąd między stronami sprawy wyrozumiawszy nakazuie aby Tomkowski oddał Aktorowi zło: 2 y gr 4 Godowski zaś ażeby oddał zło: 2 te zaś pieniądze maią oddać nazaiutrz po Urzędowskim Jarmarku.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Tertia post Dominicam Quadragesimam Proxima Anno Dni 1746\n"
            "Tomasz Antoni na Zamościu Ordynat Zamoyski Wojewoda Lubelski Płoskirowski Tarnowski Starosta etc. — Tobie Starozakonnemu Mordkowi Oryniowiczowi z małżonką twoią Scandlą Obywatelowi kraśnickiemu z osoby y dóbr twoich Juryzdykcyi moiey podlegających Pozew do Sądu mego Kommissarskiego wydał rozkazał na Dzień..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "65",
        "pagina": "pag. 30v",
        "data_rok": "1746",
        "osoby_i_podmioty": (
            "Tomasz Antoni Ordynat Zamoyski; Mordka Oryniowicz z Scandlą; Imć Ksiądz Andrzej Karpiński; "
            "Wojciech Płaza (Opatrzny, sługa miejski, relacjonujący pozew); "
            "Wulf Łomuchowicz [Zomuchowicz?] (Krawiec, Niewierny, taksator); Wojciech Troyczak (Uczciwy, właściciel żupy); Sapsza Lewkowicz (Niewierny, wierzyciel)"
        ),
        "kategoria": "Pozew Ordynata Zamoyskiego (c.d.) i relacja woźnego Wojciecha Płazy / Taksa żupy sukiennej W. Troyczaka",
        "opis_sprawy": (
            "1) Dokończenie pozwu Ordynata Zamoyskiego przeciw Mordce Oryniowiczowi (termin na poniedziałek po Niedzieli Wstępnej `28 II 1746`, trzecie powołanie o `400 zł` z prowizją, `Dat. 19 Februarii 1746 w Zamościu`). "
            "2) Urzędowa relacja (zeznanie) Opatrznego Wojciecha Płazy sługi miejskiego o wręczeniu pozwu. "
            "3) Taksa żupy sukiennej niebieskiej futrem podszytej przechodzonej Uczciwego Wojciecha Troyczaka, będącej w sekwestrze u Niewiernego Sapszy Lewkowicza za dług (`20 zł`, przy udziale krawca Niewiernego Wulfa Łomuchowicza)."
        ),
        "kwoty_i_podatki": "400 zł z prowizją; 20 zł (taksa żupy Wojciecha Troyczaka)",
        "transkrypcja": (
            "30v\n"
            "na poniedziałek po Niedzieli Wstępney to iest pro 28va Februarii Anni praesentis iako na Instancyą Przewielebnego Imć X. Andrzeia Karpińskiego Officyała Chełmskiego Proboszcza Szczebrzeskiego który cię pozywa o dług winny od lat ośmnastu zło: czterysta una cum provisione którego nieoddajesz ale tylko dyffugiami narabiasz do kosztów niepotrzebnych Imć X. Aktora przywodzisz Staway tedy na termin y bądź gotów do zapłacenia tak summy zło: 400 z prowizyą zaciągnioną wszystkich iako y kosztów na tę sprawę erogowanych w którey się iuż trzeci raz Imć X. Officyał cituie Datt d. 19 Februarii w Zamościu Anno 1746to\n"
            "Sub Eodem\n"
            "Przed tymże Urzędem y Aktami Ninieyszemi R. y Ł. przysięgłemi kraśnickiemi osobiście stanąwszy Opatrzny Wojciech Płaza sługa mieyski sponte palam publice recognovit et recognoscentibus recognoscit citato ipso ex officio sui requisitione Ad instantiam wyżey pomienionego Aktora iako iest w wyżey wyrażonym Pozwie wyrażony y de verbo ad verbum tego Pozwu oraz relacya onego Pozwu do Akt zapisana.\n"
            "Sub Eodem Actu\n"
            "Taxa żupy sukienney niebieskiey futrem podszytey przechodzoney którą Urząd otaxował przybrawszy Krawca Niewiernego Wulfa Łomuchowicza złotych dwadzieścia dwa która to żupa iest Uczciwego Wojciecha Troyczaka a w sekwestrze u Niewiernego Sapszy Lewkowicza za dług któren winien pomieniony Wojciech Troyczak"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "66",
        "pagina": "pag. 31",
        "data_rok": "1746",
        "osoby_i_podmioty": (
            "Brak podmiotów historycznych (część 1 szczegółowej taksy kamienicy rynkowej w 10 punktach — nazwiska taksatorów na #67)"
        ),
        "kategoria": "Taksa kamienicy rynkowej w Kraśniku (punkty 1–10: sklepy, lamus, izba wielka i komora)",
        "opis_sprawy": (
            "Szczegółowa, 10-punktowa ekspertyza i opis architektoniczny murowanej kamienicy w Kraśniku (z kontynuacją na #67): "
            "1) sklep dolny (długość 10 łokci, szerokość 7 ćwierci), 2) sklep dolny drugi (długość 7, szerokość 5 łokci), 3) lamus w sieni murowany z drzwiami żelaznymi i kratami, "
            "4) sklep na przodku pierwszego piętra z okiennicami i drzwiami żelaznymi, 5) sklep drugi wierzchniego piętra z czterema okiennicami żelaznymi i sześcioma wieszadłami, "
            "6) podcienia murowane między sklepami, 7) komora drewniana przy lamusie, 8) kuchnia z kominem nad dach wywiedzionym, "
            "9) Izba Wielka z pięcioma oknami, podłogą z tarcic, szafą drewnianą ze stolcem i szynkownią, 10) komora przy izbie."
        ),
        "kwoty_i_podatki": "Wymiary architektoniczne (łokcie) — wycena łączna na #67",
        "transkrypcja": (
            "31.\n"
            "Konnotacya pobudynków y sklepów tak wierzchnich iako y dolnych:\n"
            "1mo Dolnego sklepu iednego wzdłuż długości łokci 10 w szerz łokci siedm y ćwierci iednę murów zaś pół łokcia półtora.\n"
            "2do Dolni drugi sklep na wzdłuż łokci siedm na szerz łokci pięć murów po półtora łokcia.\n"
            "3tio Lamus w sieni murowany na wzdłuż łokci 10 tegoż lamusu w poprzek łokci z murami 11 w tym lamusie drzwi iedne żelazne krat dwie y okiennic żelaznych dwie łokciowych na wysokość tegoż lamusu łokci siedm muru.\n"
            "4to Sklep na przodzie pierwszego piętra wzdłuż łokci dziewięć y pół w poprzek łokci pięć ćwierci trzy a z murami szerokości łokci ośm a na długość z murami łokci trzynaście w tym sklepie okiennice żelazne dwie na podcieniu y drzwi żelazne iedne.\n"
            "5to Sklep drugi wierzchniego piętra w poprzek łokci 9 a z murami łokci 12 w poprzek na długość z murami łokci trzynaście w tymże sklepie żelaznych okiennic cztery na pół z zawiasami żelazne dwie, iedne wiciów żelaznych w tych sklepach y w lamusie na których wieszadła wiszą sześć.\n"
            "6to Między temi sklepami sień od podcienia murowaney y sklepioney wzdłuż z sklepami na długość w szerz łokci pięć.\n"
            "7mo Przy lamusie komora drewniana drzwi do niey na zawiasach żelaznych z zamkiem z wrzeciądzem y skoblami.\n"
            "8vo Kuchnia w którey komin wywiedziony nad dach pleciony tamże drzwi na zawiasach z wrzeciądzem y dwiema skoblami.\n"
            "9no Izba Wielka w niey okien pięć nowych którey na długość łokci 15 w szerz łokci trzynaście drzwi na zawiasach ze wnętrz wrzeciądz y 2 skoblami tamże piec kaflowy z blachą żelazną trochę od spodu zdezolowany szafa drewniana wielka z stolcem y druga mała szafka na szkło szynkowne pod tey szafką stolik mały z szufladką y zameczek przy niey ławy wkoło izby stołów dwa wielkich y ławek dwie z nogami.\n"
            "10 Z tey izby komora do niey troie drzwi na zawiasach żelaznych u dwoyga drzwi są wrzeciądze cztery y skoblów 8"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "67",
        "pagina": "pag. 31v",
        "data_rok": "1746 (wzm. 1722)",
        "osoby_i_podmioty": (
            "Szymon Marszałek (Sławetny, Wójt); Franciszek Potokowicz (Sławetny, Burmistrz); Antoni Petrykowski (Sławetny, Burmistrz); Grzegorz Pilaszkiewicz (Sławetny, Burmistrz); Mikołaj Biegay (Sławetny, Burmistrz); "
            "Szymon Szankiewicz (Sławetny, D.J.Z.); Jan Morel (Sławetny, Ławnik); Maciej Latoszowicz (Sławetny, Ławnik); Wojciech Potokowicz (Sławetny, Ławnik)"
        ),
        "kategoria": "Taksa kamienicy rynkowej (punkty 11–13 i wycena na 7000 zł przez pełny magistrat)",
        "opis_sprawy": (
            "Zakończenie wielkiej taksy kamienicy w Kraśniku (punkty 11–13: izba w tyle na 12 łokci z piecem chlebowym i kaflanym, dwie kratki żelazne, spichlerz górny i dolny z gankiem, chlewek, stajenka, wrota z ulicy i dachy z przodku z włoska, a z tyłu z polska). "
            "Pełny skład magistratu (wójt Szymon Marszałek, czterej burmistrzowie Franciszek Potokowicz, Antoni Petrykowski, Grzegorz Pilaszkiewicz, Mikołaj Biegay, oraz Szymon Szankiewicz, Jan Morel, Maciej Latoszowicz, Wojciech Potokowicz) oszacował pobudynki i sklepy na `7000 zł` (lub z inną oceną cieśli i mularzy `8000 zł`), lecz po odliczeniu `1000 zł` na szkody po dwóch pożarach i starym dachu ustalił taksę wraz z placem (według zapisu z `1722 r.`) na `6400 zł` (`cztery sta` nad sześć tysięcy)."
        ),
        "kwoty_i_podatki": "7000 zł (taksa magistratu) / 8000 zł (cieśle i mularze) - 1000 zł (pożary) + plac (1722) = 6400 zł",
        "transkrypcja": (
            "31v\n"
            "...tey komory łokci wzdłuż a w poprzek łokci sześć.\n"
            "11 Na tyle Izba która to izby na długość łokci 12 na szerokość łokci dziesięć tamże drzwi dwoie na zawiasach ze dwiema wrzeciądzami y 4 skoblami tamże okien dwoie w ołów oprawnych tamże komin murowany piecyk chlebowy y kaflany iest ławki wkoło izby z kratką żelazną w izbie listew na ścianie na stawianie cyny przy teyże izbie w tey sieni komórka zabudowana w teyże siance do komórki drzwi na zawiasach z wrzeciądzami dwiema y skoblami czterema.\n"
            "12 Na tyle Spichlerz górny y dolny z gankiem y schodami którego łokci na długość łokci 12 a w poprzek łokci sześć drzwi dwoie na zawiasach ławie ma wrzeciądzami y czterema skoblami.\n"
            "13 Od spichlerza ku sieni idąc chlewek przebudowany na bydło drzwi na zawiasach na biegunach wedle tego chlewik mały od sieni zabudowany drzwi na biegunie z zasuwą drewnianą sień wielka z tymże chlewkiem y stajenką podłogi sień wielka wkoło tamże żłoby y drabiny na połowie sieni przy żłobach podłoga w teyże sieni wschody zabudowane na górę drzwi na zawiasach z wrzeciądzem y skoblami 2 ma w teyże sieni wrot 2 drzwi y na tyle pod przykryciem gontami trzema ze trzema wrzeciądzami y sześcią skoblami nad sienią dylami y żerdziami przykryto nad temi sklepami y sienią dachy na przodku z włoska na tyle zaś z polska dachy lubo laty ale iż lat 9 poślednich [?]\n"
            "Te wszystkie pobudynki y sklepy tak wierzchnie iako y dolne zgodnemi głosami otaxowali Sławetni Mężowie Szymon Marszałek Wójt Franciszek Potokowicz Antoni Petrykowski Grzegorz Pilaszkiewicz Mikołay Biegay Burmistrze Szymon Szankiewicz D.J.Z. Jan Morel Maciej Latoszowicz Wojciech Potokowicz Ławnicy otaxowali siedm tysięcy lubo zaś te pobudynki y sklepy inne mniemania [?] otaxowali tak cieśle iak y mularze ośm tysięcy ale uważaiąc że pobudynki a osobliwie dachy iuż kilka lat stoią tak y sklepy iuż dwa razy były w ogniu więc na to odtrącaią tysiąc złotych za plac według zapisu Sub Actu Feria Quarta post Festum Sanctae Annae Proxima Anno Dni 1722 złotych czterysta [razem 6400 zł]."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "68",
        "pagina": "pag. 32",
        "data_rok": "1746",
        "osoby_i_podmioty": (
            "Saul Wigdorowicz (Niewierny, aktor) z synową Zafową; Antoni Troyczak (Uczciwy, pozwany); Jakub Troyczak (nieboszczyk, brat pozwanego); "
            "Tomasz Antoni Ordynat Zamoyski (Wojewoda Lubelski, Płoskirowski i Tarnowski Starosta); Mordka Oryniowicz z Scandlą; Imć Ksiądz Andrzej Karpiński (Officyał Chełmski, Proboszcz Szczebrzeski)"
        ),
        "kategoria": "Dekret Saula Wigdorowicza vs Antoni Troyczak (51 zł 28 gr pod przysięgą w bożnicy) / Drugi pozew Ordynata Zamoyskiego przeciw Mordce Oryniowiczowi (400 zł)",
        "opis_sprawy": (
            "1) Dekret w sprawie Niewiernego Saula Wigdorowicza z synową Zafową przeciw Uczciwemu Antoniemu Troyczakowi o `59 zł 28 gr` długu po nieboszczyku ojcu i bracie Jakubie Troyczaku (`Feria Quarta post Dominicam Reminiscere 1746`). Po odliczeniu korca jęczmienia za `8 zł`, sąd nakazał Saulowi z synową przysiąc w bożnicy na rodał na `51 zł 28 gr`, po czym pozwany ma natychmiast zapłacić. "
            "2) Kolejny pozew **Tomasza Antoniego Ordynata Zamoyskiego** do sądów komisarskich w Zamościu przeciw Starozakonnemu Mordce Oryniowiczowi i Scandli o `400 zł` z prowizją od 18 lat dla ks. Andrzeja Karpińskiego (`Feria Secunda post Dominicam Oculi 1746`, dokończenie na #69)."
        ),
        "kwoty_i_podatki": "59 zł 28 gr - 8 zł = 51 zł 28 gr (Wigdorowicz vs Troyczak); 400 zł z prowizją od 18 lat",
        "transkrypcja": (
            "32.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta post Dominicam Reminiscere Proxima Anno Dni 1746\n"
            "W sprawie y Akcyi między Niewiernym Saulem Wigdorowiczem y Zafową synową iego Niewiastą Aktorem a Pozwanym Uczciwym Antonim Troyczakiem oto ratione długu którego pozaciągał różnemi czasy nieboszczyk ociec u Aktora y u niewiastki iego iako ma w swoich regestrach opisano złotych pięćdziesiąt dziewięć y groszy 28 w testamencie zaś nieboszczykowskim oyca pozwanego co przyznał y opisać kazał iż na ten dług na który ma kartę Aktor dał korzec pszenicy za którą zło: 15 do Kurrowa wzioł po towar od tey fury mu się należało zło: 12 do Modliborzyc Antoni Troyczak uczynił z tey drogi ze stało zło: 2 czego wszystkiego Aktor y z swoią niewiastką neguie tak pszenicy iako też y pieniędzy od dróg tylko u Aktorowie przyznaie że nieboszczyk Jakub Troyczak dał korzec jęczmienia za który zło: ośm. Sąd między stronami sprawy wyrozumiawszy nakazuie Aktorowi y z Zafową synową iego aby wytrąciwszy za korzec jęczmienia zło: ośm na zło: 51 y gr 28 przysięgli po Przewodney Niedzieli we wtorek w Bożnicy na Rodale według roty przysięgi w zakonie opisaney iako prawdziwie regestra swe pisali y ten dług prawdziwie iest nabrany y iako korca pszenicy niebrali na ten dług ani od drogi y szeląga iednego nieboszczykowi Jakubowi Troyczakowi niezostali któren Jurament iako wykonaią tako zaraz Pozwany in instanti aby miał gotowe pieniądze do oddania zło: 51 y gr 28.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda post Dominicam Oculi Proxima Anno Dni 1746\n"
            "Tomasz Antoni na Zamościu Ordynat Zamoyski Wojewoda Lubelski Płoskirowski Tarnowski etc. Starosta Wam Niewiernym Mordkowi y Scandli Oryniowiczom Obywatelom kraśnickim z osób y dóbr waszych Juryzdykcyi moiey podległych Pozew do Sądu mego Kommissarskiego Zamku Zamoyskiego wydać rozkazałem na dzień piętnasty marca albo kiedy ta sprawa z regestru przywołana będzie a to na Instancyą Przewielebnego Imć Księdza Andrzeia Karpińskiego Officyała Chełmskiego Proboszcza Szczebrzeskiego który cię pozywa według twoiey karty o dług winny zło: 400 una cum provisione za lat 18 których nie odda-..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "69",
        "pagina": "pag. 32v",
        "data_rok": "1746 (wzm. 1742)",
        "osoby_i_podmioty": (
            "Tomasz Antoni Ordynat Zamoyski; Mordka Oryniowicz z Scandlą; Imć Ksiądz Andrzej Karpiński; "
            "Arendarze Kraśniccy (wzm.); Młynarka Budzyńska (wzm.); "
            "Jafowa Wdowa (Niewierna, aktorka); Wojciech Żakowski (Uczciwy, pozwany)"
        ),
        "kategoria": "Pozew Ordynata (zakończenie, 9 III 1746) / Taksa bydła Młynarki Budzyńskiej (94 zł) / Dekret Jafowej wdowy vs Wojciech Żakowski (22 zł 16 gr z 1742 r.)",
        "opis_sprawy": (
            "1) Dokończenie pozwu Ordynata Zamoyskiego przeciw Mordce Oryniowiczowi (`Dat. in Arce Zamoscensi Die 9 Martii 1746to` — groźba użycia jurgieltu zamojskiego). "
            "2) Taksa bydła (par wołów i krowy) podanego przez Arendarzy Kraśnickich od Młynarki Budzyńskiej za dworską wiadomością (`Feria Quarta ante Dominicam Passionis 1746`): woły oszacowano na `70 zł`, krowę na `24 zł` (łącznie `94 zł`; wiek wołów: 6 i 7 lat, krowy: 9 lat). "
            "3) Dekret w sprawie Niewiernej Jafowej wdowy przeciw Uczciwemu Wojciechowi Żakowskiemu o `22 zł 16 gr 2 szel.` z karty danej w `1742 r.` (pozwany twierdził że spłacił w szafrze i zbożu; sąd nakazał aktorce przysiąc samo trzec z dwoma wiarygodnymi Żydami w bożnicy na rodał i po przysiędze przyprowadzić krowę do wyceny, umarzając prowizję)."
        ),
        "kwoty_i_podatki": "Taksa bydła: 70 zł (woły) + 24 zł (krowa) = 94 zł; 22 zł 16 gr 2 szel. (Jafowa wdowa vs Żakowski z 1742 r.)",
        "transkrypcja": (
            "32v\n"
            "-iesz ale tylko figlami y wykrętami żydowskiemi zarabiasz do kosztów nie małych przyprowadzasz. Pozwów nie słuchasz iako y teraz na poniedziałek po Niedzieli Wstępney na Pozew dany niestanęłeś o co serio karany będziesz Staway tedy y bądź gotów do zapłacenia summy zło: czterech set z prowizyą iako y kosztów na tę sprawę erogowanych bo to iuż trzeci raz zachodzi Pozew na który ieżeli niestaniesz bez żadnego respektu do Jurdygary Zamoyskiey iako hardy żyd wzięty będziesz Datt in Arce Zamoscensi Die 9 Martii 1746to\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta ante Dominicam Passionis Proxima Anno Dni 1746\n"
            "Taxa wołów pary y krowy trzeciey które bydło do taxy podali Arendarze kraśniccy od Młynarki Budzyńskiey według woli to też bydło otaxowano y wzięte za dworską wiadomością oraz Młynarka oddała sama dobrowolnie. Woły otaxowane złotych siedmdziesiąt, krowa złotych dwadzieścia cztery te zaś bydła nie są karmne tylko robocze ieden w leciech sześciu a drugi w siedmiu krowa lat dziewięć.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Niewierną Jafową Wdową Aktorką a Pozwanym Uczciwym Wojciechem Żakowskim oto ratione długu złotych dwudziestu dwóch y groszy 16 szelągów dwa iako karta na ten dług od Pozwanego Aktorce opiewa która to karta iest dana w Roku 1742 iż Aktorka powiada że na tę kartę nic niewzięła lubo mi pozwany dawał zboże to mi dawał na inny dług w którym długu miał u mnie zastawny kontusz a na tę kartę nic niebrałam anim wzięła. Pozwany także powiada żem ia co do szeląga wypłacił ten dług na któren ma kartę ieno lekkomyślnie że moiey karty nieupominałem się chociaż dług zapłaciłem. Sąd między stronami sprawy wyrozumiawszy nakazuie Aktorce samo trzec przysięgła iako ze dwiema Żydami wiary godnemi w przyszły dzień iutrzeyszy w Bożnicy na Rodale według roty w zakonie opisaney in hanc Juramenti rotam iako własnego prawdziwego długu..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "70",
        "pagina": "pag. 33",
        "data_rok": "1746",
        "osoby_i_podmioty": (
            "Jafowa Wdowa; Wojciech Żakowski; "
            "Adam Pefsoniak (Sławetny, aktor); Maryanna Kidaczowa Wdowa (Sławetna, pozwana); Imć Pan Kamiński (wzm.); Mężowie (nieboszczyk mąż Maryanny); "
            "Wojciech Koza (Uczciwy, protestant); Stanisław Wójcik (Uczciwy, obwiniony); "
            "Katarzyna Gwizdałowa (Uczciwa, córka Michała Piotrowczyka, kwitująca); Michał Piotrowczyk (nieboszczyk, ojciec Katarzyny); Wojciech Jazdzyk (nieboszczyk) z Zofią małżonką"
        ),
        "kategoria": "Dekret Jafowej (c.d.) / Sprawa Pefsoniaka vs Kidaczowa (3 zł) / Protestacja W. Kozy vs S. Wójcik / Kwitacja Katarzyny Gwizdałowej",
        "opis_sprawy": (
            "1) Dokończenie dekretu Jafowej wdowy vs Wojciech Żakowski (umorzenie prowizji za długie nieupominanie się). "
            "2) Sprawa Sławetnego Adama Pefsoniaka przeciw Sławetnej Maryannie Kidaczowej wdowie o `3 zł` długu winnego Imć Panu Kamińskiemu przez zmarłego męża pozwanej (sąd nakazał zapłacić `3 zł`). "
            "3) Protestacja Uczciwego Wojciecha Kozy przeciw Uczciwemu Stanisławowi Wójcikowi o pogróżki zastąpienia na drodze ('ieżeli gorzey iego szwagier młynarz przeprowadził ale ia swego czasu upatrzę czas że będzie miał za swe'). "
            "4) Kwitacja Uczciwej Katarzyny Gwizdałowej (córki zmarłego Michała Piotrowczyka), która oświadczyła, iż nieboszczyk Wojciech Jazdzyk z Zofią małżonką zapłacili jej ojcu całą należność za kupioną ćwierć roli i pobudynki (`Feria Secunda ante Dominicam Palmarum 1746`)."
        ),
        "kwoty_i_podatki": "3 zł (Pefsoniak vs Kidaczowa)",
        "transkrypcja": (
            "33.\n"
            "pożyczanego na tę kartę ma od Pozwanego nic a nic niewzięła po wykonanym Juramencie ma tę krowę kazać przyprowadzić do Urzędu y otaxować a lubo zaś na tey karcie iest prowizya wyrażona od złotych dziewiętnastu więc tę prowizyą Sąd umarza z tey racyi że przez tak długi czas o ten dług Pozwanemu nieupominała się ani go do Sądu pozywała.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Sławetnym Adamem Pefsoniakiem Aktorem a Pozwaną Sławetną Maryanną Kidaczową Wdową oto ratione trzech złotych które winni zostali Imć Panu Kamińskiemu nieboszczykowi mężowi Pozwaney o który dług Aktor za żywota nieboszczykowi nieupominał się ani tego długu nikt oćcu nie kazał napisać iako inne długi spisane są. Sąd między stronami sprawy wyrozumiawszy nakazuie Aktorce aby na te trzy złote dała Aktorowi złoty ieden dnia dzisieyszego.\n"
            "Sub Eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Wojciech Koza solennie się z wielkim żalem protestował przeciw Uczciwemu Stanisławowi Wójcikowi który protestantowi odgraża zastąpić na drodze mówiąc te słowa: ieżeli gorzey iego szwagier młynarz przeprowadził ale ia swego czasu upatrzę czas że będzie miał za swe ieno go złapię.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda ante Dominicam Palmarum Proxima Anno Dni 1746\n"
            "Przed Urzędem y Aktami Ninieyszemi R. y Ł. przysięgłemi kraśnickiemi osobiście stanąwszy Uczciwa Katarzyna Gwizdałowa niegdy zmarłego Michała Piotrowczyka córka lubo przy słabości zdrowia zostaiąca iednak na rozumie przy dobrey reflexyi zeznała iż Uczciwy nieboszczyk Wojciech Jazdzyk y z Zofią małżonką swoią kupili u pomienionego Piotrowczyka oyca iey ćwierć roli y ze wszystkiemi pobudynkami na teyże ćwierci stoiącemi za którą ćwierć y te pobudynki według umowy między sobą uczynioney ciż pomienieni Jazdzykowie małżonkowie co do grosza oycu memu nieboszczykowi zapłacili y oddali o którym zapłaceniu wiedząc dobrze iako nic niezostali winni powtórnie kwituię y niepowinnam się nigdy upominać tymże Jazdzykom o żaden spłaczek ani moi sukcessorowie gdyżem tego dobrze wiadoma iako memu oycu nieboszczykowi zapłacili na co iako pisać nieumieiętna kładę Znak Krzyża ś. Katarzyna Gwizdałowa +"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "71",
        "pagina": "pag. 33v",
        "data_rok": "1746",
        "osoby_i_podmioty": (
            "Kazimierz Kowalski Kozak ze Stróży (pracowity, protestant / instancyonujący); Maciej Bryczek (Uczciwy, obwiniony / obdukant); "
            "Wojciech Potokowicz (Sławetny, Starszy Cechmistrz kunsztu szewskiego); Michał Grymuza (Sławetny, Młodszy Cechmistrz kunsztu szewskiego); "
            "Herszek Lewkowicz (Niewierny, obywatel kraśnicki, wierzyciel); Stanisław Kilianek (Uczciwy, właściciel spódnicy); "
            "Kowalowski (obwiniony); Łukasz Łyczny (obwiniony); Tomasz Rachoń (Uczciwy, 1mus Testis)"
        ),
        "kategoria": "Protestacja chłopa ze Stróży vs Maciej Bryczek / Taksa spódnicy u Herszka Lewkowicza (9 zł) / Obdukcja M. Bryczka i inkwizycja K. Kowalskiego",
        "opis_sprawy": (
            "1) Protestacja pracowitego Kazimierza Kowalskiego Kozaka ze Stróży przeciw Uczciwemu Maciejowi Bryczkowi oraz Sławetnym Wojciechowi Potokowiczowi i Michałowi Grymuzie cechmistrzom szewskim o pobicie kijem nad uchem i na palcu serdecznym (`Feria Tertia ante Dominicam Palmarum 1746`). "
            "2) Taksa spódnicy kramraszowej przechodzonej podszytej pilśnią zastawionej przez Uczciwego Stanisława Kilianka u Niewiernego Herszka Lewkowicza obywatela kraśnickiego na `9 zł`. "
            "3) Obdukcja Uczciwego Macieja Bryczka pobitego przez Kowalskiego i Łukasza Łycznego (`Feria Quarta ante Dominicam Palmarum 1746` — guzy na głowie, rany na boku, wyrwane włosy). "
            "4) Początek inkwizycji z instancji pracowitego Kazimierza Kowalskiego: 1mus Testis Uczciwy Tomasz Rachoń zeznał o bójce w sieni między Kowalskim, Bryczkiem i Michałem Grymuzą (dokończenie na #72)."
        ),
        "kwoty_i_podatki": "9 zł (taksa spódnicy kramraszowej Stanisława Kilianka)",
        "transkrypcja": (
            "33v\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Tertia ante Dominicam Palmarum Proxima Anno Dni 1746\n"
            "Przed tymże Urzędem osobiście stanąwszy pracowity Kazimierz Kowalski Kozak ze Stróży solennie się z wielkim żalem protestował przeciw Uczciwemu Macieiowi Bryczkowi który zapomniawszy boiaźni Bożey y miłości bliźniego protestantowi razy krwawe pozadawał któren to protestant takowe razy prezentował na głowie nad uchem prawym raz do krwi przecięty na członek kijem, na prawey ręce na serdecznym palcu członek z skóry zbity y na plecy protestant uskarżał się że był kijmi bity któremu pobiciu daie winę pomienionemu Bryczkowi y Sławetnym Wojciechowi Potokowiczowi y Michałowi Grymuzie Starszemu y Młodszemu Cechmistrzom kunsztu szewskiego na co protestant ma świadectwo.\n"
            "Sub Eodem Actu\n"
            "Taxa spódnicy kramraszowey przechodzoney podszytey pilśnią ale dużo podartey pilśni y pasamony zdezolowane około niey także y spódnica w niektórych mieyscach od molów popsuwana którą przyniósł do taxy Niewierny Herszek Lewkowicz Obywatel kraśnicki taż spódnica iest Uczciwego Stanisława Kilianka u tegoż pomienionego Herszka zastawna która iest otaxowana złotych dziewięć.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Dominicam Palmarum Proxima Anno Dni 1746\n"
            "Przed Urzędem y Aktami Ninieyszemi osobiście stanąwszy Uczciwy Maciey Bryczek pokazał razy kijem y podkówkami pobite na głowie guzów dwa, na boku prawym sinich y krwią zaszłych trzy y spuchłych na ręce prawey między pięścią y łokciem razów kilka, na piersiach raz ieden od podkówki tenże obdukant włosy prezentował wyrwane któremu pobiciu daie winę Kowalowskiemu y Łukaszowi Łycznemu.\n"
            "Sub Eodem Actu\n"
            "Na Instancyą Pracowitego Kazimierza Kowalskiego wysłuchana iest Inkwizycya którey Inkwizycyi iest tenor takowy:\n"
            "1mus Testis Uczciwy Tomasz Rachoń zeznał iż w izbie niebyłem niewiem z kąd się okazya wszczęła tylkom do sieni przyszedł to się iuż bili..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "72",
        "pagina": "pag. 34",
        "data_rok": "1746",
        "osoby_i_podmioty": (
            "Tomasz Rachoń (1mus Testis); Grzegorz Janczorek (Uczciwy, 2dus Testis); Kazimierz Kowalski (Ze Stróży); Maciej Bryczek; Michał Grymuza; Jan Kępa (wzm.); "
            "Marcin Zbystaw (Imć Pan, Administrator wyżnicki); Mateusz Decyk (pracowity ze wsi Wyżnicy, pokrzywdzony); Komenda Ludzi W. Imć Pana Starosty (wzm.); "
            "Marcin Prechaty (Zacnie Sławetny, Wójt Gliński); Szymon Purzchaty (brat Marcina, wzm.); Jan [?] (kwitujący, podpis)"
        ),
        "kategoria": "Inkwizycja o bójkę ze Stróżaninami / Prezentacja pobitego Mateusza Decyka przez administratora wyżnickiego / Kwitacja wójta glińskiego",
        "opis_sprawy": (
            "1) Dokończenie zeznań Tomasza Rachonia oraz zeznania 2dus Testis Grzegorza Janczorka o bójce w sieni między Kazimierzem Kowalskim, Maciejem Bryczkiem i Michałem Grymuzą (wyrywanie kija, bicie kijem w głowę, ucieczka pod dom Jana Kępy). "
            "2) Prezentacja przed sądem przez Imć Pana Marcina Zbystawa administratora wyżnickiego (`Feria Quinta ante Dominicam Palmarum 1746`) ciężko pobitego pracowitego Mateusza Decyka ze wsi Wyżnicy, którego idącego z Pańszczyzny z Stróży złapali ludzie komendy W. Imć Pana Starosty do kordegardy i tam rozsiekli rózgami za rzekomą kradzież siekierki ('ciało od dołu do połowy pleców aż po same łono po obydwu stronach iako wątroba krwią zaszłe'). "
            "3) Kwitacja z odbioru `10 zł` od Zacnie Sławetnego Marcina Prechatego Wójta Glińskiego za brata jego Szymona Purzchatego."
        ),
        "kwoty_i_podatki": "10 zł (kwitacja od wójta glińskiego Marcina Prechatego)",
        "transkrypcja": (
            "34.\n"
            "na kupie leżąc potym zerwawszy się z ziemi tom widział że Matyasz Bryczek Kowalskiemu wyrwał kij y uderzył nim Kowalskiego w głowę, tenże kij wyrwał... Bryczkowi y uderzył Michała Grymuzę niewiem siłą razy także y Bryczka bit tymże kijem wziął od niego kilkanaście kijów potym ich rozwadił y poszedł każdy w swoię drogę.\n"
            "2dus Testis Uczciwy Grzegorz Janczorek zeznał żem przyszedł do swego gospodarza po żyto do słodu oni się iuż w ten czas w sieni wodzili Kowalski ciągnął Bryczka mówiąc póydź do Jana Kępy a on się szarpał y niechciał puścić a w raz wykręciwszy się do czwartego razu to uderzył w gębę Kowalskiego potym kij wydarszy Kowalskiemu uderzył go nim w głowę y uranił Kowalski poczuwszy krew na sobie potym za czuprynę się pochwycili w tym do końca niebyłem niewiem co się tam między niemi działo.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quinta ante Dominicam Palmarum Proxima Anno Dni 1746\n"
            "Ziechawszy Imć Pan Zbystaw Administrator Wyżnicki do Kraśnika prezentował pracowitego Matyasza Decyka ze wsi Wyżnicy którego to pomienionego Decyka idącego z Pańszczyzny z Stróży złapali od komendy ludzi W. Imć Pana Starosty [?] y do kordegardy wzięli iako prędko wziąwszy zaraz kazali położyć y we dwoy rózgami siekli mówiąc żeś ty chłopie ukradł siekierkę, o którego Decyka ociec ośm niedziel wczora y dziś niedowidziwszy żadney sprawiedliwości u Imć Panów Zbystawa, ale sam... że ciało na dole do połowy pleców aż y do połowy udów aż po same łono po obydwu stronach iako wątroba krwią zaszłe y spuchłe także y oczy kułakami popodbijali y ze skóry we dwóch mieyscach do krwi zdarte, któren to pomieniony Decyk powiedział żem wziął więcey iako trzysta rózg.\n"
            "Sub Eodem Actu\n"
            "Ja niżey na podpisie wyrażony zeznawam skryptem moim iż odebrałem od Zacnie Sławetnego Marcina Prechatego Wójta Glińskiego za Szymona Purzchatego brata iego rodzonego za dług moy dawny złotych dziesięć z których odebrania kwituię y iuż niepowinienem się więcey upominać ani turbować o tenże dług na co swoią ręką własną podpisuię się [podpis nieczytelny]"
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "73",
        "pagina": "pag. 34v",
        "data_rok": "1746",
        "osoby_i_podmioty": (
            "Mateusz Polak [Polaczek?] (pracowity ze wsi Wilkołaza, aktor); Marcin Koza (Uczciwy, pozwany); Imć Pan Kamiński (Administrator kraśnicki); "
            "Kazimierz Kowalski (pracowity ze wsi Stróży); Maciej Bryczek (Uczciwy); Mikołaj Okoń (Sławetny, rozjemca); Jan Morel (Sławetny, rozjemca); "
            "Piotr Tokarczyk (Uczciwy, aktor); Kazimierzowa Tokarczykowa Wdowa (Uczciwa, pozwana)"
        ),
        "kategoria": "Dekret na Marcina Kozę (4 grzywny za pobicie chłopa z Wilkołaza na jarmarku) / Ugoda K. Kowalskiego z M. Bryczkiem (4 zł) / Spór P. Tokarczyka z K. Tokarczykową",
        "opis_sprawy": (
            "1) Dekret w sprawie pracowitego Mateusza Polaka ze wsi Wilkołaza przeciw Uczciwemu Marcinowi Kozie o pobicie na jarmarku ręką sądową (`Feria Quarta ante Dominicam Paschae 1746`): pozwany skazany na 4 grzywny aktorowi, 2 grzywny sądowi, przeprosiny i więzienie. "
            "2) Ugoda zawarta przy Sławetnych Mikołaju Okoniu i Janie Morelu między pracowitym Kazimierzem Kowalskim ze Stróży a Uczciwym Maciejem Bryczkiem (Bryczek płaci `4 zł` oraz cyrulikowi za leczenie, `Feria Quinta post Dominicam Paschae 1746`). "
            "3) Początek dekretu Uczciwego Piotra Tokarczyka przeciw Uczciwej Kazimierzowej Tokarczykowej wdowie o uprawę staju roli wspólnego (`Feria Sexta ante Festum S. Adalberti 1746`, dokończenie na #74)."
        ),
        "kwoty_i_podatki": "4 grzywny + 2 grzywny (Marcin Koza); 4 zł + koszt cyrulika (Bryczek dla Kowalskiego)",
        "transkrypcja": (
            "34v\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta ante Dominicam Paschae Proxima Anno Dni 1746\n"
            "W sprawie y Akcyi między pracowitym Matyaszem Polakiem ze wsi Wilkołaza Aktorem a Pozwanym Uczciwym Marcinem Kozą oto ratione pobicia Aktora w Jarmark bez dania okazyi iako razy pobite na ręce zarzucając się ręką pachtowy Aktor pokazywał, za które pobicie niewinnie żalił się Aktor przed Imć Panem Kamińskim Administratorem kraśnickim któren dekretem swym osądził aby Pozwany na rynku publice odniósł plag kilkanaście iednak przy iudicium tego nieczyniąc ex quo że iest Przedmieszczanin Sąd tedy nasz wyrozumiawszy sprawy między stronami y przesłuchawszy żałobę Aktora że niewinnie był zbity od Pozwanego y to pobicie pod czas jarmarku cierpliwie na swym ciele zniósł dla większey zaboyki ile przy jarmarku za które pobicie Sąd nakazuie Pozwanemu ażeby dał Aktorowi grzywien cztery dworowi sieradzkiemu grzywien dwie sądowi grzywien dwie y przeprosić Aktora po przeczytaniu zaś Dekretu ma Pozwany iść na więzienie z którego niebędzie wypuszczony poko nieuspokoi tak Aktora iak dwór także y Sąd.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quinta post Dominicam Paschae Proxima Anno Dni 1746\n"
            "Między pracowitym Kazimierzem Kowalskim ze wsi Stróży z iedney y między Uczciwym Macieiem Bryczkiem z drugiey strony stanęła ugoda iż za swoie okaleczenie pomieniony Kowalski przyznał na Sławetnych Mikołaia Okonia y Jana Morela ugodę któremu za to okaleczenie ma dać pomieniony Bryczek złotych cztery, cerulikowi osobliwie aby zapłacił tenże Bryczek którey ugody pomieniony Kazimierz Kowalski kontentował się y na to iako pisać nieumieiętny Znak Krzyża swoiego położył iako iuż niepowinien się upominać ani się mścić Kazimierz Kowalski +\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta ante Festum Sancti Adalberti Episcopi Proxima Anno Dni 1746\n"
            "W sprawie y Akcyi między Uczciwym Piotrem Tokarczykiem Aktorem a Pozwaną Uczciwą Kazimierzową Tokarczykową Wdową oto ratione uprawy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "74",
        "pagina": "pag. 35",
        "data_rok": "1746",
        "osoby_i_podmioty": (
            "Piotr Tokarczyk (aktor); Kazimierzowa Tokarczykowa Wdowa (pozwana); "
            "Antoni Troyczak (Uczciwy, aktor); Maciej Bryczek (Uczciwy, aktor); Antoni Tokarczyk (Uczciwy, pozwany); Maciej Strazonik [Strzałkowski?] (pozwany); Jakub Troyczak (nieboszczyk); Paweł Kępka (nieboszczyk); Jan Zayczykowski [Jajczyk?] (rozjemca); Marcin [?] (rozjemca); "
            "Saul Wigdorowicz (Niewierny, aktor) z żoną Cywią; Kazimierz Honkowicz [Słonkowicz?] (Uczciwy, pozwany)"
        ),
        "kategoria": "Dekret Tokarczyka vs Tokarczykowa / Spór o ćwierć Kępińską (40 zł) / Spór Saula Wigdorowicza i Cywii vs Honkowicz (23 zł 15 gr)",
        "opis_sprawy": (
            "1) Dokończenie dekretu Piotra Tokarczyka vs Kazimierzowa Tokarczykowa (pozwana ma dać aktorowi 2 tynfy za uprawę i zebrać tatarkę, a na przyszłość zasiewać na spółkę). "
            "2) Sprawa Uczciwych Antoniego Troyczaka i Macieja Bryczka przeciw Uczciwemu Antoniemu Tokarczykowi i Maciejowi Strazonikowi o ćwierć *Kępińską* na Górach (zastawioną niegdyś przez Jakuba Troyczaka za `40 zł` Pawłowi Kępce; dylacja do poniedziałku na zgodę przez Jana Zayczykowskiego i Marcina). "
            "3) Sprawa Niewiernych Saula Wigdorowicza i żony jego Cywii przeciw Uczciwemu Kazimierzowi Honkowiczowi o `2 zł 20 gr` dla Saula i `23 zł 15 gr` dla Cywii (pozwany przedstawił regestry furmanek za `18 zł`; sąd nakazał zapłacić Saulowi `2 zł 20 gr` i skierował rozliczenie z Cywią i furmankami do Starszych Synagogi, dokończenie na #75)."
        ),
        "kwoty_i_podatki": "2 tynfy (Tokarczyk); 40 zł (ćwierć Kępińska na Górach); 2 zł 20 gr + 23 zł 15 gr vs 18 zł (Wigdorowicz i Cywia vs Honkowicz)",
        "transkrypcja": (
            "35.\n"
            "...staiu roli spolnego na którym mieli przeszłego roku tatarkę y zbierali z sobą współ y tego roku Aktor usiłuje aby współ siać Sąd między stronami sprawy wyrozumiawszy a ponieważ w przeszłym roku była kosztesz na uprawie Aktorowa tedy Pozwaney na tymże staiu więc Sąd nakazuie Pozwaney aby Aktorowi dała 2 tynfy y do tego staiu odebrawszy tynfa aby się nieinteresowała a inquantum by zaś miała wolę [pozwana] z innym aktorem liczyć to staie na współ siać to bliższym Sąd czyni Aktora.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Uczciwemi Antonim Troyczakiem y Macieiem Bryczkiem Aktorami a Pozwanym Uczciwym Antonim Tokarczykiem oto ratione ćwierci Kępińskiey na Przedmieściu Górach leżącey na którey ćwierci nieboszczyk Jakub Troyczak dał zastawnym sposobem iako sukcessorowie teyże ćwierci Kępińskiey przyznaią nieboszczykowi Pawłowi Kępce złotych czterdzieści na które żadney karty ani zapisu od tegoż nieboszczyka Jakub Troyczak nieotrzymał którą to ćwierć Pozwany z Macieiem Strazonikiem iako sukcessorowie po tych małżonkach upominaią y te złotych czterdzieści oddać chcą Sąd między stronami w tey sprawie daie dyllacyi do Poniedziałku przyszłego ażeby w tych dniach pod tę dyllacyą tak Aktorowie iako y Pozwani wzięli sobie po dwóch ludzi z ich strony na woz na teyże ćwierci pogodzili, także Sąd nakazuie Pozwanym aby się oczywiście stawili ciż ludzie którzy się na teyże zgodzie maią pogodzić Jana Zayczykowskiego y Marcina nieboszczyka Jakuba Troyczaka małżonkę.\n"
            "Sub Eodem Actu\n"
            "W sprawie y Akcyi między Niewiernemi Saulem Wigdorowiczem y Cywią niewiastą iego Aktorami a Pozwanym Uczciwym Kazimierzem Honkowiczem oto ratione długu który sobie pretenduią Aktorowie u Pozwanego Saul pretenduie złotych dwa y groszy 20 Cywia pretenduie złotych dwadzieścia trzy y groszy piętnaście któren dług Pozwany przyznaie że go winien, Pozwany zaś regestrzykiem pokazał swoie pretensye do Saula iż odwiózł furami Saulowi w drogi z nim ieżdżąc z towarem na jarmarki złotych ośmnaście których Saul neguie mówiąc żem mu zawsze płacił za każdą drogę Sąd między stronami sprawy wyrozumiawszy y one zrektyfikowawszy nakazuie Pozwanemu ażeby Saulowi oddał zło: 2 y gr 20 po święcie Nawiedzenia..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "75",
        "pagina": "pag. 35v",
        "data_rok": "1746",
        "osoby_i_podmioty": (
            "Saul Wigdorowicz; Cywia Saulowa; Kazimierz Honkowicz; "
            "Antoni Tokarczyk (Uczciwy, aktor); Maciej Strazonik [Strzałkowski?] (Uczciwy, aktor); Antoni Troyczak (Uczciwy, pozwany); Paweł Kępka (nieboszczyk); Maciej Bryczek (wzm.)"
        ),
        "kategoria": "Dekret Saula i Cywii (c.d.) / Wyrok o ćwierć Kępińską na Górach (rozliczenie 7 staiek nawozu)",
        "opis_sprawy": (
            "1) Dokończenie dekretu Saula Wigdorowicza i Cywii vs Kazimierz Honkowicz (zapłata `2 zł 20 gr` na NMP i `23 zł 15 gr` dla Cywii po rozliczeniu u Starszych). "
            "2) Dekret w sprawie Uczciwych Antoniego Tokarczyka i Macieja Strazonika przeciw Uczciwemu Antoniemu Troyczakowi o zastawną ćwierć *Kępińską* na Przedmieściu Górach (`Feria Quarta ante Festum SS. Philippi et Jacobi 1746`): wyliczenie nawozu i upraw na 7 stajkach roli (sąd nakazał Troyczakowi zasiać ogródek w tym roku, a na przyszły rok połowę stajka siódmego; przyszły sukcesor ćwierci Kępińskiej ma płacić wszystkie powinności dworskie i podatki miejskie od św. Jana)."
        ),
        "kwoty_i_podatki": "2 zł 20 gr (Saulowi) + 23 zł 15 gr (Cywii); 40 zł (zastaw ćwierci Kępińskiej); rozliczenie 7 staiek roli",
        "transkrypcja": (
            "35v\n"
            "...[Nawiedze]niu Nayświętszey Panny Maryi złotych 2 groszy 20 Cywi złotych 23 y gr 15. O owe zaś pretensye za fury których ma Pozwany Saula do Starszych przypozwać y tam się u Starszych rozsądzić z nim.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta ante Festum Sanctorum Philippi et Jacobi Apostolorum Proxima Anno Dni 1746\n"
            "W sprawie y Akcyi między Uczciwemi Antonim Tokarczykiem y Macieiem Strazonikiem Aktorami a Pozwanym Uczciwym Antonim Troyczakiem oto ratione ćwierci zastawney nazwaney Kępińską na Przedmieściu Górach leżącey na którey ćwierci nieboszczyk ociec Pozwanego złotych czterdzieści dał nieboszczykowi Pawłowi Kępce na którą summę żadney karty ani zapisu nieotrzymał y do tego tenże nieboszczyk ociec Pozwanego niemaiąc sukcessorów ani niemaiąc zapisu żadnego ani Intromissyi ważył się swoiem uporem nawozić tę ćwierć pomienioną Kępińską nawozić które to nawozy takowe są na ogródku dwa roki był jęczmień po trzeciey za ogródkiem na staiu pierwszym zagonów sześć na zimę w iesieni nawożonych przyoranych, drugie staie iuż cztery lata iako nawóz był wożony y to staie przez te lata siane, trzecie staie pięć lat iako nawożone, na czwartym staiu y na piątym staiu trzy lata iako nawóz wożony na tychże staiach trzy zagony dowiezionych dwa roki minęło, szóste staie cztery lata iako nawożone, siódmego staiu połowę staie dwa roki nawożone y siane. Do teyże ćwierci Kępińskiey należy się kwatera także Kępińska wedle tey ćwierci Kępińskiey leżąca którą trzyma pomieniony Maciey Strazonik do których to półtoru ćwierci iest sukcessorów pięć osób żyiących którzy się o swoy spłaczek z tych półtoru ćwierci upominaią. Sąd między stronami sprawy wyrozumiawszy y one zrektyfikowawszy a ponieważ czas siewby nadszedł więc Sąd nakazuie ażeby pomieniony Antoni Troyczak za swoie nawozy zasiał ogródek na ten rok teraźnieyszy czyniąc tego wolą z tego połowę staika siódmego połowę ma na przyszły rok zasiać. Na potym zaś kto będzie sukcessorem teyże ćwierci Kępińskiey uważaiąc że ta ćwierć niebyła nawożona kiedy ią obeymował nieboszczyk ociec Pozwanego więc tenże sukcessor powinien będzie wszelkie powinności tak dworskie iako y podatki mieyskie płacić od przyszłego Świętego Jana..."
        ),
        "link_swa": LINK_SWA,
    },
]

data = part2 + records_part3
out_path = "/home/ubuntu/workspace/Gen/main_data_j32_part3.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Zapisano {out_path}: {len(data)} rekordów (skany 1-{len(data)}).")
