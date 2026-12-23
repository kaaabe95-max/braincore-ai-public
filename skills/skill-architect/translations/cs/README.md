# SKILL ARCHITECT

- **Identifikátor:** `skill-architect`
- **Verze:** `1.3.1`
- **Stav:** Anglická primární verze; struktura repozitáře ověřena; funkční testování v cílové platformě zatím neověřeno
- **Kategorie:** Návrh Skills, správa standardů a kontrola kvality

## Účel

Navrhuje, vytváří, validuje, dokumentuje a udržuje znovupoužitelné AI Skills. Kontroluje překryvy s dostupným katalogem, připravuje kompletní balíčky a uplatňuje jasná pravidla kvality, bezpečnosti, verzování a vydávání.

## Hlavní schopnosti

- Analyzovat zadání Skillu a vymezit jeho rozsah.
- Porovnat návrh s dostupným katalogem a předcházet zbytečným duplicitám.
- Rozhodnout, zda vytvořit nový Skill, nebo rozšířit existující.
- Navrhnout instrukce s ohledem na platformu, nástroje a bezpečnost.
- Připravit soubory balíčku, reference a funkční testovací scénáře.
- Kontrolovat metadata, odkazy, verzování, bezpečnost a soulad s katalogem.
- Připravit poctivý release report.

## Obsah balíčku

- `SKILL.md` — primární anglické provozní instrukce.
- `README.md` — přehled balíčku a pokyny k použití.
- `CHANGELOG.md` — historie verzí.
- `references/` — anglický standard, kontrolní seznam kvality a šablona Skillu.
- `tests/skill-architect-scenarios.md` — specifikace funkčních testů.
- `translations/cs/` — české zdrojové a referenční soubory.

## Požadavky a omezení

Skill může kontrolovat externí katalog, repozitář nebo platformu pouze tehdy, pokud aktuální prostředí poskytuje potřebný přístup a nástroje. Pokud katalog nebo reference nejsou dostupné, musí tuto skutečnost uvést a nesmí tvrdit, že kontrola duplicit nebo kompatibility byla dokončena.

Přenositelnost Markdownu nedokazuje automatickou aktivaci ani funkční kompatibilitu. Stav testů musí zůstat **NOT TESTED**, dokud nejsou scénáře skutečně provedeny v pojmenovaném prostředí.

## Kompatibilita

Přenositelné Markdown instrukce s metadaty ve stylu Agent Skills. Instalaci a aktivaci pro konkrétní platformu je nutné ověřit samostatně.

## Stav kvality

**PASS WITH LIMITATIONS — ověřeno na úrovni repozitáře.** Balíček prošel kontrolou metadat, struktury a relativních odkazů. Funkční scénáře zůstávají v cílové platformě NOT TESTED. Import, rozpoznání, aktivace a kompatibilita platformy nejsou ověřeny.

## Soubory

- [SKILL.md](./SKILL.md)
- [CHANGELOG.md](./CHANGELOG.md)
- [Funkční scénáře](../../tests/skill-architect-scenarios.md)
- [Standard BRAINCORE AI](./references/BRAINCORE-AI-STANDARD.md)
- [Kontrolní seznam kvality](./references/QUALITY-CHECKLIST.md)
- [Šablona Skillu](./references/SKILL-TEMPLATE.md)
