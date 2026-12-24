#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 12 Jednostki 29 (skany #276-#300 z 318, fol. 134r-146r, 1730-1746).
Wczytuje main_data_j29_part11.json (275 rekordów) i dopisuje 25 pełnych transkrypcji -> main_data_j29_part12.json (300 rekordów).
"""
import json

SWA_LINK = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990239"

with open('/home/ubuntu/workspace/Gen/main_data_j29_part11.json', encoding='utf-8') as f:
    records = json.load(f)

assert len(records) == 275, f"Oczekiwano 275 rekordów z Partii 11, jest {len(records)}"

part12_records = [
    {
        "nr_skanu": 276,
        "obraz": "35_40_0_1_29_276_2069074.jpg",
        "pagina_folio": "fol. 134r",
        "data_rok": "1744",
        "osoby_i_podmioty": "Herszko Ożyjowicz; Kahał Kraśnicki; ks. Tomasz Banaszowski (kanonik lateraneński, proboszcz kraśnicki); Tomasz Zamoyski (ordynat)",
        "kategoria": "Dekret komisarski (uwolnienie od kary)",
        "opis_sprawy": "Dokończenie dekretu komisarskiego z 3 lutego 1744 r.: komisja uwalnia Herszka Ożyjowicza od kary kryminalnej z powodu choroby umysłowej, nakazując jednak Kahałowi kraśnickiemu trzymać go pod pilną strażą i nie wypuszczać na ulicę. Nadto komisarze zobowiązują się przedstawić ordynatowi Tomaszowi Zamoyskiemu skargi proboszcza ks. Tomasza Banaszowskiego przeciwko Żydom (o kurzenie gorzałek, warzenie piwa, chowanie sług katolickich, targi i jarmarki w święta) oraz pretensje o dziesięciny i skopczyznę.",
        "kwoty_i_podatki": "Brak kwot (nakaz dozoru Kahału i przekazanie skarg proboszcza)",
        "transkrypcja": """z nim działo tę Akcyą uczynił, Wolnym go od Kary
uznaliśmy, który iako głupi y szalony podlegać nie
powinien ani mu to przez iakie kolwiek Osoby exprobro-
wane na większe umartwienie iego y afflikcyą bydz
powinno. Żeby iednak takich albo tym podobnych
Akcyi nieczynił Kahałowi krasnickiemu przy-
kazaliśmy aby go na pilnym Oku y Straży mieli na
Ulicę niewypuszczali, alias Sami Żydzi Kahału kra-
snickiego odpowiedzieć będą powinni. Co zaś należy
do Punktów przez IMCi Xięża Banaszowskiego
Kanonika Lateraneńskiego Proboszcza krasnickiego
o kurzenie gorzałek, piwa robienie, chowanie ludzi
katolickich o targi y Jarmarki w Święta przez Ży-
dów krasnickich praktykowane do nas podanych
Obligowaliśmy się donieść o tym Jasnie Wielmożne-
mu IMCi Panu Ordynatowi nas deputującemu aby
w tym podobną Dyspozycyą Zamkową iako iest Mia-
stu Zamościowi y innym dana, dać raczył. Także
podane nam były przez IMCi Xięża Proboszcza
pretensye względem Dziesięcin y skopczyzny, tu-
dzież tudzież w innych Okolicznościach do
Kościoła krasnickiego należących te Jasnie Wiel-
możnemu IMCi Panu Dziedzicowi także prezen-
tować obowiązuiemy się. Co że tak iest Ninieyszy
Akt nasz rękami tak IMCi Xięża Proboszcza
krasnickiego iako y naszemi podpisany pieczę-""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 277,
        "obraz": "35_40_0_1_29_277_2068922.jpg",
        "pagina_folio": "fol. 134v",
        "data_rok": "1744",
        "osoby_i_podmioty": "ks. Michał Runczewski [? / Dunczewski] (kanonik chełmski i zamoyski, komisarz); Jacek Hondzyński (cześnik zakroczymski, komisarz); Jakub Piotrowski (ekonom ordynacji, delegowany); ks. Tomasz Banaszowski (proboszcz kraśnicki)",
        "kategoria": "Podpisy komisarzy (1744)",
        "opis_sprawy": "Zakończenie dekretu komisarskiego z 3 lutego 1744 r. w Kraśniku z pieczęcią (LS) oraz podpisami komisarzy: ks. Michała Runczewskiego [?] kanonika zamojskiego i pisarza generalnego konsystorskiego chełmskiego, Jacka Hondzyńskiego cześnika zakroczymskiego, Jakuba Piotrowskiego ekonoma ordynacji oraz proboszcza ks. Tomasza Banaszowskiego.",
        "kwoty_i_podatki": "Brak kwot (podpisy i pieczęć komisji)",
        "transkrypcja": """ciami własnemi utwierdziliśmy. Działo się w Mieście Kra-
sniku Dnia Trzeciego miesiąca Lutego Roku Pań-
skiego 1744tego Xiądz Michał Runczewski [? / Dunczewski] Chółm-
ski Zamoyski Kanonik Pisarz Generalny Konsystor-
ski Chełmski Commissarz, Jacek Hondzyński Cze-
śnik Zakroczymski, Jakób Piotrowski Ekonom
Ordynacyey et ad hunc Actum Commissionis Delega-
tus, Xiądz Tomasz Banaszowski Kanonik Regu-
larny Lateraneński Proboszcz krasnicki
(LS)""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 278,
        "obraz": "35_40_0_1_29_278_2068934.jpg",
        "pagina_folio": "fol. 135r",
        "data_rok": "1744",
        "osoby_i_podmioty": "Franciszek Potokowicz (burmistrz); Antoni Jerzykowski (burmistrz); Grzegorz Pilaszkiewicz (burmistrz); Mikołaj Biegaj (burmistrz); Szymon Marszałek (wójt); Mikołaj Okun (ławnik); Jan Morel (ławnik); Mikołaj Grzymek (ławnik); Maciej Laszkowicz (ławnik); Wojciech Potokowicz (ławnik); Szymon Frankiewicz (deputat na Trybunał Zamoyski); Andrzej Sadowski (pisarz miejski); Józef Godowski (exaktor/szafarz); Michał Soponiak (exaktor/szafarz)",
        "kategoria": "Elekcja magistratu (1744)",
        "opis_sprawy": "Uroczysta elekcja magistratu miasta Kraśnika z 25 kwietnia 1744 r. (w święto św. Marka Ewangelisty): burmistrzowie Franciszek Potokowicz, Antoni Jerzykowski, Grzegorz Pilaszkiewicz, Mikołaj Biegaj; wójt Szymon Marszałek; ławnicy Mikołaj Okun, Jan Morel, Mikołaj Grzymek, Maciej Laszkowicz, Wojciech Potokowicz; deputat na Trybunał Zamoyski Szymon Frankiewicz; pisarz miejski Andrzej Sadowski; exaktorowie (szafarze) Józef Godowski i Michał Soponiak.",
        "kwoty_i_podatki": "Brak kwot (skład magistratu na rok 1744)",
        "transkrypcja": """Annus Domini 1744
Electio Solennis et Laudabilis totius Magistratus Ci-
uitatis Crasnicensis Die Sabbathi ipso Festo Sancti
Marci Evangelistae proxima Anno Dni 1744
Burmistrze
Sławetny Franciszek Potokowicz
Sławetny Antoni Jerzykowski
Sławetny Grzegorz Pilaszkiewicz
Sławetny Mikołay Biegay
Wóyt
Sławetny Symon Marszałek
Ławnicy
Sławetny Mikołay Okon
Sławetny Jan Morel
Sławetny Mikołay Grzymek
Sławetny Maciey Laszkowicz
Sławetny Woyciech Potokowicz
Deputat na Trybunał Zamoyski Sławetny Szymon Fran-
kiewicz
Pisarz Mieyski Sławetny Andrzey Sadowski
Exaktorowie seu Szafarze
Sławetny Józef Godowski
Sławetny Michał Soponiak""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 279,
        "obraz": "35_40_0_1_29_279_2069080.jpg",
        "pagina_folio": "fol. 135v",
        "data_rok": "1744 / 1742",
        "osoby_i_podmioty": "Mikołaj Nowaczek (przedmieszczanin); Anna Nowaczkowa (żona Mikołaja); Łukasz Starobrat (nieboszczyk); Wawrzyniec Starobrat (syn Łukasza i Anny); Stanisław Kilianek (świadek); Augustyn Piotrowczyk (świadek); Wojciech Starobrat (nieboszczyk); Symon Starobrat (nieboszczyk); Woycikówna (żona Wojciecha); Jan Czelej",
        "kategoria": "Wywód genealogiczny i dekret spadkowy",
        "opis_sprawy": "Akt z środy przed Bożym Ciałem 1744 r.: na instancję Mikołaja Nowaczka i jego żony Anny (wdowy po Łukaszu Starobracie, z którym ma syna Wawrzyńca) sędziwi świadkowie Stanisław Kilianek i Augustyn Piotrowczyk zeznali genealogię braci Wojciecha i Symona Starobratów oraz pochodzenie ćwierci roli na Zarzeczu (powołano zeznanie z 1742 r.). Sąd uznaje za bliższego sukcesora Wawrzyńca Starobrata (pasierba Nowaczka) zamiast Jana Czeleja, nakazując mu dać 4 zł na Msze św. za dusze przodków.",
        "kwoty_i_podatki": "4 zł (na Msze św. za dusze przodków)",
        "transkrypcja": """Actum Crasnicii Coram Officio Composito
Jurato Crasnicensi Feria Quarta ante Fe-
stum Corporis Christi Proxima Anno Domi-
ni Millesimo Septingentesimo Quadragesimo Quarto
Na Instancyą Ucciwego Mikołaia Nowaczka Przedmieszczanina
Krasnickiego y Anny Małżonki iego która była pierwszego
Małżeństwa za Nieboszczykiem Łukaszem Starobratem po
którym został się Wawrzyniec Syn z teyże Anny spłodzony
Zaproszeni są na zeznanie w leciech podeszli Ludzie y
dobrze pamiętni y Wiadomi, Ucciwi Stanisław Kilianek y
Augustyn Piotrowczyk Przedmieszczanie Krasniccy którzy
takowe słowa zeznali. Iż było dwoch Braci rodzonych Ro-
dzonych Woyciech y Symon Starobratowie, Woyciech ożenił się z
Woycikówną po nich została się Córka ale pomarła y dzieci
inne pomarły. Tenże Woyciech z Woycikówną Małżonką Swoią
mieszkali na Ćwierci Roli na Zarzeczu leżącey która Ćwierć
pola iego Własna była, a ta Woycikówna przystępienką była
Do teyże Ćwierci Odzywaią się dwoch Sukcessorów iedno Ucci-
wego Jana Czeleia Małżonka a drugi Wawrzyniec Starobra-
cik Wnuk Symona Starobrata a Pasierb pomienionego Miko-
łaia Nowaczka. Sąd tedy wyrozumiawszy y z tego Zezna-
nia Informacyą wziąwszy które Zeznanie iest zapisane w
Protokolle Sub Actu Feria Secunda ante Dominicam Pal-
marum Proxima Anno Dni 1742do Do teyże Ćwierci
bliższym Sukcessorem Wawrzyńca Starobracika Pasierba
Mikołaia Nowaczka Sąd Oboyni czyni iako po Dziadu
Stryiecznym iego. Aniżeli Małżonkę Jana Czeleia któ-
rey była Ciotką rodzoną pomienionego Woyciecha Starobrata
Małżonka. Temuż Wawrzyńcowi Starobratowi Sąd nakazuie
ażeby dał za dusze Zmarłych Swoich Antecessorów na Msze
Święte Złotych Cztery bez żadney Odwłoki Co iest do Akt
Ninieyszych Zapisano""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 280,
        "obraz": "35_40_0_1_29_280_2068928.jpg",
        "pagina_folio": "fol. 136r",
        "data_rok": "1744",
        "osoby_i_podmioty": "Wojciech Stec (gumienny ze wsi Wilkołaz); ks. Józef Pałkowski (promotor Bractwa Różańcowego); Maciej Kamiński (administrator klucza kraśnickiego i wilkołaskiego); Jakub Sawicki (administrator klucza kraśnickiego i wilkołaskiego)",
        "kategoria": "Fundacja pobożna (100 zł)",
        "opis_sprawy": "Akt z poniedziałku w oktawie Bożego Ciała 1744 r.: pracowity Wojciech Stec ze wsi Wilkołaza (tamtejszy gumienny) oddaje do rąk ks. Józefa Pałkowskiego promotora Bractwa Różańca Świętego sumę 100 zł w obecności administratorów klucza kraśnickiego i wilkołaskiego Macieja Kamińskiego i Jakuba Sawickiego, z zastrzeżeniem, aby kapitał ten nigdy nie ginął i nie był dawany na wyderkaf bez zgody proboszcza, promotora, przeorów i podskarbich.",
        "kwoty_i_podatki": "100 zł (fundacja Wojciecha Steca z Wilkołaza)",
        "transkrypcja": """Actum Crasnicii Coram Officio Composito Jura-
to Crasnicensi Feria Secunda post Dominicam
infra Octavam Corporis Christi Proxima Anno
Domini 1744to
Przed Urzędem Osobiście stanąwszy pracowity Woyciech Stec ze Wsi
Wilkołaza na ten czas Gumienny tameczny maiąc Wielkie Nabożeń-
stwo doznaiąc Łaski w Swoich Gospodarskich Osobliwey prote-
kcyey Nayświętszey Maryi Panny Różancowey w Mieście Krasni-
ku zostaiącey przy Kościele pod Tytułem Wniebowzięcia Nay-
świętszey Maryi Panny y pod dyrekcyą Kanoników Regular-
nych Lateraneńskich, Oddał do rąk IMCi Xięża Józefowi
Pałkowskiemu Promotorowi Bractwa Różańca Świętego Zło-
tych Sto przy bytności Ich Mciów PP Macieia Kamińskiego
y Jakuba Sawickiego Kluczów Krasnickiego y Wilkoła-
skiego Administratorów, których pieniędzy takową dys-
pozycyą czyni naprzód żeby te pieniądze nigdy nieginęły
ale w konserwacyey u Bractwa zawsze były, y nie dane były
nigdy na Wyderkauff bez Konsensu IMCi Xięża Promo-
tora na ten Czas będącego y Starszych Brackich to iest Prze-
ora, Vice Przeora y PP Podskarbich na ten Czas będących
Tę zaś Summę leguię Iż Ich Mość PP Podskarbiowie z
konsensem IMCi Xięża Proboszcza Krasnickiego y IMCi
Xięża Promotora y Ich Mciów PP Przeorów PP Podskar-
biowie mogą dać na Wyderkauff na Rok lub mniey
Inquantum się dawać bez Konsensu Wyżey pomienionych
Wszystkich Ich Mciów te Złotych Sto ważyli by się ex
tunc żeby nie Oddane były albo przepaść miały Obli-
guię PP Podskarbich na ten Czas będących żeby ich Sa-
mi Oddali. Obligacyą zaś takową stanowi ażeby co
Rocznie na Wieczne Czasy IMĆ Xiądz Promotor na""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 281,
        "obraz": "35_40_0_1_29_281_2069088.jpg",
        "pagina_folio": "fol. 136v",
        "data_rok": "1744",
        "osoby_i_podmioty": "Wojciech Stec; Anna Stecowa (żona Wojciecha); Sebastyan (nieboszczyk); Maryanna (nieboszczka); Stefan (nieboszczyk); Franciszek Chubelec [? / Kubełek] (szwagier Steca)",
        "kategoria": "Fundacja pobożna (dokończenie)",
        "opis_sprawy": "Dokończenie fundacji Wojciecha Steca z Wilkołaza (1744): z wyderkafu od 100 zł ma być odprawiona corocznie Msza św. po św. Wojciechu za dusze Sebastyana, Maryanny i Stefana oraz za żywych Wojciecha i Annę Steców (2 zł rocznie dla promotora), a reszta ma iść do skrzynki brackiej na światło; nadto zastrzeżenie, aby nie dawać pieniędzy do płonych rąk bez fantu. Podpisy krzyżykami: Wojciech Stec oraz szwagier jego Franciszek Chubelec [?].",
        "kwoty_i_podatki": "2 zł (roczne stypendium mszalne z wyderkafu od 100 zł)",
        "transkrypcja": """ten Czas będący odprawił Mszy Świętych dwie jedną na Rok
ieden, to iest iednę po Świętym Woyciechu Biskupie za Dusze
Sebastyana y Maryanny y Stefana tudzież y memento Vivorum
Woyciecha Steca y Anny Małżonki iego poki będą żyli a po
Zgonie Życia ich in Communi pro Defunctis superius expres-
sis et etiam pro Carentibus nullum Suffragium habentibus
Te Złotych dwa punktualnie quod Annis aditornie powin-
ni wydawać z Wyderkauffu od tey Summy Odebrane-
go do rąk IMCi Xięża Promotora na ten Czas będącego
a reszta Wyderkauffu od tey Summy Złotych Sto po-
winna pójść do Skrzynki Brackiey Różańca Świętego na
Swiatło. A ponieważ te Złotych Sto niemogą się loko-
wać na Gruntach żadnych krasnickich ani na Domo-
stwach. Tedy pozwalono one dać komu kolwiek ad manus
fideles ażeby nie zginęły y Wyderkauff co Roczny był
płacony, Oraz ażeby ta Summa co Rocznie komportowana
była pod czas Elekcyey Brackiey. Inquantum zaś żeby te pie-
niądze nie były Komportowane na Elekcyą to Czasu pozwalam
naymniey do dwoch Niedziel po Elekcyey, Tudzież żeby
tych pieniędzy nie dawano do płonych rąk ale takowemu
żeby dał fant albo żeby go było na czym patrzyć. Powtor-
nie Obliguię Wszystkich Starszych Bractwa Różańca
Swiętego y na Sąd Bożki powołuię inquantum by Według
Woli moiey zadosyć nieczynili. Który Zapis czyniący
y do Woli Matki Nayświętszey Różancowey krasnickiey
stosuiąc się jako nayniższy podnożek y niegodny słu-
ga pisać nieumiejący Swą ręką Własną kładę Znak
Krzyża Świętego Woyciech Stec +   Franciszek Chu-
belec [? / Kubełek] Szwagier tegoż Woyciecha Steca przy Zapisie tym
będący kładę krzyż +""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 282,
        "obraz": "35_40_0_1_29_282_2069045.jpg",
        "pagina_folio": "fol. 137r",
        "data_rok": "1744 / 1730 / 1741",
        "osoby_i_podmioty": "Jan Jeziorkowski; Mosiek Maryanczyn (syn Maryanny); Michał Zamoyski (łowczy koronny); Tomasz Zamoyski (ordynat); Jakub Piotrowski; Nosyn Moskowicz",
        "kategoria": "Oblata listu ordynata i ekstraktu",
        "opis_sprawy": "Akt z środy po św. Augustynie 1744 r.: oblata listu Michała Zamoyskiego łowczego koronnego z 20 V 1730 r. do Jana Jeziorkowskiego zakazującego Mośkowi Maryanczynemu budowania budynków w tyle domów Pinkwasowych i Ficowych ze szkodą dla nich i ozdoby miasta (z aprobatą Tomasza Zamoyskiego z 23 VIII 1744 r. i podpisem J. Piotrowskiego). Poniżej początek ekstraktu zapisu z 1741 r. dla Nosyna Moskowicza na plac pusty.",
        "kwoty_i_podatki": "Brak kwot (zakaz zabudowy z 1730/1744 r.)",
        "transkrypcja": """Actum Crasnicii Coram Officio Aduocatiali
et Scabinali Jurato Crasnicensi Feria Quarta
post Festum Sancti Augustini Proxima Anno
Dni 1744
Kopia Listu do Jana Jeziorkowskiego P. Jeziorkowski
Ponieważ iak z Relacyey Samego Waści iako y Atestacyey Mieyskiey
Oczywiscie pokazuie się przeszkoda Domom Pinkwasowym y Fi-
cowym (którzy dla Intraty moiey y ozdoby Miasta daleko ko-
sztowniey buduią się) przez stawianie budynków w tyle do-
mów pomienionych Moska Maryanczynego Syna. Więc pilno
Wści Zalecam ażebyś zziechawszy tam do Miasta absolute za-
kazał pomienionemu Moskowi aby takowego Domu dla prze-
szkody drugim nieważył się budować, y co kolwiek iuż za-
czął budować każ Waść to wszystko rozrzucić. Na tych zaś
Placach które pokupił albo niech takie Chałupki stawia iako
przed tym Zelman [?] iuż kupił był y lub niechay ie przeda.
A ieżeli chce niech się w innym Mieyscu buduie a nie na prze-
szkodzie Miasta buduie. Co y powtornie Serio zalecam a że-
by mu to do Exekucyey przyprowadzono było Datt. w Zamościu
d. 20 Maii 1730 A°
Michał Zamoyski
[Łowczy] Koronny
Ten List approbuję Tomasz Zamoyski
Pro autentico przedemną d. 23 Augusti 1744 J. Piotrowski
Kopia Zapisu na Plac pusty Wiecznemi Czasy kupiony z Akt Miey-
skich per Extractum Wydany 1741 Anno
Przed tymże Urzędem Oboygym y Aktami Ninieyszemi przysię-
głemi krasnickiemi Osobiście stanąwszy Niewierny Nosyn
Moskowicz Zdrowy będąc na Ciele y Umyśle nieprzymuszo-""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 283,
        "obraz": "35_40_0_1_29_283_2068941.jpg",
        "pagina_folio": "fol. 137v",
        "data_rok": "1741 / 1744",
        "osoby_i_podmioty": "Nosyn Moskowicz; Chaim Moskowicz; Royza Moskowiczówna; Berek Majerowicz (sąsiad); Abram Moskowicz; Lea z Pinkwasów; Benedykt Strzałkowski (burmistrz); Franciszek Kosidło (burmistrz); Adam Soponiak (burmistrz); Jan Morel (ławnik); Józef Laszkowicz (ławnik); Andrzej Sadowski (pisarz); Andrzej Surowiak (sługa miejski)",
        "kategoria": "Oblata zapisu placu (210 złp)",
        "opis_sprawy": "Dokończenie ekstraktu z 1741 r.: Nosyn Moskowicz (z wyłączeniem roszczeń brata Chaima i siostry Royzy) sprzedaje plac pusty Małeckiego [? / Soleckiego] w ul. Lubelskiej (między domem Berka Majerowicza a drogą pospolitą) Abramowi Moskowiczowi i Lei z Pinkwasów za 210 złp (intromisja: burmistrzowie Benedykt Strzałkowski, Franciszek Kosidło, Adam Soponiak; ławnicy Jan Morel, Józef Laszkowicz; pisarz Andrzej Sadowski; sługa Andrzej Surowiak). Poniżej nagłówek aktu z środy w święto św. Urszuli 1744 r.",
        "kwoty_i_podatki": "210 złp (cena placu pustego w ul. Lubelskiej)",
        "transkrypcja": """ny ani żadnym błędem Uwiedziony iaśnie jawnie dobrowolnie zeznał y
Wyraźliwemi słowy wyznał y Swą Własną ręką w Aktach Miey-
skich Donacyą Pomienioną Swoią y brata Swego Chaima y Siostry
Swey Royzy Zapisal. Iż on plac pusty Małeckiego [? / Soleckiego] quondam nazwany
tu w Mieście między Domem Berka Maierowicza z drugą Stronę
drogi pospolitey w Ulicy Lubelskiey leżący, tako iako iest zdawna
wymierzony równo z innemi zatyłnemi placami Niewiernemu Abra-
mowi Moskowiczowi y Lei de gente Pinkwasównie Małżonce iego
y iego Sukcessorom przedał dał darował y wiecznemi czasy rezygno-
wał. A to za Summę Złotych Polskich Dwieście dziesięć monety
y liczby w Koronie idącey w każdy Złoty rachując po groszy 30 go-
towych y zupełnie odliczonych pieniędzy, z których Odebrania
y rzetelnego odliczenia pomieniony Przedawca Kupca Swego
y Sukcessorów iego kwituie y Wolnym czyni Wiecznemi Czasy nie
Sobie Prawa ani Swoim Porwanym ani Sukcessorom Swoim nie
zostawuiąc ale na pomienionych Kupców Swoich y ich Sukcessorów
wlewaiąc. Dopuszczaiąc im rzetelney Intromissyey y spokoyney
Possessyey bez żadney przeszkody rożnych Osób Którego Kupna
y placu mocni będą pomienieni Kupcy y ich Sukcessorowie za-
żywać przedać dać darować y na swoy pożytek iaki będą chcieli
Obracać Submittuiąc się też pomieniony przedawca tychże Kupców
Swoich od Wszelakich Impetycyey rożnych Osób Zastępować y
Oswobodzać Według Prawa Maydeburskiego. Na którey Intromissy-
ey byli Sławetni Mężowie Benedykt Strzałkowski Franciszek Ko-
sidło Adam Soponiak Burmistrze krasniccy, Jan Morel, Józef
Laszkowicz Ławnicy Andrzej Sadowski Pisarz którzy Według
Prawa Maydeburskiego po trzy kroć Obwoławszy przez Opatrzne-
go Andrzeia Surowiaka Sługę Mieyskiego pod Zieloną rozgą
Oddali Quod Actis praesentibus Connotatum et Extraditum
Actum Crasnicii Coram Officio Aduocatiali et Scabinali
Jurato Crasnicensi Feria Quarta ipso Festo Sanctae
Ursulae Virginis et Martiris pxa Anno Dni 1744""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 284,
        "obraz": "35_40_0_1_29_284_2069036.jpg",
        "pagina_folio": "fol. 138r",
        "data_rok": "1743 / 1744",
        "osoby_i_podmioty": "Aroń Lewkowicz; Stanisław Wybranowski; Anna Banaszkowa; Szymon Frankiewicz; ks. Józef Pałkowski (przeor i promotor); Antoni Jerzykowski (prezydent); Mikołaj Biegaj (burmistrz); Grzegorz Pilaszkiewicz (burmistrz); Antoni Tokarczyk (zięć Anny Banaszkowej)",
        "kategoria": "Kwit sukienniczy / Zapis na chorągiew",
        "opis_sprawy": "Oblata kwitu z 23 IX 1743 r.: Stanisław Wybranowski potwierdza wzięcie u Aronia Lewkowicza 5,5 łokcia sukna niebieskiego, 16 łokci granatowego i 3,5 łokcia niebieskiego za 98 zł 15 gr. Poniżej akt z Dnia Zadusznego 1744 r. (2 XI): Anna Banaszkowa zeznaje, że pożyczyła Szymonowi Frankiewiczowi 60 zł i sumę tę zapisuje Bractwu Różańca Świętego na chorągiew, dając pełnomocnictwo do odbioru ks. Józefowi Pałkowskiemu (w obecności prezydenta Antoniego Jerzykowskiego, burmistrzów Mikołaja Biegaja i Grzegorza Pilaszkiewicza oraz zięcia Antoniego Tokarczyka; podpisy krzyżykami).",
        "kwoty_i_podatki": "98 zł 15 gr (sukno u Aronia Lewkowicza); 60 zł (zapis na chorągiew bracką)",
        "transkrypcja": """Kopia Kwitu de Verbo ad Verbum Wypisanego
1743 Die 23 7bris Wzięto się u Aronia Lewkowicza Sukna
Niebieskiego łokci pięć y pół, Granatowego łokci szesnaście,
Item Niebieskiego łokci półczwarta Za to się należy zł.
Złotych Dziewięćdziesiąt y Osm groszy 15
Stanisław Wybranowski
Actum Crasnicii Coram Officio Composito Jurato Cra-
snicensi ipso Die Commemorationis Fidelium Defun-
ctorum Proxima Anno Domini 1744to
Ja niżej na podpisie Wyrażona zeznaię tym Skryptem mo-
im Iż na pilną potrzebę pożyczyłam Sławetnemu Szy-
monowi Frankiewiczowi Złotych Sześdziesiąt którą
Summę zapisuię do Bractwa Różańca Świętego krasni-
ckiego na Chorągiew, y na Odebranie od pomienionego Szy-
mona Frankiewicza pomienioney Summy daię Plenipoten-
cyą IMCi Xięża Józefowi Pałkowskiemu Przeorowi y
Promotorowi na ten Czas y Wszystkim Starszym Bractwa
tegoż na co iako pisać nieumiejąca przy bytności Sławe-
tnych Antoniego Jerzykowskiego Prezydenta Mikołaia
Biegaja, Grzegorza Pilaszkiewicza Burmistrzach kra-
snickich tudzież przy bytności Antoniego Tokarczy-
ka Zięcia mego Anna Banaszkowa +
Ja zaś wiedząc o tey Summie pożyczaney prawdziwie ia-
ko pisać nieumiejętny kładę Znak Krzyża Świętego
Antoni Tokarczyk +""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 285,
        "obraz": "35_40_0_1_29_285_2068968.jpg",
        "pagina_folio": "fol. 138v",
        "data_rok": "1744",
        "osoby_i_podmioty": "Nausel Leyzorowicz; Franciszek Grzymała Dzierżanowski (komisarz generalny Ordynacji Zamoyskiej); Stanisław Myśliwiec; Barankowicz (bednarz, sąsiad); Wawrzyniec Pazdyka (sąsiad); Michał Dąbrowski; Zuzanna Dąbrowska (żona Michała)",
        "kategoria": "Sprzedaż chałupy i ogrodu Foxowskiego",
        "opis_sprawy": "Akt z poniedziałku przed św. Katarzyną 1744 r.: Nausel Leyzorowicz sprzedaje chałupę z ogrodem i górą (nabytą wcześniej za konsensem komisarza generalnego Ordynacji Franciszka Grzymały Dzierżanowskiego i urzędową intromisją w długu po Stanisławie Myśliwcu, zwaną dawniej Ogród Foxowski na przedmieściu Podlesie między Barankowiczem bednarzem a Wawrzyńcem Pazdyką) Michałowi Dąbrowskiemu i żonie jego Zuzannie za 150 złp.",
        "kwoty_i_podatki": "150 złp (cena chałupy i ogrodu Foxowskiego)",
        "transkrypcja": """Actum Crasnicii Coram Officio Composito Jura-
to Crasnicensi Feria Secunda ante Fe-
stum Sanctae Catharinae Virginis et Mar-
tyris Proxima Anno Domini 1744
Przed Urzędem y Aktami Ninieyszemi Wóytowskiemi y Ławniczemi
przysięgłemi krasnickiemi Oblicznie Stanąwszy Starozakonny Na-
usel Leyzorowicz Obywatel krasnicki Zdrowy na Ciele y Umyśle
nieprzymuszony ani żadnym błędem Uwiedziony iaśnie jawnie
dobrowolnie Zeznał y wyznał. Iż On Chałupę y z Ogrodem y Gó-
rą za Konsensem Wielmożnego IMCi Pana Franciszka Grzy-
mały Dzierżanowskiego na ten Czas Kommissarza Generalnego
Ordynacyey Zamoyskiey y pod Wolną Urzędową Intromissyą w
długu otrzymaną po Stanisławie Myśliwcu, a teraz iako włas-
ną nikomu iuż niezawiedzioną ani żadnym długiem onero-
waną nazwaną quondam Ogród Foxowski na Przedmieściu Pod-
lesiu Między miedzami z iedney Ucciwego Barankowicza Be-
dnarza a z drugiey Strony Wawrzyńca Pazdyka ze Wszyst-
kiem Prawem Państwem y dziedzictwem tak jako On sam trzy-
mał y zażywał. Przedał dał darował y wiecznemi Czasy rezy-
gnował Panu Michałowi Dąbrowskiemu y Zuzannie Małżon-
ce iego y ich Sukcessorom a to za Summę Złotych Polskich Sto Pięć-
dziesiąt monety y liczby w Koronie idącey w każdy Złoty rachując
po groszy Trzydzieści gotowych y rzetelnie odliczonych y ode-
branych pieniędzy z których Odebrania y rzetelnego Odliczenia
przerzeczony Przedawca y Swoich Spólników imieniem pomienio-
nych Kupców y ich Sukcessorów kwituie y Wolnymi czyni wie-
cznemi czasy nic Sobie Prawa y Dziedzictwa ani Sukcesso-
rom Swoim także y Spólnikom nie zostawuiąc ale na pomie-
nionych Kupców y ich Sukcessorów wlewaiąc. Dopuszczaiąc im
ex nunc przez Urząd realney Intromissyey y Spokoyney Po-
ssessyey którey Chałupy Ogroda y Góry wzwyż napisani Ku-""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 286,
        "obraz": "35_40_0_1_29_286_2068985.jpg",
        "pagina_folio": "fol. 139r",
        "data_rok": "1744–1745",
        "osoby_i_podmioty": "Franciszek Potokowicz (burmistrz); Antoni Jerzykowski (burmistrz); Grzegorz Pilaszkiewicz (burmistrz); Mikołaj Biegaj (burmistrz); Mikołaj Okun (ławnik); Jan Morel (ławnik); Mikołaj Grzymek (ławnik); Wojciech Potokowicz (ławnik); Maciej Laszkowicz (ławnik); Andrzej Sadowski (pisarz); Jędrzej Surowiak (sługa miejski); Maciej Wilczyński (przedmieszczanin z Podlesia); Maryanna z Truskawków (żona Macieja); Mikołaj Truskawka (nieboszczyk); Agnieszka Truskawina (wdowa); Szymon Truskawka (nieboszczyk)",
        "kategoria": "Intromisja / Rozliczenie spadkowe niwki",
        "opis_sprawy": "Dokończenie intromisji chałupy i ogrodu Foxowskiego dla Michała Dąbrowskiego (burmistrzowie Franciszek Potokowicz, Antoni Jerzykowski, Grzegorz Pilaszkiewicz, Mikołaj Biegaj; ławnicy Mikołaj Okun, Jan Morel, Mikołaj Grzymek, Wojciech Potokowicz, Maciej Laszkowicz; pisarz Andrzej Sadowski; sługa Jędrzej Surowiak). Poniżej akt z soboty przed niedzielą Laetare 1745 r.: Maciej Wilczyński i Maryanna z Truskawków z Podlesia (sukcesorowie połowy niwki Truskawińskiej po Mikołaju Truskawce) rozliczają się z Agnieszką Truskawiną (wdową po Szymonie Truskawce) — taksa całej niwki wynosi 20 zł, z czego Agnieszka spłaciła 17 zł 20 gr długów.",
        "kwoty_i_podatki": "20 zł (taksa niwki Truskawińskiej); 17 zł 20 gr (spłacone długi)",
        "transkrypcja": """pcy Małżonkowie y ich Sukcessorowie mają zażywać y na swoy pożytek
iako naylepszy obracać Wiecznemi Czasy bez żadney przeszkody
różnych Osób Submittuie się też pomieniony Przedawca Kupców swo-
ich y ich Sukcessorów od Wszelakich Impetycyey ile tego potrzeba
Według Prawa oswobodzać y zastępować. Na którey byli Sławe-
tni Mężowie Franciszek Potokowicz, Antoni Jerzykowski, Grze-
gorz Pilaszkiewicz, Mikołay Biegay Burmistrze krasniccy Miko-
łay Okon, Jan Morel, Mikołay Grzymek, Woyciech Potokowicz
Maciey Laszkowicz Ławnicy Andrzej Sadowski Pisarz któ-
rzy Według Prawa Maydeburskiego po trzy kroć Obwoławszy
przez Opatrznego Jędrzeia Surowiaka Sługę Mieyskiego pod
Zieloną rozgą Oddali Quae quidem Donacio et resignatio
maioris firmitatis gratia est Actis praesentibus inserta et Connotata
Memorialique firmata
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi
Die Sabbathi ante Dominicam Laetare Proxima Anno Do-
mini 1745
Przed Urzędem y Aktami Radzieckiemi Wóytowskiemi y Ławniczemi przysię-
głemi krasnickiemi Osobiście stanąwszy Ucciwi Maciey Wilczyński y Ma-
ryanna de gente Truskawionka Małżonka iego Przedmieszczanie z Przed-
mieścia Podlesia Zdrowi na Ciele y Umyśle nieprzymuszeni ani ża-
dnym błędem uwiedzeni iaśnie jawnie dobrowolnie zeznali y wyznali
Iż pomienieni Wilczyńscy Małżonkowie są Sukcessorami do połowy
Niwki Truskawińskiey która była Testamentem legowana Nieboszczykowi
Mikołaiowi Truskawce. A do drugiey połowy teyże Niwki Ucciwa Agnie-
szka Truskawina Nieboszczyka Szymona Truskawki Małżonka któ-
rą to Niwkę według Taksy sąsiedzkiey którzy wychodzili na taksę z
Wiadomością Urzędu Oboynego tęż Niwkę otaksowali Złotych Dwadzie-
ścia Więc tymże pomienionym Obiema Stronom należałoby po Zło-
tych 10 albo dla szczupłości pola iedno drugiemu spłacić. A że zaś
pomieniona Agnieszka z nieboszczykiem Szymonem Truskawką Mężem
Swoim wydali swoich pieniędzy na dług po nieboszczykach Rodzi-
cach ich, tak y za nieboszczyka Mikołaia Truskawkę przyczytanych
y Dekretem przysądzonych Złotych Siedmnaście y groszy Dwadzie-""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 287,
        "obraz": "35_40_0_1_29_287_2069008.jpg",
        "pagina_folio": "fol. 139v",
        "data_rok": "1745",
        "osoby_i_podmioty": "Maciej Wilczyński; Maryanna Wilczyńska; Agnieszka Truskawina; Wojciech Buś [? / Ruś]; Franciszek Potokowicz (burmistrz); Grzegorz Pilaszkiewicz (burmistrz); Mikołaj Grzymek (ławnik, podskarbi bracki); Andrzej Sadowski (pisarz); Maciej Kuska [? / Kustra] (sługa miejski); ks. Józef Pałkowski (przeor); Szymon Marszałek (wójt); Maryanna Strzałkowska [?]",
        "kategoria": "Spłata niwki / Dług bracki Strzałkowskich",
        "opis_sprawy": "Dokończenie rozliczenia Wilczyńskich z Agnieszką Truskawiną i Wojciechem Busiem [?] (1745): Wilczyńscy odbierają od Wojciecha Busia [?] dopłatę 2 zł 3 gr 2 szelągi i oddają mu niwkę przez intromisję (burmistrzowie Franciszek Potokowicz, Grzegorz Pilaszkiewicz; ławnik Mikołaj Grzymek; pisarz Andrzej Sadowski; sługa Maciej Kuska [?]; podpisy krzyżykami). Poniżej akt z środy przed niedzielą Palmową (Passionis) 1745 r.: rozliczenie długu Bractwa Różańcowego 60 zł + 7 zł wyderkafu za 2 lata na chałupie ciężko chorej matki Strzałkowskiej (w obecności ks. Józefa Pałkowskiego, wójta Szymona Marszałka i podskarbiego Mikołaja Grzymka).",
        "kwoty_i_podatki": "2 zł 3 gr 2 szel. (dopłata Wilczyńskim); 60 zł + 7 zł wyderkafu (dług bracki)",
        "transkrypcja": """ścia [?] ... pomienioney Agnieszce Truskawinie y temuż Woyciechowi Bu-
siowi [? / Rusiowi] y nakazał aby Złotych Dwadzieścia Takse Szeląg ieden
oddać pomienionym Agnieszce Truskawinie y Woyciechowi
Busiowi [?] którzy to Wilczyńscy Małżonkowie deklarowali byli od
se czterech Dniach po niewielkiey Chwili uważyłszy sobie ze sobie
szkodę uczynią y zaraz rzekli przy Urzędzie że Wolemy to odebrać
co przyszło co zaraz Odebrali od pomienionego Woyciecha Busia [?]
Złotych Dwa y groszy trzy szelągów dwa. I do Wolney Intromissyey
dopuścili Nic Sobie prawa ani Własności do pomienioney Niwki
nie zostawuiąc ale na pomienionego Woyciecha Busia [?] wlewaiąc Na którey
Intromissyey kondescendowali Sławetni Mężowie Franciszek Potoko-
wicz Grzegorz Pilaszkiewicz Burmistrze krasniccy Mikołay Grzy-
mek Ławnik Andrzej Sadowski Pisarz którzy Według Prawa May-
deburskiego po trzy kroć obwoławszy przez Ucciwego Macieia Ku-
skę [? / Kustrę] Sługę Mieyskiego pod Zieloną rozgą Oddali Co iest do Akt
Ninieyszych Zapisano Na co jako pisać nieumiejący Swemi rękami
Własnemi Znaki Krzyża Świętego położyli Maciey Wilczyński +
Maryjanna Wilczyńska +
Actum Crasnicii Coram Officio Composito Jurato Crasni-
censi Feria Quarta ante Dominicam Passionis Proxima
Anno Domini 1745
Na podpisach Wyrażony y Wyrażone znamy Skryptem naszym iż
My wiemy o długu Bractwa Różańca Świętego krasnickiego Zło-
tych Sześdziesiąt od którey narosło Wyderkauffu za dwie Roki
za Rok 1744 y Teraznieyszy Złotych siedm na który dług Nie-
boszczka Matka nasza z wiadomością naszą dała Urzędny Zapis
wzięła tenże pomieniony dług na Swey chałupie y na Wszystkich po-
budynkach które przy chałupie stoią. I teraz powtórnie na siły
będąca przed śmiercią przy nas samych y przy bytności IMCi Xięża
Józefa Pałkowskiego Przeora Konwentu krasnickiego przy bytności
Sławetnego Symona Marszałka Wóyta krasnickiego przy
bytności Mikołaia Grzymka Podskarbiego tegoż Bractwa przy ma-
tce Maryannie [?] Strzałkowskiey lubo w słabości zdrowia zostawa-""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 288,
        "obraz": "35_40_0_1_29_288_2069013.jpg",
        "pagina_folio": "fol. 140r",
        "data_rok": "1745",
        "osoby_i_podmioty": "Helena Strzałkowska; Maryanna Strzałkowska; Szymon Strzałkowski; Marcin Ćwieka [? / Gwicki]; Zofia Ćwiekowa (żona Marcina); Jędrzej Boguta (sąsiad)",
        "kategoria": "Cesja chałupy Bractwu / Sprzedaż chałupy",
        "opis_sprawy": "Dokończenie aktu dzieci Strzałkowskich (1745): Helena, Maryanna i Szymon Strzałkowscy zrzekają się chałupy i pobudynków na rzecz starszych Bractwa Różańcowego, aby Bractwo pochowało matkę i spłaciło długi oraz podatki. Poniżej akt z środy przed Niedzielą Palmową 1745 r.: Marcin Ćwieka [? / Gwicki] przedmieszczanin z żoną Zofią sprzedają chałupę z gruntem i górą na przedmieściu Podlesie (między dwoma ogródkami, w tym Jędrzeja Boguty).",
        "kwoty_i_podatki": "Brak kwot (zrzeczenie się chałupy za dług bracki)",
        "transkrypcja": """jącey [?] ... z ... Oycom naszym Imay ... [fragment zatarty]
... przyznała y Testamentem zapisała tenże dług pomie-
niony na Wszystkich pobudynkach na którym Testamencie Swą ręką
iako pisać nieumiejąca Znak Krzyża Świętego położyła. Owszem pro-
siła pomienionych Podskarbich ażeby ią Bractwo swoim kosztem po-
chowali, a co kolwiek na pogrzeb wydadzą ażeby do teyże Summy przy-
rachowali, y na tę Summę ażeby Chałupę y Wszystkie pobudynki z Grun-
tem przedali. Tę Summę pomienioną oraz y to co na pogrzeb wydadzą
ażeby sobie odebrali. Co my widząc że się mało albo y nic niezostanie
Więc czyniemy od tey Chałupy y od Wszystkich pobudynków y gruntów
iey iako ią Wolno Bractwu Starszym przedać ażeby powinności Wsze-
lakie powinności tak Skarbowe iako y Mieyskie nieginęły, tudzież ażeby
się więcey Wyderkauff y Mieyskie podatki niezawieszały gdyż re-
misy nie damy. Na co jakoś my Wiadomi tego Wszystkiego co Matka na-
sza przyznała przy nas y iako rzecz uczyniliśmy, iako pisać nieumiejący
Swemi rękami kładziemy Znaki Krzyża Świętego
Helena Strzałkowska +
Maryanna Strzałkowska +
Symon Strzałkowski +
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria
Quarta ante Dominicam Palmarum Proxima Anno Domini 1745
Przed Urzędem y Aktami Ninieyszemi Wóytowskiemi Ławniczemi y Radzie-
ckiemi przysięgłemi krasnickiemi Oblicznie Stanąwszy Marcin Ćwieka [? / Gwicki]
Przedmieszczanin krasnicki y Zofia Małżonka iego Zdrowi będąc na
Ciele y Umyśle nieprzymuszeni ani żadnym błędem Uwiedzeni iaśnie
jawnie dobrowolnie Małżonek Sam przez się Małżonka zaś z przy-
tomnością iego Samego jako Opiekuna dożywotniego zeznali Oboie y
Wyraźliwemi słowy wyznali Iż Chałupę Swoią Własną y z Gruntem
na którym Chałupa stoi y z Górą do tey Chałupy należącą na Przed-
mieściu Podlesiu między miedzami z iedney Ogródka [?]
z drugiey Strony Ogródka Jędrzeia Boguty ze Wszystkiem Prawem
Państwem y Dziedzictwem tak jako Oni sami trzymali prze-
dali dali darowali y wiecznemi czasy rezygnowali Ucciwemu ... [tekst zatarty]""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 289,
        "obraz": "35_40_0_1_29_289_2068997.jpg",
        "pagina_folio": "fol. 140v",
        "data_rok": "1745",
        "osoby_i_podmioty": "Marcin Ćwieka [?]; Zofia Ćwiekowa; Franciszek Potokowicz (burmistrz); Antoni Jerzykowski (burmistrz); Mikołaj Grzymek (ławnik); Maciej Laszkowicz (ławnik); Andrzej Sadowski (pisarz); Wojciech Pitar [? / Piskorz] (sługa miejski); Mikołaj Biegaj (burmistrz, opiekun)",
        "kategoria": "Intromisja / Opieka nad domem Strzałkowskich",
        "opis_sprawy": "Dokończenie sprzedaży chałupy Marcina Ćwieki [?] i Zofii (1745; intromisja: burmistrzowie Franciszek Potokowicz, Antoni Jerzykowski; ławnicy Mikołaj Grzymek, Maciej Laszkowicz; pisarz Andrzej Sadowski; sługa miejski Wojciech Pitar [?]). Poniżej akt z wtorku po Niedzieli Przewodniej (Conductus) 1745 r.: burmistrz Mikołaj Biegaj zeznaje objęcie w opiekę domku i stodoły...",
        "kwoty_i_podatki": "Brak kwot (intromisja i początek aktu opiekuńczego)",
        "transkrypcja": """... [tekst górny częściowo zatarty] ... za Summę ... monety y liczby w Koronie idącey w każdy Złoty
rachując po groszy Trzydzieści gotowych y odliczonych pieniędzy z któ-
rey Summy pomienieni Przedawcy Małżonkowie zgodnie iednostaynemi
głosy przerzeczonych Kupców swoich y ich Sukcessorów kwituią y
Wolnymi czynią Wiecznemi Czasy y zaraz ex nunc pomienioną
Chałupę y z Gruntem mianowanym y z dawna Ocerklowanym oraz y
z Wrotami przerzeczonym Kupcom Swoim w rzetelną Intromissyą y spo-
koyną possessyą puszczaią. Nic Sobie Prawa ani Własności do pomie-
nioney Chałupy y Gruntów które kolwiek są przy tey Chałupie ani Suk-
cessorom Swoim niezostawuiąc ale na pomienionego Kupca y iego
Sukcessorów wlewaiąc Którey Chałupy y z Gruntem pomienionym
mocni będą przerzeczeni Kupcy y ich Sukcessorowie zażywać prze-
dać dać darować bez żadney przeszkody różnych Osób tak po-
blizszych iako y Odległych. Submittuią się też pomienieni prze-
dawcy Kupców Swoich od Wszelakich Impetycyey które kiedy kol-
wiek by się przytrafiły Według Prawa zastępować y oswobodzać.
Na którey to Intromissyey byli Sławetni Mężowie Franciszek Poto-
kowicz Antoni Jerzykowski Burmistrze krasniccy Mikołay
Grzymek Maciey Laszkowicz Ławnicy Andrzej Sadowski Pi-
sarz którzy Według Prawa Maydeburskiego po trzy kroć Obwo-
ławszy przez Opatrznego Woyciecha Pitara [? / Piskorza] Sługę Mieyskiego pod
Zieloną rozgą Oddali Co iest do Akt Ninieyszych Zapisano
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria
Tertia post Dominicam Conductus Proxima Anno Domini
Millesimo Septingentesimo Quadragesimo Quinto
Przed Urzędem y Aktami Radzieckiemi y Wóytowskiemi y Ławniczemi
przysięgłemi krasnickiemi Oblicznie Stanąwszy Sławetny Mikołay Biegay
Burmistrz krasnicki Zdrowy na Ciele y Umyśle nieprzymuszony ani
żadnym błędem Uwiedziony iaśnie jawnie dobrowolnie
zeznał Iż Odsiedziwszy w Swą Opiekę Domek z Stodo-""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 290,
        "obraz": "35_40_0_1_29_290_2068964.jpg",
        "pagina_folio": "fol. 141r",
        "data_rok": "1745",
        "osoby_i_podmioty": "Mikołaj Biegaj (burmistrz, opiekun); Benedykt Strzałkowski (nieboszczyk); Maryanna Strzałkowska (nieboszczka); Szymon Frankiewicz (sąsiad); Antoni Pilaszkiewicz (sąsiad); Marcin Morel; Helena Morelowa (żona Marcina); Franciszek Potokowicz (burmistrz); Antoni Jerzykowski (burmistrz); Grzegorz Pilaszkiewicz (burmistrz); Mikołaj Okun (ławnik); Jan Morel (ławnik); Mikołaj Grzymek (ławnik); Andrzej Sadowski (pisarz); Wojciech Pitar [?] (sługa miejski)",
        "kategoria": "Sprzedaż opiekuńcza domu (120 zł)",
        "opis_sprawy": "Dokończenie aktu Mikołaja Biegaja (1745): jako opiekun dzieci po zmarłych Benedykcie i Maryannie Strzałkowskich (którzy popadli w długi i uczynili cesję na dzieci), sprzedaje ich domek ze stodołą i gruntem za Bramą Sandomierską (między ogrodem Szymona Frankiewicza a sadkiem Antoniego Pilaszkiewicza) Marcinowi Morelowi i Helenie małżonkom za 120 zł według taksy sześciu mężów (intromisja: burmistrzowie Franciszek Potokowicz, Antoni Jerzykowski, Grzegorz Pilaszkiewicz; ławnicy Mikołaj Okun, Jan Morel, Mikołaj Grzymek; pisarz Andrzej Sadowski; sługa Wojciech Pitar [?]).",
        "kwoty_i_podatki": "120 zł (cena domu Strzałkowskich według taksy 6 mężów)",
        "transkrypcja": """łą ... [górne 2 wiersze częściowo zatarte] ... po niegdy
Benedykcie Strzałkowskim y Maryannie Małżonkach ...
ciż sami śmiertelni za żywota Swego, zostaiąc w długach ...
którzy się za ciągneniami od którego Domku y pobudynków y gruntu na
którym też pobudynki stoją tychże Sukcessorów Strzałkowskich ...
... Dzieci uczyniły recess. Ten tedy Domek za Bramą Sando-
mierską z pobudynkami y z gruntem leżący między Miedzami z iedney
Sławetnego Szymona Frankiewicza Ogroda z drugiey Strony Ucci-
wego Antoniego Pilaszkiewicza Sadku pomieniony Opiekun
Mikołay Biegay ze Wszystkiem Prawem Państwem tak jako niegdy
Zmarli Strzałkowscy Małżonkowie trzymali y zażywali Ucciwemu
Marcinowi Morelowi y Helenie Małżonce iego y ich Sukcessorom
przedał dał darował y wiecznemi czasy rezygnował za Summę Złotych
Sto Dwadzieścia kromo Kosztów Według taksy na którey byli Sześciu
Mężów wiary godnych, Monety y liczby w Koronie idącey w każdy
Złoty rachując po groszy trzydzieści gotowych y odebranych pieniędzy
Z których Odebrania pomienionego Kupca y iego Sukcessorów
kwituie y Wolnymi czyni wiecznemi czasy nic Sobie Prawa ani Suk-
cessorom Nieboszczyków Strzałkowskich Małżonków niezostawuiąc ale
na pomienionych Kupców y ich Sukcessorów wlewaiąc Dopuszczaiąc im
ex nunc realney Intromissyey y spokoyney Possessyey którego Domku
pobudynków y gruntu mocni będą ciż Kupcy Małżonkowie jako Swe-
go Własnego zażywać y na swoy pożytek iaki będą chcieli nayle-
pszy obracać bez żadney przeszkody różnych Osób. Submittuie się
też pomieniony Przedawca pomienionych Kupców od Wszelakiey Impe-
tycyey różnych Osób ile tego potrzeba będzie według Prawa oswobodzać
y zastępować. Na którey Intromissyey byli Sławetni Mężowie Franci-
szek Potokowicz, Antoni Jerzykowski, Grzegorz Pilaszkiewicz Bur-
mistrze krasniccy Mikołay Okon Jan Morel Mikołay Grzymek
Ławnicy Andrzej Sadowski Pisarz którzy Według Prawa Mayde-
burskiego po trzy kroć obwoławszy przez Opatrznego Woyciecha [Pitara?]
Sługę Mieyskiego pod Zieloną rozgą oddali Co iest do Akt Niniey-
szych Zapisano""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 291,
        "obraz": "35_40_0_1_29_291_2069030.jpg",
        "pagina_folio": "fol. 141v",
        "data_rok": "1745",
        "osoby_i_podmioty": "Maryanna Kondupowa (wdowa); Piotr Kondupa (nieboszczyk); Paweł Kątek [? / Piątek] (przedmieszczanin); Stanisław Wuycik (sąsiad)",
        "kategoria": "Sprzedaż ćwierci roli (Zarzecze)",
        "opis_sprawy": "Akt z czwartku przed niedzielą Jubilate 1745 r.: Maryanna Kondupowa (wdowa po Piotrze Kondupie przedmieszczaninie kraśnickim) za wiedzą innych sukcesorów Kondupów (mieszczan urzędowskich) sprzedaje ćwierć roli Kondupowską na przedmieściu Zarzeczu (między ćwiercią zwaną Troyczakowską a rolą Stanisława Wuycika) Pawłowi Kątkowi [? / Piątkowi] przedmieszczaninowi kraśnickiemu za 40 złp.",
        "kwoty_i_podatki": "40 złp (cena ćwierci Kondupowskiej na Zarzeczu)",
        "transkrypcja": """Actum Crasnicii Coram Officio Composito Jurato Crasnicensi
Feria Quinta ante Dominicam Jubilate Proxima
Anno Dni 1745
Przed Urzędem y Aktami Wóytowskiemi Ławniczemi y Radzieckiemi
przysięgłemi Oblicznie Stanąwszy Ucciwa Maryanna Kondupowa
niegdy zmarłego Piotra Kondupa Przedmieszczanina krasnickiego
Małżonka Zdrowa będąc na Ciele y Umyśle nieprzymuszona ani
żadnym błędem Uwiedziona iaśnie jawnie dobrowolnie zeznała y wy-
znała Iż Ona będąc po Swym Mężu Dziedziczką do Ćwierci na-
zwaney Kondupowskiey niezawiedzioney ani żadnym długiem one-
rowaney na Przedmieściu Zarzeczu między Miedzami z iedney roley
quondam nazwaney Troyczakowskiey z drugiey Strony Ucciwego Stani-
sława Wuycika leżącey ze Wszystkiem Prawem Państwem y Dziedzi-
ctwem przedała dała darowała z innemi Sukcessorami Kondupami
Mieszczanami Urzędowskiemi tamże mieszkającemi Wiecznemi Cza-
sy rezygnowała tak iako Ona Sama trzymała Ucciwemu Pawłowi Ką-
tkowi [? / Piątkowi] Przedmieszczaninowi krasnickiemu za Summę Złotych
Polskich Czterdzieści w każdy Złoty rachując po groszy Trzydzie-
ści gotowych y rzetelnie odliczonych pieniędzy z których Odebra-
nia pomienionego Kupca Swoiego y iego Sukcessorów Kwituie y
Wolnymi czyni Wiecznemi Czasy nic Sobie Prawa ani Dzie-
dzictwa tak pomieniona Maryanna Kondupowa iako y Kondupo-
wie Mieszczanie Urzędowscy ani Sukcessorom Swoim niezosta-
wuiąc ale na przerzeczonego Kupca y iego Sukcessorów wlewaiąc
którą to Ćwierć Roli tak przez się przedaną taż Przedawczyna
dopuszcza ex nunc Kupcowi Swemu realney Urzędowey Intromissy-
ey y spokoyney używanie podaie którey to Ćwierci iako Swoiey Wła-
sney mocen będzie zażywać przedać dać darować y na Swoy
pożytek iaki będzie chciał y Swoich Sukcessorów Obracać bez
wszelakiey przeszkody różnych Osób. Submittuie się też pomie-
niona Przedawczyna Kupca Swego od Wszelakiey Impetycyey ró-
żnych Osób ile tego potrzeba będzie Według Prawa Maydebur-
skiego zastępować y oswobodzać Co iest do Akt Ninieyszych
Zapisano""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 292,
        "obraz": "35_40_0_1_29_292_2069015.jpg",
        "pagina_folio": "fol. 142r",
        "data_rok": "1745",
        "osoby_i_podmioty": "Michał N. [?]; Agnieszka z Kudrelów (żona Michała); Adam Soponiak (sąsiad); Łukasz Krączkowski [? / Kraszkowski]; Anna Krączkowska (żona Łukasza); Bartłomiej Zdyb (przedmieszczanin); Agnieszka Zdybowa (żona Bartłomieja); Marcin Zdyb (sąsiad)",
        "kategoria": "Sprzedaż domku / Sprzedaż kwatery pola",
        "opis_sprawy": "Akt przed Dniami Krzyżowymi (Rogationum) 1745 r.: Michał [?] i Agnieszka z Kudrelów małżonkowie sprzedają domek z ogródkiem na przedmieściu blisko miasta (między domkiem Adama Soponiaka a placem pustym, gdzie dawniej bywała Łaźnia Żydowska) Łukaszowi Krączkowskiemu [?] i żonie jego Annie za 60 złp. Poniżej pod tym samym aktem: Bartłomiej Zdyb i żona jego Agnieszka rozpoczynają sprzedaż swej kwatery pola (między kwaterą Marcina Zdyba a ćwiercią Skalińską [?]).",
        "kwoty_i_podatki": "60 złp (cena domku przy dawnej Łaźni Żydowskiej)",
        "transkrypcja": """Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria ... ante
Dominicam Rogationum Proxima Anno Dni 1745
Przed Urzędem y Aktami Ninieyszemi Oblicznie Stanąwszy Michał [?]
... y Agnieszka de gente Kudrelówna Zdrowi na Ciele y Umyśle nieprzymuszeni
ani żadnym błędem Uwiedzeni iaśnie jawnie dobrowolnie zeznali y wyznali
Iż Domek swoy własny z ogródkiem do tego Domku należącym na Przedmie-
ściu blisko Miasta z iedney Strony Domku Adama Soponiaka
z drugiey Strony Placu pustego gdzie Łaźnia Żydowska bywała leżący
ze Wszystkiem Prawem y Dziedzictwem tak jako Sami trzymali y zażywali
przedali dali darowali y wiecznemi czasy rezygnowali Ucciwemu Łuka-
szowi Krączkowskiemu [? / Kraszkowskiemu] y Annie Małżonce iego y ich Potomkom za Summę
Złotych Polskich Sześćdziesiąt monety y liczby w Koronie idącey w ka-
żdy Złoty rachując po groszy trzydzieści gotowych odliczonych y odebranych
pieniędzy z których Odebrania y odliczenia pomienionych Kupców
Swoich y ich Potomków kwituią y Wolnymi czynią Wiecznemi Czasy nic
Sobie Prawa ani Dziedzictwa niezostawuiąc ale na przerzeczonych Ku-
pców y ich Potomków wlewaiąc. Dopuszczaiąc im w ten Domek y Ogródek
przez Urząd realney Intromissyey y Spokoynego używania którego
Domku y Ogródka mocni będą iako Swego Własnego od tego Czasu za-
żywać przedać dać darować y na swoy pożytek iaki będą chcieli obra-
cać bez żadney przeszkody różnych Osób Submittuią się też pomie-
nieni Przedawcy Kupców Swoich od Wszelakich Impetycyey ile
tego będzie potrzeba Według Prawa Maydeburskiego zastępować
bronić y oswobodzać Co iest do Akt Ninieyszych Zapisano
Sub Eodem Actu
Przed Urzędem y Aktami Ninieyszemi Wóytowskiemi y Ławniczemi y Ra-
dzieckiemi krasnickiemi Oblicznie Stanąwszy Ucciwy Bartłomiey
Zdyb y Agnieszka Małżonka iego Przedmieszczanie krasniccy Zdrowi
na Ciele y Umyśle nieprzymuszeni ani żadnym błędem Uwiedzeni iaśnie
jawnie dobrowolnie zeznali y wyznali. Iż Oni kwaterę Roli swoiey
własney nikomu niezawiedzioney ani żadnym długiem onerowaney mię-
dzy Miedzami z iedney kwatery Roli Ucciwego Marcina Zdyba z dru-
giey Strony Ćwierci Skalińskiey [?] ze Wszystkiem Prawem y Dziedzictwem""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 293,
        "obraz": "35_40_0_1_29_293_2068990.jpg",
        "pagina_folio": "fol. 142v",
        "data_rok": "1745 / 1736",
        "osoby_i_podmioty": "Bartłomiej Zdyb; Agnieszka Zdybowa; Jan Pyzik (sąsiad); Michał Grymuziński (sąsiad); Stanisław Kidacz; Maryanna z Zaydlów (żona Stanisława)",
        "kategoria": "Rezygnacja kwatery / Oblata karty z 1736 r.",
        "opis_sprawy": "Dokończenie sprzedaży kwatery Bartłomieja i Agnieszki Zdybów (1745). Poniżej akt z wtorku po św. Stanisławie Kostce 1745 r.: kopia karty z 31 października 1736 r., w której sprzedający odstępują górę zwaną Polakowska [? / Wolakowska] (między Janem Pyzikiem a Michałem Grymuzińskim) Stanisławowi Kidaczowi i Maryannie z Zaydlów małżonkom za 6 zł.",
        "kwoty_i_podatki": "6 zł (cena góry Polakowskiej [?])",
        "transkrypcja": """... [górne 2 wiersze częściowo zatarte] ... za Summę Złotych ...
monety y liczby w Koronie idącey w każdy Złoty
po groszy Trzydzieści gotowych y rzetelnie Odebranych pieniędzy
z których Odebrania pomienionych Kupców swoich y ich Sukcessorów
Wolnymi czynią wiecznemi czasy nic Sobie Prawa ani Dziedzictwa ani
Sukcessorom Swoim niezostawuiąc ale na przerzeczonych Kupców y ich
Potomków wlewaiąc w którą to kwaterę Roli przez się przedaną iż przez
Urząd dopuszczaią ex nunc Kupcom Swoim realney Urzędney Intromissyey
y spokoyney używanie podaią którey to kwatery Roli pomienieni Kupcy
jako Swoiey Własney mocni będą zażywać przedać dać darować y na
swoy pożytek iaki będą chcieli naylepszy obracać bez wszelakiey prze-
szkody różnych Osób Submittuią się też pomienieni Przedawcy Kupców
Swoich od Wszelakiey Impetycyey różnych Osób ile tego będzie potrzeba we-
dług Prawa Maydeburskiego zastępować bronić y oswobodzać Co iest
do Akt Ninieyszych Zapisano
Actum Crasnicii Coram Officio Aduocatiali et Scabinali Jura-
to Crasnicensi Feria Tertia post Festum Sancti Stanislai
Kostka Proxima Anno Domini 1745
Kopia Karty
My na podpisie Wyrażeni znamy Skryptem naszym. Iż nam nie będące pol-
ubić [?] Górę nazwaną Polakowska [? / Wolakowska] leżącą między Jana Pyzika z iedney
Strony a między Sławetnego Michała Grymuzińskiego z drugiey Stro-
ny którą Górę przedaiemy Wiecznemi Czasy Sławetnemu Stanisła-
wowi Kidaczowi y Maryannie de gente Zaydlównie Małżonce iego
za małą kwotę to iest za Złotych Sześć, którey Góry pomienieni
małżonkowie przedać dać darować y na swoy pożytek iaki będą
chcieli naylepszy obracać, na co iakoś my przedali, y niepowin-
ni będziemy interesować do tey Góry ani Sukcessorowie nasi
a że pisać nieumiejąci Swemi rękami kładziemy Znaki Krzyża
Świętego. A zaś czas upatrzywszy powinniśmy być dla
potwierdzenia w Aktach Mieyskich roborowana y Urzędnie
... Datt. w Krasniku d. 31 8bris 1736 Anno
... Zapisano""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 294,
        "obraz": "35_40_0_1_29_294_2069068.jpg",
        "pagina_folio": "fol. 143r",
        "data_rok": "1746",
        "osoby_i_podmioty": "Marcin Jayczyk (młodzian); Antoni Jayczyk (nieboszczyk ojciec); Jędrzej Jayczyk (starszy brat); Grzegorz Pazdyk (szwagier); Franciszek Potokowicz (burmistrz, deputat); Mikołaj Biegaj (burmistrz, deputat); Jan Czelej (przyjaciel); Augustyn Piotrowczyk (przyjaciel); Antoni Tokarczyk (brat stryjeczny); Szymon Marszałek (wójt kraśnicki)",
        "kategoria": "Dział spadkowy Jayczyków",
        "opis_sprawy": "Akt ze środy po I niedzieli po Trzech Królach 1746 r.: Marcin Jayczyk młodzian żąda od urzędu działu spadkowego po ojcu Antonim Jayczyku między nim, starszym bratem Jędrzejem i szwagrem Grzegorzem Pazdykiem. Deputowani burmistrzowie Franciszek Potokowicz i Mikołaj Biegaj z 4 przyjaciółmi (Jan Czelej, Augustyn Piotrowczyk i dwaj bracia stryjeczni Antoni Tokarczykowie) dzielą majątek: Marcin bierze chałupę i ćwierć siedzianą z większym zapolem stodoły, Jędrzej ćwierć Smokowską z mniejszym zapolem, komorą i chlewem (21 zł długu u wójta Szymona Marszałka + kobyłka roczna), oraz podział wołów, źrebca, klaczy, sań, kół, bron, pługa i radła.",
        "kwoty_i_podatki": "21 zł (należność u wójta Szymona Marszałka na ćwierć Smokowską)",
        "transkrypcja": """Actum Crasnicii Coram Officio Composito Jurato Crasni-
censi Feria Quarta post Dominicam Primam post
Epiphaniam Proxima Anno Domini 1746to
Przed tymże Urzędem Oboygym przysięgłym krasnickim Oblicznie sta-
nąwszy Ucciwy Marcin Jayczyk Młodzian żądał od pomienionego
Urzędu ażeby rozporządzenie w Sukcessyey po Nieboszczyku Anto-
nim Jayczyku Oycu pozostałey Urząd między nim y Jędrzeiem
Jayczykiem Bratem tego młodszym [popr. na Starszym] także y Grzegorzem Pazdykiem Szwagrem
uczynił. Tedyż Urząd na Affectacyą pomienionego Marcina Jay-
czyka na toż rozporządzenie deputował dwoch Mężów Sławetnych
Franciszka Potokowicza y Mikołaia Biegaya Burmistrzów kra-
snickich, do których pomienieni Marcin y Jędrzey Jayczykowie
przybrali Sobie za przyjaciół czterech Sąsiadów Ucciwych
Jana Czeleia Augustyna Piotrowczyka y dwoch Antonich
Tokarczyków Braci Stryiecznych. Ciż wyżey pomienieni
Sześciu Mężów w niżey Opisany sposób takowe rozporządze-
nie uczynili. Naprzód Marcinowi młodszemu bratu Chałupa y
Ćwierć pola siedziana iemuż Zapole Stodoły większe. Jędrzeio-
wi bratu Starszemu Ćwierć pola Smokowska przykupiona iemuż
zapole mnieysze z komorą y Chlew nowy przy Stodole, a że zaś
ta Ćwierć Smokowska ieszcze nie iest zapłacona, ale na zapłace-
nie iest gotowych pieniędzy u Pana Symona Marszałka
Wóyta krasnickiego Złotych Dwadzieścia ieden, a czego
niedostanie do teyże Ćwierci, zostawili na dopłacenie Kobyłkę
roczną, Item Marcinowi Wołu płowego y źrebiec łysany młod-
szy iemuż Koło poślednie z Osią, Jędrzeiowi Wołu Szadego
y klaczę Starą iemuż przodek z Osią, Marcinowi Sanie le-
psze z tey racyey że iedno Koło dostało się mu, drugie Sanie
podleysze Jędrzeiowi, Jest bron dwie z nich się im dostać
po iedney bronie, Pług z lemieszem y z kółkami Jędrze-
iowi, Marcinowi zaś trzosto y radło z motlicą iemuż żel-""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 295,
        "obraz": "35_40_0_1_29_295_2068921.jpg",
        "pagina_folio": "fol. 143v",
        "data_rok": "1746",
        "osoby_i_podmioty": "Jędrzej Jayczyk; Marcin Jayczyk; Grzegorz Pazdyk; Jan Jayczyk; Apolonia Jayczykówna (siostra)",
        "kategoria": "Dział spadkowy Jayczyków (dokończenie)",
        "opis_sprawy": "Dokończenie działu spadkowego braci Jędrzeja i Marcina Jayczyków (1746): podział kosy sieczkowej ze skrzynką i stalnicą, 4 sierpów, świdrów, dłutek, 3 beczek kapustnych (trzecia siostrze), motyki i starej skrzyni; Marcin ma oddać Janowi Jayczykowi 5 tynfów i bity szóstak po ojcu; podział wieprza, 3 prosiąt, wspólny omłot zboża i posiew ozimy; nadto obaj bracia mają wypłacić siostrze Apolonii po 10 zł (łącznie 20 zł). Podpisy krzyżykami: Jędrzej Jayczyk, Marcin Jayczyk i Grzegorz Pazdyk.",
        "kwoty_i_podatki": "5 tynfów i bity szóstak (dług Janowi Jayczykowi); 20 zł (spłata siostry Apolonii)",
        "transkrypcja": """żelazna którą sprawił, Kosa Sieczkowa z Skrzynką y z Stalnicą
na którey maią rznąć tey zimy pospołu, a napotym ta Skrzynka
ma się zostać y z Stalnicą przy Chałupie, od teyże Skrzynki dla
Jędrzeiowi a Marcinowi trawna, Sierpów Cztery z nich się im
po dwa sierpy dostaie, Świderek tarny y dłutko małe Mar-
cinowi drugi Świderek y dłutko Jędrzeiowi, Kapustnych be-
czek trzy z nich maią wziąć po iedney beczce a Siostrze
trzecia beczka Motyka, y Skrzynia Stara. A ponieważ Mar-
cin zostaie przy Chałupie y przy Gruncie siedzianym Więc
ma Oddać Janowi Jayczykowi tynfów pięć y szóstak bity
o których wie iż Ociec Nieboszczyk pożyczył, A lubo
zaś Wieprzek iest zwiana ale że ukarmiony tym Zbożem
które miało y powinno bydź spolne Zaczem z tego Wieprzka
ma wziąć połtki Jędrzey a Marcinowi z tego Wieprzka ma się
dostać Sadło y pochrzeptizna. Prosiąt iest troie z nich
ma wziąć Jędrzey świnkę a Marcinowi dwa wieprz-
ki. Zboże zaś które iest niemłócone w Stodole te Zbo-
że maią spolnie omłócić y ziarnami się podzielić te-
mu ćwierć temu ćwierć, Strawą zaś bydło y konie
maią zarowno karmić póko będzie stawało strawy. Na-
wozu co będzie ten maią zarowno wywozić na swe
pola temu wóz y drugiemu drugi. Osiewek Zimowy Wszy-
stko da Bóg doczekawszy powinni będą żniwa
wziąć y snopkami się zarowno podzielić. Sio-
strze Swey Apoloniey maią Oddać Złotych Dwadzie-
ścia, którzy aby dali po Złotych dziesięć te zaś Złotych
20 aby iak tylko Zboża omłócą tak zaraz aby iey Odda-
ne były. Po przeczytaniu tego rozporządzenia ciż po-
mienieni kontentowali się y iako nieumiejętni pisać
Swemi rękami Znaki Krzyża Sw. położyli Jędrzey Jay-
czyk +   Marcin Jayczyk +   Grzegorz Pazdyk +""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 296,
        "obraz": "35_40_0_1_29_296_2068953.jpg",
        "pagina_folio": "fol. 144r",
        "data_rok": "1746",
        "osoby_i_podmioty": "Stanisław Kilianek (przedmieszczanin); Maryanna Kiliankowa (żona Stanisława); Szymon Jelton [? / Jeltonia] (sąsiad); Jędrzej Rzadkowski; Jadwiga Rzadkowska (żona Jędrzeja); Franciszek Potokowicz (burmistrz); Mikołaj Okun (ławnik); Andrzej Sadowski (pisarz); Wojciech Pitar [?] (sługa miejski)",
        "kategoria": "Sprzedaż sznura na Rzeczycy",
        "opis_sprawy": "Akt z czwartku po Nawróceniu św. Pawła 1746 r.: przedmieszczanie Stanisław Kilianek i żona jego Maryanna sprzedają swój sznur na Rzeczycy (między sznurem Szymona Jeltona [?] a drugim sznurem Stanisława Kilianka) Jędrzejowi Rzadkowskiemu i Jadwidze małżonkom za 26 złp (intromisja: burmistrz Franciszek Potokowicz, ławnik Mikołaj Okun, pisarz Andrzej Sadowski, sługa Wojciech Pitar [?]).",
        "kwoty_i_podatki": "26 złp (cena sznura na Rzeczycy)",
        "transkrypcja": """Actum Crasnicii Coram Officio Composito Jurato Crasni-
censi Feria Quinta post Festum Conversionis San-
cti Pauli Apostoli Proxima Anno Domini 1746
Przed Urzędem y Aktami Ninieyszemi Radzieckiemi Wóytowskiemi y Ła-
wniczemi przysięgłemi krasnickiemi Osobiście stanąwszy Ucciwy Stani-
sław Kilianek y Maryanna Małżonka iego Przedmieszczanie krasniccy Zdro-
wi będąc na Ciele y Umyśle nieprzymuszeni ani żadnym błędem Uwiedzie-
ni iaśnie jawnie dobrowolnie zeznali y Wyznali. Iż oni Sznur na Rzeczy-
cy swoy własny nikomu niezawiedziony ani żadnym długiem Obcią-
żony Między Miedzami z iedney Strony Sznura Ucciwego Szymona Jel-
tona [? / Jeltonia] z drugiey Strony drugiego Sznuru pomienionego Stanisława Kili-
anka leżący Ucciwemu Jędrzeiowi Rzadkowskiemu y Jadwidze Mał-
żonce iego y ich Sukcessorom za Summę Złotych Polskich Dwadzie-
ścia Sześć monety y liczby w Koronie idącey w każdy Złoty rachu-
iąc po groszy trzydzieści przedali dali darowali y wiecznemi Cza-
sy rezygnowali z których Odebrania y rzetelnego odliczenia prze-
rzeczeni Przedawcy Swoim y Swoich Sukcessorów imieniem pomie-
nionych Kupców y ich Sukcessorów kwituią y Wolnymi czynią Wieczne-
mi czasy nic Sobie Prawa y Dziedzictwa ani Sukcessorom Swoim nie-
zostawuiąc ale na pomienionego Kupca y iego Sukcessorów wlewaiąc do-
puszczaiąc im ex nunc przez Urząd realney Intromissyey y Spokoy-
ney Possessyey Którego Sznuru wzwyż napisani Kupcy y ich Suk-
cessorowie maią zażywać y na swoy pożytek iako naylepszy obra-
cać wiecznemi Czasy bez żadney przeszkody rożnych Osób Submit-
tuią się ciż przedawcy Kupców Swoich y ich Sukcessorów od Wszela-
kich impetycyey ile tego będzie potrzeba według Prawa oswobo-
dzać y zastępować. Na którey Intromissyey byli Sławetni Mę-
żowie Franciszek Potokowicz Bur. kras. Mikołay Okon Ławnik
Andrzej Sadowski Pisarz którzy Według Prawa Maydeburskie-
go po trzy kroć Obwoławszy przez Opatrznego Woyciecha Pitara [?]
Sługę mieyskiego pod Zieloną rozgą Oddali Co iest do Akt Ni-
nieyszych Zapisano""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 297,
        "obraz": "35_40_0_1_29_297_2069064.jpg",
        "pagina_folio": "fol. 144v",
        "data_rok": "1746",
        "osoby_i_podmioty": "Manelis Abramowicz; Lowa Manelisowa (żona Manelisa); Maryanka Zelikowa (sąsiadka); Eliasz Herckowicz (zięć); Peszla z Manelów (żona Eljasza)",
        "kategoria": "Sprzedaż chałupki przy furtce",
        "opis_sprawy": "Akt z poniedziałku po niedzieli Reminiscere 1746 r.: Manelis Abramowicz i Lowa małżonkowie sprzedają chałupkę z placem w Kraśniku w ulicy blisko Furtki ku Podlesiu (między domkiem Maryanki Zelikowej a furtką) zięciowi swemu Eliaszowi Herckowiczowi i Peszli z Manelów małżonkom za 100 złp.",
        "kwoty_i_podatki": "100 złp (cena chałupki z placem przy furtce)",
        "transkrypcja": """Actum Crasnicii Coram Officio Aduoca-
tiali et Scabinali Jurato Crasnicensi Feria
Secunda post Dominicam Reminiscere Pro-
xima Anno Domini 1746
Przed tymże Urzędem y Aktami M. W. L. przysięgłemi krasnickie-
mi Oblicznie Stanąwszy Niewierny Manelis Abramowicz y
Lowa Małżonka iego Obywatele krasniccy Zdrowi na Ciele y Umy-
śle nieprzymuszeni ani żadnym błędem Uwiedzeni iaśnie ia-
wnie dobrowolnie Małżonek Sam przez się Małżonka zaś z przy-
tomnością iego samego iako Opiekuna swego dożywotniego ze-
znała y Oboie iednostaynemi głosy zeznali Iż Chałupkę Swą
Własną nikomu niezawiedzioną ani żadnym długiem one-
rowaną y z Placem tu w Krasniku w Ulicy blisko Furtki ku
Podlesiu między Miedzami z iedney Strony Domku Mary-
anki Zelikowey od tey sciany tenże Plac zaczynaiący się
z drugiey Strony od furtki iako zdawna wymierzony y Ocerklo-
wany iest ze Wszystkiem Prawem Państwem y Dziedzictwem
przedali dali darowali y wiecznemi czasy rezygnowali Niewier-
nemu Eljaszowi Herckowiczowi y Peszli de gente Manelównie Małżon-
ce iego y ich Sukcessorom Za Summę Złotych Polskich Sto
monety y liczby w Koronie idącey w każdy Złoty rachując po gro-
szy 30 gotowych y Skutecznie odliczonych y odebranych pie-
niędzy Z których Odebrania pomienionego Kupca y iego Suk-
cessorów Kwituią y Wolnym czynią wiecznemi czasy nic Sobie
Prawa ani Dziedzictwa ani Sukcessorom Swoim niezostawuią
ale na pomienionego Kupca Zięcia Swego y iego Sukcessorów
wlewaią Dopuszczaiąc mu w pomienioną Chałupkę y z Placem
realney Urzędnie Intromissyey y Spokoyney Possessyey któ-
rey to Chałupki y Placu iako Swego Własnego mocen będzie
tenże Kupiec zażywać przedać dać darować y na swoy po-
żytek iaki będzie chciał Obracać bez żadney przeszkody
rożnych Osób Submittuią się też pomienieni przedawcy prze-""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 298,
        "obraz": "35_40_0_1_29_298_2069057.jpg",
        "pagina_folio": "fol. 145r",
        "data_rok": "1746",
        "osoby_i_podmioty": "Eliasz Herckowicz; Peszla z Manelów; Berek Markowicz; Wulw Berkowicz (syn); Mosiek Lewkowicz; Lewko z Lublina (rabin kraśnicki); Icko Ożyjowicz (rozjemca); Szymon Herszkowicz (syndyk kraśnicki)",
        "kategoria": "Intromisja / Kopia kompromisu z hebrajskiego",
        "opis_sprawy": "Zakończenie intromisji chałupki dla Eljasza Herckowicza (1746). Poniżej akt ze środy po niedzieli Reminiscere 1746 r.: kopia kompromisu z hebrajskiego na polski przetłumaczonego z 9 III 1746 r. między Berkiem Markowiczem z synem Wulwem a Mośkiem Lewkowiczem o dług 850 zł na domostwie Berka naprzeciw Szkoły (Bóżnicy), płatny po 3 latach w czwartym roku w kwartalnych ratach. Rozjemcy: Lewko z Lublina rabin kraśnicki, Icko Ożyjowicz i Szymon Herszkowicz syndyk kraśnicki; u dołu karty podpisy w języku hebrajskim.",
        "kwoty_i_podatki": "850 zł (dług Berka Markowicza na domu naprzeciw Szkoły)",
        "transkrypcja": """rzeczonego Kupca Swego od Wszelakiey Impetycyey rożnych Osób Obowią-
tak poblizszych iako y odległych ile tego będzie potrzeba według Pra-
wa Zastępować y Oswobodzać Co iest do Akt Ninieyszych zapisano
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi
Feria Quarta post Dominicam Reminiscere Proxima
Anno Domini 1746
Kopia Kompromissu z Hebrayskiego na Polski przetłumaczonego
Według Kontrowersyey między dwiema Stronami to iest z iedney Strony
Berka Markowicza z Wulwem Synem iego z drugiey Strony Moska
Lewkowicza Zaczem przystali obiedwie Strony na co y poły podawali
że my Obrani na ten Kompromiss niżey podpisani mamy w to wezrzeć
y do zgody przyprowadzić. A my co uznamy tym się deklarowali
nieodmiennie Kontentować. Tedyż takowy Kompromiss wydaiemy że
Berek powinien zapłacić Moskowi Lewkowiczowi Summy Złotych
Ośmset pięćdziesiąt to iest po Trzech Latach od Dnia niżey Wyra-
żonego powinien Berek zapłacić w Czwartym Roku co Ćwierć Ro-
ku Czwartą Część tey Summy ażeby wypłacona była Summa
Ośmset pięćdziesiąt w Czwartym Roku a dla lepszej pewności
daie Berek na Domostwie Swoim które naprzeciw Szkoły iest Za-
pis na tę pomienioną Summę. I to się dokłada iżeliby Berek
pierwszy raty niemiał Oddać Moskowi Lewkowiczowi to Wolno
będzie Moskowi to Domostwo otaxować y przedać ażeby swoie
pieniądze odebrał. A oprocz tego żadna Strona niema do dru-
giey Strony do Dnia niżey Wyrażonego żadney pretensyey ani
Berek z Wulwem Synem Swoim do Moska ani Mosiek do Ber-
ka y do Wulwa Syna iego. A ta Karta kompromissu naszego ma
mieć takowy Walor iako Wszelkie Kompromissy bywają w nayle-
pszych Walorach to Wszystko uznali my Obrani z Obu dwoch
Stron niżey podpisani dla dokumentu lepszego Sami się podpisa-
iemy Lewko z Lublina Rabin krasnicki, Icko Ożyiowicz
Szymon Herszkowicz Sendyk krasnicki Datt. Die 9 Martii
Anno 1746 Na to zaś iakąż my się kontentowali tym Kompromissem
podpisuiemy się [podpisy w języku hebrajskim]""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 299,
        "obraz": "35_40_0_1_29_299_2068938.jpg",
        "pagina_folio": "fol. 145v",
        "data_rok": "1746",
        "osoby_i_podmioty": "Wojciech Cząstkowicz; Anna Cząstkowiczowa (żona Wojciecha); Wilkowa (wdowa, sąsiadka); Antoni Potokowicz; Ewa Potokowiczowa (żona Antoniego); Franciszek Potokowicz (burmistrz); Antoni Jerzykowski (burmistrz); Grzegorz Pilaszkiewicz (burmistrz); Mikołaj Okun (ławnik); Jan Morel (ławnik); Maciej Laszkowicz (ławnik); Andrzej Sadowski (pisarz); Wojciech Pitar [?] (sługa miejski); Jadwiga Tokarzówna (panna)",
        "kategoria": "Sprzedaż ogrodu / Rezygnacja ćwierci",
        "opis_sprawy": "Akt z czwartku po niedzieli Reminiscere 1746 r.: Wojciech Cząstkowicz i Anna małżonkowie sprzedają ogród Cząstkowiczowski na podwalu za miastem ku Podlesiu (między drogami z trzech stron, wedle ogrodu Wilkowej wdowy) Antoniemu Potokowiczowi i żonie jego Ewie za 46 złp (intromisja: burmistrzowie Franciszek Potokowicz, Antoni Jerzykowski, Grzegorz Pilaszkiewicz; ławnicy Mikołaj Okun, Jan Morel, Maciej Laszkowicz; pisarz Andrzej Sadowski; sługa Wojciech Pitar [?]). Poniżej początek aktu z wtorku przed św. Janem Chrzcicielem 1746 r.: panna Jadwiga Tokarzówna.",
        "kwoty_i_podatki": "46 złp (cena ogrodu Cząstkowiczowskiego)",
        "transkrypcja": """Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Quin-
ta post Dominicam Reminiscere Proxima Anno Domini 1746
Przed tymże Urzędem osobiście stanąwszy Ucciwy Woyciech Cząstkowicz y Anna
Małżonka iego Zdrowi będąc na Ciele y Umyśle nieprzymuszeni ani żadnym
błędem uwiedzeni iaśnie jawnie dobrowolnie Zeznali y Wyznali Iż Oni Swoy
Własny Ogród po ich Rodzicach naturalnym sposobem Onym należący na
Podwalu za Miastem ku Podlesiu z trzech stron między drogami z czwar-
tey Strony wedle Ogroda Wilkowey wdowy leżący nazwany Cząstkowi-
czowski nikomu niezawiedziony ani żadnym długiem Onerowany ze Wszy-
stkiem Prawem Państwem y Dziedzictwem tak jako Oni Sami trzymali prze-
dali dali darowali y wiecznemi czasy rezygnowali Ucciwemu Antoniemu Potoko-
wiczowi y Ewie Małżonce iego y ich Sukcessorom a to za Summę Złotych
Polskich Czterdzieści Sześć monety y liczby w Koronie idącey w każdy
złoty rachując po groszy 30 gotowych y odliczonych pieniędzy Z którey Sum-
my pomienieni Przedawcy Małżonkowie zgodnie iednostaynemi głosy prze-
rzeczonych Kupców Swoich y ich Sukcessorów kwituią y Wolnymi czynią
Wiecznemi Czasy y zaraz ex nunc pomieniony Ogród przerzeczonym
Kupcom Swoim w realną przez Urząd Intromissyą y spokoyną Possessyą
puszczaią Nic Sobie Prawa ani Własności do pomienionego Ogroda ani
Sukcessorom Swoim niezostawuiąc ale na pomienionego Kupca y iego Suk-
cessorów wlewaiąc Którego Ogroda mocni będą przerzeczeni Kupcy y ich
Sukcessorowie zażywać przedać dać darować bez żadney przeszkody
rożnych Osób tak poblizszych iako y odległych Submittuią się też po-
mienieni Przedawcy Kupców Swoich od Wszelakich Impetycyey które
kiedy kolwiek by się przytrafiły Według Prawa Zastępować y Oswobodzać
Na którey to Intromissyey byli Sławetni Mężowie Franci-
szek Potokowicz Antoni Jerzykowski Grzegorz Pilaszkiewicz Bur-
mistrze krasniccy Mikołay Okon Jan Morel Maciey Laszkowicz Ła-
wnicy Andrzej Sadowski Pisarz którzy Według Prawa Maydebur-
skiego po trzy kroć Obwoławszy przez Opatrznego Woyciecha Pi-
tara [?] Sługę Mieyskiego pod Zieloną rozgą oddali Quod Actis
praesentibus Connotatum
Actum Crasnicii Coram Officio Composito Jurato Crasnicensi Feria Tertia
ante Festum Sancti Joannis Baptistae Proxima Anno Dni 1746
Przed Urzędem y Aktami Ninieyszemi Wóytowskiemi Ławniczemi y Radzieckiemi
przysięgłemi krasnickiemi Oblicznie Stanąwszy Ucciwa Jadwiga Tokarzó-""",
        "link_swa": SWA_LINK
    },
    {
        "nr_skanu": 300,
        "obraz": "35_40_0_1_29_300_2068960.jpg",
        "pagina_folio": "fol. 146r",
        "data_rok": "1746",
        "osoby_i_podmioty": "Jadwiga Tokarzówna (panna); Marcin Jayczyk (sąsiad); Jędrzej Jayczyk; Anna z Bryczków (żona Jędrzeja); Antoni Jerzykowski (burmistrz); Grzegorz Pilaszkiewicz (burmistrz); Jan Morel (ławnik); Maciej Laszkowicz (ławnik); Andrzej Sadowski (pisarz); Wojciech Pitar [?] (sługa miejski); Paul Berkowicz; Chana Berkowiczowa (żona Paula); Jakub Moskowicz; Estera z Izraelowiczów (żona Jakuba); Moszek Abramowicz; Jachweta z Izraelowiczów (żona Moszka)",
        "kategoria": "Sprzedaż ćwierci na Piasku / Sprzedaż placów",
        "opis_sprawy": "Dokończenie aktu panny Jadwigi Tokarzówny (1746): sprzedaje ojczystą ćwierć roli na przedmieściu Piasku (między ćwiercią Marcina Jayczyka a ćwiercią Smokowską) Jędrzejowi Jayczykowi i Annie z Bryczków małżonkom za 60 złp (intromisja: burmistrzowie Antoni Jerzykowski, Grzegorz Pilaszkiewicz; ławnicy Jan Morel, Maciej Laszkowicz; pisarz Andrzej Sadowski; sługa Wojciech Pitar [?]). Poniżej akt sprzedaży placów pustych Kondrowskiego i Muszyńskiego w Kraśniku przez Paula Berkowicza z żoną Chaną, Jakuba Moskowicza z żoną Esterą z Izraelowiczów oraz Moszka Abramowicza z żoną Jachwetą z Izraelowiczów (dokończenie w Partii 13).",
        "kwoty_i_podatki": "60 złp (cena ćwierci na Piasku)",
        "transkrypcja": """wna Panna Zdrowa na Ciele y Umyśle nieprzymuszona ani żadnym błędem uwie-
dziona iaśnie jawnie dobrowolnie Zeznała y Wyraźliwemi słowy Wyznała. Iż Ćwierć
Roli Swoiey Własney naturalnym sposobem po iey Rodzicach należącą nikomu nie-
zawiedzioną ani żadnym długiem Onerowaną na Przedmieściu Piasku między
Miedzami z iedney Ćwierci Roli Marcina Jayczyka a z drugiey Strony Ćwierci
Smokowskiey nazwaney leżącą Ze Wszystkiem Prawem Państwem y Dziedzictwem
przedała darowała y wiecznemi Czasy rezygnowała Ucciwemu Jędrzeiowi Jay-
czykowi y Annie de gente Bryczkównie Przedmieszczanom Krasnickim y ich
Sukcessorom za Summę Złotych Polskich Sześćdziesiąt monety y liczby w Ko-
ronie idącey w każdy Złoty rachując po groszy 30 gotowych Skutecznie y rze-
telnie Odebranych pieniędzy Z których Odebrania pomienionego Kupca Swego
y ich Sukcessorów Kwituie y Wolnymi czyni wiecznemi czasy nic Sobie Pra-
wa ani Dziedzictwa niezostawuiąc ale na pomienionych Kupców y ich Suk-
cessorów wlewaiąc. W którą Ćwierć Roli przez się przedaną taż Przedawczy-
nia Kupcowi pozwala Urzędnie realney Intromissyey y podaje w spokoyną
Używanie którey Ćwierci Roli iako Swoiey Własney pomieniony Kupiec mo-
cen będzie zażywać przedać dać darować y na swoy pożytek iaki bę-
dzie chciał y swoich Sukcessorów naylepszy obracać bez żadney prze-
szkody rożnych Osób Submittuie się też pomieniona Przedawczyna
Kupca Swego od Wszelakiey Impetycyey rożnych Osób ile tego będzie po-
trzeba Według Prawa Oswobodzać y zastępować. Na którey to Intromissy-
ey byli Sławetni Mężowie Antoni Jerzykowski Grzegorz Pilaszkiewicz
Bur. kras. Jan Morel Maciey Laszkowicz Ławnicy Andrzej Sadowski
Pisarz którzy Według Prawa Maydeburskiego po trzy kroć Obwoła-
wszy przez Opatrznego Woyciecha Pitara [?] Sługę Mieyskiego pod Zieloną rozgą od-
dali Co iest do Akt Ninieyszych Zapisano
Sub Eodem Actu
Przed tymże Urzędem y Aktami Ninieyszemi Wóytowskiemi Ławniczemi y Ra-
dzieckiemi przysięgłemi krasnickiemi Oblicznie Stanąwszy StaroZakonni Paul
Berkowicz y Chana Małżonka iego y Jakub Moskowicz y Estera Małżon-
ka iego y Moszek Abramowicz y Jachweta de gente Izraelowiczówna
Małżonka iego Zdrowi będąc na Ciele y Umyśle nieprzymuszeni ani ża-
dnym błędem uwiedzeni iaśnie jawnie dobrowolnie zeznali y Wyznali Iż
Oni Placów półtora pustych Plac nazwany Kondrowski aput [? / alias] Placek nazwany
Muszyński tu w Mieście Krasniku leżące Prawem przyrodzonym na się
spadłe y całe należące ze Wszystkiem Prawem Państwem y Dziedzictwem""",
        "link_swa": SWA_LINK
    },
]

records.extend(part12_records)
assert len(records) == 300, f"Błąd: łączna liczba rekordów wynosi {len(records)}, oczekiwano 300"

with open('/home/ubuntu/workspace/Gen/main_data_j29_part12.json', 'w', encoding='utf-8') as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print(f"Zapisano {len(records)} rekordow do main_data_j29_part12.json")
