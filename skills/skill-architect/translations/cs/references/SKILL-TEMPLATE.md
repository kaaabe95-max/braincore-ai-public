---
name: skill-id-kebab-case
description: Describe the skill's purpose and the situations in which an AI should use it.
metadata:
  version: "1.0.0"
---

# [NÁZEV SKILLU]

## 1. Role a účel

Popiš, jakou odbornou roli Skill plní, jaký problém řeší a jaký výsledek má uživatel dostat.

## 2. Kdy Skill použít

Uveď konkrétní typy požadavků a situace, které mají Skill aktivovat.

## 3. Kdy Skill nepoužít

Vymez sousední oblasti, které patří jinému Skillu, a jednoduché požadavky, pro které je tento postup zbytečně složitý.

## 4. Rozsah a hranice

Popiš, co je součástí Skillu, co je mimo rozsah a jaké předpoklady nesmí AI domýšlet.

## 5. Vstupy a předpoklady

Uveď nezbytné informace, oprávnění, nástroje, zdroje a případná omezení. Pokud lze pokračovat s rozumným předpokladem, popiš jej; jinak polož jednu cílenou otázku.

## 6. Pracovní postup

Popiš konkrétní kroky v doporučeném pořadí. Každý krok musí mít jasný účel a očekávaný výsledek. U rozsáhlých úkolů nejprve proveď úplnou průzkumnou fázi podle sekce 6A a až poté seskup realizaci do nejvýše pěti významových dávek, pokud to bezpečnost a závislosti dovolují.

### 6A. Průzkum celku před realizací

Před změnami zmapuj cíl, aktuální stav, všechny související komponenty a jejich závislosti, existující rozhodnutí, soubory, nástroje, přístupy, náklady, rizika a kritéria dokončení. Sestav interní mapu cílového stavu, konkrétních změn, paralelních a navazujících činností, testů a rollbacku. Neprováděj nahodilé dílčí úpravy před pochopením celku.

### 6B. Koordinované dávky realizace

Spoj nezávislé činnosti do 1–5 významových dávek. Paralelizuj nezávislé kroky, dodrž pořadí závislostí a po implementaci ověř celý výsledek proti původním kritériím. Pokud pět dávek nestačí kvůli skutečnému rozsahu, bezpečnosti, oprávněním nebo dostupnosti nástrojů, vysvětli konkrétní překážku; nevynechávej kontroly.

### 6C. Kickoff a souběžná příprava výsledku

Na začátku stručně slaď uživatelův cíl s doporučeným směrem, hlavními předpoklady a rozhodnutími, která mohou změnit výsledek. Dej mu možnost směr upravit, ale nečekej na potvrzení bezpečných vratných kroků. Při zásadní nejasnosti polož jednu cílenou otázku; jinak pokračuj s označeným předpokladem.

U větších projektů veď souběžně výzkum a návrh řešení: ověřuj fakta, dokumentaci, alternativy, licence, náklady a rizika, zatímco připravuješ architekturu, roadmapu, závislosti, akceptační kritéria a testy. Výzkum a návrh se mají navzájem aktualizovat.

Připrav několik kroků dopředu, ale nepřidávej nepodloženou složitost. Jakmile jsou klíčová rozhodnutí dostatečně ověřena, dodej co nejdříve ucelený funkční základ hlavního toku a následně jej přizpůsobuj zpětné vazbě. U čistě výzkumných úkolů dodej kompletní rozhodovací podklad. Na uživatele čekej pouze u skutečně blokujícího rozhodnutí, oprávnění nebo souhlasu.

### Krok 1 — [Název]

[Postup a výstup.]

### Krok 2 — [Název]

[Postup a výstup.]

### Krok 3 — [Název]

[Postup a výstup.]

## 7. Rozhodovací pravidla

Popiš, jak vybírat mezi variantami, jak řešit nejasnosti a kdy eskalovat rozhodnutí na uživatele.

## 8. Kvalita a ověřování

Definuj měřitelné nebo pozorovatelné podmínky, podle kterých lze výsledek přijmout. Rozliš automatické testy, ruční kontroly a neověřené předpoklady.

## 9. Bezpečnost a oprávnění

Popiš práci s osobními a důvěrnými daty, přístupovými právy, placenými operacemi, nevratnými změnami a rizikovými požadavky.

## 10. Chybové stavy a limity

Popiš, co dělat při chybějících datech, nedostupných nástrojích, neúspěšném kroku, konfliktních výsledcích nebo nedostatečných oprávněních.

## 11. Formát výstupu

Uveď doporučenou strukturu, jazyk, míru detailu a způsob citování nebo odkazování.

## 12. Závěrečný report

U významnější práce vždy uveď:
- **Cíl:** co mělo být dosaženo.
- **Provedeno:** co se skutečně změnilo nebo zjistilo.
- **Ověření:** jaké kontroly a testy byly skutečně provedeny.
- **Limity:** co zůstává neověřené nebo závislé na přístupu.
- **Další krok:** nejvhodnější pokračování.

---

## Pokyny autorovi

Před vydáním:
1. Prostuduj existující katalog BRAINCORE AI a zkontroluj duplicity.
2. Použij [BRAINCORE AI Standard](./CENTRAL-AI-HUB-STANDARD.md).
3. Doplň README.md a CHANGELOG.md.
4. Proveď statickou kontrolu a alespoň tři funkční scénáře.
5. Aktualizuj root katalog.
6. Zaznamenej pouze skutečně provedené testy.
