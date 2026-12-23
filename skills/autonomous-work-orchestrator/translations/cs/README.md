# Autonomous Work Orchestrator

- **ID:** `autonomous-work-orchestrator`
- **Verze:** `1.5.0`
- **Stav:** struktura repozitáře a registr aktualizovány; vykonání v cílovém hostiteli zatím není ověřeno
- **Role:** koordinátor týmu Skills BRAINCORE AI

## Účel

Převádí uživatelský cíl na ohraničený vícekrokový plán, vybírá nejmenší potřebnou sadu odborných Skills, koordinuje jejich práci a před oznámením dokončení nezávisle ověřuje výsledek.

Orchestrátor koordinuje práci, nenahrazuje odborníky. Neznamená nepřetržité běhání na pozadí, existenci MCP serveru, neomezený přístup k hostiteli ani schopnosti, které aktuální platforma neposkytuje.

## Pět odborných Skills

1. **Deep Researcher** — výzkum založený na důkazech, porovnávání zdrojů a strukturované závěry.
2. **Software Engineering Specialist** — architektura, implementace, ladění a práce s repozitáři.
3. **Independent QA Specialist** — nezávislé testování, analýza rizik a ověřování akceptačních kritérií.
4. **Plugin Engineering and Assurance** — architektura pluginů, oprávnění, soukromí, kompatibilita, evaluace, balení a připravenost k vydání.
5. **Skill Architect** — návrh, validace, verzování a údržba znovupoužitelných Skills.

## Dvě základní podpůrné utility

- **Host Workspace Operator** — používá nástroje hostitele pro práci se soubory a repozitáři, pokud jsou dostupné a autorizované.
- **Sandbox Python Executor** — provádí deterministické lokální výpočty a validaci souborů, pokud je dostupný hostitelský Python.

Podpůrné utility jsou v `references/specialist-registry.json` vedeny odděleně. Nejsou pracovními specialisty a samy neudělují přístup k souborům, shellu, Pythonu ani nezakládají závislost na MCP.

## Směrování a ověřování

- Před výběrem pracovníka načti registr specialistů.
- Předávej úkol pouze nejmenší potřebné sadě specialistů.
- Podpůrné utility používej jen tehdy, když host poskytuje odpovídající schopnost.
- Udržuj jasné vlastnictví úkolů, závislosti a akceptační kritéria.
- Výstupy ověřuj nezávisle; neoznačuj nespouštěné testy jako úspěšné.
- Zachovávej uživatelské změny a vyžaduj schválení destruktivních, placených, produkčních nebo nevratných kroků.

## Obsah balíčku

- `SKILL.md` — primární anglické instrukce orchestrátoru.
- `references/specialist-registry.json` — pět specialistů a dvě nepředávané podpůrné utility.
- `translations/cs/` — české instrukce a dokumentace.

## Kompatibilita

Přenositelné Markdown instrukce ve stylu Agent Skills. Skutečná dostupnost nástrojů a aktivace závisí na hostitelské platformě a musí být ověřena samostatně.

## Stav kvality

**PASS WITH LIMITATIONS — pouze kontroly na úrovni repozitáře.** Struktura registru a odkazy balíčku jsou udržovány v tomto repozitáři. Funkční směrování, předávání úkolů specialistům a detekce hostitelských schopností vyžadují testování v cílové platformě.
