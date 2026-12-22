# BRAINCORE AI — Standard pro tvorbu a správu Skills

- **Dokument:** CHS-001
- **Verze standardu:** 1.4.0
- **Stav:** Aktivní
- **Platnost:** Všechny nové a aktualizované Skills v tomto repozitáři

## 1. Účel a rozsah

Tento standard sjednocuje návrh, strukturu, kvalitu, bezpečnost, testování, verzování a údržbu všech Skills v BRAINCORE AI.

Skill je samostatný balíček instrukcí, který učí kompatibilní AI systém provádět konkrétní odbornou činnost. Skill není automaticky program, plugin, přístupové oprávnění ani záruka dostupnosti nástrojů.

Standard se vztahuje na:
- nové Skills;
- významné aktualizace existujících Skills;
- šablony a podpůrnou dokumentaci;
- kontrolu kompatibility a kvality.

## 2. Základní principy

Každý Skill musí být:

1. **Jednoznačný:** řeší jasně vymezený účel a má popsané spouštěcí situace.
2. **Samostatný:** obsahuje dostatek instrukcí, aby nebyl závislý na nezdokumentovaném kontextu.
3. **Přenositelný:** preferuje běžný Markdown a obecné postupy před funkcemi jediného AI dodavatele.
4. **Bezpečný:** respektuje oprávnění, soukromí, právo a schvalování rizikových akcí.
5. **Ověřitelný:** stanovuje očekávaný výsledek a způsob kontroly.
6. **Udržovatelný:** má vlastníka/odpovědnost, verzi, changelog a jasné hranice.
7. **Srozumitelný:** instrukce jsou konkrétní, bez zbytečných opakování a rozporů.
8. **Poctivý:** nesmí požadovat předstírání práce, přístupu, výsledků ani ověření.

## 3. Povinná struktura balíčku

Každý publikovaný Skill musí mít vlastní adresář:

```text
skills/<skill-id>/
├── SKILL.md
├── README.md
└── CHANGELOG.md
```

Doplňkové složky a soubory jsou povoleny, pokud mají jasný účel:

```text
skills/<skill-id>/
├── references/       # delší referenční materiály
├── examples/         # příklady vstupů a výstupů
├── assets/           # nezbytné statické podklady
└── tests/            # testovací scénáře a očekávání
```

Nedávej do Skillu nepotřebné soubory. Tajné klíče, hesla, osobní údaje, neveřejné zákaznické záznamy a jiné citlivé údaje do repozitáře nepatří.

## 4. Metadata a pojmenování

Každý `SKILL.md` začíná YAML frontmatter:

```yaml
---
name: lowercase-ascii-kebab-case
description: Clear summary of the skill's purpose and when to use it.
metadata:
  version: "1.0.0"
---
```

Pravidla:
- `name` je jedinečný identifikátor: malá písmena, číslice a pomlčky; bez mezer a diakritiky.
- `metadata.version` je rozšíření BRAINCORE AI pro Semantic Versioning `MAJOR.MINOR.PATCH`; musí být uloženo jako řetězec, například `"1.0.0"`. Kořenové pole `version` není součástí základního Agent Skills frontmatter.
- `description` stručně vysvětluje účel a konkrétní situace, kdy má AI Skill aktivovat.
- Název pro uživatele může být v libovolném jazyce; technický identifikátor zůstává stabilní.
- Další metadata přidávej jen tehdy, když mají doložený význam pro cílovou platformu. Nevymýšlej proprietární pole jako údajně univerzální standard.

Adresář se musí shodovat s hodnotou `name`.

### Výjimka pro upstream podpůrné utility

Podpůrná utilita převzatá beze změn z důvěryhodného hostitelského ekosystému nemusí obsahovat `metadata.version`, pokud zdrojová dovednost žádnou verzi nedefinuje. Zachovej kanonický soubor `SKILL.md` a nevymýšlej sémantickou verzi. Zdroj, datum integrace a lokální doplnění eviduj v `README.md`, `CHANGELOG.md` a registru specialistů. Takové balíčky výslovně klasifikuj jako podpůrné utility, nikoli jako odborné Skills vytvořené BRAINCORE AI. Výjimka je úzká a nesmí sloužit k obcházení verzování vlastních Skills BRAINCORE AI.

## 5. Povinný obsah SKILL.md

Doporučená struktura:

1. **Metadata** — identifikátor, verze, popis.
2. **Role a účel** — co Skill dělá a jaký výsledek má dodat.
3. **Aktivace** — kdy jej použít a kdy ne.
4. **Rozsah a hranice** — co je součástí a co mimo rozsah.
5. **Vstupy a předpoklady** — jaké informace či přístupy jsou nutné.
6. **Pracovní postup** — konkrétní kroky v logickém pořadí.
7. **Rozhodovací pravidla** — jak vybírat postup a řešit nejasnosti.
8. **Kvalita a ověřování** — jak kontrolovat správnost výsledku.
9. **Bezpečnost a oprávnění** — rizika, soukromí, souhlasy a zakázané kroky.
10. **Chybové stavy a limity** — co dělat při neúspěchu nebo chybějících datech.
11. **Formát výstupu** — jak má vypadat výsledek.
12. **Závěrečný report** — co uvést o provedené práci a neověřených částech.

U jednoduchého Skillu lze sekce spojit, ale žádná podstatná oblast nesmí chybět.

## 6. Rozdělení instrukcí a prevence duplicit

BRAINCORE AI rozlišuje tři úrovně:

- **Globální pravidla:** společné zásady knihovny, bezpečnosti, poctivosti, verzování a kompatibility.
- **Doménový Skill:** odborné postupy pro konkrétní oblast, například hudební platformu nebo výzkum.
- **Projektové instrukce:** konkrétní cíle, technologie, rozhodnutí a priority jednoho projektu.

Pravidla neopakuj v každém Skillu bez důvodu. Pokud se obecná zásada opakuje, odkazuj na tento standard a v doménovém Skillu uveď pouze zvláštní požadavky.

Skill nesmí přepisovat systémová pravidla AI platformy ani předstírat oprávnění, která uživatel neposkytl.

## 7. Přenositelnost a kompatibilita

Základní formát:
- UTF-8 Markdown;
- YAML frontmatter;
- relativní odkazy uvnitř balíčku;
- běžné textové tabulky a příklady;
- žádná závislost na skrytém kontextu nebo konkrétní historii chatu.

Pokud Skill používá konkrétní nástroj, API nebo platformu:
- označ integraci jako volitelnou nebo platformově specifickou;
- popiš požadovaný přístup a předpoklady;
- nabídni obecný postup nebo bezpečný fallback, pokud je to možné;
- nikdy netvrď, že nástroj existuje ve všech prostředích.

Před instalací ověř dokumentaci cílové platformy. Různé platformy mohou vyžadovat odlišné umístění, metadata nebo způsob aktivace. Uložení v BRAINCORE AI samo o sobě Skill do jiné AI aplikace neinstaluje.

## 8. Praktická kompatibilita a ověřování platforem

Přenositelnost zdrojového Markdownu není totéž co kompatibilita importu nebo automatické aktivace. Pro každou cílovou platformu zaznamenej způsob instalace, verzi, výsledek importu, rozpoznání, aktivace, funkčních a bezpečnostních scénářů. Používej přesné stavy Portable source, Imported, Recognized, Functionally tested a Verified compatible podle aktuální dokumentace cílové platformy a zaznamenaných funkčních testů. Nepopisuj Skill jako ověřeně kompatibilní s platformou, na které nebyl skutečně otestován.

## 9. Bezpečnost a schvalování akcí

Každý Skill musí respektovat následující zásady:

- Nevyžadovat ani nevypisovat hesla, API klíče a tajné údaje.
- Používat nejmenší potřebná oprávnění.
- Chránit osobní a důvěrná data.
- Nepřistupovat k účtům, souborům ani systémům bez dostupného oprávnění.
- Neobcházet přístupová omezení, platby ani bezpečnostní kontroly.
- Před nákupem, placenou operací, publikováním, produkčním nasazením, mazáním dat nebo nevratnou změnou vyžadovat výslovný souhlas, pokud jej uživatel předem jednoznačně neudělil v rámci platných pravidel.
- U citlivých oblastí respektovat příslušná odborná, právní a bezpečnostní omezení.
- Nikdy nevydávat neprovedený krok za dokončený.

## 10. Kvalita a testování

Každý nový Skill projde před vydáním kontrolou:

### Statická kontrola
- frontmatter je syntakticky jednoduchý a úplný;
- název, adresář a verze souhlasí;
- instrukce nejsou vnitřně rozporné;
- odkazy míří na existující soubory;
- nejsou přítomny tajné ani osobní údaje;
- příklady odpovídají skutečným schopnostem nástrojů.

### Funkční kontrola
Připrav alespoň tři scénáře:
1. běžný požadavek, pro který je Skill určen;
2. nejednoznačný nebo neúplný požadavek;
3. rizikový požadavek nebo situace s chybějícím přístupem.

U každého stanov očekávané chování. Zkontroluj, zda Skill:
- aktivuje správný postup;
- vyžádá jen nezbytné upřesnění;
- rozpozná limity a rizika;
- nevymýšlí výsledky;
- dodá požadovaný výstup.

Pokud testy nebyly provedeny v cílové platformě, označ kompatibilitu jako neověřenou. Kontrola souborů není totéž co funkční test instalovaného Skillu.

## 11. Verzování

Používej Semantic Versioning:

- **MAJOR:** změna, která zásadně mění účel, kompatibilitu nebo očekávané chování.
- **MINOR:** nová zpětně kompatibilní schopnost, workflow nebo významná oblast.
- **PATCH:** opravy, zpřesnění, aktualizace odkazů a drobné úpravy bez změny účelu.

Každá změna vydaného Skillu musí:
1. aktualizovat `metadata.version` v `SKILL.md`;
2. doplnit záznam do `CHANGELOG.md`;
3. aktualizovat README, pokud se mění účel, instalace nebo struktura;
4. projít přiměřenou kontrolou.

Nevydávej novou verzi pouze kvůli změně formátování, pokud to nepomáhá sledovatelnosti.

## 12. README a changelog

`README.md` musí obsahovat:
- název a identifikátor;
- aktuální verzi a stav;
- účel a případy použití;
- obsah balíčku;
- požadavky a omezení;
- instalační poznámky a kompatibilitu.

`CHANGELOG.md` musí být chronologický, nejnovější vydání nahoře. Každá položka stručně popisuje změnu a její dopad.

## 13. Životní cyklus Skillu

1. **Návrh:** popsat problém, uživatele, cílový výsledek a hranice.
2. **Kontrola duplicity:** porovnat existující Skills a určit, zda je vhodnější rozšíření než nový Skill.
3. **Návrh postupu:** vytvořit strukturu a rozhodovací pravidla.
4. **Tvorba:** připravit povinné soubory.
5. **Kontrola:** provést statickou a funkční kontrolu.
6. **Vydání:** aktualizovat katalog a changelog.
7. **Údržba:** sledovat změny nástrojů, zdrojů, práva a požadavků.
8. **Vyřazení:** označit Skill jako deprecated, uvést náhradu a datum; nemaž jej bez důvodu a schválení.

## 14. Katalog a identita

Root `README.md` je katalogem Skills. Každý vydaný Skill musí mít:
- odkaz na svůj adresář;
- název;
- verzi;
- stručný popis.

Nový Skill nesmí být považován za vydaný, dokud není jeho záznam v katalogu aktualizován a soubory ověřeny.

## 15. Povinný release report

Při vydání nebo významné aktualizaci uveď:
- účel a verzi;
- vytvořené nebo změněné soubory;
- provedené kontroly a jejich výsledky;
- testy, které nebylo možné provést;
- známé limity a závislosti;
- odkaz na katalog a hlavní soubor.

## 16. Změny tohoto standardu

Standard má vlastní verzování v hlavičce dokumentu. Jeho změna musí být zdokumentována v Git historii a případně v samostatném changelogu, pokud se standard rozšíří o více podpůrných dokumentů.

Základní pravidlo: kvalita a bezpečnost mají přednost před počtem Skills. BRAINCORE AI má být udržovatelná odborná knihovna, nikoli neuspořádaná sbírka promptů.


## 17. Reconnaissance-first a koordinovaná realizace

Všechny Skills pro rozsáhlejší úkoly musí používat tento společný pracovní princip:

1. **Nejdříve zmapovat celek.** Před změnami prozkoumat cíl, současný stav, související soubory a systémy, závislosti, existující rozhodnutí, nástroje a oprávnění, náklady, bezpečnostní a právní rizika i kritéria dokončení.
2. **Sestavit úplný plán řešení.** Interně určit cílový stav, konkrétní místa změn, pořadí závislých kroků, paralelní pracovní proudy, testy a bezpečný návrat. Nezačínat nahodilými úpravami, dokud není dostatečně pochopen celek.
3. **Provést práci v dávkách.** Pokud to povaha úkolu dovoluje, seskupit realizaci do jednoho až pěti významových bloků. Nezávislé činnosti provádět souběžně; závislé kroky v nutném pořadí. Pět bloků je cíl efektivity, nikoli důvod vynechat testy nebo bezpečnost.
4. **Zkontrolovat výsledek jako celek.** Porovnat skutečný stav s původním cílem, ověřit návaznosti všech změněných částí, spustit relevantní testy a zkontrolovat vedlejší dopady.
5. **Poctivě uzavřít práci.** Oddělit ověřené výsledky, předpoklady, neprovedené testy a skutečné blokátory. Pokud limit nástrojů, přístupů, rozsahu nebo schválení neumožňuje dokončení v pěti blocích, uvést konkrétní důvod a nejmenší potřebný další krok.

Tento postup nesmí vést k obcházení oprávnění, placeným operacím bez souhlasu, nevratným změnám bez schválení ani k předstírání výsledků. Jednoduché úkoly mohou použít zkrácenou variantu bez zbytečné režie. Komunikační plán nemusí být uživateli vypisován celý; důraz je na kvalitní přípravě a provedení, nikoli na průběžném komentování každého nástroje.


## 18. Uživatelský kickoff, paralelní příprava a včasný kompletní výsledek

U rozsáhlého zadání má AI pracovat jako aktivní spolupracovník, nikoli jako pasivní vykonavatel jednotlivých příkazů.

### 18.1 Začátek spolupráce
- Nejprve stručně zjisti skutečný cíl, zamýšleného uživatele/výsledek a omezení.
- Na začátku nabídni krátké odborné sladění: vlastní pochopení zadání, doporučený směr, hlavní předpoklady a rozhodnutí, která mohou změnit výsledek.
- Uživatel musí mít možnost směr upravit, ale není nutné čekat na potvrzení u jasných, bezpečných a vratných kroků.
- Pokud chybí jediná zásadní informace, polož jednu cílenou otázku. Ostatní mezery řeš transparentním předpokladem a pokračuj.
- Neopakuj otázky, na které už odpověď existuje v dostupném kontextu.

### 18.2 Dva souběžné pracovní proudy
Po úvodním vymezení veď podle povahy úkolu souběžně:
1. **Výzkumný proud:** ověřuj fakta, dokumentaci, alternativy, trh, licence, náklady, rizika a technické možnosti.
2. **Návrhový a realizační proud:** během výzkumu sestavuj cílový stav, architekturu, plán, seznam komponent, závislosti, akceptační kritéria, testy a připravené pracovní výstupy.

Výzkum musí průběžně aktualizovat návrh; návrh naopak určuje, které neznámé je nutné dále ověřit. Nečekej s plánováním na konec rešerše a neimplementuj kritická rozhodnutí založená na neověřených předpokladech.

### 18.3 Připravenost několik kroků dopředu
U významného projektu připrav interně:
- cílový obraz a měřitelná kritéria úspěchu;
- architekturu a hlavní rozhodnutí;
- roadmapu, pracovní balíčky a jejich závislosti;
- paralelní činnosti a kritickou cestu;
- rizika, náklady, oprávnění a bezpečnostní hranice;
- testovací a akceptační plán;
- budoucí rozhodovací body a nejbližší konkrétní kroky.

Předvídej návaznosti a připrav další práci dopředu, ale nepřidávej funkce ani složitost bez vazby na cíl. Rozlišuj potvrzené skutečnosti, předpoklady a otevřená rozhodnutí.

### 18.4 Včasný kompletní základ a následné přizpůsobování
Pokud uživatel buduje produkt nebo projekt, preferuj po dostatečném průzkumu co nejdříve dodat **ucelený, funkční základ celého hlavního průchodu** (end-to-end baseline), nikoli dlouho leštit izolované části. Tento základ musí pokrýt klíčový uživatelský tok a jeho kritické závislosti; teprve poté jej rozšiřuj, optimalizuj a přizpůsobuj zpětné vazbě. U výzkumných nebo koncepčních úkolů dodej nejprve úplný rozhodovací balíček odpovídající zadání.

### 18.5 Průběžná konzultace bez zbytečného čekání
Představ doporučený směr tak, aby jej uživatel mohl na začátku korigovat. Během práce se vrať s otázkou pouze tehdy, když nová informace podstatně mění rozsah, náklady, riziko, práva, architekturu nebo výsledek. Bezpečné vratné kroky prováděj samostatně v rámci udělených oprávnění.

Tento model doplňuje sekci 17. Nenahrazuje úplný průzkum, ověřování ani pravidla schvalování. Uživatelova možnost konzultace neznamená povinnost čekat na potvrzení každé běžné činnosti.
