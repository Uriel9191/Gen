#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 3 Jednostki 27 (skany 51-75 z 157, fol. 24v-36v, rok 1701).
Dopisuje 25 skanow (#51-#75) do main_data_j27_part2.json -> main_data_j27_part3.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990213"

with open("main_data_j27_part2.json", "r", encoding="utf-8") as f:
    records = json.load(f)

assert len(records) == 50, f"Oczekiwano 50 rekordow z Partii 2, jest {len(records)}"

new_records = [
    {
        "nr_skanu": "51",
        "pagina": "fol. 24v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Sławetny Pan Wojciech Grzymałowski Burmistrz Kraśnicki], [Teresa Grzymałowska], [Jan Szlachetka], [Sławetny Pan Jan Barankowicz Podwójci Kraśnicki], [Niewierny Żyd Herszko Obywatel Kraśnicki], [Sławetna Pani Katarzyna Nowacka], [Sławetny Wojciech Nowacki Lentwójt]",
        "kategoria": "Dekret / Rozrachunek",
        "opis_sprawy": "Ciąg dalszy dekretu wójtowskiego w sprawie rozrachunków spadkowych i majątkowych między burmistrzem Wojciechem Grzymałowskim i jego żoną Teresą, podwójcim Janem Barankowiczem, Katarzyną Nowacką (żoną Wojciecha Nowackiego) oraz Żydem kraśnickim Herszkiem; rozliczenie sumy 496 zł, 36 zł, 150 zł i 80 zł.",
        "kwoty_i_podatki": "496 zł polskich (ad complementum summy), 36 zł, 150 zł, 80 zł",
        "transkrypcja": (
            "[fol. 24v]\n"
            "Na co w niedziele przyszłą, po otrzymanej intencji naszej, Daj Boże, między sobą stronami, "
            "Sławetny Pan Wojciech Grzymałowski Burmistrz Kraśnicki y Teresa de gente Jana [Szlachetki?] "
            "małżonkowie, z jednej strony, a sukcesorowie y strony... [dalej tekst o testamencie] "
            "między Sławetnymi Pany Ordynaryjnymi Kraśnickimi... "
            "Wskazał się między nimi Sławetny Pan Jan Barankowicz Podwójci Kraśnicki... "
            "ad complementum summy od Niewiernego Żyda Herszka Kraśnickiego Obywatela, "
            "ad complementum summy 496 złotych na osobę pro persoluto przyjął, przeciwko... "
            "Niewiernemu Żydowi Herszkowi per condictamen... "
            "Sławetna Pani Katarzyna Nowacka Sławetnego [Jana? / Wojciecha?] Nowackiego Lentwójta Bedarskiego? "
            "sukcesorów, w prezencji Sławetnej Pani Katarzyny Nowackiej... "
            "że dał złotych 36 osobno... [dalej] złotych sto pięćdziesiąt... złotych zaś ośmdziesiąt..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "52",
        "pagina": "fol. 25r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Sławetna Pani Katarzyna Nowacka], [Niewierny Żyd Herszko]",
        "kategoria": "Dekret / Rozrachunek",
        "opis_sprawy": "Dalszy ciąg dekretu w sprawie Katarzyny Nowackiej i Żyda Herszka o rejestra konnotowane, raty (150 zł i 80 zł) na rękę podpisaną oraz rekompensatę za szkody.",
        "kwoty_i_podatki": "150 zł, 80 zł",
        "transkrypcja": (
            "[25.]\n"
            "Rejestra swoje konnotowane, że zaś pomieniona P. Nowacka słusznie odpowiada "
            "ze wszystkimi swoimi rejestrami... "
            "którą to zleconą summę oddał należycie... "
            "juramentem swoim że summy... aby stronie krzywdy nie było. "
            "Ale gdy na raz z tenora nie oddał, ale kwaterkami i racjami pewnymi odtąd... "
            "aby oddał jako na rękę jego podpisanej jest na ostatek złotych sto pięćdziesiąt "
            "na własne swoje... "
            "Pani Nowacka pozwoliła że na rękę... Sławetna zaś Pani Nowacka złotych ośmdziesiąt... "
            "rekompensy... et his propter futurae breviatis facta de causis labore existente."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "53",
        "pagina": "fol. 25v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Wawrzyniec Jagiełka], [Tomasz Jagiełka], [Wdowa Katarzyna Smołowa / Katarzyna Smołkówna?], [Sąd Zamku Zamoyskiego]",
        "kategoria": "Dekret / Oblig",
        "opis_sprawy": "Zakończenie dekretu w sprawie Nowackiej i Grzymałowskiego (57 zł, ad summam 206 zł, apelacja do Sądu Zamku Zamoyskiego). Poniżej Sub Eodem Actu: Wawrzyniec Jagiełka i Tomasz Jagiełka z Przedmieścia Kraśnickiego zeznają dług 158 zł wobec wdowy Katarzyny Smołowej zaciągnięty w czasie drogich lat.",
        "kwoty_i_podatki": "57 zł, 206 zł; oblig 158 zł",
        "transkrypcja": (
            "[fol. 25v]\n"
            "Sąd niniejszy Obywatelom Kraśnickim... złotych 57... "
            "ad summam 206 zł na ostatek... "
            "do Sądu Zamku Zamoyskiego... peremptorium.\n\n"
            "Sub Eodem Actu.\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych Kraśnickich w osobie swojej stanąwszy "
            "Wawrzyniec Jagiełka [Klucz? / Kleczarz?] y Tomasz Jagiełka Przedmieszczanie "
            "Kraśniccy z jednej, a Uczciwa Wdowa Katarzyna Smołowa [Smołkówna?] z drugiej strony, "
            "prosił przyjęcia do Ksiąg długu pewnego złotych sto pięćdziesiąt y ośm, "
            "których temuż synowi na potrzebę przy drogich latach... jest przyjęty na affektację."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "54",
        "pagina": "fol. 26r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Uczciwy Józef Wołek mieszczanin Kraśnicki], [Katarzyna Gnebianka / Gnebianka matka], [Trybunał Zamoyski]",
        "kategoria": "Protestacja / Dekret",
        "opis_sprawy": "1) Actum z 10 III 1701 (czwartek po Laetare): Protestacja dotycząca spraw przed Trybunałem Zamoyskim. 2) Actum z 18 III 1701 (piątek po Niedzieli Męki Pańskiej): Sprawa między Józefem Wołkiem mieszczaninem kraśnickim a jego matką Katarzyną? Gnebianką o kocioł miedziany, wydatki na wesele i sumę 20 zł.",
        "kwoty_i_podatki": "20 zł, kocioł miedziany",
        "transkrypcja": (
            "[26.]\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Quinta "
            "post Dominicam Laetare proxima Anno Domini Millesimo Septingentesimo Primo.\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych Kraśnickich w osobie swojej stanąwszy... "
            "przedmieszczanin... przed Trybunałem... Zamoyskim...\n\n"
            "Actum Coram Officio Composito Crasnicensi Feria Sexta post Dominicam Passionis Domini "
            "proxima Anno Domini Millesimo Septingentesimo Primo.\n"
            "W sprawie z Aktów między Uczciwym Józefem Wołkiem mieszczaninem Kraśnickim z jednej, "
            "a [Katarzyną?] Gnebianką, matką jego... "
            "o miedziany [kocioł?]... złoty... które sprawował na akt weselny... "
            "wiano... złotych 20... in instanti oddała..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "55",
        "pagina": "fol. 26v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Józef Wołek], [Mathiae Biernacki], [Joannis Furtak / Joannes Fuit?], [Uczciwy Wojciech Dalmatyk], [Sławetny Jan Barankowicz], [Agnieszka Dalmatykówna], [Nobilis et Honoratus Albertus Grzymałowski Consul], [Joannes Stefanowicz Scabinus], [Thomas Ziołek / Tomasz Ziobro? de Suburbio Góra], [Bedellus Mathias Magierski], [Infidelis Herszko Judaeus]",
        "kategoria": "Kontumacja / Protestacja / Relacja",
        "opis_sprawy": "Dokończenie sprawy Józefa Wołka. Następnie: kontumacja z instancji Macieja Biernackiego i Jana Furtaka; sprawa Wojciecha Dalmatyka z Janem Barankowiczem o córkę Agnieszkę; protestacja Barankowicza przeciw Dalmatykowi; relacja rajcy Wojciecha Grzymałowskiego i ławnika Jana Stefanowicza z Przedmieścia Góry o Tomaszu Ziołku i bedelu Macieju Magierskim; protestacja Żyda Herszka przeciw Grzymałowskiemu.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[fol. 26v]\n"
            "...w tym szafunku... za dosyć uczyniła...\n\n"
            "Ex Instantia Honestorum Mathiae Biernacki et Joannis Furtak [Fuit?], "
            "Contumax... aprobata...\n\n"
            "Sprawa z Aktów z zachowanego terminu do Jura... między Uczciwym Wojciechem Dalmatykiem, "
            "aktorem, a Sławetnym Panem Janem Barankowiczem, pozwanym, o córkę swą Agnieszkę...\n\n"
            "Videatur hoc loco protestatio facta per Joannem Barankowicz contra Honestum Albertum Dalmatyk...\n\n"
            "Videatur hoc loco Relatio facta per Nobiles et Honoratos Albertum Grzymałowski, Consulem, "
            "et Joannem Stefanowicz, Scabinum, ex parte Honesti Thomae Ziołka [Ziobra?] de Suburbio Góra "
            "dicti... Relatio Bedelli Mathiae Magierski.\n\n"
            "Videatur hic loco protestatio Infidelis Herszko Judaei contra Famatos Albertum Grzymałowski..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "56",
        "pagina": "fol. 27r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Bedellus Mathias Magierski], [Infideles Judaei Herszko et Moszko], [Famatus Albertus Grzymałowski], [Sławetny Pan Wojciech Grzymałowski Burmistrz Kraśnicki], [Teresa Grzymałowska], [Katarzyna Nowacka Obywatelka Kraśnicka]",
        "kategoria": "Relacja / Protestacja / Oblata",
        "opis_sprawy": "Relacja bedela Macieja Magierskiego w sprawie Żydów Herszka i Moszka. Protestacja Wojciecha Grzymałowskiego przeciw Żydowi Herszkowi. Następnie Actum z 14 II 1701 (poniedziałek po I niedzieli Postu): Wojciech Grzymałowski burmistrz z żoną Teresą wpisują zabezpieczenie na rzecz Katarzyny Nowackiej z tytułu domu w Rynku Kraśnickim.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[27.]\n"
            "...w Zamku Zamoyskim...\n"
            "Videatur hoc loco relatio facta per Bedellum Mathiam Magierski...\n"
            "contra Infideles Judaeos Herszko et Moszko? incolarum Crasnicensium...\n\n"
            "Videatur hoc loco protestatio facta per Famatum Albertum Grzymałowski contra Infidelem Herszko "
            "Judaeum Crasnicensem...\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Secunda post Dominicam "
            "Quadragesimalem proxima Anno Domini Millesimo Septingentesimo Primo.\n"
            "Przed Urzędem y Aktami niniejszymi Wójtowskimi y Ławniczymi Kraśnickimi w osobie swojej stanąwszy "
            "Sławetny Pan Wojciech Grzymałowski Burmistrz Kraśnicki y z żoną swą Sławetną Teresą "
            "de gente [Janowiczów?], małżonkowie, praesentibus ratihabitione... "
            "względem Katarzyny Nowackiej Obywatelki Kraśnickiej... tu w Rynku Kraśnickim..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "57",
        "pagina": "fol. 27v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Sławetna Pani Katarzyna Nowacka], [Sławetny Pan Wojciech Nowacki Lentwójt Kraśnicki], [Uczciwy Andrzej Pawlik?]",
        "kategoria": "Kwitacja / Protestacja",
        "opis_sprawy": "Dokończenie rozliczenia Grzymałowskich z Katarzyną Nowacką (małżonką lentwójta Wojciecha Nowackiego) na kwoty 155 zł i 80 zł ze zrzeczeniem procesu. Poniżej Actum z 24 III 1701 (Wielki Czwartek po Palmowej): protestacja przedmieszczanina z Przedmieścia Góry przeciwko Andrzejowi Pawlikowi.",
        "kwoty_i_podatki": "155 zł, 80 zł",
        "transkrypcja": (
            "[fol. 27v]\n"
            "...na Sądzie Zamku Zamoyskiego... Sławetna Pani Katarzyna Nowacka, "
            "Sławetnego Pana Wojciecha Nowackiego Lentwójta Kraśnickiego małżonka... "
            "złotych polskich sto pięćdziesiąt y pięć... na drugie złotych ośmdziesiąt... "
            "ad complementum summy... zrzekają się procesu...\n\n"
            "Actum Coram Officio Composito Crasnicensi Feria Quinta post Dominicam Palmarum "
            "Quadragesimalem proxima Anno Domini Millesimo Septingentesimo Primo.\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych Kraśnickich... "
            "Przedmieszczanin Kraśnicki z Przedmieścia Góry nazwanego... "
            "protestował się przeciwko Uczciwemu [Andrzejowi Pawlikowi?]..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "58",
        "pagina": "fol. 28r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Sławetny Pan Jan Barankowicz], [Andrzej Pawlik], [Pan Jan Marowski?], [Uczciwy Tomasz Kłodka / Słodka?], [Uczciwy Marcin Pańko / Paszek?]",
        "kategoria": "Protestacja",
        "opis_sprawy": "Ciąg dalszy protestacji z udziałem Jana Barankowicza, Andrzeja Pawlika i Jana Marowskiego. Poniżej Sub Eodem Actu: Tomasz Kłodka przedmieszczanin kraśnicki protestuje przeciw Marcinowi Pańkowi (Paszkowi) o słowa nieprzystojne i zarzut fałszu przed wójtem.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[28.]\n"
            "...Sławetnego Pana Jana Barankowicza... między stronami... "
            "z [Andrzejem Pawlikiem?]... Pan [Jan Marowski?]...\n\n"
            "Sub Eodem Actu.\n"
            "Przed Urzędem y Aktami niniejszymi w osobie swojej stanąwszy Uczciwy Tomasz Kłodka [Słodka?] "
            "Przedmieszczanin Kraśnicki solennie protestował się przeciwko Uczciwemu Marcinowi Pańkowi [Paszkowi?] "
            "o słowa nieprzystojne przed Sławetnym Panem Wójtem, że nie ma fałszu na niego..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "59",
        "pagina": "fol. 28v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Uczciwy Marcin Pańko / Paszek?], [Tomasz Kłodka], [Sławetny Pan Stanisław Jesiurkiewicz Burmistrz], [Stanisław Solecki Radca Dawny], [Uczciwa Zofia Cnocina], [Maciej Skrzypek], [Wojciech Cnota mieszczanin y kuśnierz Kraśnicki]",
        "kategoria": "Manifestacja / Oblata testamentu",
        "opis_sprawy": "Kontrmanifestacja Marcina Pańka (Paszka) przeciw Tomaszowi Kłodce. Następnie Actum z 30 III 1701 (środa przed Niedzielą Przewodnią): Stanisław Jesiurkiewicz burmistrz i Stanisław Solecki radca dawny jako opiekunowie wnoszą do ingrossacji testament zmarłej Zofii Cnociny (primo voto Macieja Skrzypka, secundo voto Wojciecha Cnoty kuśnierza).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[fol. 28v]\n"
            "Sub Eodem Actu.\n"
            "Przed Urzędem y Aktami niniejszymi w osobie swojej stanąwszy Uczciwy Marcin Paszek [Pańko?] "
            "przeciwko Tomaszowi Kłodce o sprawę... manifestował się...\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Quarta ante Dominicam "
            "Conductus Paschae proxima Anno Domini Millesimo Septingentesimo Primo.\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych Kraśnickich w osobach swoich stanąwszy "
            "Sławetni Panowie Stanisław Jesiurkiewicz Burmistrz, Stanisław Solecki Radca Dawny, "
            "testament niegdy Uczciwej Zofiej Cnociny, niegdy Uczciwego pierwszego małżeństwa Macieja Skrzypka, "
            "powtórnego Wojciecha Cnoty mieszczanina y kuśnierza Kraśnickiego pozostałej wdowy, "
            "opiekunowie woli ostatniej zapisanej y potwierdzonej prosili, aby ten testament słowo w słowo "
            "pisany do Akt niniejszych Wójtowskich y Ławniczych Kraśnickich był przyjęty y ingrossowany, "
            "którego tenor następuje takowy."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "60",
        "pagina": "fol. 29r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Famatus Joannes Barankowicz Viceadvocatus], [Stanislaus Jesiurkiewicz Consul], [Stanislaus Solecki Antiquus Consul], [Adamus Michael Chmielowicz Notarius Juratus], [Spectabilis ac Famosus Joannes Majewski Advocatus Crasnicensis], [Honestus Martinus Rymarczyk], [Uczciwa Zofia z domu Wolakowa / Zofia Cnocina], [Wojciech Cnota], [Uczciwy Jan Szypka]",
        "kategoria": "Testament",
        "opis_sprawy": "Początek oblatowanego testamentu Zofii z domu Wolakowej (wdowy po kuśnierzu Wojciechu Cnocie), spisanego 11 III 1701 w jej domu wobec sądu potrzebnego (J. Barankowicz, S. Jesiurkiewicz, S. Solecki, A. M. Chmielowicz, z ramienia wójta J. Majewskiego, przy świadku Marcinie Rymarczyku). Dyspozycja pochówku na cmentarzu przy kościele w Kraśniku za 80 zł z sumy u Jana Szypki.",
        "kwoty_i_podatki": "80 zł polskich na pogrzeb",
        "transkrypcja": (
            "[29.]\n"
            "In Nomine Domini Amen.\n"
            "Judicium Necessarium Bannitum per Famatos Joannem Barankowicz Viceadvocatum, "
            "Stanislaum Jesiurkiewicz Consulem, Stanislaum Solecki Antiquum Consulem, "
            "Adamum Michaelem Chmielowicz Notarium Juratum et ex Brachio Spectabilis ac Famosi "
            "Joannis Majewski Advocati Crasnicensis ad condendum testamentum Testatricis infrascriptae deputatos, "
            "adstantibus Honestis Martino Rymarczyk cive et suburbeano Crasnicensi, "
            "celebratum in Domo eiusdem Testatricis Feria Sexta post Dominicam Laetare Quadragesimalem proxima "
            "Anno Domini Millesimo Septingentesimo Primo.\n"
            "Przed obecnymi w Aktach wyrażonymi do rozporządzenia woli swojej ostatniej "
            "Uczciwa Zofia z domu Wolakowa, niegdy Uczciwego Wojciecha Cnoty mieszczanina y kuśnierza Kraśnickiego "
            "pozostała małżonka wdowa, na ciele chorobą od Boga nawiedzona, na umyśle jednak zdrowa, "
            "jasnie, jawnie, dobrowolnie zeznała... Ciało swoje zmarłe ziemi zkąd poszło, "
            "a duszę w nieogarnione Miłosierdzie Boskie oddaje, które ciało tu przy kościele Kraśnickim "
            "w mieście na cmentarzu aby pochowane było według obrzędu Katolickiego za sprawą Sławetnych Panów Opiekunów. "
            "Na którego pogrzebienie sumę złotych ośmdziesiąt polskich naznacza, która summa zostaje u Uczciwego Jana Szypki."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "61",
        "pagina": "fol. 29v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Jan Szypka], [Augustyn Skrzypek], [Maciej Skrzypek], [Anna Nieboskówna?], [Sławetni Panowie Stanisław Solecki], [Stanisław Jesiurkiewicz], [Marina Dzierlatczyna?]",
        "kategoria": "Testament",
        "opis_sprawy": "Dalszy ciąg testamentu Zofii Cnociny: zapis 20 zł 15 gr od Jana Szypki za sad; chałupa z ogrodem i ćwierć roli na Podlesiu zachowana dla syna Augustyna (z pierwszego małżeństwa z Maciejem Skrzypkiem), a w razie jego nieobecności do sprzedaży przez opiekunów Stanisława Soleckiego i Stanisława Jesiurkiewicza; dług Annie Nieboskównie; ruchomości u siostry Mariny Dzierlatczyny.",
        "kwoty_i_podatki": "20 zł 15 gr za sad",
        "transkrypcja": (
            "[fol. 29v]\n"
            "...mieszczanina Kraśnickiego, za sad który kupił u mnie u tegoż Jana Szypki, złotych dwadzieścia y groszy piętnaście. "
            "Na toż swoje pogrzebienie naznacza... zapisując złotych dwadzieścia które powinien oddać do rąk Sławetnych Panów Opiekunów "
            "na czas y święto Narodzenia Panny Maryi roku tegoż 1701... Chałupę zaś swoją z ogrodem przy niej będącym y ćwierć roli "
            "na Podlesiu Przedmieściu Kraśnickim zachowaną leguje synowi swemu Augustynowi, spłodzonemu z Uczciwym Maciejem Skrzypkiem "
            "pierwszego małżeństwa, gdyby do roku z wojska nie powrócił y znikąd nie odezwał się, to summa za tę chałupę z ogrodem "
            "do rąk pomienionych Sławetnych Panów Opiekunów obrócona być powinna na duszę moją... "
            "Item zeznała że ma dług u [Anny Nieboskówny?]... na obiad dla ubogich... "
            "Sławetnym Panom Stanisławowi Soleckiemu, Stanisławowi Jesiurkiewiczowi Panom Starszym zlecam... "
            "Z ruchomych zaś rzeczy które do czasu przy sobie mam, przy siostrze mojej [Marinie Dzierlatczynie?]..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "62",
        "pagina": "fol. 30r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Zofia Cnocina], [Stanisław Jesiurkiewicz Burmistrz], [Stanisław Solecki Radca Dawny], [Uczciwy Jan Szarfa?], [Maciej Skrzypek], [Wojciech Cnota]",
        "kategoria": "Testament / Kontrakt kupna-sprzedaży",
        "opis_sprawy": "Zakończenie testamentu Zofii Cnociny (wykaz odzieży: sukmana błękitnawa, płachta, chusty, fartuch). Poniżej Sub Eodem Actu: opiekunowie Stanisław Jesiurkiewicz, Stanisław Solecki i Jan Szarfa przystępują do sprzedaży chałupy po zmarłej Zofii Cnocinie.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[30.]\n"
            "...sukmanę błękitnawą, płachtę starą lnianą, chust chodnych dwie parze y fartuch... "
            "według inwentarza domowego przy chałupie... "
            "Die recepto Officio pntes Quieverunt.\n\n"
            "Sub Eodem Actu.\n"
            "Przed Urzędem y Aktami niniejszymi Wójtowskimi y Ławniczymi Kraśnickimi w osobach swoich stanąwszy "
            "Sławetni Panowie Stanisław Jesiurkiewicz Burmistrz, Stanisław Solecki Radca Dawny, "
            "Uczciwy [Jan Szarfa?] mieszczanin y opiekunowie testamentu niegdy Uczciwej Zofiej Cnociny, "
            "niegdy Uczciwych Macieja Skrzypka pierwszego małżeństwa, powtórnego Wojciecha Cnoty mieszczanina "
            "y kuśnierza Kraśnickiego pozostałej małżonki wdowy, Opiekunowie woli jej ostatniej..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "63",
        "pagina": "fol. 30v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Zofia Cnocina], [Uczciwy Grzegorz Wilk mieszczanin Kraśnicki], [Zofia Wilkowa], [Augustyn Skrzypek]",
        "kategoria": "Kontrakt kupna-sprzedaży",
        "opis_sprawy": "Opiekunowie testamentowi Zofii Cnociny sprzedają jej chałupę z ogrodem na rzecz Grzegorza Wilka mieszczanina kraśnickiego i jego żony Zofii za sumę 180 zł polskich (płatnych w ratach rocznych po 7 zł od Niedzieli Przewodniej 1701, z zastrzeżeniem na wypadek powrotu syna Augustyna w ciągu 3 lat).",
        "kwoty_i_podatki": "180 zł polskich (raty po 7 zł rocznie)",
        "transkrypcja": (
            "[fol. 30v]\n"
            "...dobrowolnie zeznali... iż oni z mocy testamentu wyżej mianowanego od Testatorki... "
            "chałupę z ogrodem przy niej będącą... Uczciwemu Grzegorzowi Wilkowi mieszczaninowi Kraśnickiemu "
            "y Zofiej małżonkom y ich sukcesorom własnym za summę złotych polskich sto ośmdziesiąt, "
            "w monetę w koronie idącą... sprzedali y darowali. Od której summy pryncypalnej... "
            "pomienieni kupcy zacząwszy od Niedzieli Przewodniej roku teraźniejszego 1701 na raty, "
            "rok po roku do rąk pomienionych Sławetnych Panów Opiekunów po złotych siedmi na poratowanie dusze "
            "pomienionej testament czyniącej... do powrotu syna w testamencie wyrażonego..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "64",
        "pagina": "fol. 31r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Uczciwa Zofia Cnocina], [Stanisław Jesiurkiewicz Burmistrz], [Stanisław Solecki Radca Dawny]",
        "kategoria": "Kontrakt / Inwentarz",
        "opis_sprawy": "Zakończenie sprzedaży chałupy Grzegorzowi Wilkowi. Poniżej Sub Eodem Actu: Inwentarz chałupy niegdy Zofii Cnociny spisany przez opiekunów Stanisława Jesiurkiewicza i Stanisława Soleckiego (stolik, skrzynki, garnce, miski, dzbanek zielony, 6 łyżek drewnianych, konewka, faska, stępka, niecka, poduszka, kociołek, beczułka, śledziówka, sito lipowe, dzieża, drabina, cepy).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[31.]\n"
            "...w tym inwentarzu... za którą summę in forma juris... pro evictionis cautione "
            "quam plenissima et perfectissima.\n\n"
            "Sub Eodem Actu.\n"
            "Inwentarz Chałupy niegdy Uczciwej Zofiej Cnociny wdowy przez Sławetnych Panów "
            "Stanisława Jesiurkiewicza Burmistrza, Stanisława Soleckiego Radcę Dawnego Opiekunów spisany, "
            "w tenore taki:\n"
            "Stolik prosty na nogach prostych z ułamanym... skrzynka z łubicą stara połupana, naczynia garnców "
            "różnych jedenaście, misek dwie, dzbanek półgarcowy zielony, łyżek drewnianych No 6, konewka, "
            "dzbanek... faska... stępka drewniana, niecka... poduszka mała z pierzem, kociołek, beczułka... "
            "śledziówka... kadłubek... sito lipowe, korczubek, dzieża stara, skrzynka sześciokątna, "
            "drabina stara na górze, olstnik, tarcica do tarcia drewna, cepy z żelazkami..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "65",
        "pagina": "fol. 31v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Adam Michał Chmielowicz Pisarz Miejski Przysięgły], [Stefan Cieszkowic Ławnik Przysięgły], [Stanisław Solecki], [Stanisław Jesiurkiewicz], [Marcin Chudek?], [Józef Macała], [Uczciwy Kazimierz Ostrowski? tkacz Kraśnicki], [Uczciwy Jan Pielaszkowicz], [Anna z domu Kurowska? / Kubacka?]",
        "kategoria": "Inwentarz / Świadectwo",
        "opis_sprawy": "Dokończenie inwentarza budynków Zofii Cnociny (komórka, obora, dwa chlewy, beczka kapustna), spisanego 16 III 1701 wobec pisarza A. M. Chmielowicza, ławnika S. Cieszkowica, opiekunów oraz sąsiadów Marcina Chudka i Józefa Macały. Poniżej: tkacz Kazimierz Ostrowski? zeznaje w sprawie Jana Pielaszkowicza i jego zmarłej żony Anny.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[fol. 31v]\n"
            "Inwentarz Budynku: od izby komórka... obora w której krowa chowała, chlewów dwa przy chałupie, "
            "beczka kapustna, budynek sam przedni z sieni... Ten Inwentarz spisany jest we środę "
            "przed Niedzielą Kwietnią najbliższą Roku 1701 przy bytności Sławetnych Panów "
            "Adama Michała Chmielowicza Pisarza Miejskiego Kraśnickiego przysięgłego, "
            "Stefana Cieszkowica Ławnika przysięgłego, tudzież opiekunów... Stanisława Soleckiego, "
            "Stanisława Jesiurkiewicza y przy sąsiadach [Marcinie Chudku?], Józefie Macale, "
            "który inwentarz do Akt niniejszych jest per oblatam podany i przyjęty.\n\n"
            "Sub Eodem Actu.\n"
            "Przed Urzędem y Aktami niniejszymi w osobie swojej przyszedłszy Uczciwy [Kazimierz Ostrowski?] "
            "mieszczanin y tkacz Kraśnicki... zeznaje do prawa przewodu między Uczciwym Janem Pielaszkowiczem "
            "o sukcesję... którego niegdy małżonka Anna z domu [Kurowska? / Kubacka?]..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "66",
        "pagina": "fol. 32r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Uczciwy Tomasz Zdebik Przedmieszczanin Kraśnicki], [Uczciwy Andrzej Panek], [Sławetny Pan Stanisław Solecki], [Opatrzny Maciej Mozołek? famulus], [Uczciwa Agnieszka Kurdupowa wdowa], [Uczciwy Wojciech Kurdup]",
        "kategoria": "Protestacja / Relacja",
        "opis_sprawy": "Zakończenie zeznania w sprawie Pielaszkowicza. Następny wpis: Tomasz Zdebik protestuje przeciw Andrzejowi Pankowi i jego żonie o dokończenie sprzedaży gruntu zgodnie z poleceniem Stanisława Soleckiego. Poniżej Actum z 1 IV 1701 (piątek przed Niedzielą Przewodnią): woźny Maciej Mozołek zeznaje położenie aresztu na rzeczach wdowy Agnieszki Kurdupowej i Wojciecha Kurdupa.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[32.]\n"
            "...obie strony... de quo plena relatio.\n\n"
            "Sub Eodem Actu. Videatur hoc loco.\n\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych Kraśnickich w osobie swojej przyszedłszy "
            "Uczciwy Tomasz Zdebik Przedmieszczanin Kraśnicki solennie z wielkim żalem protestował się "
            "przeciwko Uczciwemu Andrzejowi Pankowi y małżonce jego o to że on dokończył sprzedaży gruntu "
            "a ten odebrać nie chce... jako Sławetny Pan Stanisław Solecki powiedział.\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Sexta Ante Dominicam "
            "Conductus Paschae proxima Anno Domini Millesimo Septingentesimo Primo.\n"
            "Do Urzędu y Akt niniejszych w osobie swojej przyszedłszy Opatrzny [Maciej Mozołek?] famulus "
            "eiusdem Officii... areszt położył Uczciwej Agnieszce Kurdupowej wdowie y Uczciwemu "
            "Wojciechowi Kurdupowi na dobrach jego..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "67",
        "pagina": "fol. 32v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Honestus Laurentius Jagiełko], [Honestus Simon Stolarczyk], [Uczciwy Andrzej Panek], [Zofia Pankowa z Wójcików], [Marcin Panek], [Uczciwy Wojciech Szlachetka], [Uczciwy Wojciech Kurdup], [Szymon Wójcik], [Uczciwy Tomasz Zdebik], [Maryna Zdebikowa]",
        "kategoria": "Protestacja / Kontrakt kupna-sprzedaży",
        "opis_sprawy": "Protestacja Wawrzyńca Jagiełki przeciw Szymonowi Stolarczykowi o niesłuszne odbieranie na Suchyniach. Następnie Sub Eodem Actu: Andrzej Panek, żona Zofia z Wójcików i syn Marcin Panek sprzedają rolę z budynkiem na Przedmieściu Góry (między Wojciechem Szlachetką a granicą Rzeczycy Ziemieńskiej, od miedzy Wojciecha Kurdupa) za 150 zł Tomaszowi Zdebikowi i jego żonie Marynie.",
        "kwoty_i_podatki": "150 zł",
        "transkrypcja": (
            "[fol. 32v]\n"
            "...po Conductus Paschae... de quo protestatio.\n\n"
            "Videatur hoc loco protestatio facta per Honestum Laurentium Jagiełko contra Honestum "
            "Simonem Stolarczyk o niesłuszne odbieranie... na Suchyniach polach...\n\n"
            "Sub Eodem Actu.\n"
            "Przed Urzędem y Aktami niniejszymi w osobie swojej stanąwszy Uczciwy Andrzej Panek "
            "Przedmieszczanin Kraśnicki y Zofia de gente Wójcikówna małżonkowie, tudzież Marcin Panek syn... "
            "dobrowolnie zeznali iż oni dobra swoje własne dziedziczne, mianowicie rolę z budynkiem... "
            "na Przedmieściu Góry nazwanym, między miedzami Uczciwego Wojciecha Szlachetki z jednej "
            "a drugiego gruntu... ciągnąc się do granicy Rzeczycy Ziemieńskiej, od miedzy Uczciwego "
            "Wojciecha Kurdupa Przedmieszczanina Kraśnickiego po niegdy Zofiej Wójcikównie de gente "
            "Szymona Wójcika... za summę złotych sto pięćdziesiąt... kupnem sprzedali Uczciwemu Tomaszowi Zdebikowi "
            "Przedmieszczaninowi Kraśnickiemu y Marynie małżonkom..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "68",
        "pagina": "fol. 33r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Wojciech Kurdup], [Tomasz Zdebik], [Uczciwy Wawrzyniec Jagiełka], [Tomasz Jagiełka], [Uczciwy Tomasz Kowalski?], [Tomasz Nowaczek?]",
        "kategoria": "Kontrakt / Dekret",
        "opis_sprawy": "Zakończenie sprzedaży roli Zdebikom (prawo przyrodzone Wojciecha Kurdupa, 150 zł, ewikcja). Poniżej Actum z 6 IV 1701 (środa po Niedzieli Przewodniej): 1) Spór Wawrzyńca Jagiełki (syna) z ojcem Tomaszem Jagiełkiem o pracę na Suchyniach — termin inkwizycji; 2) Sprawa Tomasza Kowalskiego? z Tomaszem Nowaczkiem?.",
        "kwoty_i_podatki": "150 zł",
        "transkrypcja": (
            "[33.]\n"
            "...którym należy Wojciechowi Kurdupowi prawem przyrodzonym... za summę złotych sto pięćdziesiąt... "
            "quam plenissima et perfectissima.\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Quarta post Dominicam "
            "Conductus Paschae proxima Anno Domini Millesimo Septingentesimo Primo.\n"
            "W sprawie z Aktów między Uczciwym Wawrzyńcem Jagiełkiem Przedmieszczaninem Kraśnickim synem, "
            "aktorem, a Tomaszem Jagiełkiem ojcem, według pretensji podanych, aby aktor pokazał... "
            "świadectwo kto pracę wykopał na Suchyniach... terminum conservatur peremptorius.\n\n"
            "W sprawie z Aktów między Uczciwym [Tomaszem Kowalskim?]... a [Tomaszem Nowaczkiem?]..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "69",
        "pagina": "fol. 33v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Uczciwa Zofia Kurdupowa wdowa], [Wojciech Kurdup], [Uczciwy Wojciech Kurdup pasierb], [Uczciwy Andrzej Panek], [Uczciwa Gucka wdowa], [Sławetny Pan Jan Barankowicz Podwójci Kraśnicki], [Agnieszka Barankowiczowa], [Uczciwy Wojciech Dalmatyk Krawiec Kraśnicki]",
        "kategoria": "Dylacja / Protestacja",
        "opis_sprawy": "Spór Zofii Kurdupowej wdowy z pasierbem Wojciechem Kurdupem o rolę na Przedmieściu Zarzecze. Odroczenie sprawy Andrzeja Panka z wdową Gucką o ogród na Kupiskach?. Protestacja podwójciego Jana Barankowicza w imieniu żony Agnieszki przeciw krawcowi Wojciechowi Dalmatykowi o kontumację. Początek wpisu poręczenia.",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[fol. 33v]\n"
            "...aby zażywał... podług dekretu...\n\n"
            "W sprawie z Aktów między Uczciwą Zofią Kurdupową wdową niegdy Wojciecha Kurdupa "
            "Przedmieszczanina Kraśnickiego małżonką, a Uczciwym Wojciechem Kurdupem pasierbem, "
            "względem roli na Przedmieściu Zarzecze nazwanym... areszt... terminum conservatur.\n\n"
            "Inter Honestum Andream Panek et Gucka.\n"
            "Między Uczciwym Andrzejem Pankiem, aktorem, a Uczciwą Gucką wdową o ogród na [Kupiskach?] "
            "na Przedmieściu leżący... Dilatio productionis jurium... terminum conservatur.\n\n"
            "Sub Eodem Actu.\n"
            "Do Urzędu y Akt niniejszych w osobie swojej przyszedłszy Sławetny Pan Jan Barankowicz Podwójci Kraśnicki "
            "w imieniu Agnieszki małżonki swojej protestował się przeciwko Uczciwemu Wojciechowi Dalmatykowi "
            "Krawcowi Kraśnickiemu o kontumację według dekretu ferowanego...\n\n"
            "Przed Urzędem y Aktami niniejszymi Wójtowskimi y Ławniczymi Kraśnickimi..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "70",
        "pagina": "fol. 34r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Sławetny Pan Stanisław Grzymała Radca Dawny Kraśnicki], [Maciej Gorzowski?], [Stanisław Luterak], [Jacek Abramowicz Obywatel Kraśnicki], [Honestus Laurentius Jagiełko], [Honestus Thomas Jagiełko Pater], [Honestus Walenty Janeczek? Suburbanus Crasnicensis], [Honestus Joannes Nowaczek?], [Szymon Stolarczyk]",
        "kategoria": "Poręczenie / Inkwizycja",
        "opis_sprawy": "Dokończenie poręczenia Stanisława Grzymały, Macieja Gorzowskiego? i Stanisława Luteraka za Jacka Abramowicza na sumę 76 zł płatną na Narodzenie NMP 1701 (podpisane krzyżykami). Poniżej Actum z 8 IV 1701 (piątek przed Misericordia): zeznania świadków Walentego Janeczka i Jana Nowaczka w sprawie Wawrzyńca Jagiełki przeciw ojcu Tomaszowi Jagiełce.",
        "kwoty_i_podatki": "poręczenie na 76 zł; zeznanie o 4 zł i 7 zł",
        "transkrypcja": (
            "[34.]\n"
            "Sławetny Pan Stanisław Grzymała Radca Dawny Kraśnicki, [Maciej Gorzowski?], Stanisław Luterak "
            "mieszczanie Kraśniccy... że jest za niego rękojmia na złotych 76... "
            "za pomienionego Jacka Abramowicza Obywatela Kraśnickiego... oddać na czas Narodzenia Panny Maryi "
            "Roku 1701... nie umiejący pisać znakiem Krzyża Świętego † † †.\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Sexta Ante Dominicam "
            "Misericordiae proxima Anno Domini Millesimo Septingentesimo Primo.\n"
            "Ex Instantia Honesti Laurentii Jagiełko contra Honestum Thomam Jagiełko Patrem.\n"
            "1mus Testis: Honestus [Walenty Janeczek?] Suburbanus Crasnicensis Recognovit: "
            "iż najmował mnie Tomasz Jagiełko do kopania na Suchyńskich polach... dał mi naprzód złotych cztery "
            "a potem złotych siedm... więcej nie wiadomo niczego.\n"
            "2dus Testis: Honestus [Joannes Nowaczek?] Recognovit: Ex Instantia Szymona Stolarczyka... "
            "świadom jestem że był przy tym Wawrzyniec Jagiełka z córką Szymona Stolarczyka... "
            "aby się Tomasz Jagiełka z nim w tym pozwolił na wesele..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "71",
        "pagina": "fol. 34v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Honesta Sophia Madejczykowa], [Simon Madejczyk], [Tomasz Jagiełka], [Wawrzyniec Jagiełka], [Christophorus Szczęsny?], [Honesta Agnes Kurdupowa Vidua], [Joannes Kurdup], [Thomas Celej], [Albertus Kurdup Pasierb], [Wojciech Biegaj?], [Jan Pielaszkowicz]",
        "kategoria": "Inkwizycja",
        "opis_sprawy": "Zeznanie 3. świadka Zofii Madejczykowej (żony Szymona Madejczyka) w sprawie Jagiełków. Następnie zeznania świadków w sprawie wdowy Agnieszki Kurdupowej (po zmarłym Janie Kurdupie) przeciw pasierbowi Wojciechowi Kurdupowi: Krzysztof Szczęsny? oraz Tomasz Celej (wspomniany Wojciech Biegaj i Jan Pielaszkowicz).",
        "kwoty_i_podatki": "półćwierć roli i para wołów",
        "transkrypcja": (
            "[fol. 34v]\n"
            "...więcej nie wiadomo.\n"
            "3tius Testis: Honesta Sophia Madejczykowa, Simonis Madejczyk Consors, Recognovit: "
            "iż była u Żyda z Tomaszem Jagiełkiem, synu Wawrzyńcu... nieboszce żonie, a matce swej... "
            "ani w chacie, ani na podwórzu nie dam... więcej nie wiem.\n\n"
            "1mus Testis: [Christophorus Szczęsny?]. Ex Instantia Honestae Agnetis Kurdupowej Viduae "
            "olim Honesti Joannis Kurdupa Recognovit: Wiadomo dobrze będący na testamencie nieboszczyka "
            "Jana Kurdupa, z nieboszczykiem Łukaszem... legował żonie swojej czwartej półćwierć roli "
            "y wołów parę... do jednej kwatery matce a żonie swojej legował... Ultra nihil Recognovit.\n\n"
            "2dus Testis: Thomas Celej. Ex Instantia Alberti Kurdup Pasierba Viduae Agnetis Kurdupowej, "
            "Recognovit: Wiadomo tego dobrze, bom był z strony proszony do Wojciecha Kurdupa z przyjacioły, "
            "z [Wojciechem?] Biegajem y Janem Pielaszkowiczem, Macieiem... u Pani Suchiej jest temu lat mniej więcej trzy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "72",
        "pagina": "fol. 35r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Tomasz Celej], [Wawrzyniec Jagiełka], [Szymon Stolarczyk], [Tomasz Jagiełka], [Wdowa Agnieszka Kurdupowa], [Wojciech Kurdup], [Niewierny Hychiel Dawidowicz Żyd], [Kazimierz Maziarzyk], [Famatus Joannes Barankowicz], [Albertus Dalmatyk]",
        "kategoria": "Dekret",
        "opis_sprawy": "Zakończenie zeznania Tomasza Celeja. Poniżej cztery dekrety: 1) W sprawie Wawrzyńca Jagiełki i Szymona Stolarczyka przeciw Tomaszowi Jagiełce — nakaz zapłaty za beczkę; 2) W sprawie Agnieszki Kurdupowej z pasierbem Wojciechem Kurdupem — dożywotnie mieszkanie w chałupie; 3) W sprawie Żyda Hychla Dawidowicza z Kazimierzem Maziarzykiem o 3 zł; 4) Kontumacja Wojciecha Dalmatyka z instancji Jana Barankowicza.",
        "kwoty_i_podatki": "3 zł (Hychiel Dawidowicz vs Maziarzyk)",
        "transkrypcja": (
            "[35.]\n"
            "...Wojciecha Kurdupa... Ultra nihil scit.\n\n"
            "W sprawie z Aktów między Stanami Wawrzyńcem Jagiełkiem y Szymonem Stolarczykiem ojcem żony jego, "
            "aktorami, a Tomaszem Jagiełkiem pozwanym... Sąd niniejszy nakazuje aby pozwany na niezbycie "
            "oddał za beczkę... y listka swoje podarte...\n\n"
            "W sprawie z Aktów między Wdową Agnieszką Kurdupową macochą a Wojciechem Kurdupem pasierbem... "
            "z tej kwatery aby w chałupie dożywotnie w pokoju mieszkała... Decreti praesentis vigore.\n\n"
            "W sprawie z Aktów między Niewiernym Hychlem Dawidowiczem Żydem a Kazimierzem Maziarzykiem, "
            "pozwanym o oddanie złotych trzy... aby w bliską niedzielę oddał sub poena Decreti.\n\n"
            "Ex Instantia Famati Joannis Barankowicz et consortum, Contumax Albertus Dalmatyk ratione contraventionis Decreti."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "73",
        "pagina": "fol. 35v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Uczciwy Paweł Madej Przedmieszczanin Kraśnicki], [Zofia Madejowa], [Szymon Madejczyk], [Anna z Kotarskich?], [Jan Madej?], [Szymon Wójcik?]",
        "kategoria": "Ordynacja majątkowa",
        "opis_sprawy": "Actum z 11 IV 1701 (poniedziałek po Misericordia): Paweł Madej przedmieszczanin kraśnicki czyni porządek majątkowy między dziećmi i sukcesorami: opis posagu pierwszej żony Zofii dla syna Szymona Madejczyka (30 zł i para wołów) oraz rozliczenie z drugą żoną Anną z Kotarskich? i rolą Baranowską.",
        "kwoty_i_podatki": "30 zł polskich, para wołów",
        "transkrypcja": (
            "[fol. 35v]\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Secunda post Dominicam "
            "Misericordiae proxima Anno Domini Millesimo Septingentesimo Primo.\n"
            "Przed Urzędem y Aktami niniejszymi Wójtowskimi y Ławniczymi Kraśnickimi Uczciwy Paweł Madej "
            "Przedmieszczanin Kraśnicki zdrowy na umyśle y ciele jasnie, jawnie, dobrowolnie zeznał iż on "
            "uważając w starości lat swoich słabość... między sukcesorami swymi... porządek uczynił naprzód "
            "z dobrami Zofiej pierwszej żony swojej... Szymonowi Madejczykowi synowi swemu... złotych "
            "trzydzieści polskich oddał, a parę wołów... "
            "Co do powtórnej małżonki Anny z [Kotarskich?], z którą miał syna... za nieboszczyka Jana... "
            "na dopłacenie tejże gruntu ustąpił... z roli Baranowskiej [Szymonowi Wójcikowi?]..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "74",
        "pagina": "fol. 36r",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Paweł Madej], [Szymon Madejczyk], [Uczciwy Błażej Stachowicz Przedmieszczanin Kraśnicki], [Katarzyna Stachowiczowa], [Katarzyna Wójtówna?], [Uczciwy Bartłomiej Piękieć / Piękoś?], [Agnieszka Piękciowa]",
        "kategoria": "Ordynacja majątkowa / Zastaw",
        "opis_sprawy": "Zakończenie ordynacji Pawła Madeja dla syna Szymona Madejczyka (pola na Suchyniach, krowa). Poniżej Sub Eodem Actu: Błażej Stachowicz przedmieszczanin kraśnicki i żona Katarzyna oddają w zastaw na 3 lata (od 1701 r.) Bartłomiejowi Piękciowi (Piękosiowi) i żonie Agnieszce niwkę roli za 80 zł polskich.",
        "kwoty_i_podatki": "zastaw na 80 zł polskich na 3 lata",
        "transkrypcja": (
            "[36.]\n"
            "...na Suchyńskich polach... na tej staj dwie żyta... "
            "ale wszystko w dom syna swego Szymona Madejczyka wnoszę y krowę iedną... Quod Actis Comprobat.\n\n"
            "Sub Eodem Actu.\n"
            "Przed Urzędem y Aktami niniejszymi Wójtowskimi y Ławniczymi w osobach swoich stanąwszy "
            "Uczciwy Błażej Stachowicz Przedmieszczanin Kraśnicki y Katarzyna małżonkowie jasnie, "
            "jawnie, dobrowolnie zeznali iż oni niwkę roli między miedzami Uczciwego [Macieja?] "
            "z jednej, a niegdy [Katarzyny Wójtówny?] z drugiej strony, od ogrodu Kozłowskiego do półanka "
            "Zagrabskiego... Uczciwemu Bartłomiejowi [Piękciowi? / Piękosiowi?] Przedmieszczaninowi Kraśnickiemu "
            "y Agnieszce małżonkom, Obywatelom Kraśnickim, w summe złotych polskich ośmdziesiąt w zastaw "
            "puścili na lat trzy od daty teraźniejszej 1701 trzymać y używać..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "75",
        "pagina": "fol. 36v",
        "data_rok": "1701",
        "osoby_i_podmioty": "[Bartłomiej Piękieć / Piękoś], [Agnieszka Piękciowa], [Uczciwa Krystyna Furklina wdowa], [Katarzyna Furklina], [Uczciwy Tomasz Kępka Przedmieszczanin Kraśnicki]",
        "kategoria": "Zastaw / Protestacja i obdukcja",
        "opis_sprawy": "Dokończenie zastawu Błażeja Stachowicza. Poniżej: Krystyna Furklina (wdowa, matka) i córka Katarzyna Furklina (żona Tomasza Kępki) protestują przeciwko Tomaszowi Kępce o pobicie obu kobiet; szczegółowa obdukcja ran (sińce na dłoni, palcach, łopatce, ramieniu i plecach). Na dole nagłówek z 12 IV 1701 (wtorek po Misericordia).",
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "[fol. 36v]\n"
            "...do wykupna... pomienieni Bartłomiej y Agnieszka małżonkowie... do używania...\n\n"
            "Do Urzędu y Akt niniejszych Wójtowskich y Ławniczych Kraśnickich w osobach swoich przyszedłszy "
            "Uczciwa Krystyna Furklina wdowa matka y Katarzyna Furklina córka, Uczciwego Tomasza Kępki "
            "Przedmieszczanina Kraśnickiego małżonka, solennie z wielkim żalem protestowały się przeciwko temuż "
            "Uczciwemu Tomaszowi Kępce małżonkowi, iż on jako w małżeństwie przystojnym żyć powinien "
            "a o żonę swoją poważył się... przeciwko matce żony swej... na dłoni, na łopatce y ramieniu "
            "raz krwawy wzdłuż przez plecy... Ostentationis Verificatione po Katarzynie: "
            "na prawej stronie raz krwawy wierzch na dłoni y pięć palców, item na lewej stronie na łopatce "
            "y ramieniu raz krwawy wzdłuż przez plecy...\n\n"
            "Actum Coram Officio Advocatiali et Scabinali Crasnicensi Feria Tertia post Dominicam "
            "Misericordiae proxima Anno Domini Millesimo [Septingentesimo Primo]."
        ),
        "link_swa": LINK_SWA,
    },
]

records.extend(new_records)
assert len(records) == 75, f"Oczekiwano 75 rekordow, jest {len(records)}"

with open("main_data_j27_part3.json", "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print(f"OK: Zapisano {len(records)} rekordow do main_data_j27_part3.json")
