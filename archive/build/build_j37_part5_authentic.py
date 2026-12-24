#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Jednostka 37 (sygn. 35/40/0/1/37) — Partia 5 (skany #101–#125 z 482)
Autentyczne transkrypcje dyplomatyczne całych stron i metadane.
"""
import json

SWA_LINK = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990317"

records = [
    {
        "nr_skanu": 101,
        "pagina": "fol. 49v",
        "data_rok": "1758 (29 IV – 2 V)",
        "osoby_i_podmioty": "Adam Posuniak [Adam Posoniak] (Majster szewski, apelujący); Kazimierz Młynarski (Sławetny cechmistrz pierwszy kunsztu szewskiego, manifestant)",
        "kategoria": "Dekret / Manifestacja cechowa",
        "opis_sprawy": "Zakończenie dekretu przeciw Adamowi Posuniakowi (pozwany cech kontentował się wyrokiem, Posuniak apelował do Trybunału Zamoyskiego) oraz początek powtórnej manifestacji z 2 V 1758 r. (wtorek po Rogationum) cechmistrza Kazimierza Młynarskiego i cechu szewskiego przeciwko Posuniakowi za uporczywe niestawiennictwo przed cechem i zwołanymi cechmistrzami innych cechów.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "49v\n"
            "siesc na Więzienie Zkąd Nie Wynidzie poki Nie\n"
            "Uczyni Satysfakcyi Według Dekretu Co Mocą Zwierz-\n"
            "chnosci Naszey przykazuiemy Pozwani Kontentowali\n"
            "się Dekretem Aktor Appellował Do Przeswiętne-\n"
            "go Trybunału Zamoyskiego\n\n"
            "Actum In Officio Consulari Jurato Cra-\n"
            "snicensi Fra 3tia post Dcam Rogatio-\n"
            "num proxima 1758 Anno\n\n"
            "Przed tym że Urzędem y Aktami persona-\n"
            "liter Stanąwszy Sław: Kazimierz Młynarski\n"
            "Cechmistrz Pierwszy Konsztu Szewskiego\n"
            "y z Całym Cechem powtornie Manifesto-\n"
            "wali się przeciw Uczciwego Adama Posonia-\n"
            "ka oto ktory niechcąc bydz posłusznym\n"
            "Prawu za obesłaniem po trzy razy Cechy\n"
            "Braterskiey Stanąc Niechciał aż za przy-\n"
            "niewoleniem Za ktore Nieposłuszeństwo Pra-\n"
            "wa Cały Cech Zasiadłszy na Schodkach przy-\n"
            "brawszy do Siebie Cechmistrzow z Jnnych\n"
            "Cechow Założyli Winę na Adama Posoniaka\n"
            "Ktory Nie kontentuiąc się Naprzod refero-\n"
            "wał się do Jmć Pana Gubernatora wczym\n"
            "Zwazywszy Jmć P. Gubernator kazał mu Sta-\n"
            "nąc do Cechu Braterskiego gdzie bydz obwinio-\n"
            "ny Wyrażony Adam Posoniak potym Wyssed-\n"
            "szy do Miasta Niegodziwymi Wszystkich"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 102,
        "pagina": "fol. 50r",
        "data_rok": "1758 (2–22 V)",
        "osoby_i_podmioty": "Adam Posuniak [Adam Posoniak] (Pozwany); Jan Przestawski (Sławetny cechmistrz wtóry); Maciej Łysak (Uczciwy aktor); Maciej Decyk (Uczciwy pozwany); Stanisław Bryszkiewicz (Sławetny rezydent); Szymon Frankiewicz (Sławetny)",
        "kategoria": "Manifestacja / Dylacja / Zdanie rezydencji",
        "opis_sprawy": "Dokończenie manifestacji cechu szewskiego przeciw Adamowi Posuniakowi (słowa przed wtórym cechmistrzem Janem Przestawskim: „nie ja będę słuchał tych psów, ale oni mnie muszą słuchać”), dylacja z 20 V 1758 r. między Maciejem Łysakiem a Maciejem Decykiem o dokumenty na grunt na Rokicinie oraz wpis z 21–22 V 1758 r. o zdaniu rezydencji i rachunków przez Stanisława Bryszkiewicza Szymonowi Frankiewiczowi.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "49 [przekreślone]  50\n"
            "Braci publikował Słowy Solennie przed Sław: Janem\n"
            "Przestawskim Cechm: Wtorym Ktory perswadował\n"
            "Adamowi Posoniakowi Mowiąc Boy się Boga Ada-\n"
            "mie Staway za Cechą Braterską naco odpo-\n"
            "wiedział Adam Posoniak nie Ja będę słuchał\n"
            "tych psow ale Oni mnie Muszą słuchać Kto-\n"
            "rey publiki Obcey Ani się Wyraża przez Ob-\n"
            "serwancyą Prawa O ktory Niegodziwy pro-\n"
            "gres Wyży Wyrażeni Manifestanci przeciw\n"
            "Uczci: Adama Posoniaka Jako Naysolen-\n"
            "niey Iterum atque Iterum Manifestuią się\n\n"
            "Actum In Officio Consulari Jurato\n"
            "Crasnicensi Sabbatho ante Festum\n"
            "SSmae Trinitatis proxima 1758 Anno\n\n"
            "Między Uczciwym Macieiem Łysakiem Aktorem\n"
            "Sprawy a Pozwanym Uczciwym Macieiem Decykiem\n"
            "z drugy Strony Sąd Daie Dilacyą do Srody Następui-\n"
            "ącey aby Pozwany prezentował Dokumenta na\n"
            "Sznur Ktory trzyma na Rokicinie Jakim Pra-\n"
            "wem trzyma Ktorych Dokumentow Pozwany\n"
            "kwerendowac y na termin Naznaczony prezento-\n"
            "wac Sądowi.\n\n"
            "Actum In Fto SSmae Trinitatis 1758\n"
            "Anno\n"
            "Sławetny Stanisław Bryszkiewicz oddał Rezy-\n"
            "dencyą Sławetnemu Szymonowi Frankiewi-\n"
            "czowi y Rachunek Uczynił przy Pospol-\n"
            "stwie die 22 Maij Anno ut Supra"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 103,
        "pagina": "fol. 50v",
        "data_rok": "1758 (4–24 V)",
        "osoby_i_podmioty": "Maciej Łysak (Uczciwy aktor); Maciej Decyk (Uczciwy pozwany); Wojciech Pałka (Uczciwy aktor); Antoni Tokarczyk (Pozwany); Wawrzyniec Biegaj (Uczciwy manifestant)",
        "kategoria": "Dylacje / Manifestacja",
        "opis_sprawy": "Wpisy z 24 V 1758 r. (wigilia Bożego Ciała): dylacja w sprawie Macieja Łysaka przeciw Maciejowi Decykowi o sznur na Rokicinie, dylacja w sprawie Wojciecha Pałki przeciw Antoniemu Tokarczykowi o zabicie wieprza oraz początek wpisu wstecznego z 4 V 1758 r. (Wniebowstąpienie Pańskie) manifestacji Wawrzyńca Biegaja.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "50v\n"
            "Actum In Officio Consulari Jurato Crasn: Fra\n"
            "In Vigilia SSmi Corporis Xsti 1758 Anno\n\n"
            "Między Uczciwym Macieiem Łysakiem y Ma-\n"
            "ciem Decykiem ato ratione Sznura na Roki-\n"
            "cinie na ktory Lubo ieszcze Maciey Łysak Nima\n"
            "dokumentow Więc Sąd Daie dilacyą od Soboty\n"
            "Następuiącey za tydzien aby się Maciey Decyk\n"
            "Starał o Dokumenta y One prezentował Są-\n"
            "dowi na termin Wyży Wyrażony na ktory\n"
            "Obydwie Strony maią Stawac do Sądu bez\n"
            "Pozwu\n\n"
            "Sub Eodem Actu\n"
            "Między Uczciwym Woyciechem Pałką Akto-\n"
            "rem a Pozwanym Antonim Tokarczykiem\n"
            "ato ratione Wieprza Zabitego Aktorowi\n"
            "przez Pozwanego naco aby Aktor Stawił\n"
            "Swiadectwo Jako Pozwany Zabił Wieprza a\n"
            "Niekto Jnny y do Szkody pozwany powinien\n"
            "Wziąć Wizyą Więc daie się dilacya do Soboty\n"
            "Następuiącey na ktory termin Obydwie Stro-\n"
            "ny Maią Stawac do Sądu bez Pozwu\n\n"
            "Actum In Officio Consulari Jurato Crasn: In\n"
            "Fto Festo Ascensionis In Coelum Jesu Christi\n"
            "Domini Nostri 1758 Anno\n\n"
            "Przed tym że Urzędem y Aktami personaliter Sta-"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 104,
        "pagina": "fol. 51r",
        "data_rok": "1758 (4 V)",
        "osoby_i_podmioty": "Wawrzyniec Biegaj (Uczciwy manifestant); Antoni Kawecki (Uczciwy pozwany); Maciejowa Latosiewiczowa (Wdowa, wspomniana posesorka)",
        "kategoria": "Manifestacja o najście gruntu",
        "opis_sprawy": "Dokończenie manifestacji Wawrzyńca Biegaja z 4 V 1758 r. przeciw Antoniemu Kaweckiemu, który w święto Wniebowstąpienia Pańskiego po południu bezprawnie zaorał i zasiał sznur na Rokicinie (nadany wdowie Maciejowej Latosiewiczowej po wyjściu z urzędu), ignorując areszt założony do powrotu rezydenta z Zamościa.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "50 [przekreślone]  51\n"
            "nąwszy Uczciwy Wawrzyniec Biegay Solennie się ma-\n"
            "nifestował przeciw Uczciwego Antoniego Kaweckiego O-\n"
            "to ktory Zapomniawszy Boiazni Pana Boga y Nie uważa-\n"
            "iąc na tak Wielki Dzien Swięty to Jest Swięto\n"
            "Wniebowstąpienia Panskiego po południu Siał Jęczmien\n"
            "na Sznurze Spodziewszym Podług Katolikow zgorsze-\n"
            "nia do Tego ze Zaszedł Urzędny Arest Aby\n"
            "się Wyrażony Antoni Kawecki Nieważił Zasie-\n"
            "wac tego Sznura poki do powrotu Sławetnego\n"
            "Rezydenta z Zamoscia z Przeswiętnego Trybunału\n"
            "gdzie miał na ten czas Sprawę Wczym Nie-\n"
            "Uważaiąc Antoni Kawecki na tak Wielkie do-\n"
            "roczne Swięto ktory Ważył się gwałcić y arest-\n"
            "tu nie aprendowac Nimaiąc Zadney pretensyi\n"
            "do tego Sznura gdyż Zadnego tak od Juryzdykcyi\n"
            "Dworskiey Jako Mieyskiej Niemiał Nadania y Pozwo-\n"
            "lenia Tylko przypuszczony do Spolki Z woli Ma-\n"
            "cieiowey Latosiewiczowey Wdowy\n"
            "ktora ten Sznur trzyma po Wyjściu Swoim Nada-\n"
            "ny od Urzędu ponieważ te Sznury Mieyskie Zaku-\n"
            "pne ale Wyrażony do Skarbu Należące\n"
            "to Niesłusznie Antoni Kawecki Usurpuie So-\n"
            "bie ten Sznur bez Zadney pretensyi a Jeżeli\n"
            "co nowego Uczynił to Deklarował mu za to Na-\n"
            "grodzic Manifestant ktory o ten Niegodziwy\n"
            "postępek przeciw Wspomnionego Antoniego Ka-\n"
            "weckiego Jako Naysolenniey Iterum atque Iterum\n"
            "Manifestuie się"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 105,
        "pagina": "fol. 51v",
        "data_rok": "1758 (3 VI)",
        "osoby_i_podmioty": "Maciej Łysak (Uczciwy aktor apelujący); Maciej Decyk (Uczciwy pozwany); Marcin Starobrat (Pradziad aktora / świadek); Szymon Starobrat (Dziad aktora)",
        "kategoria": "Dekret gruntowy / Prawo magdeburskie",
        "opis_sprawy": "Początek dekretu z 3 VI 1758 r. (sobota po oktawie Bożego Ciała) w sprawie apelacyjnej Macieja Łysaka przeciw Maciejowi Decykowi o sznur na Rokicinie — analiza testamentu pradziada Marcina Starobrata, zeznań świadków o dziadzie Szymonie Starobracie i braku pisanych dokumentów po stronie Decyka mimo blisko 60-letniej posesji.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "51v\n"
            "Actum In Officio Consulari Jurato Crasn: Sab-\n"
            "batho post Octavam SSmi Corporis Christi\n"
            "1758 Anno\n\n"
            "Między Uczciwym Macieiem Łysakiem Aktorem\n"
            "Sprawy toczący się przez Appellacyą od Sądu Woytowskiego\n"
            "do Sądu Radzieckiego z Jedny a Pozwanym Uczci-\n"
            "wym Macieiem Decykiem z Drugy Strony Sąd Ni-\n"
            "nieyszy Radziecki Przysięgły Krasn: Z obydwu\n"
            "Stron Zważywszy Kontrowersye y pretensye tu-\n"
            "dzież Inkwizycye z Strony Pozwanego przeczyta-\n"
            "wszy ktore Swiadczą że Ociec Pozwanego trzymał\n"
            "Lat Szessdziesiąt blisko Siedmdziesiąt\n"
            "Jednak te Inkwizycye Niepoprzysiężone Ani też\n"
            "Pozwany Zadnych Dokumentow Sądowi Nieprezen-\n"
            "tował Jakim Prawem trzymali Antecessoro-\n"
            "wie Jego Kupnym Zastawnym Czyli Nadanym\n"
            "na ktory Sznur pokazał Aktor dokument to\n"
            "Jest Testament Pradziada Swego Między Zmar-\n"
            "łego Marcina Starobrata y na to Stawił Swiad-\n"
            "ka Jako Prawdziwy Pradziad był Marcin Staro-\n"
            "brat a Szymon Dziad aktora Jego naco ten że Swiadek\n"
            "chciał przysiąc czego Pozwany Niepretendował ani\n"
            "dopuszczał do przysięgi Swiadka y Sam przyznał\n"
            "że Prawdziwy Dziad był Szymon Starobrat Aktora A\n"
            "że Zaś Aktor Nierekwierował tego Sznura y nie\n"
            "Jnteressował się do tey Posesyi to z tey Przyczyny\n"
            "że Niewiedział o tym Sznurze Successive"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 106,
        "pagina": "fol. 52r",
        "data_rok": "1758 (3 VI)",
        "osoby_i_podmioty": "Maciej Łysak (Aktor); Maciej Decyk (Pozwany); Michał Krzywicki (Sławetny wójt kraśnicki); Szymon Starobrat (Dziad aktora)",
        "kategoria": "Dekret gruntowy / Speculum Saxonum",
        "opis_sprawy": "Dokończenie dekretu Maciej Łysak vs Maciej Decyk z obszernym powołaniem się na artykuły Speculum Saxonum / Prawa Magdeburskiego (Art. 14, Lib. 3 Art. 83, Lib. 2 Art. 35, 41, 44, Lib. 1 Art. 20, Art. 28) — sąd przysądza sznur na Rokicinie Maciejowi Łysakowi; Decyk apeluje do Trybunału Zamoyskiego.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "51 [przekreślone]  52\n"
            "na Niego Spadaiącym Lecz Jak prędko dowiedział się\n"
            "Aktor od Zacnie Sł: Michała Krzywickiego Woyta Krasn:\n"
            "o Testamencie Dziada Swego Szymona Starobrata Tak za-\n"
            "raz Sądził Prawo o to tudzież zobowiązany będąc do-\n"
            "brze Informowany od Zacnie Sł: Woyta Krasn: kto-\n"
            "ry Czytał takową Sobie daną dyspozycyą Według Przedmie-\n"
            "szcanom aby ktokolwiek dowiedział o Swoiey Sukces-\n"
            "syi choćby od Stu Lat a\n"
            "tyż by pozywali Swoie Sukcessye A teraz wedle Pra-\n"
            "wa Maydeburskiego Artykuł 14 Porządku Speculo Sa-\n"
            "xonum Libro 3tio Articulo 83 et Libro 2do Articu-\n"
            "lo 35to et Articulo 41mo et Libro primo Articulo\n"
            "20mo et 2do że pod Jednym Dzwonem Mieszkaią\n"
            "y Lat Szessc Niedziel Sądzą y Nie odzywaią się\n"
            "do Sukcessyi od niey odpada a Dawność zaś 10\n"
            "letniey Artykuł 28 Porządku Speculo Saxonum\n"
            "Libro 2do Articulo 44 Et Libro 3tio Articulo\n"
            "35to kto niepokaże Zapisu darowania lub Ku-\n"
            "pna Jakiey Posesyi od niey odpadac powinien\n"
            "choćby Urząd Dawnosci Naco y Pozwany Zadne-\n"
            "go Zapisu y dokumentu na ten Sznur Niepokazał\n"
            "Więc Sąd Pozwanego tego Sznura Posesorem\n"
            "Nie Uznał ale Aktora ktory w tym Roku ma\n"
            "Zkosic trawę na tym Sznurze a Pozwany co Zasiał\n"
            "zbierze a to Respektem Nawozu na ten Sznur do\n"
            "ktorego w przyszłym da Bog Roku y dalszych\n"
            "Latach Jnteressowac się Niepowinien Co Mocą\n"
            "Zwierzchnosci Naszey przykazuiemy Aktor Kon-\n"
            "tentował się Dekretem Pozwany Appellował do\n"
            "Naywyższych Sądow Przeswiętnego Trybunału\n"
            "Zamoyskiego"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 107,
        "pagina": "fol. 52v",
        "data_rok": "1758 (7–31 VII)",
        "osoby_i_podmioty": "Franciszek Pełka (Uczciwy nowo budujący się); Bartłomiej [?] (Uczciwy obdukowany); Szymon Krzeszowski (Sławetny ławnik); Piotr Rodzonek (Sprawca pobicia); Maciej Łysak (Uczciwy obdukowany)",
        "kategoria": "Libertacja podatkowa / Obdukcje ran",
        "opis_sprawy": "Libertacja z 7 VII 1758 r. (piątek po Nawiedzeniu NMP) uczciwego Franciszka Pełki na pół roku od podatków pospolitych (z wyjątkiem pogłównego Rzeczypospolitej) jako nowo budującego się, obdukcja z 31 VII 1758 r. (św. Ignacego) Bartłomieja [nieczytelne] pobitego pałką dębową przez Piotra Rodzonka oraz początek obdukcji Macieja Łysaka.",
        "kwoty_i_podatki": "Zwolnienie z podatków pospolitych (prócz pogłównego) na pół roku",
        "transkrypcja": (
            "52v\n"
            "Actum In Officio Consulari Jurato Cra-\n"
            "snicensi Fra 6ta post Festum Visitationis\n"
            "Beatissimae Virginis Mariae proxima 1758 Ao\n\n"
            "Przed tym że Urzędem y Aktami Stanąwszy Uczci-\n"
            "wy Franciszek Pełka Upraszał Urzędu Wyra-\n"
            "żonego o Libertacyą Jako Nowo buduiący się Ktory\n"
            "Urząd Ninieyszy Radziecki Stosuiąc się do Da-\n"
            "wnych Dekretow Kommissarskich y Maiąc\n"
            "Wzgląd na Budowanie się Franciszka Pełki\n"
            "Uwalnia go od Podatkow Pospolitych y Nie\n"
            "winien procz podatku Rzpltey to Jest Pogło-\n"
            "wnego ktora Libertacya pozwolona prze-\n"
            "znaczonemu Franciszkowi Pełce do Roku\n"
            "Niedziel Szesciu\n\n"
            "Actum In Officio Consulari Jura-\n"
            "to Crasn: Ipso Die Festi S. Ignatii\n"
            "1758 Anno\n\n"
            "Obductio Honesti Bartholomei [nieczytelne] ktory\n"
            "przed Urzędem Ninieyszym przy Prezencyi Sł:\n"
            "Szymona Krzeszowskiego Ław: tak że prezen-\n"
            "tował razy rozkrwawione na Głowię Na-\n"
            "prawy ręce wyży łokcia zaszły raz duży na cało-\n"
            "w trzy ktory razy poniosł od Piotra Rodzonka\n"
            "przez Uderzenie pałką Dębową y gdyby był\n"
            "trafił w Jnne Mieysce obductanta Zapewne\n"
            "by go był zabił oco Wyrażonego Piotra Ro-\n"
            "dzonka Winiem Obduktant\n\n"
            "Sub Eodem Actu\n"
            "Obductio Uczciwego Macieia Łysaka ktory"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 108,
        "pagina": "fol. 53r",
        "data_rok": "1758 (31 VII)",
        "osoby_i_podmioty": "Maciej Łysak (Uczciwy obdukowany / pozwany); Szymon Krzeszowski (Sławetny ławnik); Piotr Rodzonek (Obdukowany / poszkodowany szkodą); Antoni Tokarczyk (Sławetny rajca); Marcin Rymarczyk (Sławetny deputowany); Andrzej Rzatkowski [Andrzej Rzadkowski] (Deputowany); Bartłomiej Celek (Oskarżony o szkodę); Grzegorz Jardzik [Gardzik?] (Oskarżony o szkodę); Stanisław Rodzonek (Brat rodzony Piotra)",
        "kategoria": "Obdukcja / Wizja szkód w zbożu",
        "opis_sprawy": "Dokończenie obdukcji Macieja Łysaka przeciw Piotrowi Rodzonkowi oraz dwukrotna wizja szkody w jęczmieniu i tatarce Piotra Rodzonka (15 snopów jęczmienia, 2 kopy tatarki, następnie po wpadnięciu 50 sztuk bydła — 4 kopy tatarki), dokonana przez ławnika Szymona Krzeszowskiego, rajcę Antoniego Tokarczyka, Marcina Rymarczyka i Andrzeja Rzatkowskiego (winni: Bartłomiej Celek, Grzegorz Jardzik, Stanisław Rodzonek i Maciej Łysak).",
        "kwoty_i_podatki": "15 snopów jęczmienia; 2 + 4 kopy tatarki",
        "transkrypcja": (
            "52 [przekreślone]  53\n"
            "przed Urzędem Ninieyszym przy prezencyi Sł: Szy-\n"
            "mona Krzeszowskiego Ław: prezentował razy\n"
            "to Jest rozbity na cali trzy wszyrz y wzdłuż na-\n"
            "członkow dwa na Łopatce Lewey pod Łopat-\n"
            "ką spuchnięte oco daie Winę Piotrowi Ro-\n"
            "dzonkowi ktory Jako wyży na obduktan-\n"
            "tow Napadł\n\n"
            "Sub Eodem Actu\n"
            "Wizyia Szkody w Jęczmieniu y Tatarce Uczci-\n"
            "wego Piotra Rodzonka na ktory Kon-\n"
            "descendowali Sł: Mężowie Szymon Krzeszow-\n"
            "ski Ławnik Antoni Tokarczyk Radzca Mar-\n"
            "cin Rymarczyk Ktorzy Uznali Szkody\n"
            "Jęczmienia Snopow 15 Tatarki Kop 2\n"
            "tegoż dnia po odeysciu Wyrażonych Mę-\n"
            "żow wpadło bydła Sztuk z pięcdziesiąt\n"
            "ktore Wykośiły Szkodę Uczyniło do ktorey\n"
            "Drugiego dnia Kondescendowali Sł: Mężo-\n"
            "wie Wyrażony Szymon Krzeszowski y Ję-\n"
            "drzey Rzadkowski Ktorzy Uznali Tatar-\n"
            "ki Kop Cztery to Jest Natego Łąko\n"
            "żyd z Rzadko aby Sobie Zebrali Ci ktorzy\n"
            "Szkodę Uczynili Jęczmienia pustego\n"
            "o tę Szkodę daie Winę Uczciwym Bar-\n"
            "tłomieiowi Celkowi Grzegorzowi Jardzy-\n"
            "kowi y Stanisławowi Rodzonkowi Bra-\n"
            "tu Swemu Rodzonemu y Macieiowi\n"
            "Łysakowi z ktorego Okazyi powtorna"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 109,
        "pagina": "fol. 53v",
        "data_rok": "1758 (14 XI) – 1759 (18 VI)",
        "osoby_i_podmioty": "Piotr Rodzonek (Poszkodowany); Grzegorz Pilaszkiewicz [Grzegorz Piliński] (Sławetny burmistrz kraśnicki); Łukasz Krzeszowski (Sławetny rezydent); Franciszek Barankiewicz (Sławetny ławnik kraśnicki); Antoni Potokowicz (Sławetny mieszczanin kraśnicki)",
        "kategoria": "Wizja / Zdanie rezydencji / Nadanie łąki",
        "opis_sprawy": "Zakończenie wizji Piotra Rodzonka, wpis z 14 XI 1758 r. (wtorek po św. Marcinie) o przejęciu rezydencji przez burmistrza Grzegorza Pilińskiego [Pilaszkiewicza] od Łukasza Krzeszowskiego oraz początek nadania z 18 VI 1759 r. (poniedziałek przed św. Janem Chrzcicielem) łąki na Rokicinie bez sukcesorów dla Franciszka Barankiewicza i Antoniego Potokowicza.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "53v\n"
            "Stała się Szkoda ze Kot Wyrył z ktorym\n"
            "Wrota były Zabite\n\n"
            "Actum Coram Officio Consulari\n"
            "Jurato Crasnicensi. Feria 3tia\n"
            "Post Festum Sancti Martini Ponti-\n"
            "fficis Proxima 1758 Anno\n\n"
            "Odebrał Sławetny Grzegorz Pilinski [Pilaszkiewicz]\n"
            "Burm: Krasnic: Rezydencyią od Sławet:\n"
            "Łukasza Krzeszowskiego Według Daw-\n"
            "nego Zwyczaiu Die et anno ut supra\n\n"
            "Actum Coram Officio Composito\n"
            "Jurato Crasn: Feria Secunda\n"
            "ante Festum Sancti Joannis Baptistae\n"
            "proxima Anno Domini 1759.\n\n"
            "Przed Urzędem y aktami ninieyszemi\n"
            "stanąwszy personaliter. Sławet: Fran-\n"
            "ciszek Barankiewicz Ł. K: y Antoni Po-\n"
            "tokowicz M. K: którzy zanieśli rekwi-\n"
            "zycyą do Urzędu naszego, prosząc o na-\n"
            "danie Łąki na rokicinie leżący do\n"
            "ktorey Łąki żadnego nie masz Sukcessora\n"
            "Więc widząc Urząd nasz obopulny tych-\n"
            "że potrzebę, tenże sznur nadał do dal-"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 110,
        "pagina": "fol. 54r",
        "data_rok": "1759 (18 VI – 13 VIII)",
        "osoby_i_podmioty": "Franciszek Barankiewicz (Sławetny); Antoni Potokowicz (Sławetny); Grzegorz Gromko (Uczciwy kwitujący); Sebastian Pawlicki (Uczciwy szwagier G. Gromka); Franciszek Pankiewicz (Urodzony manifestant); Wojciech Wilk (Uczciwy mieszczanin kraśnicki, pozwany)",
        "kategoria": "Nadanie łąki / Kwitacja / Manifestacja",
        "opis_sprawy": "Dokończenie nadania sznura łąki na Rokicinie dla Barankiewicza i Potokowicza (po pół sznurka), kwitacja z 13 VIII 1759 r. Grzegorza Gromka dla szwagra Sebastiana Pawlickiego z odbioru 19 złt według komplanacji (podpis krzyżykiem) oraz początek manifestacji urodzonego Franciszka Pankiewicza przeciw Wojciechowi Wilkowi.",
        "kwoty_i_podatki": "19 złt",
        "transkrypcja": (
            "53 [przekreślone]  54\n"
            "szey dyspozycyi skarbowey, ażeby wyży wyra-\n"
            "żeni po pół sznurku w sukcesyi trzymali,\n"
            "putey, pokiey, dalsza Panska nie nastąpi\n"
            "dyspozycyia, y potwierdzenie skarbu. Co\n"
            "Jest do Akt zapisano y per Extractum\n"
            "wydano\n\n"
            "Actum Coram Officio Advoca-\n"
            "ciali et Scabinali Jurato Crasn:\n"
            "Feria Secunda Ante Festum Assum-\n"
            "ptionis B. V. M. In Coelum 1759 Anno\n\n"
            "Przed Urzędem y aktami ninieyszemi\n"
            "stanąwszy personaliter uczciwy Grzegorz\n"
            "Gromko P. K: odebrałszy satysfakcyą od\n"
            "Uczciwego Sobestyana Pawlickiego szwagra\n"
            "swego według komplanacyi Kwituie\n"
            "wiecznemi czasy Jako odebrał złot 19.\n"
            "naco dla lepszey wiary znakiem krzy-\n"
            "ża swiętego utwierdza.\n"
            "Grzegorz Gromko (+)\n\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi\n"
            "stanąwszy personaliter urodzony Fran-\n"
            "ciszek Pankiewicz solennie y jak nay\n"
            "solen: manifestował się y protestował\n"
            "przeciw uczciwego Woyciecha Wilka\n"
            "mieszczanina"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 111,
        "pagina": "fol. 54v",
        "data_rok": "1759 (13–20 VIII)",
        "osoby_i_podmioty": "Franciszek Pankiewicz (Urodzony manifestant); Wojciech Wilk (Uczciwy mieszczanin); Piotr Tokarczyk młodszy (Uczciwy z Przedmieścia Piasków, aresztujący); Stanisław Wolak (Uczciwy pozwany)",
        "kategoria": "Manifestacja / Areszt zboża",
        "opis_sprawy": "Dokończenie manifestacji Franciszka Pankiewicza przeciw Wojciechowi Wilkowi (spór o zbiór żyta z części wnieszkowiczowskiej i obelgi „ty szelmo kanalijo”) oraz początek aresztu z 20 VIII 1759 r. (poniedziałek przed św. Bartłomiejem) Piotra Tokarczyka młodszego z Piasków na staje owsa zasiane bez jego wiedzy przez Stanisława Wolaka.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "54v\n"
            "mieszczanina Kraśnickiego, oto Jako ma-\n"
            "nifestant maiąc na swoiey części nazwa-\n"
            "ney wnieszkowiczowska zasiawszy Woyciech\n"
            "Wilk bez wiedzy manifestanta żyto na jed-\n"
            "nym stayku półtancym gdy manifestant\n"
            "też same półtance zasiał, gdy do zbioru\n"
            "przyszło omiliwszy się manifestant, pół-\n"
            "tanie wyży wyrażonego Woyciecha Wilka\n"
            "kazał wyżąć y potym manifestant\n"
            "widząc że nie na swoimo półtancu użąt\n"
            "przyszedłszy do Woyciecha Wilka mowił\n"
            "Ja tobie te żyto ustępuię tylko mi żniwa\n"
            "kow odday, a ten Woyciech Wilk zaś\n"
            "urzędnie niegodziwemi nakarmił sło-\n"
            "wami mowiąc ty szelmo kanalijo, y\n"
            "do tego diabłami łajał, w ktory ma-\n"
            "teryi manifestant Inkwizycyami dowo-\n"
            "dzić będzie o krzywdę swoią oco Iterum\n"
            "atque Iterum manifestat et protestat\n\n"
            "Actum Coram Officio Advocatiali\n"
            "et Scabinali Jurato Crasn: Feria\n"
            "Secunda Ante Festum Sancti Apostoli\n"
            "Bartolomei proxima 1759 anno.\n\n"
            "Uczciwy Piotr Tokarczyk młodzian z Przed-\n"
            "miescia Piaskow, aresztował uczciwemu\n"
            "Stanisławowi Wolakowi P. K: staie owsa,\n"
            "ktore staię zasiał bez wiedzy aktora, a te-\n"
            "raz"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 112,
        "pagina": "fol. 55r",
        "data_rok": "1759 (20–25 VIII)",
        "osoby_i_podmioty": "Piotr Tokarczyk młodszy (Aresztujący z Piasków); Stanisław Wolak (Pozwany); Matyasz Ptaszyk [Mateusz Ptaszyk] (Pracowity poddany ze wsi Stróży); Marianna Ptaszykowa (Żona Matyasza ze Stróży); Paweł Fruga (Uczciwy mieszczanin kraśnicki, pozwany)",
        "kategoria": "Areszt / Manifestacja i obdukcja ran",
        "opis_sprawy": "Dokończenie aresztu Piotra Tokarczyka przeciw Stanisławowi Wolakowi oraz początek manifestacji i obdukcji ran z 25 VIII 1759 r. (sobota nazajutrz po św. Bartłomieju) pracowitych Matyasza i Marianny Ptaszyków, poddanych ze wsi Stróży, pobitych i potarganych za włosy w gospodzie w Stróży u Szynkarki przez Pawła Frugę.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "54 [przekreślone]  55\n"
            "raz chce zbierać sam a to staie na tarczyzku było\n"
            "zasiane, Więc wyży wyrażonemu Piotrowi\n"
            "Tokarczykowi arest przyięty póty pokiey\n"
            "Sąd sprawiedliwosci nie rozsądzi, a ten owies\n"
            "na karczmi aktorowey zostaie.\n\n"
            "Actum Coram Officio Advoca-\n"
            "ciali et Scabinali Jurato Crasn:\n"
            "Die Sabatho In Crastino Festi Sancti\n"
            "Bartholomeyi Apostoli 1759 anno\n\n"
            "Przed Urzędem y aktami ninieysze-\n"
            "mi stanąwszy personaliter. Pracowity\n"
            "Matyasz Ptaszyk z żoną swoią Marianną\n"
            "ze wsi Struży poddani solennie y jak nay\n"
            "solenney manifestował się y protestował\n"
            "przeciwko uczciwego Pawła Frugi M. K.\n"
            "ktory zapomniawszy boiazni Pana Boga\n"
            "y miłosci bliźniego, nie respektuiąc na\n"
            "prawo Magdeburskie Manifestanta w gos-\n"
            "podzie w Struży u Szynkarki poniewierał\n"
            "bił y targał za włosy tak samego mani-\n"
            "festanta, Jako y żonę tegoż. Jako prima-\n"
            "ryio na głowie wierzchu na samym cie-\n"
            "mieniu włosy wydarte w dłuż na członek\n"
            "dwa, w szerz na calow dwa, ucho lewe\n"
            "skrwawione do krwi y napuchłe na całą\n"
            "głowę, y na krzyż guzy dwie, żony tegoż znaki\n"
            "naprzod"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 113,
        "pagina": "fol. 55v",
        "data_rok": "1759 (25 VIII)",
        "osoby_i_podmioty": "Matyasz Ptaszyk (Poddany ze Stróży); Marianna Ptaszykowa (Żona Matyasza); Paweł Fruga (Pozwany); Szymon Nowacki (Uczciwy magister kunsztu szewskiego, manifestant); Kazimierz Młynarski (Sławetny pierwszy magister i cechmistrz szewski)",
        "kategoria": "Obdukcja / Manifestacja cechowa",
        "opis_sprawy": "Dokończenie obdukcji ran Matyasza i Marianny Ptaszyków ze Stróży (liczne siniaki nad okiem, pod okiem, na jagodzie, wyrwane włosy i podarta podwikła) oraz początek manifestacji szewca Szymona Nowackiego przeciwko cechmistrzowi Kazimierzowi Młynarskiemu.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "55v\n"
            "naprzod na prawey stronie nad okiem raz\n"
            "sini y napuchły, w dłuż na członek, wszerz\n"
            "na cal ieden, pod tymże samym okiem\n"
            "raz krwawy, zasiniały y zapuchły y cała\n"
            "powieka Jest zapuchła y krwią zaszła, pod\n"
            "okiem lewym raz sini y krwią zaszły na\n"
            "put cala pod tymże okiem raz zbity zasiniały\n"
            "y zapuchły prawie bez całe oko, na jagodzie\n"
            "prawey raz krwią zaszły y zapuchły na\n"
            "samym rogu czoła na lewey stronie raz\n"
            "sini zapuchły w dłuż na członek wszerz\n"
            "na puł cala z głowy włosy wydarte y ko-\n"
            "siec zdarty y podwicka razem podarta\n"
            "y na całe głowie manifestanta żony guz\n"
            "tynie o ktory krzywdę swoią manife-\n"
            "stant Inkwizycyami dowodzić chce y\n"
            "w tey materyi Iterum atque Iterum ma-\n"
            "nifestat et protestat.\n\n"
            "Sub eodem actu\n"
            "Przed urzędem y aktami ninieyszemi\n"
            "stanąwszy personaliter uczciwy Szy-\n"
            "mon Nowacki M. K. konsztu szewskiego\n"
            "magister ktory solennie y jak nay solenney\n"
            "manifestował się y protestował przeciw sławet:\n"
            "Kazimierza Młynarskiego konsztu tegoż\n"
            "pierwszego magistra alias Cechmistrza kto-\n"
            "ry zapomniawszy boiazni Pana Boga y\n"
            "miłosci bliźniego manifestanta primaryio\n"
            "naprzod"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 114,
        "pagina": "fol. 56r",
        "data_rok": "1759 (25 VIII)",
        "osoby_i_podmioty": "Szymon Nowacki (Majster szewski, komornik); Kazimierz Młynarski (Sławetny cechmistrz szewski); Wojciech Stachowicz (Gospodarz domu)",
        "kategoria": "Manifestacja cechowa / Pobicie",
        "opis_sprawy": "Dokończenie manifestacji Szymona Nowackiego przeciw Kazimierzowi Młynarskiemu: cechmistrz przyszedł do domu Wojciecha Stachowicza, gdzie Nowacki mieszkał jako komornik, porwał go z warsztatu za czuprynę, pobił, podarł koszulę na kawałki, zafantował trzewiki, a potem przysłał cechę na schadzkę braterską, gdzie nikogo nie było.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "55 [przekreślone]  56\n"
            "naprzod manifestant będąc w stachowicza [Stachowiczow] przyszedłszy\n"
            "Kazimierz Młynarski do domu Woyciecha Stacho-\n"
            "wicza naprzod inwazyio uczynił gdyż manifes-\n"
            "tanta siedzącego na warsztacie porwał za czuprynę\n"
            "y bił y tłukł po ziemi y na tymże manifestancie\n"
            "koszulę podarł na kawałki a gospodarz tego\n"
            "domostwa mowił do Kazimierza Młynarskiego\n"
            "Buy się Pana Boga a nie biy, Jeśli masz jako ra-\n"
            "cyią to się uskarz a Młynarski odpowiedział\n"
            "gospodarzowi Ja ciebie przeproszę a twego\n"
            "komornika zbiję że sobie kawałka chleba\n"
            "nie zarobi, a gospodarz mowił do Młynar-\n"
            "skiego nie biy bo potrzeba odpowiedzieć\n"
            "zato y tym się nie kontentuiąc manifestanta\n"
            "trzewiki wziął y powtorną wiolencyą uczy-\n"
            "nił nie pozywaiąc manifestanta Sam\n"
            "na to mieysce został ponieważ sam\n"
            "grabił, nie opowiadaiąc się magistratowi\n"
            "potym sam Kazimierz Młynarski\n"
            "Cechmistrz posławszy Cechę do ma-\n"
            "nifestanta ażeby na schackę braterską\n"
            "stanął w czym manifestant był posłuszny\n"
            "według Prawa Cechowego ale żadnego nie\n"
            "było schadki tylko manifestanta bił y\n"
            "sam sobie sprawiedliwosc czynił nieza-\n"
            "kaiąc braterskiego schadku Co przeciwko\n"
            "Prawu uczynił w ktory materyi Iterum\n"
            "atque Iterum manifestat et protestat."
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 115,
        "pagina": "fol. 56v",
        "data_rok": "1759 (4 IX)",
        "osoby_i_podmioty": "Wojciech Ćwich [Wojciech Cwicha] (Uczciwy); Piotr Gołębiowski (Przyjaciel); Wojciech Bzuś (Przyjaciel); Piotr Rodzonek (Przyjaciel); Jan Jajczyk (Przyjaciel); Jan Lonart (Przyjaciel); Józef Gąska (Oskarżony o szkodę); Antoni Witek (Oskarżony o szkodę); Wawrzyniec Tokarz (Oskarżony o szkodę); Mateusz Zdybł (Oskarżony o szkodę); Matyasz Zdybł z Pasieki (Pracowity poddany, obdukowany)",
        "kategoria": "Wizja szkód / Obdukcja ran",
        "opis_sprawy": "Wizja z 4 IX 1759 r. (wtorek po św. Augustynie) szkody w tatarce Wojciecha Ćwichy na Podlesiu (12 zagonów / 55 snopów wyjedzonych przez bydło rogate — winni Józef Gąska, Antoni Witek, Wawrzyniec Tokarz i Mateusz Zdybł; świadkowie: Piotr Gołębiowski, Wojciech Bzuś, Piotr Rodzonek, Jan Jajczyk, Jan Lonart) oraz początek obdukcji pobitego Matyasza Zdybła z Pasieki.",
        "kwoty_i_podatki": "55 snopów tatarki (12 zagonów)",
        "transkrypcja": (
            "56v\n"
            "Actum Coram Officio Advocatiali et\n"
            "Scabinali Jurato Crasn: Feria 3tia\n"
            "post Festum Sancti Augustini Episcopi\n"
            "Anno Domini 1759.\n\n"
            "Wizyia Uczciwego Woyciecha Cwichi\n"
            "P. K. ktory uprosiwszy sobie przyiacioł ucz-\n"
            "ciwych Piotra Gołębiowskiego Woycie-\n"
            "cha Bzusia Piotra Rodzonka Jana Jay-\n"
            "czyka Jana Lonarta M. K. którzy to przy-\n"
            "iaciele uznali na ćwierci w tarce na\n"
            "Podlesiu zagonow dwanascie wyiednych\n"
            "w niwce ziedionych to Jest snopow\n"
            "55 więcey znajdziem. Winę daie tey\n"
            "szkody uczciwym Jozefowi Gąsce, Anto-\n"
            "niemu Witkowi, Wawrzyncowi Tokarzowi\n"
            "Mateuszowi Zdybłowi ta szkoda Jest uczy-\n"
            "niona od bydła nie rogatego, tatarka była\n"
            "urodzayna Jako Sami przyiaciele uznali\n"
            "y przeszacowali.\n\n"
            "Sub eodem actu.\n"
            "Obdukcyia Pracowitego Matyasza\n"
            "Zdybła z Pasieki Poddanego ktory przy-\n"
            "szedłszy do urzędu naszego prezen-\n"
            "tował rany na głowie na prawey\n"
            "stronie w dłuż na członkow trzy, w\n"
            "głąb do samey kości y cała twarz\n"
            "zbroczona y głowa także y szyia\n"
            "y piersi całe krwią zbroczone y na\n"
            "całą głowę"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 116,
        "pagina": "fol. 57r",
        "data_rok": "1759 (1–4 IX)",
        "osoby_i_podmioty": "Matyasz Zdybł z Pasieki (Obdukowany); Józef Skarzyński (Ślusarczyk, sprawca); Marcin Morel (Sławetny podżegacz); Matyasz Fruziński [Krusiński?] (Uczciwy obecny); Łukasz Krzeszowski (Sławetny burmistrz); Antoni Suliczyński (Sławetny ławnik); Adam Radła (Sławetny ławnik); Andrzej Piątek [Andrzej Piatek] (5-letnie dziecko); Zofia Piątkowa (Matka Andrzeja)",
        "kategoria": "Obdukcje ran (pobicie i pokąsanie przez wieprza)",
        "opis_sprawy": "Dokończenie obdukcji Matyasza Zdybła z Pasieki (winni: Józef Skarzyński ślusarczyk i Marcin Morel, który kazał bić; obecni ławnicy Antoni Suliczyński i Adam Radła oraz burmistrz Łukasz Krzeszowski) oraz początek obdukcji z 1 IX 1759 r. (sobota przed Narodzeniem NMP) 5-letniego Andrzeja Piątka, syna Zofii, ciężko pokąsanego przez wieprza.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "56 [przekreślone]  57\n"
            "całą głowę guz tynie winę daie Jozefo-\n"
            "wi Skarżyńskiemu ślusarczykowi y do tego\n"
            "pobicia był motorem Sławet: Marcin Mo-\n"
            "rel ponieważ kazał bić y przy tym był\n"
            "uczciwy Matyasz Fruziński y do tego\n"
            "tenże winowayca sam się przyznał\n"
            "że mu Sławet: Marcin Morel Jako\n"
            "Sławet: Łukasz Krzeszowski B. K.\n"
            "sam zeznał przy tey obdukcyi byli\n"
            "Sławet: mężowie Antoni Suliczyń-\n"
            "ski, Adam Radła Ławnicy Kras:\n\n"
            "Actum Coram Officio Advo-\n"
            "caciali et Scabinali Jurato Crasn:\n"
            "Die Sabatho Ante Festum Nati-\n"
            "vitatis B. V. Mariae proxima\n"
            "Anno Domini 1759\n\n"
            "Obdukcyia Andrzeia Piatka dzie-\n"
            "cięcia na Jmię Zofii lat maiącey 5 ktory przy-\n"
            "szedłszy do urzędu naszego tegoż dzie-\n"
            "cięcia prezentował rany krwawe sine po-\n"
            "kąsane od wieprza niży opisanego\n"
            "naprzod na głowie na samym czole guz\n"
            "do krwi zbity na członku jednym w\n"
            "dłuż y szerz koło tego guza ranka mała\n"
            "od kła do krwi zraniona na samym czole\n"
            "ranka"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 117,
        "pagina": "fol. 57v",
        "data_rok": "1759 (1–3 IX)",
        "osoby_i_podmioty": "Andrzej Piątek (Dziecko); Zofia Piątkowa (Matka); Paweł Fruga (Uczciwy mieszczanin, właściciel wieprza); Mateusz Głosik [Mateusz Głosik?] (Parobek W. Tokarza, obdukowany); Wojciech Tokarz (Uczciwy przedmieszczanin kraśnicki, gospodarz)",
        "kategoria": "Obdukcje ran",
        "opis_sprawy": "Dokończenie obdukcji 5-letniego Andrzeja Piątka pokąsanego przez wieprza Pawła Frugi oraz początek obdukcji z 3 IX 1759 r. (poniedziałek przed Narodzeniem NMP) parobka Mateusza Głosika u Wojciecha Tokarza (pobita głowa, zadrapania koło ucha i na skroni).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "57v\n"
            "ranka do krwi zraniona w dłuż y szerz 2\n"
            "na członku małym na nosie raz krwawy\n"
            "bez cały nos długością na członek ieden\n"
            "szerokością na put członka pod samym okie\n"
            "prawym rana do krwi w dłuż na członek\n"
            "w szerz na put cala pod nosem zadrap\n"
            "krwawy mały na dziąsłach raz krwawy\n"
            "y ząb poruszony y na dziąsłach rana nie-\n"
            "wielka od kła twarz cała zapuchła\n"
            "ręka prawa od łokcia do samey dłoni\n"
            "spuchła y zasiniała na tey ręce\n"
            "od kła zdrap krwawy mały ieden y\n"
            "ręka zwichniona winę daie uczciwe-\n"
            "mu Pawłowi Frudze M. K.\n\n"
            "Actum Coram Officio Advo-\n"
            "caciali et Scabinali Jurato Crasn:\n"
            "Feria Secunda Ante Festum B.\n"
            "V. Nativitatis proxima 1759 Ao\n\n"
            "Obdukcyia Parobka Mateusza Gło-\n"
            "sika u uczciwego Woyciecha Toka-\n"
            "rza P. K. ktory przyszedłszy rany swoie\n"
            "zbite y krwawe naprzod głowa cała\n"
            "prawie wytargana y potłuczona po\n"
            "tym na prawey stronie zdrapow krwa-\n"
            "wych dwa ieden na członku iednym\n"
            "drugi mały na członku małym na drugi\n"
            "stronie"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 118,
        "pagina": "fol. 58r",
        "data_rok": "1759 (3 IX)",
        "osoby_i_podmioty": "Mateusz Głosik (Parobek); Jan Młynarczyk (Pracowity poddany z Wyżnicy); Paweł Kołtak [Koszak?] (Pracowity poddany z Wyżnicy); Mateusz Marek (Uczciwy przedmieszczanin kraśnicki, obdukowany); Krystyna Markowa (Żona Mateusza)",
        "kategoria": "Obdukcje ran",
        "opis_sprawy": "Dokończenie obdukcji parobka Mateusza Głosika (winni pracowici Jan Młynarczyk i Paweł Kołtak ze wsi Wyżnicy, którzy naszli aż na rezydencję wójtowską) oraz początek obdukcji uczciwego Mateusza Marka i żony jego Krystyny.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "57 [przekreślone]  58\n"
            "na głowie guz zasiniały y zapuchły długoś-\n"
            "cią na pultora członka szerokością na dwa\n"
            "cale nad tymże razem raz zbity y\n"
            "krwią zaszły długością na członku dużym\n"
            "szerokością na członku małym za uchem\n"
            "lewym zdrap krwawy mały głowy tył\n"
            "napuchły na prawey stronie raz sini krwią\n"
            "zaszły twarz cała krwią zbroczona war-\n"
            "gi całe skrwawione zbite y zapuchłe na\n"
            "lewey stronie na nosie zdrap krwawy\n"
            "nos spuchły cały y do tego z nosa krew\n"
            "broczyła piersi prawie całe stłuczone\n"
            "na głowie całe guzy y nieślichmania\n"
            "włosy przed sobą y rękawy krwią\n"
            "zbroczone koszula pod szyią y pier-\n"
            "siach krwią zbroczona winę daie\n"
            "pracowitym Janowi Młynarczykowi\n"
            "Pawłowi Kołtakowi [Koszakowi?] ze wsi Wyżnicy\n"
            "poddanym y do tego naszedszy rezy-\n"
            "dencyi Woytowskiey posponowali\n"
            "Jak chcieli. Sub eodem actu.\n\n"
            "Obdukcyia uczciwego Mateusza Mar-\n"
            "ka P. K. y żony Jego Krystyny ktorzy przy-\n"
            "szedłszy do urzędu naszego prezento-\n"
            "wali rany swoie naprzod na prawey\n"
            "stronie razow krwawych 5 na lewey\n"
            "stronie raz krwawy na członku iednym\n"
            "pod"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 119,
        "pagina": "fol. 58v",
        "data_rok": "1759 (3 IX)",
        "osoby_i_podmioty": "Mateusz Marek (Obdukowany); Krystyna Markowa (Żona Mateusza, obdukowana); Andrzej Rzatkowski [Andrzej Rzadkowski] (Sławetny szafarz miejski); Grzegorz Pilaszkiewicz (Sławetny burmistrz kraśnicki); Jan Szubertowski (Sławetny ławnik); Szymon Krzeszowski (Sławetny ławnik); Antoni Latosiewicz (Uczciwy mieszczanin); Antoni Suliczyński (Sławetny ławnik); Franciszek Barankiewicz (Sławetny ławnik)",
        "kategoria": "Obdukcja / Taksa rzeczy zaresztowanych",
        "opis_sprawy": "Dokończenie obdukcji Mateusza i Krystyny Marków (pobici na gruncie szafarza miejskiego Andrzeja Rzatkowskiego w obecności burmistrza Grzegorza Pilaszkiewicza i ławników Jana Szubertowskiego i Szymona Krzeszowskiego) oraz początek taksy tacy miedzianej wyprowadzonej przez Antoniego Latosiewicza z ławnikami Antonim Suliczyńskim i Franciszkiem Barankiewiczem.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "58v\n"
            "pod garłem pod tymże razem zdrap\n"
            "jeden na członku jednym na lewey\n"
            "stronie na twarzy zdrapow małych\n"
            "pięć jagoda lewa zapuchła żupan\n"
            "na rękawie na prawey stronie podar-\n"
            "ty na głowie guz tynie żony tegoż\n"
            "razy sine y krwią zaszłe pod okiem\n"
            "lewym siniak krwią zaszły dłu-\n"
            "gością na członku srednim szerokoś-\n"
            "cią na calu jednym na plecach na\n"
            "prawey stronie raz sini krwią zaszły\n"
            "szerokością y długością na trzy cale od\n"
            "kamienia uderzenia plecy pod samą\n"
            "głową razy zbite krwią zaszłe obita\n"
            "kolanami na głowie guz tynie od\n"
            "włoczenia za włosy to pobicie było\n"
            "na gruncie wyży wyrażonego winę\n"
            "daie Sławet: Andrzejowi Rzatko-\n"
            "wskiemu Szafarzowi mieyskiemu\n"
            "na tey obdukcyi byli sławet: mę-\n"
            "żowie Grzegorz Pilaszkiewicz B. K. Jan\n"
            "Szubertowski, Szymon Krzeszowski Ł. K.\n\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi\n"
            "stanąwszy personaliter uczciwy Antoni\n"
            "Latosiewicz M. K. uprosił sobie na wi-\n"
            "zyą sławet: mężow Antoniego Suliczyń-\n"
            "skiego y Franciszka Barankiewicza Ł. K.\n"
            "alias"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 120,
        "pagina": "fol. 59r",
        "data_rok": "1759 (3–7 IX)",
        "osoby_i_podmioty": "Antoni Latosiewicz (Uczciwy); Etlina (Niewierna wdowa); Szymon Marzec (Uczciwy przedmieszczanin kraśnicki, manifestant); Stanisław Rodzonek (Uczciwy przedmieszczanin kraśnicki, pozwany)",
        "kategoria": "Taksa fantu / Manifestacja o napaść",
        "opis_sprawy": "Dokończenie oszacowania tacy miedzianej wziętej przez woźnego wójtowskiego w areszt u niewiernej wdowy Etliny za kupców żydowskich gościnnych (oszacowana na 3 zł) oraz manifestacja z 7 IX 1759 r. (piątek przed Narodzeniem NMP) Szymona Marca przeciw Stanisławowi Rodzonkowi o napaść na drodze, targanie za włosy i groźby.",
        "kwoty_i_podatki": "3 zł (taksa tacy miedzianej)",
        "transkrypcja": (
            "58 [przekreślone]  59\n"
            "alias do tacy miedziany ktora Jest zabita wdo-\n"
            "wie niewierney Etliny od kupcow żydow\n"
            "gościnnych gdzie z woytowskiego rozkazu\n"
            "chodził wozny z arestem ale niewier-\n"
            "na Etlina nie chciała przyiąc y cysz mę-\n"
            "żowie oszaxowali tegoż miedziak złot: 3.\n\n"
            "Actum Coram Officio Advo-\n"
            "caciali et Scabinali Jurato Crasn:\n"
            "Feria Sexta Ante Festum Nati-\n"
            "vitatis B. V. Mariae 1759 anno\n\n"
            "Przed Urzędem y aktami ninieyszemi\n"
            "stanąwszy personaliter uczciwy Szy-\n"
            "mon Marzec P. K. solennie y jak nayso-\n"
            "lenniey manifestował y protestował\n"
            "przeciw Uczciwego Stanisława Rodzonka\n"
            "P. K. oto Jako Manifestant idąc sobie\n"
            "przez łąki, Stanisław Rodzonek zastą-\n"
            "piwszy Manifestantowi na drodze\n"
            "porwawszy z tyłu za włosy targał jak\n"
            "chciał, a manifestant nie spodziewał się\n"
            "y potym Stanisław Rodzonek mowił\n"
            "Ja ciebie biję za żonę za te bestyie kurę\n"
            "y to mowił Manifestantowi nieśiesz tatar-\n"
            "kę nie swoie w nocy w ktory\n"
            "materyi manifestant Inkwizycyami\n"
            "dowodzić będzie oco Iterum atque Iterum\n"
            "manifestat et protestat."
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 121,
        "pagina": "fol. 59v",
        "data_rok": "1759 (7–10 IX)",
        "osoby_i_podmioty": "Kazimierz Młynarski (Sławetny pierwszy magister szewski, aktor); Szymon Nowacki (Uczciwy magister szewski, pozwany); Stanisław Rodzonek (Uczciwy przedmieszczanin, manifestant); Szymon Marzec (Uczciwy przedmieszczanin, pozwany)",
        "kategoria": "Dylacja cechowa / Manifestacja",
        "opis_sprawy": "Dylacja z 7 IX 1759 r. w sprawie cechmistrza Kazimierza Młynarskiego przeciw Szymonowi Nowackiemu o pobicie i kalumnie (do poniedziałku na świadków) oraz początek kontrmanifestacji z 10 IX 1759 r. (poniedziałek przed Podwyższeniem Krzyża Św.) Stanisława Rodzonka przeciw Szymonowi Marcowi o nocną kradzież tatarki ze snopków.",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "59v\n"
            "Sub eodem actu.\n"
            "W sprawie przez sławetnego Kazimie-\n"
            "rza Młynarskiego konsztu szewskiego\n"
            "pierwszego magistra aktora sprawy ied-\n"
            "ny A pozwanego uczciwego Szymona\n"
            "Nowackiego konsztu tegoż magistra\n"
            "z drugiej ato racyone pobicia aktora\n"
            "rozney także kalumniyi Sąd nasz obopul-\n"
            "ny uważywszy między stronami kontrower-\n"
            "syie a że aktor odwołał się na więcey\n"
            "świadkow, daie dylacyią do poniedział-\n"
            "ku następuiącego ażeby obie strony bez\n"
            "pozwu stawali na termin następuiący.\n\n"
            "Actum Coram Officio Advo-\n"
            "caciali et Scabinali Jurato Crasnic:\n"
            "Feria Secunda Ante Festum Exal-\n"
            "tationis S. Crucis Anno Domini 1759.\n\n"
            "Przed urzędem y aktami ninieyszemi\n"
            "stanąwszy personaliter uczciwy Stanisław\n"
            "Rodzonek P. K. solennie y jak nay sole-\n"
            "nniey manifestował się y protestował prze-\n"
            "ciw uczciwego Szymona Marca P. K.\n"
            "oto Jako Jadąc Szymon Marzec przez łąki\n"
            "a manifestant spał na łące y potym w\n"
            "krutkim czasie Szymon Marzec szedł\n"
            "przez też same łąkę niesiąc tatarkę w snop-\n"
            "kach w nocy a manifestant wyskoczyw-\n"
            "szy wyrwał garść dobrą tatarki dla"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 122,
        "pagina": "fol. 60r",
        "data_rok": "1759 (10–15 IX)",
        "osoby_i_podmioty": "Stanisław Rodzonek (Manifestant); Szymon Marzec (Pozwany); Antoni Okoń (Sławetny mieszczanin, manifestant); Marcin Kwiatkowski (Uczciwy mieszczanin, pozwany)",
        "kategoria": "Manifestacje",
        "opis_sprawy": "Dokończenie manifestacji Stanisława Rodzonka przeciw Szymonowi Marcowi (okazanie części snopka tatarki w urzędzie), manifestacja Antoniego Okonia przeciw Marcinowi Kwiatkowskiemu o obrazę słowną („ty psie w cudzej pracy siedzisz”) oraz nagłówek sesji z 15 IX 1759 r. (sobota po Podwyższeniu Krzyża Św.).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "59 [przekreślone]  60\n"
            "dla ktory racyi przyniosłszy do urzędu na-\n"
            "szego prezentował Tatarki część snopka\n"
            "Jednego w ktory racyi manifestant zabił\n"
            "Szymona Marca In festo a teraz po\n"
            "nocy sucho mową nosił y korzystał.\n\n"
            "Sub eodem actu\n"
            "Przed urzędem y aktami ninieyszemi\n"
            "stanąwszy personaliter sławet: Antoni\n"
            "Okon M. K. solennie y jak nay solenniey\n"
            "manifestował się y protestował przeciw\n"
            "uczciwego Marcina Kwiatkowskiego\n"
            "M. K. oto Jako manifestanta nie wie-\n"
            "dzieć z Jakiey racyi nazwał psem mo-\n"
            "wiąc te słowa ty psie w cudzej pracy\n"
            "siedzisz w ktory materyi manifestant\n"
            "Inkwizycyami dowodzić będzie a do tego\n"
            "maiąc wadium między sobą wyży wy-\n"
            "rażony Marcin Kwiatkowski zacze-\n"
            "pił manifestanta w ktory racyi\n"
            "Iterum atque Iterum manifestat et\n"
            "protestat.\n\n"
            "Actum Coram Officio Advo-\n"
            "caciali et Scabinali Jurato Crasn:\n"
            "Die Sabatho post Festum Exaltatio-\n"
            "nis S. Crucis 1759 Anno.\n\n"
            "Przed Urzędem y aktami ninieyszemi\n"
            "stanąwszy"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 123,
        "pagina": "fol. 60v",
        "data_rok": "1759 (15 IX)",
        "osoby_i_podmioty": "Jan Szubertowski (Sławetny ławnik); Andrzej Majewski [Andrzey Maiewski] (Uczciwy magister kunsztu kowalskiego); Andrzej Rzatkowski [Andrzey Rzadkowski] (Sławetny exaktor miejski); Antoni Panek (Uczciwy przedmieszczanin kraśnicki, pozwany); Marcin Rymarczyk (Świadek); Franciszek Olcha (Świadek)",
        "kategoria": "Manifestacja o obelgi i zniewagę urzędnika",
        "opis_sprawy": "Początek manifestacji z 15 IX 1759 r. ławnika Jana Szubertowskiego, majstra kowalskiego Andrzeja Majewskiego i exaktora miejskiego Andrzeja Rzatkowskiego przeciwko Antoniemu Pankowi o publiczne obelgi w obecności Marcina Rymarczyka i Franciszka Olchy (nazywanie durniem, wyganianie ze wsi, zarzuty o nieprawidłowości w Chrzanowie).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "60v\n"
            "stanąwszy personaliter. Sławet: Jan Szu-\n"
            "bertowski Ław: Uczciwy Andrzey Ma-\n"
            "iewski konsztu kowalskiego magister\n"
            "Sławet: Andrzey Rzatkowski Exaktor\n"
            "mieyski solennie y jak nay solenniey ma-\n"
            "nifestowali się przeciw uczciwego An-\n"
            "toniego Panka Przed: Krasn: ktory za-\n"
            "pomniawszy boiazni Pana Boga y mi-\n"
            "łosci bliźniego śmiał na przod Andrze-\n"
            "ia Maiewskiego lżyc publikować mo-\n"
            "wiąc te słowa Co ty jesteś jaki dziad\n"
            "w pysk goś w diabli wezmę w kto-\n"
            "rey materyi Jan Szubertowski, Mar-\n"
            "cin Rymarczyk, Franc: Olcha temuż\n"
            "Antoniemu Pance perswadowali ażeby\n"
            "się nie porywał do bicia, ponieważ\n"
            "Antoni Panek mowił ułożenie Jako\n"
            "pies co po raz y powtornie wymuwił\n"
            "się nie tylko na gospodzie ale y w rezy-\n"
            "dencyi Woytowskiey wymawiał się Ja-\n"
            "nowi Szubertowskiemu Antoni Panek\n"
            "mowił ty chłopie ze wsi co jednego\n"
            "wygnał to y mnie chcesz wczym ode-\n"
            "zwał się Andrzey Rzatkowski mowił\n"
            "Co ty mowisz coś Jednego wygnał y\n"
            "mnie chcesz y dyfamujesz nie winie\n"
            "człeka, a Antoni Panek mowił co ty\n"
            "durniu"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 124,
        "pagina": "fol. 61r",
        "data_rok": "1759 (15 IX)",
        "osoby_i_podmioty": "Andrzej Rzatkowski (Sławetny exaktor); Antoni Panek (Uczciwy przedmieszczanin, obdukowany); Jan Szubertowski (Ławnik); Andrzej Majewski (Kowal)",
        "kategoria": "Manifestacja / Obdukcja ran",
        "opis_sprawy": "Dokończenie manifestacji przeciw Antoniemu Pankowi (usiłował zadusić Andrzeja Rzatkowskiego za gardło w bójce) oraz początek obdukcji ran samego Antoniego Panka (rana nad prawym okiem na członku jednym, dwa zadrapania na czole, lewe ucho skrwawione i opuchnięte, z nosa krew).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "60 [przekreślone]  61\n"
            "durniu mowisz a Andrzey mowił Rzatkow-\n"
            "ski co Ja u ciebie za duren jesteś duren że\n"
            "się uymuiesz a Andrzey Rzatkowski odpo-\n"
            "wiedział Co ty mowisz cheba sam tako-\n"
            "wiś jesteś że drugiego dyfamujesz An-\n"
            "toni Panek mowił powtornie tyś samo\n"
            "taki ponieważ na dziesięc lat będziec\n"
            "miał coś wziął chranicy [Chrzanowicy?] y kontacie\n"
            "będę y dowodzić ci będę w ktory ma-\n"
            "teryi złapały ucho y Antoni Panek\n"
            "ledwie nie zadusił Andrzeia Rzatko-\n"
            "wskiego dusząc za garło oco Iterum atque\n"
            "Iterum manifestant et protestant.\n\n"
            "Sub eodem actu\n"
            "Obdukcyia Uczciwego Antoniego Pan-\n"
            "ka Przed: Krasn: ktory przyszedłszy do urzę-\n"
            "du naszego prezentował rany swoie krwa-\n"
            "we y sine naprzod na prawey stronie\n"
            "na samey brwi zdrap do krwi zbity\n"
            "długością na członku jednym wielki\n"
            "srednim szerokością na ćwierć cala\n"
            "y ten raz zapuchły nad całym okiem\n"
            "nad to brwio prawe zdrapow dwa kr-\n"
            "wawych Jeden na czole wyży drugi\n"
            "niży na lewey stronie na twarzy zdrap\n"
            "krwawy mały ucho lewe całe zdarte\n"
            "y krwią zbroczone y zapuchłe pod garłem\n"
            "zdrapow sinich 4 z nosa krew broczyła"
        ),
        "link_swa": SWA_LINK,
    },
    {
        "nr_skanu": 125,
        "pagina": "fol. 61v",
        "data_rok": "1759 (15–17 IX)",
        "osoby_i_podmioty": "Antoni Panek (Uczciwy przedmieszczanin, obdukowany i kontrmanifestant); Jan Szubertowski (Sławetny ławnik); Andrzej Rzatkowski (Sławetny exaktor); Andrzej Majewski (Uczciwy kowal)",
        "kategoria": "Obdukcja / Kontrmanifestacja",
        "opis_sprawy": "Dokończenie obdukcji Antoniego Panka (włosy wytargane, zakrwawiony żupan, plecy i łopatki opuchnięte), jego kontrmanifestacja przeciwko ławnikowi Janowi Szubertowskiemu, exaktorowi Andrzejowi Rzatkowskiemu i kowalowi Andrzejowi Majewskiemu o pobicie na gospodzie i przed chałupą oraz nagłówek sesji z 17 IX 1759 r. (poniedziałek przed św. Mateuszem).",
        "kwoty_i_podatki": "—",
        "transkrypcja": (
            "61v\n"
            "cała twarz zbroczona była krwią włosy\n"
            "wytargane od targania za czuprynę żupan\n"
            "na piersiach y na połach zbroczony na całe\n"
            "plecy y łopatki guz tynie o naybóley wi-\n"
            "nę dayde Sławet: Janowi Szubertow-\n"
            "skiemu Ław: Andrzejowi Rzatkowskiemu\n"
            "Exaktorowi uczciwemu Andrzejowi\n"
            "Maiewskiemu kowalowi.\n\n"
            "Sub eodem actu.\n"
            "Przed urzędem y aktami ninieyszemi\n"
            "stanąwszy personaliter uczciwy An-\n"
            "toni Panek Przed: Krasn: solennie y jak\n"
            "nay solenney reprotestował się y manifes-\n"
            "tował przeciw Sławet: mężow Jana\n"
            "Szubertowskiego Ławnika y Andrzeia\n"
            "Rzatkowskiego Exaktora y uczciwego\n"
            "Andrzeia Maiewskiego kowala kto-\n"
            "rzy zapomniawszy boiazni Pana Boga\n"
            "y miłosci bliźniego nie wiedzieć z Ja-\n"
            "kiey racyi manifestanta na gospo-\n"
            "dzie bili y poniewierali do tego y\n"
            "po pobiciu z Andrzeia Maiewskiego\n"
            "y chałas poszedł w ktory materyi\n"
            "maiąc krzywdę manifestant Iterum\n"
            "atque Iterum manifestat et protestat.\n\n"
            "Actum Coram Officio Advocatiali et\n"
            "Scabinali Jurato Crasn: Feria Secunda\n"
            "ante Festum S. Mathai Apostoli proxima\n"
            "Anno Domini 1759"
        ),
        "link_swa": SWA_LINK,
    },
]

out_path = "/home/ubuntu/workspace/Gen/main_data_j37_part5.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(records)} rekordów do {out_path}")
