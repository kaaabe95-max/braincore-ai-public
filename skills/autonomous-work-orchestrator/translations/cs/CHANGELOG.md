# Changelog

## [1.4.1] - 2026-12-20

### Změny
- Výslovně oddělena role Orchestrátoru jako koordinátora od čtyř pracovních specialistů.
- Zakázáno předávání Orchestrátoru sobě samému; směrování je povoleno pouze na položky `worker-specialist` s `dispatchable: true`.
- Doplněn bezpečný náhradní postup při chybějícím nebo neplatném registru.


## [1.4.0] - 2026-12-20

### Přidáno
- Strojově čitelný registr specialistů první strany včetně spouštěcích podmínek, cest k balíčkům, skupin nástrojů a bezpečných náhradních postupů.
- Routování na Software Engineering Specialist pro weby, aplikace, API, databáze a programování.
- Stavy dostupnosti nástrojů a výslovné upozornění, že registr nezajišťuje externí nástroje, účty, přístupové údaje ani oprávnění.

## [1.3.0] - 2026-12-20

### Změny
- Přidána česká verze instrukcí pro mezinárodní balíček Core.
- Verze českého souboru je synchronizována s vydáním 1.3.0.


## [1.2.0] - 2026-12-19

### Changed
- Generalized specialist selection so the Orchestrator no longer depends on a specific private product or domain Skill.
- Clarified that domain specialists are optional and must be confirmed as available in the active environment before use.


## [1.1.0] - 2026-12-19

### Added
- Automation-first execution: discover and reuse available tools, connected apps, plugins, MCP servers, APIs, and authorized computer access before assigning routine manual work to the user.
- End-to-end workflow automation and explicit minimization of user effort, with human involvement reserved for identity, secure authorization, physical actions, consent, consequential judgment, and required approvals.
- Cost-benefit, security, privacy, least-privilege, observability, and maintainability checks before building new integrations.
- Clear distinction between one-time tool execution and verified durable background automation.


## [1.0.0] - 2026-12-19

### Added
- Initial orchestration Skill for proactive, tool-aware, multi-step project execution.
- Specialist Skill routing, full-task reconnaissance, dependency mapping, and coordinated execution batches.
- Clear distinction between instructions, available tools, access, authorization, and verified execution.
- Approval gates for paid, destructive, production, privacy-sensitive, and irreversible actions.
- Precise completion states, failure recovery, and truthful delivery reporting.
- Communication guidance that reduces routine confirmations and repetitive progress narration.

### Limitations
- Import, recognition, activation, and functional behavior in target AI platforms remain untested.
