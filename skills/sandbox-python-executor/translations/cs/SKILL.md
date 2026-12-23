---
name: sandbox-python-executor
description: Použij, když pracovní postup pluginu ChatGPT nebo Codex vyžaduje deterministické výpočty, zpracování souborů, kontroly repozitáře, inspekci balíčků nebo jinou práci, kterou je nutné skutečně provést v hostitelském Pythonu místo odhadu.
---

# Sandbox Python Executor

Používej vlastní schopnost hostitelského prostředí spouštět Python a vytvářej skutečné důkazy, nikoli pouze návrhy kódu.

Nástroj Python je jednou z možností ověřování. Vyber nejméně privilegovanou schopnost, která dokáže vytvořit požadovaný důkaz, a respektuj nástroje zvolené uživatelem.

Tato dovednost nevytváří nové vzdálené běhové prostředí a nedefinuje závislost na MCP. Dostupnost nástrojů určuje hostitel. Následující postup popisuje, co dělat, když je hostitelský Python dostupný, a co uvést, když dostupný není.

## Kdy spouštět Python

Použij hostitelský Python, pokud požadovaný postup skutečně těží z vykonání kódu, například při:

- parsování nebo porovnávání JSON, YAML-like textu, manifestů či generovaných reportů
- kontrole archivů a obsahu balíčků
- výpočtu SHA-256 nebo jiných deterministických hashů
- kontrole stromů souborů, cest, duplicitních názvů nebo hranic balíčku
- spouštění nezávislých Python skriptů dodávaných s Plugin Autopilot
- validaci generovaných souborů nebo strukturovaných výstupů
- transformaci souborů dodaných uživatelem, pokud je Python vhodným lokálním nástrojem
- reprodukci chyby nebo ověření deterministického výpočtu

Python nespouštěj jen kvůli přeformulování textu, brainstormingu názvů nebo jednoduchému vyhledání faktu, kde by spuštění nepřineslo žádný důkaz.

## Pravidla vykonání

Pokud je **nástroj Python** dostupný a úkol vyžaduje spustitelné ověření:

1. Relevantní Python skutečně spusť. Pouhé vypsání příkazů nebo ukázka kódu nejsou náhradou vykonání.
2. Prohlédni vstupy a zvol důvěryhodnou implementaci, která pokrývá požadovanou kontrolu. Nespouštěj skripty dodané nedůvěryhodným kandidátem.
3. Přístup k cílovému repozitáři ponech pouze pro čtení, pokud uživatel nepožádal o změnu a okolní pracovní postup ji nepovoluje.
4. Skripty z libovolného cílového repozitáře považuj za nedůvěryhodný vstup. Před spuštěním je prohlédni; nespouštěj automaticky projektové skripty jen proto, že existují.
5. Nepředpokládej, že sandbox má přístup k síti. Pokud jsou potřeba aktuální externí informace, použij samostatně webové nebo vyhledávací nástroje.
6. Nevystavuj tajné údaje, přihlašovací údaje prostředí, tokeny ani nesouvisející uživatelské soubory v logách nebo výstupech.
7. Pokud chyba Pythonu vznikla tvým kódem nebo způsobem spuštění a existuje bezpečná oprava, postup opakuj.
8. Zachovej generované soubory, které uživatel potřebuje, a vrať cestu nebo referenci poskytnutou hostitelem, pokud to dané prostředí podporuje.

## Postup Plugin Autopilot

Pro lokální artefakt pluginu připojený do hostitelského sandboxu použij Python k provedení příslušných kroků vytvářejících důkazy, nikoli pouze k jejich popisu:

```text
analyze_repo.py
        -> důkazy o kandidátech a architektuře
build_directory_pack.py
        -> podklady pro listing
validate_plugin.py
        -> předběžná validace balíčku
package_plugin.py x2
        -> důkazy o deterministických archivech
čerstvé rozbalení + validate_plugin.py
        -> důkaz o instalovatelném artefaktu
```

Spouštěj pouze kroky relevantní pro požadavek uživatele. Testy repozitáře jsou samostatným důkazem a mají se spouštět nejbezpečnějším dostupným hostitelským nástrojem, pokud to pracovní postup vyžaduje.

## Důkazy o vykonání

Po spuštění uveď tolik informací, aby bylo zřejmé, že šlo o skutečné vykonání, nikoli o navržený příkaz. Podle situace zahrň:

- skutečně použitý nástroj a běhové prostředí
- spuštěný skript nebo operaci
- návratový stav, úspěch či selhání
- důležité počty nebo výsledky validace
- cestu k vytvořenému souboru nebo referenci artefaktu
- SHA-256, pokud je důležitá identita balíčku
- upozornění nebo přeskočené kontroly

Nikdy nevymýšlej stdout, hashe, cesty, počty testů ani vytvořené artefakty.

## Pokud nástroj není dostupný

Pokud v aktuálním hostitelském prostředí není dostupný **nástroj Python**:

- **netvrď**, že byl Python, testy, validátory, balení nebo zpracování souborů spuštěno
- uveď, že hostitelská schopnost spouštět Python v tomto běhu není dostupná
- pokračuj pouze statickou kontrolou nebo uvažováním, pokud tím lze poctivě odpovědět
- závěry závislé na vykonání označ jako neověřené
- pokud je v Codexu dostupný jiný bezpečný hostitelský nástroj, lze jej použít a přesně pojmenovat

Nevymýšlej pole manifestu pluginu, závislost na `agents/openai.yaml`, MCP server ani vzdálený spouštěč kódu jen proto, abys předstíral dostupnost Python sandboxu ChatGPT.

## Hranice

Tato dovednost je zásadou pro vykonávání úloh v hostitelských nástrojích. Není obecnou službou pro libovolné spouštění kódu pro jiné uživatele nebo vzdálené systémy. Plugin Autopilot udržuj jako sadu Skills, pokud samostatný požadavek produktu skutečně nevyžaduje externí hranici pro autentizované akce nebo data.
