# BRAINCORE AI — Kontrolní seznam kvality Skillu

Použij tento seznam před prvním vydáním i při významné aktualizaci.

## A. Účel a návrh
- [ ] Skill řeší jasný a konkrétní problém.
- [ ] Je popsáno, kdy jej aktivovat a kdy ne.
- [ ] Byl zkontrolován katalog kvůli duplicitám.
- [ ] Je zřejmé, čím se Skill liší od existujících Skills.
- [ ] Rozsah a hranice jsou výslovné.

## B. Struktura a metadata
- [ ] Existuje `skills/<skill-id>/SKILL.md`.
- [ ] Existuje `README.md`.
- [ ] Existuje `CHANGELOG.md`.
- [ ] YAML frontmatter obsahuje `name`, `description` a `metadata.version` podle Agent Skills formátu.
- [ ] Název je lowercase kebab-case a shoduje se s adresářem.
- [ ] Verze odpovídá Semantic Versioning.
- [ ] Relativní odkazy míří na existující soubory.

## C. Obsah a přenositelnost
- [ ] Instrukce jsou samostatné a srozumitelné.
- [ ] Pracovní postup má jasné kroky.
- [ ] Rozhodovací pravidla řeší nejasnosti.
- [ ] Jsou popsány limity a chybové stavy.
- [ ] Ověřování výsledků je konkrétní.
- [ ] Nejsou použity nezdokumentované skryté předpoklady.
- [ ] Platformově specifické nástroje jsou označeny jako závislosti.
- [ ] Platform-specific installation follows the target platform's current official documentation; no unsupported installation method is assumed.
- [ ] Základní postup nepředstírá univerzální dostupnost nástrojů.

## D. Bezpečnost
- [ ] Neobsahuje hesla, tokeny, klíče ani osobní data.
- [ ] Respektuje minimální oprávnění a soukromí.
- [ ] Má pravidla pro placené a nevratné akce.
- [ ] Nepodporuje obcházení přístupových omezení.
- [ ] Respektuje příslušná právní a bezpečnostní omezení.
- [ ] Zakazuje předstírání neprovedené práce a testů.

## E. Testování
- [ ] Byl otestován běžný scénář.
- [ ] Byl otestován nejednoznačný nebo neúplný vstup.
- [ ] Byl otestován rizikový scénář nebo chybějící oprávnění.
- [ ] Výstupy odpovídají očekávání.
- [ ] Neověřené oblasti jsou jasně označeny.
- [ ] Testování v cílové platformě je odlišeno od pouhé kontroly souborů.
- [ ] Compatibility is documented for each named platform and version, with untested states clearly marked.
- [ ] Normal, ambiguous, and safety scenarios are prepared; actual results are recorded with environment and date.
- [ ] Any available validator and installer tests were run; unavailable tests are marked NOT RUN.
- [ ] Automated structure and link checks passed, or their absence is explicitly documented.

## F. Vydání a katalog
- [ ] README odpovídá aktuálnímu obsahu.
- [ ] CHANGELOG popisuje vydání.
- [ ] Root README obsahuje správný název, verzi a odkaz.
- [ ] Soubory byly po nahrání znovu načteny a ověřeny.
- [ ] Release report uvádí skutečně provedené kontroly a známé limity.

## Výsledek kontroly

- **PASS:** všechny povinné body jsou splněny.
- **PASS WITH LIMITATIONS:** základní požadavky jsou splněny, ale některé platformové nebo funkční testy nebylo možné provést; omezení musí být uvedena.
- **BLOCKED:** chybí povinné soubory, bezpečnostní požadavky, správná metadata nebo zásadní ověření.

Nepoužívej PASS, pokud nebyly provedeny deklarované kontroly.
