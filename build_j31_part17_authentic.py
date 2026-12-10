#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Partia 17 Jednostki 31 (skany 401-425 z 497, pag. 196-208, rok 1744).
Łączy rekordy Partii 1-16 (#1-#400) z nowymi rekordami (#401-#425) do main_data_j31_part17.json.
"""
import json

LINK_SWA = "https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/6990269"

with open("/home/ubuntu/workspace/Gen/main_data_j31_part16.json", "r", encoding="utf-8") as f:
    part16 = json.load(f)

records_part17 = [
    {
        "nr_skanu": "401",
        "pagina": "pag. 196",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Antoni Okoń (Uczciwy, instancja); Bartłomiej Rzadkowski (Uczciwy, 1mus Testis); "
            "Wojciech Potokowicz (Sławetny, Cechmistrz szewski); Wawrzyniec Pefsoniak (uczestnik zajścia); "
            "Stanisław Kilianek (Uczciwy, 2dus Testis); Mikołaj Nowaczek (obecny); Mikołaj Okoń (obecny); "
            "Franciszek Potokowicz (Sławetny, ojciec cechmistrza); Jan Okoń (Uczciwy, przybyły)"
        ),
        "kategoria": "Inkwizycja w sprawie bójki cechmistrza Potokowicza z Antonim Okoniem (#1–#2)",
        "opis_sprawy": (
            "Inkwizycja na instancję Uczciwego Antoniego Okonia: 1mus Testis Uczciwy Bartłomiej Rzadkowski zeznał o zajściu w domu cechmistrza Wojciecha Potokowicza podczas robienia świec (obecni Wawrzyniec Pefsoniak, Stanisław Kilianek, Mikołaj Nowaczek, Mikołaj Okoń, Franciszek Potokowicz), gdzie po sprzeczce cechmistrz uderzył Okonia w gębę, a na ulicy doszło do szarpaniny za czupryny między cechmistrzem a Pefsoniakiem; 2dus Testis Uczciwy Stanisław Kilianek (przybył Jan Okoń)."
        ),
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "196\n"
            "Zdybiowi ażeby mieli po kwaterze pola.\n"
            "Sub eodem Actu\n"
            "Na instancyą Uczciwego Antoniego Okonia wysłuchana iest inkwizycya:\n"
            "1mus Testis Uczciwy Bartłomiey Rzadkowski sub iuramento pectorali zeznał żem przyszedł w dom cechmistrzów podczas świec robienia y zastałem tamże Pefsoniaka y siedziałem u niego na piwie... stanął przy płocie, potym wyszedł Cechmistrz y spytał się Okonia kędy ty idziesz... y poszli obadwa do izby... w tym przyszli do izby Stani. Kilianek z Mikołaiem Nowaczkiem y Mik. Okoń... Franciszek Potokowicz odezwał się... Cechmistrz skoczył do Ant. Okonia y uderzył go w gębę razy nie wiem ile... na ulicy uchwycił za czuprynę W. Pefsoniaka a Pefsoniak także Cechmistrza...\n"
            "2dus Testis Uczciwy Stanisław Kilianek sub iuramento pectorali recognovit że ia przyszedłszy kazał Cechmistrz wypychać mnie za drzwi... Jan Okoń rzekł nie przeć się, tom widział że Cechmistrz dał w gębę kilka razy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "402",
        "pagina": "pag. 196v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Stanisław Kilianek (2dus Testis); Mikołaj Nowaczek (Uczciwy, 3tius Testis); "
            "Antoni Szulciński (Uczciwy, świadek ex parte Alberti Potokowicz); Wojciech Potokowicz (Sławetny, aktor); "
            "Piotr Potokowicz (brat); Franciszek Potokowicz (ojciec); Wawrzyniec Pefsoniak (pozwany); Antoni Okoń (pozwany); "
            "Ks. Józef Pałkowski (JMć Xiądz, Przeor Konwentu Kraśnickiego, skarżący); Augustyn Piotrowczyk (Uczciwy, pozwany)"
        ),
        "kategoria": "Dokończenie inkwizycji / Odesłanie do cechmistrzów / Skarga Przeora Pałkowskiego",
        "opis_sprawy": (
            "1) Dokończenie inkwizycji: 3tius Testis Mikołaj Nowaczek; Testis ex parte Alberti Potokowicz Uczciwy Antoni Szulciński (cechmistrz z dwoma kijami gonił Pefsoniaka aż przed Komin). "
            "2) Odesłanie sprawy Wojciecha Potokowicza przeciw Wawrzyńcowi Pefsoniakowi i Antoniemu Okoniowi do wszystkich panów cechmistrzów z prawem apelacji do Sądu Obojnego. "
            "3) Początek skargi JM Księdza Józefa Pałkowskiego Przeora Konwentu Kraśnickiego przeciw Uczciwemu Augustynowi Piotrowczykowi o zbiegłego chłopca (syna)."
        ),
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "196v\n"
            "w gębę A. Okoniowi potym rzekł Cechmistrz Młodszy wypchay wszystkich z izby... Cechmistrz na ulicy uchwycił za czuprynę W. Pefsoniaka... A Okoń potym odebrał tę laskę Piotr Potokowicz od Okonia y uderzył go przez plecy, Jan Okoń widząc że brata uderzył laską y pchnął go przez płot...\n"
            "3tius Testis Uczciwy Mikołay Nowaczek similia recognovit.\n"
            "Testis ex parte Alberti Potokowicz: Uczciwy Antoni Szulciński zeznał iż na dworze ułamał kij brzozowy Cechmistrz... potym Cechmistrz ze dwiema kijami gonił Pefsoniaka aż przed Komina ale się niemi nie bili.\n"
            "Sub eodem Actu\n"
            "Między Sławetnym Woyciechem Potokowiczem Aktorem a Pozwanemi Uczciwemi Wawrzyńcem Pefsoniakiem y Antonim Okoniem ratione pobicia w cechu... Sąd odsyła do wszystkich Panów Cechmistrzów ażeby ciż pomienieni na sessyi dali Panom Cechmistrzom ażeby tę sprawę rozsądzili a in quantum by rozsądku nie uczynili finalnego... do Sądu Oboynego Urzędu...\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między JMcią Xiędzem Józefem Pałkowskim Przeorem Konwentu Kraśnickiego któren wniósł skargę do Sądu..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "403",
        "pagina": "pag. 197",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Ks. Józef Pałkowski (Przeor Konwentu Kraśnickiego, skarżący); Augustyn Piotrowczyk (Uczciwy, pozwany); Syn Augustyna Piotrowczyka (zbiegły chłopiec); "
            "Marcin Zdyb (Uczciwy, zbywca); Zofia Zdybowa (małżonka Marcina, zbywczyni); "
            "Jan Jayczyk (Uczciwy, nabywca); Katarzyna Jayczykowa (małżonka Jana, nabywczyni); Stanisław Kilianek (wzm.)"
        ),
        "kategoria": "Dekret o sukienkę chłopca klasztornego / Ugoda Marcina Zdyba z Janem Jayczykiem",
        "opis_sprawy": (
            "1) Dokończenie skargi ks. Józefa Pałkowskiego przeciw Augustynowi Piotrowczykowi o zbiegłego syna, który po 4 latach służby bez powodu uciekł z sukienką klasztorną i innymi rzeczami: sąd nakazuje Piotrowczykowi zapłacić 12 zł za kontusik oraz osadza go w więzieniu aż zaspokoi księdza Przeora. "
            "2) Dobrowolna ugoda Marcina Zdyba z Zofią małżonką i Jana Jayczyka z Katarzyną o kawałek gruntu pod chałupą i chlewem od stodoły po rzekę za 8 zł (ciąg dalszy na pag. 197v)."
        ),
        "kwoty_i_podatki": "12 zł (kontusik klasztorny); 8 zł (grunt pod chałupą)",
        "transkrypcja": (
            "197\n"
            "przeciw Uczciwemu Augustynowi Piotrowczykowi iż zaleciwszy syna swoiego do pomienionego IMci Xiędza Pałkowskiego tegoż chłopca okrył sukienką dla powagi swoiey. Tenże chłopiec nie maiąc żadney krzywdy y nie służący tylko ćwierć roku nie będąc pobitym bez żadney okazyi dania do uciekania swywolnie y bez opowiednie zabrawszy sukienkę y ieszcze przez tego uciekanie tak wiele rzeczy poginęło IMci Xiędzu Pałkowskiemu... Więc Sąd nakazuie Augustynowi Piotrowczykowi ażeby dał IMci Xiędzu Pałkowskiemu za te sukienki a osobliwie za kontusik złotych dwanaście... ma iść Aug. Piotrowczyk na więzienie z którego nie ma schodzić poko nie uspokoi IMci Xiędza Pałkowskiego...\n"
            "Sub eodem Actu\n"
            "Lubo dekretem Oboynego Urzędu nakazano było ażeby byli ustąpili kwatery pola Uczciwi Stanisław Kilianek y Marcin Zdyb... teraz po przeczytanym dekrecie... sami się dobrowolnie zgodzili takowym sposobem że Marcin Zdyb z Zofią małżonką swoią ustępuią tego gruntu na którym chałupa stoi y chlew od stodoły aż po rzekę... za który kawałek gruntu dał Jan Jayczyk Marcinowi Zdybowi złotych ośm którego kawałka pola mocen będzie Jan Jayczyk z Katarzyną małżonką swoią y potomkami swemi wiecznemi czasy zażywać..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "404",
        "pagina": "pag. 197v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Marcin Zdyb (zeznający); Zofia Zdybowa (zeznająca); Jan Jayczyk (nabywca); "
            "Augustyn Piotrowczyk (dłużnik, zwolniony za poręką); Ks. Józef Pałkowski (Przeor); "
            "Krzysztof Grzymek (poręczyciel); Mikołaj Nowaczek (poręczyciel); Stanisław Kilianek (poręczyciel); "
            "Berek (Niewierny, zięć Szymonowy, aktor); Wojciech Potokowicz (Sławetny, pozwany); Michał Grymuza (Sławetny, wzm.)"
        ),
        "kategoria": "Dokończenie ugody Zdybów / Rękojmia za Piotrowczyka / Dekret Berka vs Potokowicz",
        "opis_sprawy": (
            "1) Dokończenie ugody Marcina i Zofii Zdybów z Janem Jayczykiem (podpis: Marcin Zdyb +, Zofia Zdybowa). "
            "2) Poręczenie trzech mężów (Krzysztof Grzymek, Mikołaj Nowaczek, Stanisław Kilianek) za Augustyna Piotrowczyka osadzonego w więzieniu na 12 zł długu wobec ks. Józefa Pałkowskiego (termin zapłaty na św. Kiliana). "
            "3) Feria Sexta ante Dominicam Quartam post Pentecostes [19 VI] 1744: Początek dekretu Niewiernego Berka zięcia Szymonowego przeciw Sławetnemu Wojciechowi Potokowiczowi o 30 zł 10 gr + 19 zł za Michała Grymuzę (razem 49 zł 10 gr)."
        ),
        "kwoty_i_podatki": "12 zł (rękojmia za Piotrowczyka); 30 zł 10 gr + 19 zł = 49 zł 10 gr (dług Potokowicza)",
        "transkrypcja": (
            "197v\n"
            "pomieniony Jayczyk do żadnego podatku z tego kawałka nie przykładać ani na dworski czynsz... tylko już ta chałupa ma być przyłączona do gruntu Jana Jayczyka... na co dla lepszey wagi y pewności... kładą znaki krzyża świętego: Marcin Zdyb +, Zofia Zdybowa.\n"
            "Sub eodem Actu\n"
            "Będąc na więzieniu z dekretu naznaczonego Uczciwy Augustyn Piotrowczyk o złotych 12 więc za niego ręczyli trzech mężów Krzysztof Grzymek, Mikołay Nowaczek, Stanisław Kilianek którego wyręczyli iako odda na Święty Kilian w roku ninieyszym...\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta ante Dominicam Quartam post Pentecostes pta Anno Dni 1744.\n"
            "W sprawie y Akcyi między Niewiernym Berkiem zięciem Szymonowym Aktorem a Pozwanym Sławetnym Woyciechem Potokowiczem oto ratione wziętych pieniędzy od aktora złotych 30 y groszy 10 krom tych 30 y gr 10 co przyrzekł pozwany za Sław. Michała Grymuzę złotych 19. Sąd sprawy między stronami wyrozumiawszy nakazuie pozwanemu ażeby zł..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "405",
        "pagina": "pag. 198",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Berek (zięć Szymonowy, aktor); Wojciech Potokowicz (pozwany); "
            "Saul Wigdorowicz (Starozakonny, aktor); Bartłomiej Rzadkowski (Uczciwy, pozwany); Syn Bartłomieja Rzadkowskiego; "
            "Mikołaj Grzymek (Sławetny, Ławnik, wizytator); Maciej Latoszowicz (Sławetny, Ławnik, wizytator); Andrzej Sadowski (Pisarz, wizytator); "
            "Marcin Morel (Uczciwy, poszkodowany)"
        ),
        "kategoria": "Dekret Berka / Dylacja Saula Wigdorowicza / Wizja szkody końskiej w jęczmieniu i kapuście",
        "opis_sprawy": (
            "1) Dokończenie dekretu Berka zięcia Szymonowego vs Wojciech Potokowicz (nakaz zapłaty 49 zł 10 gr po św. Kilianie). "
            "2) Dylacja do poniedziałku w sprawie Starozakonnego Saula Wigdorowicza przeciw Uczciwemu Bartłomiejowi Rzadkowskiemu o 44 zł 29 gr (pozwany ma stawić syna). "
            "3) Die Sabbathi ante Dominicam Quartam post Pentecostes [20 VI] 1744: Wizja szkody końskiej w jęczmieniu (14 zagonów zjedzonych i zdeptanych) i kapuście (5 zagonów zjedzonych i stratowanych kopytem końskim) Uczciwego Marcina Morela (wizytatorowie: Mikołaj Grzymek, Maciej Latoszowicz ławnicy, Andrzej Sadowski pisarz). "
            "4) Feria Secunda ante Festum S. Joannis Baptistae [22 VI] 1744: Początek dekretu Saula Wigdorowicza przeciw Bartłomiejowi Rzadkowskiemu o 44 zł 29 gr."
        ),
        "kwoty_i_podatki": "49 zł 10 gr (dług Potokowicza); 44 zł 29 gr (pretensja Saula); 14 zagonów jęczmienia + 5 zagonów kapusty",
        "transkrypcja": (
            "198\n"
            "tych 49 y groszy 10 oddał aktorowi po Świętym Kilianie nazaiutrz. Zaś braci którym te pieniądze porozdawał ma pozwany w tych dniach pociągać ażeby mu pieniądze oddali...\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Starozakonnym Saulem Wigdorowiczem Aktorem a Pozwanym Uczciwym Bartłomieiem Rzadkowskim oto ratione długu zł 44 y gr 29 których pozwany neguie, w tey sprawie daie Sąd dyllacyą do poniedziałku blisko przyszłego... oraz pozwany syna swego ma stawić do Sądu przy zeznaniu co w drodze brał od aktorki.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Die Sabbathi ante Dominicam Quartam post Pentecostes pta Anno Dni 1744.\n"
            "Wizya szkody poczynioney w ięczmieniu y w kapuście końmi... do którey szkody wychodzili z Urzędu Wóytowskiego Sławetni Mikołay Grzymek, Maciey Latoszowicz Ławnicy, Andrzej Sadowski Pisarz którzy takową szkodę widzieli: ięczmienia zagonów półczternasta... ziedzone y z błotem zmieszane... na drugiey połowie zagonów było pięć kapusty, te pięć zagonów ledwo na kapustę na dwuch zagonach ziedzone y wytratowane prawie stopą końską... ta szkoda stała się Uczciwemu Marcinowi Morelowi.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda ante Festum Sancti Joannis Baptistae pta Anno Dni 1744.\n"
            "W sprawie y Akcyi między Niewiernym Saulem Wigdorowiczem Aktorem a Pozwanym Uczciwym Bartłomieiem Rzadkowskim oto ratione złotych 44 y groszy 29..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "406",
        "pagina": "pag. 198v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Saul Wigdorowicz (aktor); Bartłomiej Rzadkowski (pozwany); Małżonka Bartłomieja Rzadkowskiego; "
            "Paweł Biegaj (Uczciwy, aktor); Małżonka Pawła Biegaja (aktorka); Siostra żony Pawła Biegaja (aktorka); "
            "Antoni Szulciński (Uczciwy, pozwany); Partyka (sukcesor ogrodu); Komisarz (WJMć Pan, konsens)"
        ),
        "kategoria": "Dekret Saula Wigdorowicza vs Rzadkowski / Spór o ogród Partyczynego",
        "opis_sprawy": (
            "1) Dokończenie dekretu Saula Wigdorowicza vs Bartłomiej Rzadkowski (żona pozwanego przyznała 7 zł 10 gr; sąd nakazuje pozwanemu oddać 9 zł 10 gr przed juramentem i przysiąc na pozostałe 37 zł 19 gr w piątek). "
            "2) Feria Sexta post Festum S. Joannis [26 VI] 1744: Początek sprawy Uczciwego Pawła Biegaja z małżonką i jej siostrą przeciw Uczciwemu Antoniemu Szulcińskiemu o ogród Partyczynego (na którym aktorowie mają kartę na 30 zł, a pozwany ma konsens od WJM Pana Komisarza)."
        ),
        "kwoty_i_podatki": "7 zł 10 gr + 9 zł 10 gr + przysięga na 37 zł 19 gr; 30 zł (karta na ogród Partyczynego)",
        "transkrypcja": (
            "198v\n"
            "aktor pretenduie u pozwanego a pozwany wszystkiego neguie mówiąc żem mu y grosza niewinien na co się w piersi bił y przysiądz chciał... Małżonka zaś pozwanego z ustępu będąc do Sądu przywołana która przyznała aktorowi na te złotych 44 y gr 29 złotych siedm y groszy 10... Sąd... nakazuie pozwanemu ażeby przyznanych złotych siedm y groszy 10 oddał aktorowi a o złotych trzydzieści siedm y gr 19 ma iurament wykonać od aktu dzisieyszego w piątek blisko przyszły... te zaś zł 9 y gr 10 powinien będzie przed iuramentem oddać...\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Sancti Joannis Baptistae pta Anno Dni 1744.\n"
            "W sprawie y Akcyi między Uczciwym Pawłem Biegaiem y małżonką iego także y siostrą iey a Uczciwym Antonim Szulcińskim oto ratione ogroda Partyczynego na któren ogród maią aktorowie kartę na złotych 30 a tenże ogród ma pozwany konsens od WJMci Pana Kommissarza... Aktorowie upominaią się o swóy dług o złotych 30... nakazał Sąd... ażeby aktor tego Partykę za tydzień do Sądu stawił dla przyznania co iest dano na tę kartę."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "407",
        "pagina": "pag. 199",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Nawtole [Naftal] Leyzorowicz (Starozakonny, aktor); Wojciech Potokowicz (Sławetny, pozwany); "
            "Augustyn Piotrowczyk (Uczciwy, przedmieszczanin kraśnicki, zeznający); Jędrzej Rzadkowski (Uczciwy, nabywca); "
            "Stanisław Piotrowczyk (wzm. o ćwierci Olechowej)"
        ),
        "kategoria": "Dekret Nawtolego Leyzorowicza vs Potokowicz / Zeznanie o ćwierci Olechowej na Zarzeczu",
        "opis_sprawy": (
            "1) Dekret Starozakonnego Nawtolego Leyzorowicza przeciw Sławetnemu Wojciechowi Potokowiczowi o 29 zł 25 gr za trunek brany na innych braci (nakaz zapłaty w dwóch ratach: na Wniebowzięcie NMP i na św. Franciszek, z prawem dochodzenia przez pozwanego od pięciu braci dłużników, a sporne 2 zł do przysięgi). "
            "2) Dobrowolne zeznanie Uczciwego Augustyna Piotrowczyka przedmieszczanina kraśnickiego o odstąpieniu ćwierci Olechowej na Przedmieściu Zarzeczu Uczciwemu Jędrzejowi Rzadkowskiemu na dwa lata (z obowiązkiem płacenia podatków dworskich, miejskich i Rzeczypospolitej)."
        ),
        "kwoty_i_podatki": "29 zł 25 gr + 2 zł sporne (dług cechowy)",
        "transkrypcja": (
            "199\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Starozakonnym Nawtolim Leyzorowiczem Aktorem a Pozwanym Sławetnym Woyciechem Potokowiczem oto ratione pieniędzy branych na innych braci od aktora których uczyniło za trunek tak y na prowizyą złotych 29 y gr 25 y krom tych zł 29 gr 25 złotych 2 sprzecznych, do których to branych pieniędzy należy do oddania pięciu osób. Sąd między stronami sprawy wyrozumiawszy nakazuie ażeby pozwany od tych za których pożył poodbierał przez połowę dwiema ratami: iednę ratę na Święto Wniebowzięcia NMP, drugą ratę na Święty Franciszek... Te zaś zł 2 sprzecznych ieżeli się nie wywiodą iako są oddane aktorowi to y te zł 2... powinny będą być oddane...\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Augustyn Piotrowczyk Przedmieszczanin Kraśnicki... wyznał iż ćwierć Olechową na Przedmieściu Zarzeczu leżącą puścił Uczciwemu Jędrzeiowi Rzadkowskiemu na dwa lata z którey ćwierci roli pomieniony Jędrzey Rzadkowski wszelkie powinności tak dworskie iako y mieyskie powinien będzie płacić... w tych dwóch latach podatków Rzeczypospolitey..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "408",
        "pagina": "pag. 199v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Mikołaj Grzymek (Ławnik, taksator); Antoni Jayczyk (taksator); Mikołaj Nowaczek (taksator); Marcin Zdyb (Wójt z Piasku, taksator); "
            "Jędrzejowa Jankowiczowa (Uczciwa); Tomaszowa Kępina (Uczciwa); Krzysztof Grzymek; "
            "Wojciech Potokowicz (Sławetny, aktor); Michał Grymuza (Sławetny, pozwany); Jędrzej Potokowicz (brat? / dłużnik); Jędrzej Jankowicz (nieboszczyk)"
        ),
        "kategoria": "Taksa ćwierci Wawrzyńcowej / Taksa trzech spódnic / Spór Potokowicza z Grymuzą",
        "opis_sprawy": (
            "1) Taksa ćwierci roli Wawrzyńcowej na Przedmieściu leżącej na 45 zł przez Mikołaja Grzymka ławnika +, Antoniego Jayczyka +, Mikołaja Nowaczka + i Marcina Zdyba wójta z Piasku +. "
            "2) Feria Tertia post Festum SS. Petri et Pauli [30 VI] 1744: Taksa trzech spódnic (zielona tabinowa z tasiemką za 8 zł Uczciwej Jędrzejowej Jankowiczowej, zielona sukienna za 6 zł Tomaszowej Kępiny, kramrasowa z pilśnią za 12 zł Krzysztofa Grzymka). "
            "3) Feria Quarta in Vigilia Visitationis BVM [1 VII] 1744: Początek dekretu Sławetnego Wojciecha Potokowicza przeciw Sławetnemu Michałowi Grymuzie o 16 zł długu za skóry u Żyda (10 zł i 6 zł oraz 4 zł na pogrzeb Jędrzeja Jankowicza)."
        ),
        "kwoty_i_podatki": "45 zł (taksa ćwierci Wawrzyńcowej); 8 zł + 6 zł + 12 zł (taksa 3 spódnic); 16 zł + 4 zł (dług Grymuzy)",
        "transkrypcja": (
            "199v\n"
            "Z Urzędu Wóytowskiego byli Sławetni y Uczciwi mężowie na taxę zaproszeni ćwierci roli Wawrzyńcowej na Przedmieściu leżącey którego to roli... za którą ćwierć złotych czterdzieści pięć otaxowali ciż mężowie niżey wyrażeni... Mikołay Grzymek Ławnik +, Antoni Jayczyk +, Mikołay Nowaczek +, Marcin Zdyb Wóyt z Piasku +.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Tertia post Festum Sanctorum Petri et Pauli Apostolorum pta Anno Dni 1744.\n"
            "Taxa trzech spódnic: naprzód iedna spódnica zielona tabinowa... złotych ośm, ta spódnica iest Uczciwey Jędrzeiowey Jankowiczey; item spódnica druga zielona sukienna... przechodzona Tomaszowey Kępiny otaxowana zł 6; trzecia spódnica kramrasowa z pilśnią starą pasamonkami... Krzysztofa Grzymka iest otaxowana zł 12.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta in Vigilia Visitationis Beatissimae Mariae Virginis proxima Anno Dni 1744.\n"
            "W sprawie y Akcyi między Sławetnym Woyciechem Potokowiczem Aktorem a Pozwanym Sławetnym Michałem Grymuzą... oto ratione długu wyrażonego u Michała Grymuzy... za skóry zł 10 u Jędrzeia Potokowicza branych... zł 6 y zł 4 za trunek któren to dług zaciągniony był na pogrzeb śp. pomienionego Jędrzeia Jankowicza... Sąd między stronami sprawy wyrozumiawszy..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "409",
        "pagina": "pag. 200",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Wojciech Potokowicz (aktor); Michał Grymuza (pozwany); Jędrzej Potokowicz (dłużnik); "
            "Antoni Jayczyk (Uczciwy, instancja); Barbara Tokarzowa (Uczciwa, 1mus Testis); "
            "Jan Smok (nieboszczyk); Tomasz Tokarz (nieboszczyk); "
            "Paweł Biegaj (Uczciwy, aktor); Małżonka Pawła Biegaja (aktorka); Siostra żony Pawła Biegaja (aktorka); "
            "Antoni Szulciński (Uczciwy, pozwany); Stanisławowa Partyczyna (wystawczyni karty); Ewa (córka Partyczyny)"
        ),
        "kategoria": "Dekret Potokowicza vs Grymuza / Inkwizycja o spadek po Janie Smoku / Spór o ogródek Partyczynego",
        "opis_sprawy": (
            "1) Dokończenie dekretu Wojciecha Potokowicza vs Michał Grymuza (nakaz oddania 16 zł Żydowi za skóry, do czasu zapłaty aktor ma użytkować półtory ćwierci Łazińskich na Podlesiu; Jędrzej Potokowicz ma spłacić 12 zł na raty po 6 zł). "
            "2) Feria Sexta post Festum Visitationis BVM [3 VII] 1744: Inkwizycja na instancję Uczciwego Antoniego Jayczyka: 1mus Uczciwa Barbara Tokarzowa zeznała, że nieboszczyk Jan Smok miał się dobrze i handlował żelazem, a po jego śmierci wszystko zabrał nieboszczyk Tomasz Tokarz. "
            "3) Początek dekretu Uczciwego Pawła Biegaja z małżonką i jej siostrą przeciw Uczciwemu Antoniemu Szulcińskiemu o ogródek Partyczynego (aktorowie okazali kartę od Stanisławowej Partyczyny i córki Ewy za 3 korce tatarki po 12 zł = 36 zł)."
        ),
        "kwoty_i_podatki": "16 zł + 12 zł (długi cechowe); 36 zł (3 korce tatarki na ogródku Partyczynego)",
        "transkrypcja": (
            "200\n"
            "...ponieważ pomieniony Michał Grymuza nie ma żadnego sposobu do oddania tych zł 16 zaczem Sąd nakazuie aktorowi ażeby te złotych 16 Żydowi oddał a za tych złotych 16 ma zażywać ćwierci półtory Łazińskich na Podlesiu leżących... po odebraniu zaś Jędrzey Potokowicz ażeby te zł 12 oddał lub Żydowi... na raty dwie po zł 6...\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Visitationis Beatissimae Mariae Virginis proxima Anno Dni 1744.\n"
            "Na instancyą Uczciwego Antoniego Jayczyka wysłuchana iest inkwizycya:\n"
            "Pierwsza Uczciwa Barbara Tokarzowa zeznała że nieboszczyk Jan Smok miał się dobrze że handlował żelazem tarkami miał woły konie y statki tak domowe iako y polne, to wszystko zabrał nieboszczyk Tomasz Tokarz ale tego nie wiem gdzie się podziało.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Pawłem Biegaiem y małżonką iego także y siostrą iey aktorami a pozwanym Uczciwym Antonim Szulcińskim oto ratione ogródka Partyczynego na któren ogródek aktorowie pokazali kartę od Stanisławowey Elżbiety Partyczyny y Ewy córki iey za trzy korce tatarki po zł 12 facit zł 36 na tenże ogród iako bez sukcesorów tu w Kraśniku mieszkających otrzymał konsens..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "410",
        "pagina": "pag. 200v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Antoni Szulciński (pozwany); Paweł Biegaj (aktor); Stanisław Kilianek (szwagier Partyki); "
            "Adam Wilczyński (nieboszczyk); Matka Pawła Biegaja; Kazimierz Wilczyński (nieboszczyk); "
            "Marta Wilczyńska (nieboszczka); Adam (pisarz miejski); Komisarz (WJMć Pan, konsens)"
        ),
        "kategoria": "Dokończenie dekretu o ogródek Partyczynego",
        "opis_sprawy": (
            "Dokończenie dekretu Pawła Biegaja vs Antoni Szulciński o ogródek Partyczynego: WJM Pan Komisarz nadał konsens Antoniemu Szulcińskiemu z zastrzeżeniem spłaty 12 zł długu z karty; sąd zważył zeznanie ojca Partyki i Stanisława Kilianka (szwagra Partyki), który przypominał sobie kartę na 2 zł za półtora korca tatarki (oraz wykarczowanie pniaków po nieboszczyku Adamie Wilczyńskim), nakazał przysięgi Szulcińskiemu i Kiliankowi oraz nakazał taksę ogródka przez trzech ludzi z uwzględnieniem ekspensów Szulcińskiego."
        ),
        "kwoty_i_podatki": "12 zł (wzm. w konsensie); 2 zł (półtora korca tatarki)",
        "transkrypcja": (
            "200v\n"
            "od Wielmożnego IMci Pana Kommissarza y Dobrodzieia pomieniony Antoni Szulciński y w konsensie sobie napisał ażeby tenże Antoni Szulciński dał złotych dwanaście... ociec zeznał y chce iurament na to wykonać iako ta karta iest za zł 2... Stanisław Kilianek będący szwagrem tegoż Partyki o tenże ogródek upominał się w niebytności tu y nie mieszkania tegoż Partyki... nieboszczyka Adama Wilczyńskiego z matką tychże aktorek... Sąd między stronami sprawy wyrozumiawszy nakazuie ażeby tenże Partyka przysiągł in hanc iuramenti rotam... iako nie winien był tylko zł 2, także y Stanisław Kilianek ma na to przysiądz... jako mu przyobiecał... Piotr Wilczyński nieboszczyk Kazimierz y Marta... Ale zaś iako zaszedł konsens dany na ten ogródek WJMci Pana Kommissarza Antoniemu Szulcińskiemu którego konsensu Urząd Radziecki iako y Wóytowski kassować nie może... iednak Sąd nakazuie temuż Szulcińskiemu wziąć ludzi..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "411",
        "pagina": "pag. 201",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Antoni Szulciński (pozwany / protestant); Paweł Biegaj (aktor); "
            "Rozmarynowska (Uczciwa, wdowa, aktorka); Maciej Wilczyński (Uczciwy, pozwany); "
            "Mikołaj Grzymek (Sławetny, taksator); Stanisław Kilianek (Uczciwy, taksator); Tomasz Tokarczyk (Uczciwy, taksator); "
            "Michał Pefsoniak (Sławetny, pozwany)"
        ),
        "kategoria": "Taksa ogródka Partyczynego / Dylacja Rozmarynowskiej vs Wilczyński / Protestacja Szulcińskiego",
        "opis_sprawy": (
            "1) Dokończenie dekretu o ogródek Partyczynego (taksa ogródka z uwzględnieniem nakładów Antoniego Szulcińskiego). "
            "2) Dylacja do poniedziałku w sprawie Uczciwej Rozmarynowskiej wdowy przeciw Uczciwemu Maciejowi Wilczyńskiemu o sukcesję gruntów na Piasku i ćwierciach (spisanie pretensji i długów). "
            "3) Taksa ogródka Partyczynego na 30 zł przez Mikołaja Grzymka, Stanisława Kilianka i Tomasza Tokarczyka. "
            "4) Protestacja Antoniego Szulcińskiego przeciw Sławetnemu Michałowi Pefsoniakowi o przeszkadzanie w postawieniu budynku na ogródku Partyczynego mimo konsensu pańskiego. "
            "5) Nagłówek: Feria Secunda ante Festum S. Kiliani [6 VII] 1744."
        ),
        "kwoty_i_podatki": "30 zł (taksa ogródka Partyczynego)",
        "transkrypcja": (
            "201\n"
            "według teraźnieyszego czasu otaxować ten ogródek co trzy lady z uwagi sąsiedzkiey... i expensa Szulcińskiego które iuż spendował...\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwą Rozmarynowską Wdową Aktorką a Pozwanym Uczciwym Macieiem Wilczyńskim oto ratione sukcesyi na gruntach tak w ogrodach iako y w ćwierciach... Sąd daie dyllacyą do poniedziałku blisko przyszłego aby swoie pretensye na piśmie pokazał...\n"
            "Sub eodem Actu\n"
            "Taxa z dekretu sądownego wychodzących trzech mężów na otaxowanie ogródka Partyczyńskiego któren otaxowany iest zł 30 przez Mikołaia Grzymka, Stanisława Kilianka y Tomasza Tokarczyka.\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem personaliter stanąwszy Antoni Szulciński solennie się z wielkim żalem protestował przeciw Sławetnemu Michałowi Pefsoniakowi iż on zapomniawszy boiaźni Bożey y miłości bliźniego... ma dobry konsens od WJMci Pana Kommissarza na ogródek Partyczyński na który protestant iuż dawno drzewo zwiozł y by postawił się ale pomieniony Pefsoniak y podbudza różnych ludzi którzy nie dopuszczaią postawić się protestantowi...\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda ante Festum Sancti Kiliani pta Anno Dni 1744."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "412",
        "pagina": "pag. 201v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Jan Czubarowski [Szubarowski?] (Uczciwy, instancja); Sebastian (parobek Biegajów, 1mus Testis); "
            "Chłopczak ze Stróży (poszkodowany); Marcin Morel (Uczciwy, obwiniony / pozwany); "
            "Maciej Latoszowicz (Sławetny, protestant); "
            "Agnieszka Jazdzykowa (Uczciwa, zeznająca); Jan Czelej (zeznający); Jan Smok (nieboszczyk); Tomasz Tokarz (nieboszczyk)"
        ),
        "kategoria": "Inkwizycja o pobicie chłopczaka ze Stróży / Protestacja Latoszowicza / Zeznania o majątku Smoka",
        "opis_sprawy": (
            "1) Inkwizycja na instancję Uczciwego Jana Czubarowskiego [Szubarowskiego?]: 1mus Testis Sebastian parobek Biegajów zeznał, że gdy paśli konie w polu, Marcin Morel pobił chłopczaka ze Stróży biczem we dwoje i rzucił na ziemię. "
            "2) Protestacja Sławetnego Macieja Latoszowicza przeciw Uczciwemu Marcinowi Morelowi o wyzwiska („ty kpie”) i groźby przy grodzeniu drogi na podworzu. "
            "3) Zeznania Uczciwej Agnieszki Jazdzykowej i Jana Czeleja o majątku nieboszczyka Jana Smoka (że żelaza i statki miał dobre, woły poszły na dwór, a reszta została u nieboszczyka Tomasza Tokarza)."
        ),
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "201v\n"
            "Na instancyą Uczciwego Jana Czubarowskiego wysłuchana iest inkwizycya:\n"
            "1mus Sebastyan Parobek Biegaiów zeznał żeśmy z pola paśli chłopczak ze Stróży gnał woły a Marcin Morel... zaraz począł bić biczem raz duży... a chłopczaka o ziemię uderzył y zwinąwszy bicz we dwoie y na ziemi bił a chłopczak się prosił móy Oycze móy Dobrodzieiu...\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Sławetny Maciey Latoszowicz z wielkim żalem protestował się przeciw Uczciwemu Marcinowi Morelowi iż on przyszedłszy na podworze protestanta... żeś pobił chłopczaka... nie grodzisz to byś szkody nie... powiedział: kpie... albo diabła ziadł...\n"
            "Sub eodem Actu\n"
            "Uczciwa Agnieszka Jazdzykowa zeznała że nieboszczyk Smok sprawdził był żelaza do kupi do kucia... miał dobrze ale nie wiem gdzie co podziało.\n"
            "Sub eodem Actu\n"
            "Jan Czeley to zeznał że przyimie co przedał nieboszczyk Tomasz Tokarz po nieboszczyku Smoku woły na dwór wziął... o statkach zaś nie wiem gdzie się podziały gdyż..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "413",
        "pagina": "pag. 202",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Jan Czubarowski [Szubarowski?] (Uczciwy, aktor); Marcin Morel (Uczciwy, pozwany); Chłopczak ze Stróży; "
            "Truskawińska (Uczciwa, wdowa, aktorka); Siostra Truskawińskiej (aktorka); "
            "Maciej Wilczyński (Uczciwy, pozwany); Mikołaj Truskawiński (nieboszczyk); Szymon Truskawiński (nieboszczyk)"
        ),
        "kategoria": "Dekret Czubarowskiego vs Morel / Dekret Truskawińskich vs Maciej Wilczyński",
        "opis_sprawy": (
            "1) Dokończenie sprawy o Smoku (wszystko zostało u Tomasza). "
            "2) Dekret Uczciwego Jana Czubarowskiego [Szubarowskiego?] przeciw Uczciwemu Marcinowi Morelowi o pobicie chłopczaka ze Stróży (1 grzywna aktorowi za cierpliwość chłopczaka, 1 grzywna sądowi, a szkodę ma pozwany wyprowadzić przez wizję). "
            "3) Dekret Uczciwej Truskawińskiej wdowy z siostrą przeciw Uczciwemu Maciejowi Wilczyńskiemu o sukcesję po rodzicach: sąd zatwierdza testament matki we wszystkich punktach, natomiast dług 10 zł 15 gr po nieboszczyku Mikołaju Truskawińskim i 10 zł dla nieboszczyka Szymona Truskawińskiego odsyła na dalsze dowody (ciąg dalszy na pag. 202v)."
        ),
        "kwoty_i_podatki": "1 grzywna (aktorowi) + 1 grzywna (sądowi); 10 zł 15 gr + 10 zł (długi Truskawińskich)",
        "transkrypcja": (
            "202\n"
            "do kupy sprowadził... u Tomasza zostało wszystko.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Janem Czubarowskim Aktorem a Pozwanym Uczciwym Marcinem Morelem oto ratione pobicia chłopczaka aktorowego którego pozwany pobił czyli słusznie czyli niesłusznie... Sąd nakazuie ażeby dał pozwany za koszta y za cierpliwość chłopczaka aktorowi grzywnę iednę, sądowi zaś grzywnę iednę... szkodę od aktora powinien sobie wizyą wyprowadzić którą szkodę ma nadgrodzić aktor.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwą Truskawińską Wdową z siostrą a Pozwanym Uczciwym Macieiem Wilczyńskim oto ratione sukcesyi po ich rodzicach wyżey pomienionych... Sąd we wszystkich punktach approbuie testament matki ich... Co zaś do długu należy na nieboszczyka Mikołaia Truskawińskiego Sąd dalszego czasu odkłada... o złotych 10 y gr 15... także y te złotych dziesięć które miał oddać Maciey Wilczyński nieboszczykowi Szymonowi Truskawińskiemu..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "414",
        "pagina": "pag. 202v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Truskawińska (wdowa, aktorka); Maciej Wilczyński (pozwany); "
            "Franciszek Potokowicz (Sławetny, aktor); Jan Ćwiek (Uczciwy, pozwany); "
            "Wojciech Troyczak (Uczciwy, mąż, zgłaszający obdukcję); Małżonka Wojciecha Troyczaka (pobita); "
            "Syn Antoniego Jayczyka (obwiniony); Antoni Jayczyk"
        ),
        "kategoria": "Dekret Potokowicza vs Jan Ćwiek / Obdukcja żony Wojciecha Troyczaka",
        "opis_sprawy": (
            "1) Dokończenie dekretu Truskawińskiej vs Maciej Wilczyński (aktorka ma trzymać niwkę aż do złożenia 10 zł z testamentu). "
            "2) Dekret Sławetnego Franciszka Potokowicza przeciw Uczciwemu Janowi Ćwiece o znieważenie słowy nieuczciwemi w domu aktora na gospodzie (nakaz przeproszenia przy ludziach godnych, 1 grzywna sądowi i dzień więzienia dla lepszej pamięci). "
            "3) Obdukcja małżonki Uczciwego Wojciecha Troyczaka pobitej pięściami po głowie i podrapanej przez syna Antoniego Jayczyka, gdy poszła wygnać bydło ze szkody w polu."
        ),
        "kwoty_i_podatki": "10 zł (z testamentu); 1 grzywna (sądowi)",
        "transkrypcja": (
            "202v\n"
            "...iednak aktorka ma tę niwkę trzymać do dalszego czasu w tych złotych 10 które testamentem nieboszczyka męża iey pokazane.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Sławetnym Franciszkiem Potokowiczem Aktorem a Pozwanym Uczciwym Janem Ćwieką oto ratione znieważenia słowy nieuczciwemi na gospodzie aktora... Sąd nakazuie pozwanemu przeprosić aktora w domu iego ludźmi godnemi y sądowi grzywnę iednę ażeby dał, dla lepszey pamięci ażeby tego nie czynił ma w więzieniu dzień siedzieć.\n"
            "Sub eodem Actu\n"
            "Przed tenże Urząd osobiście stanąwszy Uczciwy Woyciech Troyczak z żoną małżonką swoią która żaliła się pobitą od syna Antoniego Jayczyka... posłał swoię małżonkę wygnać bydło... syn Antoniego Jayczyka tę żonę Woyciecha Troyczaka pięściami po głowie zbił y rozczepił y włosy darł..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "415",
        "pagina": "pag. 203",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Kazimierz Młynarski (Uczciwy, mieszczanin i magister kunsztu szewskiego, obdukcja / aktor); Franciszek Barankowicz (Uczciwy, obwiniony / pozwany); "
            "Jędrzej Jayczyk (Uczciwy, obdukcja); Wojciech Troyczak (Uczciwy, obwiniony); Żona Wojciecha Troyczaka"
        ),
        "kategoria": "Obdukcje Kazimierza Młynarskiego i Jędrzeja Jayczyka / Dylacja Młynarskiego vs Barankowicz",
        "opis_sprawy": (
            "1) Ipso Festo Sancti Kiliani [8 VII] 1744: Obdukcja Uczciwego Kazimierza Młynarskiego mieszczanina i magistra kunsztu szewskiego pobitego, pokrwawionego w nosie i podrapanego na twarzy przez Uczciwego Franciszka Barankowicza. "
            "2) Feria Quinta post Festum S. Kiliani [9 VII] 1744: Obdukcja Uczciwego Jędrzeja Jayczyka uderzonego w rękę żerdzią z płotu przez Uczciwego Wojciecha Troyczaka (który potem jego matkę/żonę obduktanta za czuprynę porwał i bił). "
            "3) Feria Sexta post Festum S. Kiliani [10 VII] 1744: Dylacja do środy w sprawie Uczciwego Kazimierza Młynarskiego przeciw Uczciwemu Franciszkowi Barankowiczowi (nakaz przysięgi dla aktora i stawienia świadków przez pozwanego)."
        ),
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "203\n"
            "Actum Crasnicij Ipso Festo Cilifissimo Sancti Kiliani Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Anno Dni 1744.\n"
            "Obdukcya Uczciwego Kazimierza Młynarskiego Mieszczanina y Magistra kunsztu szewskiego który takowe krwawe razy na lewey stronie nosa y na twarzy drapów wielkich y mnieyszych ośm z nosa krew... za czuprynę włóczony któremu pobiciu y pokrwawieniu daie winę Uczciwemu Franciszkowi Barankowiczowi...\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quinta post Festum Sancti Kiliani pta Anno Dni 1744.\n"
            "Obductio Uczciwego Jędrzeia Jayczyka któren takowy pokazał raz na ręce lewey siny y krwią zaszły blisko ramienia szeroki o dłoni któremu uderzeniu daie winę Uczciwemu Woyciechowi Troyczakowi który ułamawszy kawałek żerdzi z płotu y tym ułomkiem uderzył w rękę, tegoż małżonkę obduktanta za czuprynę pochwyciwszy y na ziemię powalił y na ziemi bił.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Sancti Kiliani pta Anno Dni 1744.\n"
            "W sprawie y Akcyi między Uczciwym Kazimierzem Młynarskim Aktorem a Pozwanym Uczciwym Franciszkiem Barankowiczem oto ratione pobicia się między sobą y podrapania aktora... daie Sąd dyllacyą do środy przyszłey... ażeby na przyszłą środę był gotów do iuramentu... pozwany ma stawić na środę..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "416",
        "pagina": "pag. 203v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Kilka braci kunsztu szewskiego (protestanci); Franciszek Barankowicz (Uczciwy, pozwany); Kazimierz Młynarski (wzm. brat szewski); "
            "Jędrzejowa Rymarczykowa (Uczciwa, żaląca się); Maryna Decykówna (córka Decykowej, pozwana); "
            "Wojciech Troyczak (Uczciwy, aktor); Małżonka Wojciecha Troyczaka (aktorka); Antoni Jayczyk (Uczciwy, pozwany); Jędrzej Jayczyk (syn Antoniego, pozwany); "
            "Wojciech Wilczyński (Sławetny, pozwany); Tomasz Tokarz (nieboszczyk); Jadwiga Tokarzówna (córka Tomasza)"
        ),
        "kategoria": "Protestacja cechu szewskiego / Skarga Rymarczykowej / Sprawa o ćwierć Smokowską (134 zł)",
        "opis_sprawy": (
            "1) Protestacja kilku braci kunsztu szewskiego przeciw Uczciwemu Franciszkowi Barankowiczowi za wymawianie braciom, że przyjęli do cechu podhurtka Kazimierza Młynarskiego. "
            "2) Skarga Uczciwej Jędrzejowej Rymarczykowej na Marynę córkę Decykową o zbicie i podrapanie twarzy i nosa. "
            "3) Dylacja do środy w sprawie Wojciecha Troyczaka z małżonką przeciw Antoniemu Jayczykowi i synowi jego Jędrzejowi o pobicie (oraz wizja szkody w zbożu). "
            "4) Początek dekretu Uczciwego Antoniego Jayczyka przeciw Sławetnemu Wojciechowi Wilczyńskiemu o ćwierć pola Smokowską (pozwany z żoną podniósł pretensje o 134 zł płacone przez nieboszczyka Tomasza Tokarza)."
        ),
        "kwoty_i_podatki": "134 zł (pretensje Wilczyńskiego)",
        "transkrypcja": (
            "203v\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy kilka braci kunsztu szewskiego ciż bracia protestowali się przeciw Uczciwemu Franciszkowi Barankowiczowi iż przy tychże braci wymówił te słowa że maia podhurtka ważnieyszego iako Kazimierz Młynarski y wy wszyscy coście go do cechu przyięli...\n"
            "Sub eodem Actu\n"
            "Przed tenże Urząd osobiście Uczciwa Jędrzeiowa Rymarczykowa żaliła się na Marynę córkę Decykowey która obduktantkę rozczepiwszy z głowy włosów nadarła y pięściami głowę zbiła y twarz y nos aż krew z nosa szła...\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Woyciechem Troyczakiem y małżonką iego aktorami a pozwanym Uczciwym Antonim Jayczykiem y Jędrzeiem synem iego ratione pobicia... daie Sąd dyllacyą do środy przyszłey...\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Antonim Jayczykiem Przedmieszczaninem Kraśnickim Aktorem a Pozwanym Sławetnym Woyciechem Wilczyńskim oto ratione ćwierci pola Smokowskiey którą ćwierć pola trzyma aktor od lat kilkudziesiąt z którey przez ciężkie ruiny podatki aktor wypłacał... pretensye pozwany z małżonką swoią iako płacił nieboszczyk Tomasz Tokarz ociec pozwaney których pretensyi iest zł 134..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "417",
        "pagina": "pag. 204",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Antoni Jayczyk (aktor, wuj rodzony Jadwigi); Wojciech Wilczyński (pozwany); Małżonka Wojciecha Wilczyńskiego; "
            "Jadwiga Tokarzówna (córka Tomasza Tokarza i matki Smokówny); Tomasz Tokarz (nieboszczyk); Smokówna (nieboszczka matka); Jan Smok (nieboszczyk); "
            "Katarzyna Radziwitowa (Uczciwa, obdukcja); Kazimierz Rachoń (Uczciwy, obwiniony); Żona Kazimierza Rachonia (obwiniona); Żydówka (jedyny świadek)"
        ),
        "kategoria": "Dokończenie dekretu o ćwierć Smokowską / Obdukcja Katarzyny Radziwitowej",
        "opis_sprawy": (
            "1) Dokończenie dekretu Antoniego Jayczyka vs Wojciech Wilczyński: sąd nakazuje Wilczyńskiemu i jego żonie nie interesować się już do ćwierci Smokowskiej (bo poprzednią ćwierć sprzedali za 55 zł i nie dali nic Jadwidze Tokarzównie, córce Tomasza z matki Smokówny); ćwierć zostaje przy wuju Antonim Jayczyku za dopłatą 40 zł dla Jadwigi (ponieważ wcześniej zapłacił 20 zł na podymne i Kapachotków). "
            "2) Die Sabbathi ante Dominicam 7mam post Pentecostes [11 VII] 1744: Obdukcja Uczciwej Katarzyny Radziwitowej pobitej kijem przez Uczciwego Kazimierza Rachonia, gdy żona Rachonia trzymała ją za włosy (jedyny świadek Żydówka). "
            "3) Nagłówek: Feria Tertia post Festum S. Margarithae [14 VII] 1744."
        ),
        "kwoty_i_podatki": "55 zł (poprzednia ćwierć), 40 zł (spłata dla Jadwigi Tokarzówny), 20 zł (podymne)",
        "transkrypcja": (
            "204\n"
            "...nakazuie pozwanemu ażeby się iuż z małżonką swoią nie interesowali do tey ćwierci ponieważ iuż iednę ćwierć Smokowską przedali za zł 55 także y podymki y półtory ćwierci... komplanatorowie nie przysądzili nic dać Jadwidze Tokarzównie która iest spłodzona z Smokówny pierwszej żony oyca ich... Zaczem tę ćwierć pola którą trzyma pomieniony Antoni Jayczyk a wuy rodzony teyże Jadwigi z dekretu urzędnego ma teyże Jadwidze zapłacić za którą ma iey dać zł 40 gdyż iż podczas ruiny opłacał na podymne y Kapachotków zł 20 dał...\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Die Sabbathi ante Dominicam Septimam post Pentecostes pta Anno Dni 1744.\n"
            "Obductio Uczciwey Katarzyny Radziwitowey która pokazała raz siny y krwią zaszły na ręce lewey nad łokciem o dłoni napuchły, item raz siny na łopatce lewey, na smutney twarzy na samym mieście raz siny napuchły y krwią zaszły... któremu pobiciu daie winę Uczciwemu Kazimierzowi Rachoniowi który obduktantce te razy zadał kiiem a żona iego tegoż Rachonia za włosy rozczepiwszy trzymała... nie było nikogo na oświadczenie tylko Żydówka...\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Tertia post Festum Sanctae Margarithae Virginis et Mart. pta Anno Dni 1744."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "418",
        "pagina": "pag. 204v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Franciszek Potokowicz (Sławetny, wizytator); Mikołaj Biegaj (Burmistrz, wizytator); "
            "Antoni Tokarczyk (Uczciwy, wizytator); Wojciech Zakowski (Uczciwy, wizytator); "
            "Strzałkowska (Uczciwa, wdowa, poszkodowana); Antoni Kępa (wzm. świnie); Grzegorz Pilaszkiewicz (Sławetny, konie); "
            "Szymon Szankiewicz (Sławetny, konie); Józef Godowski (Sławetny, konie); Poddany Samey Zawadzkiey (konie); "
            "Jędrzej Boguta (świnie); Żyd zięć Abraama Rzeźnika (konie); "
            "Eliasz Moskowicz (Starozakonny, Starszy Synagogi, manifestant); Szymon Eliaszowicz (Starszy Synagogi, manifestant); "
            "Mortko Józefowicz (Starszy Synagogi, manifestant); Dawid Michałowicz (Starszy Synagogi, manifestant); "
            "Abcia Moskowicz (Starozakonny, pozwany); Mosiek Oszyiowicz (nieboszczyk); Maryanka Marka (właśc. domu)"
        ),
        "kategoria": "Wizja szkód za Figurą na Piasku / Manifestacja Starszych Synagogi przeciw Abciowi Moskowiczowi",
        "opis_sprawy": (
            "1) Wizja szkody świniami w ogrodzie za Figurą na Piasku (groch, proso, marchew, jęczmień, owies, pszenica) dla Strzałkowskiej wdowy i sąsiadów przez Franciszka Potokowicza, Mikołaja Biegaja Burmistrza, Antoniego Tokarczyka i Wojciecha Zakowskiego (winni szkód: Grzegorz Pilaszkiewicz, Szymon Szankiewicz, Józef Godowski, poddany Zawadzkiej, Jędrzej Boguta, zięć Abraama Rzeźnika i Antoni Kępa). "
            "2) Feria Tertia post Festum S. Margarithae [14 VII] 1744: Początek manifestacji Starszych Synagogi (Eliasz Moskowicz, Szymon Eliaszowicz, Mortko Józefowicz, Dawid Michałowicz) przeciw Abciowi Moskowiczowi o zabudowę placu Soleckiego wbrew żydowskim zapisom (z 15 łokci od domu Maryanki Marki i 4 łokci od okna Dawida Michałowicza)."
        ),
        "kwoty_i_podatki": "1 kopa grochu, 0,5 korca prosa, 1 kopa jęczmienia, 20 snopów pszenicy",
        "transkrypcja": (
            "204v\n"
            "Wizya szkody świniami poczynioney w ogrodzie za Figurą na Piasku w prosie y w marchwi do którey szkody wychodzili Sławetni Franciszek Potokowicz, Mikołay Biegay Burmistrz, Uczciwi Antoni Tokarczyk y Woyciech Zakowski... w grochu kopę iednę... w marchwi półkorca... Uczciwey Strzałkowskiey wdowy... w ięczmieniu kopa iedna... pszenice snopów dwadzieścia, w którey szkodzie bywały konie na co świadectwo iest: Sławetnego Grzegorza Pilaszkiewicza koni troie, Pana Szymona Szankiewicza koni troie, Sław. Józefa Godowskiego koni para z zrebięciem, poddanego samey Zawadzkiey koni para, Jędrzeia Boguty świnie Oszyiowych... Żyda zięcia Abraama Rzeźnika koni para, Antoniego Kępy świnie.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Tertia post Festum Sanctae Margarithae Virginis et Martyris pta Anno Dni 1744.\n"
            "Przed tymże Urzędem personaliter stanąwszy Starozakonni Eliasz Moskowicz, Szymon Eliaszowicz, Mortko Józefowicz, Dawid Michałowicz Obywatele Kraśniccy solennie się manifestowali przeciw Starozakonnemu Abciowi Moskowiczowi Obywatelowi Kraśnickiemu iż on maiąc zapis od nieboszczyka Mośka Oszyiowicza y Maryanki Marki... na plac nazwany Soleckiego którego to placu według zapisów żydowskich łokci piętnaście na szerokość od ściany domu Maryancynego, a wzdłuż zaś tego placu ma być nie dłuższy tylko tak dom Maryanczyn; w drugim zaś zapisie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "419",
        "pagina": "pag. 205",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Dawid Michałowicz (Starszy Synagogi, manifestant); Eliasz Moskowicz (manifestant); Szymon Eliaszowicz (manifestant); Mortko Józefowicz (manifestant); "
            "Abcia Moskowicz (pozwany); Pinkwas (nieboszczyk, nabywca placu na przejazd); "
            "Strzałkowska (Sławetna, wdowa, instancja); Janowa Fissierowa (Uczciwa, 1mus Testis); "
            "Służebna Antoniego Kępy (dziewczyna); Antoni Kępa; Balcerowa Racimirska (2dus Testis); "
            "Katarzyna Radziwitowa (Uczciwa, aktorka); Kazimierz Rachoń (Uczciwy, pozwany)"
        ),
        "kategoria": "Dokończenie manifestacji Starszych Synagogi / Inkwizycja Strzałkowskiej wdowy / Sprawa Radziwitowej",
        "opis_sprawy": (
            "1) Dokończenie manifestacji Starszych Synagogi przeciw Abciowi Moskowiczowi (nie słucha ani starszych synagogi, ani duchownych, ani urzędu; plac był kupiony przez nieboszczyka Pinkwasa dla przejazdu i bezpieczeństwa pożarowego, by z dziećmi było gdzie uciekać; prośba o areszt). "
            "2) Feria Quarta post Festum S. Margarithae [15 VII] 1744: Inkwizycja na instancję Sławetnej Strzałkowskiej wdowy (1mus Uczciwa Janowa Fissierowa i 2dus Balcerowa Racimirska zeznały, że służebna dziewczyna Antoniego Kępy wyganiała pięcioro świń z ogrodu Strzałkowskiej). "
            "3) Początek dekretu Uczciwej Katarzyny Radziwitowej przeciw Uczciwemu Kazimierzowi Rachoniowi o pobicie."
        ),
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "205\n"
            "Dawida Michałowicza tak zapisano żydowskim zapisem aby przeciw oknu ustąpił tego placu łokci cztery w szerz, wzdłuż zaś... y po drugą stronę krom okna po łokci cztery... Tenże pomieniony Abcia na te zapisy nic nie uważaiąc y Oboynego Urzędu Kraśnickiego nie słuchaiąc iako ani plac wymierzył nikogo tudzież Starszych Synagogi Kraśnickiey y duchownych... temi słowy nie raz mówiąc do Urzędu... to budować każe. A że zaś ten kawałek placu iest z własności y przeiazdowi służący do kilku domostw dlatego tenże plac kupił nieboszczyk Pinkwas dla samych zaiazdów y dla przypadku ognia żeby z duszami miał gdzie uciekać... prosząc Urzędu o areszt ażeby się Abcia nie ważył budować inaczej tylko iako zapisy świadczą żydowskie.\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Quarta post Festum Sanctae Margarithae pta Anno Dni 1744.\n"
            "Na instancyą Sławetney Strzałkowskiey Wdowy wysłuchana iest inkwizycya:\n"
            "Uczciwa Janowa Fissierowa zeznała żem widziała co... służebna Antoniego Kępy wyganiała świni pięcioro z ogroda Strzałkowskiego.\n"
            "Drugie świadectwo Balcerowey Racimirskiey toż samo zeznała że widziała świnie wyganiaiące z tegoż ogroda Strzałkowskiey dziewczyca Antoniego Kępy.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwą Katarzyną Radziwitową Aktorką a Pozwanym Uczciwym Kazimierzem Rachoniem oto ratione..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "420",
        "pagina": "pag. 205v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Katarzyna Radziwitowa (aktorka); Kazimierz Rachoń (pozwany); Żona Kazimierza Rachonia; Córka Kazimierza Rachonia; "
            "Jędrzejowa Rymarczykowa (Uczciwa, aktorka); Antoninowa Jayczykowa [Decykowa?] (Uczciwa, pozwana); Córka Antoninowej; "
            "Mikołaj Nowaczek (Uczciwy, sąsiad)"
        ),
        "kategoria": "Dekret Radziwitowej vs Rachoń / Dylacja Rymarczykowej vs Jayczykowa [Decykowa?]",
        "opis_sprawy": (
            "1) Dokończenie dekretu Katarzyny Radziwitowej przeciw Kazimierzowi Rachoniowi (aktorka przyznała, że kijem pobiła córkę pozwanego — sąd skazał aktorkę na 1 grzywnę pozwanemu i 1 grzywnę do kaplicy Matki Najświętszej Różańcowej, a pozwanego, który zamiast rozwadzić żonę z aktorką, sam zadał jej kijem razy sine — na 2 grzywny aktorce, 1 grzywnę sądowi i dzień więzienia dla obojga). "
            "2) Dylacja do piątku w sprawie Uczciwej Jędrzejowej Rymarczykowej przeciw Uczciwej Antoninowej Jayczykowej [Decykowej?] i jej córce o pobicie przy drodze (sąsiad Mikołaj Nowaczek ma dać 2 zł Jędrzejowej Rymarczykowej, bo z jego okazji bitwa się stała)."
        ),
        "kwoty_i_podatki": "1 grzywna (pozwanemu) + 1 grzywna (Kaplica Różańcowa); 2 grzywny (aktorce) + 1 grzywna (sądowi); 2 zł (od Nowaczka)",
        "transkrypcja": (
            "205v\n"
            "pobicia aktorki iako obdukcya iest opisana... Sąd między stronami sprawy wyrozumiawszy... pokazało się na aktorkę że kiiem pobiła córkę pozwanego iako się sama aktorka przed Sądem przyznała żem uderzyła... Sąd nakazuie aktorce aby pozwanemu dała grzywnę iednę, za pomstę zaś wołaiąc na pozwanego aby cię pioruny paliły... ma dać aktorka grzywnę iednę do Kaplice Matki Nayświętszey Różańcowey. Pozwany zaś... widząc że się aktorka z iego żoną za włosy pochwyciły to powinien był rozwadzić a samemu kiiem nie bić... Za takowe pobicie aktorce pozwany ma dać grzywien dwie y sądowi grzywnę iednę więzienia dzień siedzieć. Aktorka także dla lepszey pamięci... na więzieniu dzień siedzieć.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwą Jędrzeiową Rymarczykową Aktorką a Pozwaną Uczciwą Antoninową Jayczykową y córką iey oto ratione pobicia aktorki y pokrwawienia... daie Sąd dyllacyą do piątku przyszłego ażeby strony obiedwie stawiły świadectwo... a że zaś aktorka będąc pobitą przy drodze powinna mąż obstawać a nie obstawa... Uczciwy Mikołay Nowaczek ma dać... Jędrzeiowey Rymarczykowey ponieważ z iego okazyi ta bitwa stała się..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "421",
        "pagina": "pag. 206",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Jędrzejowa Rymarczykowa (Uczciwa, instancja / aktorka); Janowa Plitankowa [Bielankowa?] (Uczciwa, 1mus Testis); "
            "Wojciech Czostkowicz (wzm. o domu); Stanisław Kilianek (Uczciwy, 2dus Testis); "
            "Decykowa (wzm. / pozwana); Maryna Decykówna (córka, dziewka); Marcin Rymarczyk (mąż? / brat Jędrzeja); "
            "Józef Łapka (Uczciwy, 3tius Testis); Jędrzej Rymarczyk (mąż aktorki)"
        ),
        "kategoria": "Inkwizycja i dekret Jędrzejowej Rymarczykowej vs Decykowa",
        "opis_sprawy": (
            "1) Feria Sexta post Festum S. Margarithae [17 VII] 1744: Inkwizycja na instancję Uczciwej Jędrzejowej Rymarczykowej: 1mus Świadek Uczciwa Janowa Plitankowa (przyszła po bójce, odprowadziła ją do domu Wojciecha Czostkowicza); 2dus Świadek Uczciwy Stanisław Kilianek (widział dziewkę córkę Decykowej przy praniu chust u rzeki, Rymarczykowa wzięła kijankę i poszła za nią za płot na ogród, gdzie się szarpały, a Marcin Rymarczyk zamiast bronić, popchnął i uderzył Rymarczykową); 3tius Świadek Uczciwy Józef Łapka (widział Marcina Rymarczyka popychającego ją aż się wywróciła). "
            "2) Początek dekretu Jędrzejowej Rymarczykowej przeciw Decykowej i jej córce (Jędrzej Rymarczyk sam zeznał, że podpity bił żonę)."
        ),
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "206\n"
            "Actum Crasnicij Coram Officio Composito Jurato Crasnicensi Feria Sexta post Festum Sanctae Margarithae proxima Anno Dni 1744.\n"
            "Na instancyą Uczciwey Jędrzeiowey Rymarczykowey wysłuchana iest inkwizycya:\n"
            "Pierwszy Świadek Uczciwa Janowa Plitankowa zeznała żem nie widziała kiedy biły... leżała na drodze Jędrzeiowa Rymarczowa tam przyszła y oczepiłam ią wzięliśmy ią za ręce z Woyciechem Czostkowiczem y zaprowadziliśmy ią do chałupy.\n"
            "Drugi Świadek Uczciwy Stanisław Kilianek zeznał iż siedziałem u mosta prawda podpiły alem dobrze uważał że dziewka córka Decykowey prała chusty u rzeki a Rymarzowa szła z chustami do rzeki prać... wzięła kiiąnkę usnęła ią z płot na ogród... y tam się za płotem biły y darły za włosy, Marcin Rymarczyk przybiegłszy zamiast bronienia to Rymarzową ku... uderzył y o płot popychał...\n"
            "Trzeci Świadek Uczciwy Józef Łapka zeznał żem z początku nie był z czego się powadziły ienom widział kiedy Marcin Rymarczyk biegł do nich... y Rymarzowę odepchnął od dziewki aż się wywróciła.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwą Jędrzeiową Rymarzową Aktorką a Pozwaną córką pierwszego małżeństwa Decykowey oto ratione pobicia się między sobą... Jędrzey Rymarczyk przed Sądem przyznał że wziął od niey podpiły tak piskę mu dała..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "422",
        "pagina": "pag. 206v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Jędrzejowa Rymarczykowa (aktorka); Córka Decykowej (pozwana); Marcin Rymarczyk (skazany); Jędrzej Rymarczyk (skazany); "
            "Strzałkowska (Sławetna, wdowa, aktorka); Antoni Kępa (Uczciwy, pozwany)"
        ),
        "kategoria": "Dokończenie dekretu Rymarczyków / Dekret Strzałkowskiej wdowy vs Antoni Kępa",
        "opis_sprawy": (
            "1) Dokończenie dekretu Rymarczykowej vs Decykówna: za pobicie i podrapanie dziewka Decykowej ma siedzieć 2 dni za kłodą i dać 1 grzywnę sądowi; Marcin Rymarczyk za popychanie Rymarczykowej 1 grzywnę i dzień więzienia; Jędrzej Rymarczyk za bicie żony po pijanemu 3 grzywny sądowi i 2 dni więzienia; vadium 10 grzywien dla obu stron. "
            "2) Dekret Sławetnej Strzałkowskiej wdowy przeciw Uczciwemu Antoniemu Kępie o wypasienie świniami grochu i marchwi w ogrodzie: nakaz oddania z nowego kopy grochu i półkorca marchwi oraz zebrania grochu z ogrodu."
        ),
        "kwoty_i_podatki": "1 grzywna + 1 grzywna + 3 grzywny (sądowi), vadium 10 grzywien; 1 kopa grochu + półkorca marchwi",
        "transkrypcja": (
            "206v\n"
            "...zaczem dziewka Decykowey ma za pobicie y włosów oberwanie na więzieniu dni dwa siedzieć za kłodą y sądowi grzywnę iednę ażeby dała. A że zaś na Jędrzeia Rymarczyka pokazało się... Marcin Rymarczyk za popychanie Rymarczykowey ma dać grzywnę iednę y więzienia dzień siedzieć... A że zaś na Jędrzeia Rymarczyka pokazało że podpiły bił y piskę... za co ma dać sądowi grzywien trzy y więzienia dwa dni dobrowolnie ażeby siedział... Na potym Sąd na strony zakłada grzywien dziesięć tak na dziewkę iako y na Jędrzeia Rymarczyka...\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Sławetną Strzałkowską Wdową Aktorką a Pozwanym Uczciwym Antonim Kępą oto ratione wypasienia świniami grochu y marchwi w ogrodzie aktorki. Sąd... nakazuie ażeby z nowego oddał pozwany aktorce grochu kopę y marchwi półkorca, ten zaś groch co iest w ogrodzie ma sobie pozwany sprzątnąć..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "423",
        "pagina": "pag. 207",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Wojciech Troyczak (Uczciwy, instancja / aktor); Janowa Kępina (Uczciwa, 1mus Testis); "
            "Syn Antoniego Jayczyka (pozwany); Antoni Jayczyk (Uczciwy, pozwany); Małżonka Wojciecha Troyczaka (aktorka); "
            "Bartłomiej Rzadkowski (Uczciwy, dłużnik); Żydówka (wierzycielka)"
        ),
        "kategoria": "Inkwizycja i dekret Troyczaka vs Jayczyk / Nakaz zapłaty długu Bartłomieja Rzadkowskiego",
        "opis_sprawy": (
            "1) Inkwizycja na instancję Uczciwego Wojciecha Troyczaka: 1mus Uczciwa Janowa Kępina zeznała, że gdy chciała wygnać konie Troyczakowe, syn Jayczyka wywrócił ją na ziemię i bił. "
            "2) Dekret Uczciwego Wojciecha Troyczaka przeciw Antoniemu Jayczykowi i jego synowi o pobicie małżonki aktora (syn Jayczyka uderzył ją w nos aż krew poszła, a Troyczak ułamawszy kij z płota uderzył go w rękę): aktor ma dać synowi Jayczyka 1 grzywnę za uderzenie kijem, a pozwany za syna ma dać 2 grzywny aktorowi, 1 grzywnę sądowi i dzień więzienia (szkody w 5 snopach zboża umorzone). "
            "3) Nakaz dla Uczciwego Bartłomieja Rzadkowskiego zapłaty 8 zł gotówką po św. Marii Magdalenie zamiast fur dla Żydówki (z assekuracji sprzed 8 tygodni)."
        ),
        "kwoty_i_podatki": "1 grzywna (synowi Jayczyka); 2 grzywny (aktorowi) + 1 grzywna (sądowi); 8 zł (dług Rzadkowskiego)",
        "transkrypcja": (
            "207\n"
            "Sub eodem Actu\n"
            "Na instancyą Uczciwego Woyciecha Troyczaka wysłuchana iest inkwizycya:\n"
            "Pierwszy świadek Janowa Kępina zeznała żem szła od swych grząd tom widziała że chciała wygnać Troyczakowa konie przybiegłszy syn Jayczyków na ziemię ią wywrócił y na ziemi bił.\n"
            "Sub eodem Actu\n"
            "W sprawie y Akcyi między Uczciwym Woyciechem Troyczakiem Aktorem a Pozwanym Antonim Jayczykiem y synem iego oto ratione pobicia małżonki aktora... uderzył syn Jayczyków aktorkę w nos aż z nosa krew szła y rozczepił. Co widząc aktor że żonę biie ułamawszy kij z płota uderzył w rękę syna Jayczykowego... Sąd... nakazuie aktorowi ażeby dał synowi Jayczykowemu za kijem uderzenie grzywnę iednę. Pozwany zaś za syna swego ma dać za pobicie aktorowi grzywien dwie, sądowi grzywnę iednę, więzienia aby dzień siedział, koszta zaś z obu stron Sąd umarza y te pięć snopków szkody...\n"
            "Sub eodem Actu\n"
            "Ponieważ iuż iest temu niedziel ośm iak dał na siebie assekuracyą przy Urzędzie U. Bartłomiey Rzadkowski Żydówce na złotych ośm iako miał furami odwieść... Sąd nakazuie Bartłomiejowi Rzadkowskiemu ażeby bez żadney odwłoki... pieniądze zł ośm nazaiutrz po ś. Maryi Magdalenie oddał..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "424",
        "pagina": "pag. 207v",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Grzegorz Jazdzyk (Uczciwy, protestant / pozwany); Kazimierzowa Ćwiekowa (Uczciwa, reprotestantka / aktorka); "
            "Kazimierz Ćwiek (Uczciwy, aktor)"
        ),
        "kategoria": "Protestacja, reprotestacja i dekret Jazdzyka z Kazimierzem i Kazimierzową Ćwiekami",
        "opis_sprawy": (
            "1) Feria Secunda ante Festum S. Mariae Magdalenae [20 VII] 1744: Protestacja Uczciwego Grzegorza Jazdzyka przeciw Uczciwej Kazimierzowej Ćwiekowej o uderzenie pięścią w twarz aż krew z nosa poszła i targanie za czuprynę. "
            "2) Reprotestacja Uczciwej Kazimierzowej Ćwiekowej przeciw Grzegorzowi Jazdzykowi o pobicie żelaznymi widłami (prezentacja krwi na koszuli i fartuchu). "
            "3) Feria Sexta ante Festum S. Jacobi [24 VII] 1744: Dekret Uczciwych Kazimierza Ćwieki z małżonką przeciw Uczciwemu Grzegorzowi Jazdzykowi o pobicie (winne obie strony: pozwany ma dać aktorce 1 grzywnę i sądowi 1 grzywnę oraz siedzieć w więzieniu, a po wyjściu oboje mają się przeprosić)."
        ),
        "kwoty_i_podatki": "1 grzywna (aktorkce) + 1 grzywna (sądowi)",
        "transkrypcja": (
            "207v\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda ante Festum Sanctae Mariae Magdalenae proxima Anno Dni 1744.\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwy Grzegorz Jazdzyk solennie się protestował przeciw Uczciwey Kazimierzowey Ćwiekowey która protestanta uderzyła pięścią w twarz aż mu z nosa krew szła y za czuprynę targała.\n"
            "Sub eodem Actu\n"
            "Przed tymże Urzędem osobiście stanąwszy Uczciwa Kazimierzowa Ćwiekowa reprotestowała się przeciw Uczciwemu Grzegorzowi Jazdzykowi która takowe pokazała razy: naprzód przyszła rozczepiona z nosa krew prezentowała, na prawym ramieniu raz do kości pręgi, na ręce lewey raz krwią zaszły, na boku lewym razów trzy krwią zaszłych które razy pozadawał pomieniony Grzegorz Jazdzyk zdyb z żelaznemi widłami, krew prezentowała na koszuli y na fartuchu.\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Sexta ante Festum Sancti Jacobi Apostoli pta Anno Dni 1744.\n"
            "W sprawie y Akcyi między Uczciwym Kazimierzem Ćwieką y małżonką iego aktorami a pozwanym Uczciwym Grzegorzem Jazdzykiem oto ratione pobicia aktorki... Sąd... nakazuie ażeby pozwany dał aktorce grzywnę iednę y sądowi drugą grzywnę... Sąd oboie winnemi czyni zaczem oboie maią iść na więzienie dobrowolnie..."
        ),
        "link_swa": LINK_SWA,
    },
    {
        "nr_skanu": "425",
        "pagina": "pag. 208",
        "data_rok": "1744",
        "osoby_i_podmioty": (
            "Marcin Morel (Uczciwy, protestant / instancja); Adamowa Pefsoniakowa (Sławetna, pozwana); Małżonka Marcina Morela; "
            "Wojciech Potokowicz (Sławetny, Cechmistrz kunsztu szewskiego, protestant); Bracia wszyscy Cechu Szewskiego (protestanci); "
            "Sebastian Kozak (Uczciwy, przedmieszczanin kraśnicki, pozwany); "
            "Maciejowa Latoszowiczowa (Sławetna, 1mus Testis); Bartłomiej Rzadkowski (Uczciwy, 1mus Testis)"
        ),
        "kategoria": "Protestacja Morela vs Pefsoniakowa / Wielka protestacja Cechu Szewskiego przeciw Kozakowi",
        "opis_sprawy": (
            "1) Feria Secunda post Festum S. Annae [27 VII] 1744: Protestacja Uczciwego Marcina Morela przeciw Sławetnej Adamowej Pefsoniakowej o publiczne zniewagi na Rynku („ty psu bracie”, „ty psubko”). "
            "2) Protestacja Sławetnego Wojciecha Potokowicza Cechmistrza kunsztu szewskiego ze wszystkimi braćmi cechu przeciw Uczciwemu Sebastianowi Kozakowi przedmieszczaninowi kraśnickiemu o zniewagę całego cechu w domu cechmistrza („że szewcy wszyscy złodzieje, cygańscy synowie, kanalije, szelmy, podczas jarmarku wypędzimy ich pałkami za miasto”). "
            "3) Feria Quarta post Festum S. Annae [29 VII] 1744: Inkwizycja na instancję Marcina Morela (1mus Sławetna Maciejowa Latoszowiczowa o kłótni dwóch kobiet na Rynku) oraz początek inkwizycji cechmistrzów i braci cechu szewskiego (1mus Uczciwy Bartłomiej Rzadkowski słyszał obelgi Sebastiana Kozaka)."
        ),
        "kwoty_i_podatki": "brak",
        "transkrypcja": (
            "208\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Secunda post Festum Sanctae Annae pta Anno Dni 1744.\n"
            "Przed tymże Urzędem personaliter stanąwszy Uczciwy Marcin Morel solennie się z wielkim żalem protestował przeciw Sławetney Adamowey Pefsoniakowey która zapomniawszy boiaźni Bożey y miłości bliźniego protestanta y małżonkę iego publice na Rynku słowy nieuczciwemi zbeształa mówiąc: ty psu bracie y małżonce iego ty psubko zastorawa...\n"
            "Sub eodem Actu\n"
            "Przed tenże Urząd osobiście stanąwszy Sławetny Woyciech Potokowicz Cechmistrz kunsztu szewskiego ze wszystkiemi bracią cechu tegoż którzy solennie się protestowali przeciw Uczciwemu Sebastyanowi Kozakowi Przedmieszczaninowi Kraśnickiemu iż ciż protestanci słyszeli z pewnych wiary godnych ludzi którzy donieśli protestantom iako mówił pomieniony Sebastyan Kozak przed temiż ludźmi... u Pana Cechmistrza w domu iego że szewcy wszyscy złodzieie, cygańscy synowie, kanalije, szelmy, podczas iarmarku wypędzimy ich pałkami za miasto, na co protestanci maią trzech świadków...\n"
            "Actum Crasnicij Coram Officio Advocatiali et Scabinali Jurato Crasnicensi Feria Quarta post Festum Sanctae Annae pta Anno Dni 1744.\n"
            "Na instancyą Uczciwego Marcina Morela wysłuchana iest inkwizycya:\n"
            "1mus Testis Sławetna Macieiowa Latoszowiczowa zeznała że przyszła Adamowa Pefsoniakowa na Rynek do Marcinowey Morelowey... y z tego poczęły się wadzić iedna drugiey odmawiała tyś taka y tyś sama taka.\n"
            "Sub eodem Actu\n"
            "Inkwizycya na instancyą Cechmistrzów y braci cechu szewskiego:\n"
            "1mus Testis Uczciwy Bartłomiey Rzadkowski zeznał żem przyszedł do stróżkiego starego tom słyszał od Sebastyana Kozaka..."
        ),
        "link_swa": LINK_SWA,
    },
]

merged = part16 + records_part17
out_path = "/home/ubuntu/workspace/Gen/main_data_j31_part17.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(merged, f, ensure_ascii=False, indent=2)

print(f"Zapisano {out_path}: {len(merged)} rekordów (skany 1-{len(merged)}).")
