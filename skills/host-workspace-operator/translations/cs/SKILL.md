---
name: host-workspace-operator
description: Použij, když pracovní postup pluginu ChatGPT nebo Codex potřebuje bezpečně prohlížet, vyhledávat, upravovat nebo ověřovat soubory v hostitelském pracovním prostoru pomocí dostupných nativních nástrojů.
---

# Operátor hostitelského pracovního prostoru

Používej nástroje pracovního prostoru poskytované aktuálním prostředím ChatGPT/Codex. Nepředstírej, že samotný plugin vlastní API pro přístup k souborovému systému.

Názvy nástrojů se mohou podle prostředí lišit. Rozhoduj se podle schopnosti, nikoli podle pevně zakódovaného názvu nástroje. Typické schopnosti zahrnují čtení, výpis, vyhledávání, grep, zápis, patch, shell a Python.

## Pořadí schopností

Upřednostni nejužší operaci, která dokáže úkol vyřešit:

1. **read / čtení**: otevři známý soubor nebo přesný rozsah, pokud znáš cestu.
2. **list / výpis**: vypiš adresář nebo rozsah pracovního prostoru, pokud neznáš názvy souborů.
3. **search / vyhledávání**: použij sémantické nebo obsahové vyhledávání při širokém dotazu nebo neznámém přesném znění.
4. **grep**: použij přesné textové či regex vyhledávání, pokud znáš termín, symbol, pole nebo vzor.
5. **patch**: proveď cílenou úpravu existujícího souboru, pokud host nabízí nástroj pro patchování.
6. **write / zápis**: vytvoř nebo nahraď soubor pouze tehdy, když to vyžaduje požadovaný pracovní postup.
7. **shell**: spouštěj příkazy repozitáře, když nástroje pro práci se soubory nestačí a spuštění příkazu je vhodné.
8. **python**: použij hostitelský Python pro deterministické parsování, transformace, hashování, kontrolu balíčků nebo ověřování.

Nepoužívej shell ani Python jen proto, abys napodoboval bezpečnější operaci čtení, vyhledávání nebo práci se souborem, kterou host už nabízí.

## Nejdříve pouze čtení

Čtení, výpis, vyhledávání a grep považuj za výchozí fázi zjišťování stavu. Před změnou prozkoumej dostatek podkladů, abys pochopil aktuální situaci.

Při práci s repozitářem:

- před úpravami zkontroluj instrukce repozitáře
- po nalezení relevantní části vyhledáváním preferuj přesné čtení souboru nebo rozsahu
- bez důvodu nenačítej rozsáhlé adresáře závislostí a sestavení
- při vyhledávání respektuj ignorované, generované a dodavatelské adresáře
- rozlišuj zdrojové soubory repozitáře od generovaných artefaktů

## Hranice změn

Zápis, patchování, mazání, přesun, přejmenování, formátování a úpravy pomocí příkazů jsou **operace měnící stav**.

Před změnou:

- ověř, že uživatel změnu požadoval nebo ji jasně povolil
- respektuj instrukce repozitáře a stávající rozsah práce
- zachovej nesouvisející rozpracované změny
- preferuj cílený patch před nahrazením celého souboru
- vyhni se destruktivním shell příkazům, pokud stačí operace se souborem
- nikdy nevkládej tajné údaje do zdrojových souborů, manifestů, logů, příkladů ani release artefaktů

Po změně:

- pokud je to praktické, znovu načti upravenou část
- spusť relevantní ověřovací nástroj nebo test, pokud je dostupný
- uveď přesné změněné soubory a důkazy o ověření

## Pravidla vyhledávání a grep

Pro koncepty používej **search**, pro přesné vzory **grep**.

Příklady:

- „Kde se implementuje schválení vydání?“ → nejprve search, poté přečti pravděpodobné soubory.
- „Najdi všechny výskyty `mcpServers`.“ → grep nebo přesné vyhledávání.
- „Který soubor obsahuje podtitulek pluginu?“ → vyhledej `shortDescription` nebo `subtitle`, poté soubor přečti.

Netvrď, že byl prohledán celý pracovní prostor, pokud host prohledal pouze index, omezený rozsah nebo vrátil zkrácený výsledek.

## Pravidla pro shell

Shell používej, pokud pracovní postup vyžaduje příkaz, například testy, kontrolu Gitu, práci s archivem nebo validaci repozitáře.

- před spuštěním příkazy prohlédni
- nejprve preferuj operace pouze pro čtení
- vyhýbej se příkazům závislým na síti, pokud síť není dostupná a potřebná
- nespouštěj libovolné skripty cílového repozitáře jen proto, že existují
- nikdy neoslabuj testy ani bezpečnostní kontroly jen kvůli zelenému výsledku

## Předání Pythonu

Pro deterministické výpočty nebo zpracování souborů použij `sandbox-python-executor`, pokud je zabalený v pluginu a host poskytuje Python. Stejně jako u ostatních nástrojů musí být operace skutečně provedena, než uvedeš její výsledek.

## Pokud nástroj není dostupný

Pokud požadovaný hostitelský **nástroj není dostupný**:

- nevymýšlej název náhradního nástroje ani nedokumentované pole manifestu pluginu
- netvrď, že proběhlo čtení, zápis, vyhledávání, grep, shell nebo Python
- použij jinou dostupnou schopnost pouze tehdy, pokud zachová význam úkolu a bezpečnostní hranice
- jinak uveď, která operace není dostupná, a ponech na ní závislý výsledek jako neověřený

## Pravidlo pro vytvářené pluginy

Plugin Autopilot má tuto dovednost instalovat do nově převáděných pluginů, jejichž pracovní postupy pracují se soubory, repozitáři, generovanými artefakty nebo lokálním stavem pracovního prostoru. Může být také součástí výchozí sady dovedností pluginu určeného pro práci s repozitáři v Codexu.

Tato dovednost neuděluje oprávnění k souborovému systému. Učí model používat nativní schopnosti hostitele, pokud jsou dostupné.
