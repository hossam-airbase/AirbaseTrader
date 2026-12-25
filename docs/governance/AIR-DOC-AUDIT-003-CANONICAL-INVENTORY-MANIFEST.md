# AIR-DOC-AUDIT-003 — Canonical Documentation Inventory Manifest

**Document ID:** AIR-DOC-AUDIT-003  
**Version:** 1.0.0-proposed  
**Status:** Reconciled pinned snapshot; owner approval and integration-head refresh pending  
**Owner:** Engineering Governance (proposed; approval pending)  
**Repository:** `hossam-airbase/AirbaseTrader`  
**Inventory snapshot commit:** `842da3333ec5d3618e89fb57b01bc10d49d0d744`  
**Inventory source:** Complete, non-truncated recursive Git tree  
**Scope:** Tracked Markdown and YAML files  
**Review meaning:** Inventory membership only; not document approval, implementation evidence, or test execution.

## 1. Canonical snapshot

The snapshot contains **142 candidates**: **139 Markdown** and **3 YAML** files. The 142 numbered first-pass records in AIR-DOC-AUDIT-002 were compared against this exact path set: all 142 paths match, with zero missing paths, zero extra paths, and zero duplicate record paths.

The register has 157 numbered table rows because later batch sections repeat some records; the initial 142-record inventory set itself contains 142 unique paths. Repeated rows are not additional inventory entries.

## 2. Reconciliation against repository snapshots

| Snapshot | Markdown | YAML | Candidate total | Interpretation |
|---|---:|---:|---:|---|
| `main` baseline `db7b5db9ba97fa6c8de99aeda71164d5af858e88` | 136 | 3 | 139 | Original project baseline |
| Audit snapshot `842da3333ec5d3618e89fb57b01bc10d49d0d744` | 139 | 3 | 142 | Exact scope for the 142 first-pass records |
| PR #21 head `9f36ef9007db5f46f151c1f3de7c1a87ff43fffb` | 140 | 3 | 143 | Includes the post-snapshot review register |
| PR #20 head `846408db0262547536662e44728411e518a14ffb` | 142 | 3 | 145 | Includes six additional Markdown specifications |

Counts are snapshot-specific. “142/142” means 142 Markdown/YAML candidate paths at the pinned audit snapshot; it does not mean 142 Markdown files and does not establish exhaustive substantive review.

## 3. Exact inventory

Blob SHAs pin the exact file contents at the inventory snapshot.

| # | Repository path | Git blob SHA | Format |
|---:|---|---|---|
| 001 | `.github/copilot-instructions.md` | `401bf1494a601413cd1079caac2b5815fa5b5604` | Markdown |
| 002 | `.github/ISSUE_TEMPLATE/engineering-task.yml` | `6827673887b532c568379ce24507525482a68306` | YAML |
| 003 | `.github/PULL_REQUEST_TEMPLATE.md` | `0e3a1d7ba181ee2899aac62629cfaf56bfcb2074` | Markdown |
| 004 | `.github/workflows/ci.yml` | `3cc34663c2399b5c64525c50f0fda977d5c8edbb` | YAML |
| 005 | `.github/workflows/docs.yml` | `3f2d4269a24852cbc497d44eaf7eed1797b3e369` | YAML |
| 006 | `agent.md` | `9ce04ad2a0c3f2385f5d0b515f68bea55582ac77` | Markdown |
| 007 | `CONTRIBUTING.md` | `8f48db47fcdacb0c26eabe672c0f693fb887ec20` | Markdown |
| 008 | `docs/ai/AGENT-COMMUNICATION-CONTRACTS.md` | `655158333343f8c6308a3d34e49a46b5289d40ce` | Markdown |
| 009 | `docs/ai/AI-AGENT-SPECIFICATIONS.md` | `5fd320abcfd16fea8e011ef934bc0b30e23b9f4c` | Markdown |
| 010 | `docs/ai/AI-DECISION-AUDIT-SPECIFICATION.md` | `ad62e745aa0604e07f0e3868dde4b5639272b9c3` | Markdown |
| 011 | `docs/ai/AI-GOVERNANCE.md` | `4a68fa2019831d88ab966203f716f66c1e2bf29b` | Markdown |
| 012 | `docs/ai/AI-SAFETY-CONTROLS.md` | `9286d8122fd906933dae66503e5bf01df40af2e4` | Markdown |
| 013 | `docs/ai/AI-SYSTEM-ARCHITECTURE.md` | `8c5b4046296e66ab6bc619230ecd89897b4cf37c` | Markdown |
| 014 | `docs/ai/AI-TOOL-PERMISSION-MATRIX.md` | `5fc72207eb94390e032c733407cbba558d9b65ae` | Markdown |
| 015 | `docs/ai/CONTEXT-AND-MEMORY-ARCHITECTURE.md` | `f223c1e1b344463530508bb3716217252dd71888` | Markdown |
| 016 | `docs/ai/INFERENCE-API-CONTRACTS.md` | `ed3f8d9ebaecd68cbda77016e33513480d72134f` | Markdown |
| 017 | `docs/ai/MODEL-EVALUATION-PROCEDURES.md` | `bd15a27d483fc687184ac464e6a2b17827f4417b` | Markdown |
| 018 | `docs/ai/MODEL-INTEGRATION-SPECIFICATION.md` | `4b7e22bddd82502f07fc685f295a86a9aeb360d8` | Markdown |
| 019 | `docs/ai/README.md` | `933820e61935e52b054373d783576794625daa5d` | Markdown |
| 020 | `docs/architecture/ADRs.md` | `b987d8fc235e6887db699130ca35b05c283adaf7` | Markdown |
| 021 | `docs/architecture/ARCHITECTURE-IMPLEMENTATION-BASELINE.md` | `e77f7a3cf610a6b2b279ffe5721449798efedcd7` | Markdown |
| 022 | `docs/architecture/AUTONOMOUS-OPERATIONS-SPEC.md` | `71d372991bd5bb400ee367b88345b8dda483dc75` | Markdown |
| 023 | `docs/architecture/C4.md` | `8687328717bc2aaba9f60417c604f9d3146f8dda` | Markdown |
| 024 | `docs/architecture/COMPONENT-SPECS.md` | `cb68b3665ee5893bf43ba270fe30ccd6a1745aec` | Markdown |
| 025 | `docs/architecture/DEPLOYMENT-AND-ENVIRONMENTS.md` | `6a6e157482a03bbe9282fdcff2f94777fc5f91e8` | Markdown |
| 026 | `docs/architecture/DOMAIN-MODEL.md` | `e7d4816bfa9cf56a1711e2022e2096960a7a3d05` | Markdown |
| 027 | `docs/architecture/REPOSITORY-STRUCTURE.md` | `496d0597a164f44e601b44b18eacc459fbd9d500` | Markdown |
| 028 | `docs/architecture/SAD.md` | `5f5303e574c9ad44472154b8d968a1a283a0f730` | Markdown |
| 029 | `docs/architecture/TECHNOLOGY.md` | `3fdd88a3163919f6b36f5e057243e6863208befc` | Markdown |
| 030 | `docs/audit/BLACK-BOX-TRADE-RECORDER-SPEC.md` | `fdd93fa6e98b9827a460004e9e08a00c49254367` | Markdown |
| 031 | `docs/backend/API-AND-INTERNAL-PROTOCOL-SPECIFICATION.md` | `a6a898cecec2ac1efa5deddc196a890b1c4ea097` | Markdown |
| 032 | `docs/backend/BROKER-ADAPTER-AND-INTERNAL-MESSAGING-CONTRACTS.md` | `db1153d86084c46ca568a24de3d70abbdeb9a99d` | Markdown |
| 033 | `docs/backend/DATABASE-AND-DATA-MODEL-SPECIFICATION.md` | `91f7a988e8d592927e3a88364f64a7d85ae73d35` | Markdown |
| 034 | `docs/backend/IAM-AUTHORIZATION-AND-CONFIGURATION-SPECIFICATION.md` | `4dce26d3d4b84162d858c9dcf53003856617d87a` | Markdown |
| 035 | `docs/backend/OBSERVABILITY-LOGGING-AND-RECOVERY-SPECIFICATION.md` | `3269a43d52eae55a4a09a7598776f9b8032cbffd` | Markdown |
| 036 | `docs/backend/SERVICE-AND-MODULE-SPECIFICATIONS.md` | `7a7144d010a7964950c1ed24506af303f91f06ee` | Markdown |
| 037 | `docs/backend/WEBSOCKET-AND-STREAMING-SPECIFICATION.md` | `97bc8d791e17577816130e50404369fb8a963f5a` | Markdown |
| 038 | `docs/broker/BROKER-ABSTRACTION-AND-CAPITAL-COM-INTEGRATION-SPEC.md` | `11405251e3869e40089723a46ddd3043a8c58a39` | Markdown |
| 039 | `docs/broker/CAPITAL-COM-API-ENDPOINT-AND-SCHEMA-MAP.md` | `aa2a9e674c145c99e19444bd4f236cdadd47311c` | Markdown |
| 040 | `docs/broker/CAPITAL-COM-AUTHENTICATION-SESSION-SPEC.md` | `4f8aa0cbdf847a00e803c243d885400ba20432b4` | Markdown |
| 041 | `docs/broker/CAPITAL-COM-CAPABILITY-MATRIX.md` | `76d7aae12f6e1f11cc093cb88ce4f625eb33f647` | Markdown |
| 042 | `docs/broker/CAPITAL-COM-ERROR-RATE-LIMIT-RECOVERY-SPEC.md` | `d394bdddc275f2680dfa407f3b9925e6bb10a310` | Markdown |
| 043 | `docs/broker/CAPITAL-COM-EXECUTION-AND-POSITION-SYNC-SPEC.md` | `5e11078379da46f34c552ed4034b4bc749898d00` | Markdown |
| 044 | `docs/broker/CAPITAL-COM-INSTRUMENT-AND-MARKET-DATA-SPEC.md` | `1576bfd1b1c6a10aef67a0906f4e868f77b03e8b` | Markdown |
| 045 | `docs/broker/CAPITAL-COM-INTEGRATION-PACKAGE.md` | `0e7035113ac769cacbdc47b43cc603034d431396` | Markdown |
| 046 | `docs/broker/CAPITAL-COM-INTEGRATION-TEST-AND-LIVE-GATES.md` | `103c916c037b5f10c39bdac822b39f81250f67d1` | Markdown |
| 047 | `docs/broker/CAPITAL-COM.md` | `9190bd73162ee3e22a5e9a54b9e0249ccab9a8c2` | Markdown |
| 048 | `docs/broker/README.md` | `bf8c606c3d6decb74a7607ad552cbe3d6cdf48bf` | Markdown |
| 049 | `docs/data/DATA-ARCHITECTURE.md` | `9751a7718d23e66c22e1efc33f9679b140461458` | Markdown |
| 050 | `docs/data/SCHEMA-SPECIFICATION.md` | `0e39a28340bdd68f21f1f96aac9a0b732bd17a58` | Markdown |
| 051 | `docs/engine/AIR-NT-COMPAT-001-NAUTILUSTRADER-ENGINEERING-COMPATIBILITY.md` | `7ee98de3e12c99f91601f06f2a6bc832bcbc8795` | Markdown |
| 052 | `docs/engine/CLOCK-EVENT-REPLAY.md` | `bc6dd35aa92f0a6a2c9a1fe33fc41a4051ff244a` | Markdown |
| 053 | `docs/engine/ENGINE-ARCHITECTURE.md` | `7335c9b66932549b5e96f23e2677250013072710` | Markdown |
| 054 | `docs/engine/STRATEGY-SDK-PARITY.md` | `3132c290683725e19da7a51e0c2380c211ab7d56` | Markdown |
| 055 | `docs/engineering/DOCUMENTATION-GOVERNANCE.md` | `d986f3f1e37f7873efed51a54b628b0ecea89c7f` | Markdown |
| 056 | `docs/engineering/PRODUCTION-SOFTWARE-ENGINEERING-STANDARDS.md` | `99bae25cb86073c9a7b31fa9b53eaae242847df7` | Markdown |
| 057 | `docs/frontend/COMMAND-CENTER-AND-WORKSPACE-SPEC.md` | `209d304dd5bf55f18dc6a9e5e022059871769d25` | Markdown |
| 058 | `docs/frontend/COMPONENT-LIBRARY-SPECIFICATION.md` | `1a0c4eb9b9bd760e724a95497e041b259f14a288` | Markdown |
| 059 | `docs/frontend/DESIGN-SYSTEM.md` | `6f88e9b0735938833dec40e7ec3c47c745ccaf5c` | Markdown |
| 060 | `docs/frontend/DESIGN-TOKENS-COLOR-TYPOGRAPHY-ICONOGRAPHY.md` | `fb75f315ce9f537810f4bde2192165adba725f75` | Markdown |
| 061 | `docs/frontend/FRONTEND-IMPLEMENTATION-AND-ACCEPTANCE.md` | `af4dade96457d23c269fd8f03b1f84830ebf4df7` | Markdown |
| 062 | `docs/frontend/FRONTEND-UX-ENGINEERING-PACKAGE.md` | `28d94b69c059f8546c7272c3f0b17df9c72a9de0` | Markdown |
| 063 | `docs/frontend/INFORMATION-ARCHITECTURE-AND-USER-JOURNEYS.md` | `7e36d6416c806f26642bc89bbf0c3ad01ab48b83` | Markdown |
| 064 | `docs/frontend/INTERACTION-RESPONSIVE-ACCESSIBILITY-SPEC.md` | `188bf55d8fbdc7b12a3d007cf0937641c3e9d3fc` | Markdown |
| 065 | `docs/frontend/INTERACTIVE-TOOL-GUIDANCE-AND-CONTEXTUAL-HELP-SPEC.md` | `d27d2948ddd8b5ab612b97dc5d4f51d2afa940f4` | Markdown |
| 066 | `docs/frontend/SCREEN-SPECIFICATIONS.md` | `c6eeeb99e721d24a8738a37e7419a2f917c9349a` | Markdown |
| 067 | `docs/frontend/STATE-MANAGEMENT-AND-UI-BACKEND-CONTRACTS.md` | `55b0eafb3bcaf78c8ccd9964ebe655867c22480b` | Markdown |
| 068 | `docs/frontend/UI-ARCHITECTURE.md` | `1fbf5dd2f21eb06e89c657e635a06b8ea04d4e40` | Markdown |
| 069 | `docs/governance/AIR-DOC-AUDIT-001-COMPLETE-DOCUMENTATION-AUDIT.md` | `1208c726cdb84de5ab94ce20afdebc4e71be10eb` | Markdown |
| 070 | `docs/governance/CLAIMS-AND-PROVENANCE.md` | `c6162c377d054c61351a350e35d778501ecc70ce` | Markdown |
| 071 | `docs/governance/CONTRACT-REGISTRY.md` | `c91f07248ecebc4bc28db5e5830e978926cd2031` | Markdown |
| 072 | `docs/governance/DOCUMENTATION-CONSISTENCY-REVIEW-2026-12-24.md` | `fb813dab9371bed877d6bb1971174912df56039f` | Markdown |
| 073 | `docs/governance/GLOSSARY.md` | `64d204d483ba03de01a8b7720ad1d425f870557f` | Markdown |
| 074 | `docs/governance/INTERFACE-BOUNDARY-REGISTRY.md` | `49efd14005b9a6836e14a9e1e7e18dc104f83a44` | Markdown |
| 075 | `docs/governance/SEVEN-DOMAIN-TRACEABILITY.md` | `235a7bd056858abd10ae8646a1e197cfd43cf7bb` | Markdown |
| 076 | `docs/governance/TRACEABILITY.md` | `9782a6020881384d08a999653cd7b0faa3576930` | Markdown |
| 077 | `docs/interfaces/API-CONTRACTS.md` | `54063aa7d4ea2f101a59353a32b36aed8410944f` | Markdown |
| 078 | `docs/interfaces/EVENT-CONTRACTS.md` | `8756c2ae57b2208d6a02e4ea499df4b6d992d021` | Markdown |
| 079 | `docs/markets/ADVANCED-CHARTING-ANALYTICS-SPEC.md` | `4cca3e6f98387999bb01d3d74865062fa75e9a46` | Markdown |
| 080 | `docs/markets/DATA-CATALOG.md` | `ec390915f7dac6e0eb526f520612fa5b17a3e963` | Markdown |
| 081 | `docs/markets/INSTRUMENT-MODEL.md` | `8625d3844777ba0e0216d385d6c41bed8937a608` | Markdown |
| 082 | `docs/MASTER-ENGINEERING-MANDATE.md` | `b80d2f1102dbdf773812a366dca95405cd6c044f` | Markdown |
| 083 | `docs/operations/AUDIO-ALERT-CATALOG-AND-SOUND-MAPPING.md` | `1c2a6ad8bcd5fe84d4fb3710f422d77b0d4fe20a` | Markdown |
| 084 | `docs/operations/INTELLIGENT-NOTIFICATION-AUDIO-SPEC.md` | `7c5a5d473bb15636e7d4177335178b004e1be8cc` | Markdown |
| 085 | `docs/operations/NOTIFICATION-API-AND-PREFERENCE-CONTRACTS.md` | `6b39ab739dda15992a5c721a65d93af50fcd5050` | Markdown |
| 086 | `docs/operations/NOTIFICATION-ARCHITECTURE-AND-EVENT-TAXONOMY.md` | `e8459f5c372d9e07734d4a8080b07f0dc681ed47` | Markdown |
| 087 | `docs/operations/NOTIFICATION-PRIORITY-ESCALATION-AND-DELIVERY.md` | `2d2a2b6a20855ab2a77a16e9552f8c8f3f09a504` | Markdown |
| 088 | `docs/operations/OPERATIONS-AND-INCIDENT-RUNBOOKS.md` | `1aeda9978ee649f011f280aef0aac55cbce7d203` | Markdown |
| 089 | `docs/operations/RELEASE-AND-REAL-CAPITAL-GATES.md` | `4d7ed83a6bfa69eb22a79eea0c5afeda1871ce52` | Markdown |
| 090 | `docs/operations/VISUAL-NOTIFICATION-AND-ACCESSIBILITY-SPEC.md` | `765cc878cb3cec11d22a7ba3bdf4103c7dce7898` | Markdown |
| 091 | `docs/product/PRODUCT-CHARTER.md` | `302eb8df9495987e3ec55939505314966c5f4c0f` | Markdown |
| 092 | `docs/PROJECT-COMPLETENESS-REVIEW.md` | `12177d7a8a2639efe6c8ca6907157f6dbca1663a` | Markdown |
| 093 | `docs/quality/BROKER-TESTING-DEPLOYMENT-SPEC.md` | `372db30e96baf6d6291302f3b0453653cf51cf12` | Markdown |
| 094 | `docs/quality/DETERMINISTIC-SIMULATION.md` | `8211aa3a61a88e35ec7ecf6a3d29ffc6bcf2c69e` | Markdown |
| 095 | `docs/quality/PERFORMANCE-LATENCY-AND-RELIABILITY-SPEC.md` | `ef5fea59a369d92083ea86897d83fc951ed7009c` | Markdown |
| 096 | `docs/quality/VALIDATION-STRATEGY.md` | `c5836bce13b332f828b9ad4fb4a861c75c80d2d2` | Markdown |
| 097 | `docs/quant/BACKTESTING-ARCHITECTURE.md` | `63de43f1bd7a0a333b9ff47de403038ded236f8b` | Markdown |
| 098 | `docs/quant/CAPITAL-ALLOCATION-SPECIFICATION.md` | `d2eb66e16ad87af43e15608dfadd5ad5593017f1` | Markdown |
| 099 | `docs/quant/EXECUTION-ANALYTICS-SPECIFICATION.md` | `f12e040d84bbc9bc8e1803686c285c2975fe6abc` | Markdown |
| 100 | `docs/quant/EXECUTION-MANAGEMENT-SPECIFICATION.md` | `69c9abb022ad81cb575910933765050d8918b500` | Markdown |
| 101 | `docs/quant/INTELLIGENT-TRADE-MANAGEMENT-SPECIFICATION.md` | `81cfe23b2998c3b524625ac05c3743104be756b0` | Markdown |
| 102 | `docs/quant/ORDER-MANAGEMENT-SPECIFICATION.md` | `6ce70eac8c4e4d3c05c1d36be54826fd7a7b46fc` | Markdown |
| 103 | `docs/quant/PERFORMANCE-ATTRIBUTION-MODELS.md` | `d442b46c77aafd1ddfb6e607308f7b4aa9dee1b2` | Markdown |
| 104 | `docs/quant/POSITION-MANAGEMENT-SPECIFICATION.md` | `b077714ab73899ed30fdc22206b54ecf5f50ed85` | Markdown |
| 105 | `docs/quant/README.md` | `574d5ef8072fcde6d1aa626ac505b5e5af454673` | Markdown |
| 106 | `docs/quant/RISK-ENGINE-SPECIFICATION.md` | `56965a6b6e5f117e48e2da328e227b01e9bd417b` | Markdown |
| 107 | `docs/quant/SIGNAL-PROCESSING-ARCHITECTURE.md` | `c7338934b27b4c2c560fb6a79b0a6224a08310d7` | Markdown |
| 108 | `docs/quant/SIMULATION-SPECIFICATION.md` | `9a85d380a8c5ba1f09a477256624e123327c5f4a` | Markdown |
| 109 | `docs/quant/STRATEGY-LIFECYCLE-SPECIFICATION.md` | `a33ee1b96d16234ba6ac62a9ec7fba1e640289cc` | Markdown |
| 110 | `docs/quant/STRATEGY-SDK-SPECIFICATION.md` | `0fcdb03d2430735a277e5ea9354a1ca146545545` | Markdown |
| 111 | `docs/quant/STRATEGY-VALIDATION-PROCEDURES.md` | `6f0d697b9050ae8f62bb429bdebe98487d6b323a` | Markdown |
| 112 | `docs/quant/TRADE-INTENT-CONTRACTS.md` | `79c65bb55ee2b0982e993b562a9e4ebdd48c9de3` | Markdown |
| 113 | `docs/README.md` | `9a77e3db34345a2f3e63fcac77e0065f2f517c24` | Markdown |
| 114 | `docs/requirements/ENGINE-REQUIREMENTS.md` | `aba20e53bc6528c6eb70aab7697320b039892750` | Markdown |
| 115 | `docs/requirements/SRS.md` | `05fba39d7ac8fdf6a6ce1d9438962caa3d4eccaf` | Markdown |
| 116 | `docs/research/AI-INTEGRATION-REFERENCE-REVIEW.md` | `5d091cf9fbf1091b74ee07002e6ce356ec5786d8` | Markdown |
| 117 | `docs/research/AIR-NT-RE-002-NAUTILUSTRADER-SOURCE-LEVEL-REVERSE-ENGINEERING.md` | `be3256c523b3d8f9af9a826eae1d5f2358519985` | Markdown |
| 118 | `docs/research/BROKER-ADAPTER-REFERENCE-COMPONENT-REVIEW.md` | `1b3dc5d6e7f08f2cb29841cdb7e383f446ef28c9` | Markdown |
| 119 | `docs/research/FRONTEND-TRADING-WORKSTATION-REFERENCE-REVIEW.md` | `bb92fa94b78b1580a2a445a50e51b32ec0ce6cf3` | Markdown |
| 120 | `docs/research/NAUTILUSTRADER-ARCHITECTURE-REVIEW.md` | `375b7ce915cfaf834221bf6a71cf16319eb8376e` | Markdown |
| 121 | `docs/research/NOTIFICATION-REFERENCE-ENGINE-COMPONENT-REVIEW.md` | `79429bac8da270a25e9f88b32a432c52ad016e53` | Markdown |
| 122 | `docs/research/PERFORMANCE-REFERENCE-ENGINE-RESEARCH.md` | `d2a4c463ecd8b382f390057ad49d29b3b8082cf1` | Markdown |
| 123 | `docs/research/PRODUCTION-ENGINEERING-REFERENCE-RESEARCH.md` | `8fabf1a60638e50585fb7bda93bc5a7806013316` | Markdown |
| 124 | `docs/research/QUANT-REFERENCE-COMPONENT-MAPPING.md` | `f7b2ccd1d27a7ce517883446cc4f8f530503b1b3` | Markdown |
| 125 | `docs/research/REFERENCE-ENGINE-ANALYSIS.md` | `3fb376779ac721211136ac503a1edf657791ad1d` | Markdown |
| 126 | `docs/research/REFERENCE-ENGINE-EVALUATION.md` | `79014a4c935ee6b4209e46ae523ca6512cc0793d` | Markdown |
| 127 | `docs/research/REFERENCE-ENGINE-SOURCE-REVIEW-2026-12-24.md` | `697f37706190319cd4eb8a32ddaaca64bcea84de` | Markdown |
| 128 | `docs/research/REVERSE-ENGINEERING-IMPLEMENTATION-PLAN.md` | `c3c1515c59c1f87cff2cea580de9254ee99a0114` | Markdown |
| 129 | `docs/roadmap/ENGINEERING-EPICS-AND-ACCEPTANCE.md` | `8d92a5ee711d2bcf54c64a5f5f4440118535991a` | Markdown |
| 130 | `docs/roadmap/ROADMAP.md` | `a9244f7a0411d996ebd9d581c58a61e2ca7e95aa` | Markdown |
| 131 | `docs/security/SUPPLY-CHAIN-RELEASE.md` | `51912bec6cfcb133fe6ac779fb076c0715ed2d9c` | Markdown |
| 132 | `docs/security/THREAT-MODEL.md` | `7a8b577b198255666d129a119aafeaaa9d815ef5` | Markdown |
| 133 | `docs/trading/EXECUTION.md` | `1471e3d08f3986108498271b00908323f0894623` | Markdown |
| 134 | `docs/trading/ITME-PRETRADE-EXIT-REALLOCATION-SPEC.md` | `11e9195916a3fc371bf8c440dfa62f142f558a97` | Markdown |
| 135 | `docs/trading/ORDER-LIFECYCLE-STATE-MACHINES.md` | `c1f6177fec98bd469a6864a26a7503fd2fe6d899` | Markdown |
| 136 | `docs/trading/PORTFOLIO-ACCOUNTING.md` | `caedf54c9cb7595101a139596d5444f4407f51cd` | Markdown |
| 137 | `docs/trading/POSITION-MANAGEMENT-ITME-SPEC.md` | `1eb8b90bc5035cf7bc596831eda22b981071539b` | Markdown |
| 138 | `docs/trading/RISK-ITME.md` | `e4632f92872c08a393d575430acbaf0eb7a3793b` | Markdown |
| 139 | `docs/trading/TRADING-MODE-ORCHESTRATION-SPEC.md` | `e50bc875e2c652b9bee3ff1f6c0491cfcb5f2444` | Markdown |
| 140 | `docs/visual/COMPLETE-VISUAL-DESIGN-AND-ARCHITECTURE.md` | `1a27453e961deac05bedc6c3947ba47f168babc4` | Markdown |
| 141 | `README.md` | `63fe24e83ef99e2463da3d16de1f45172c11fbec` | Markdown |
| 142 | `SECURITY.md` | `646ba6deec8f361fe549c00ed2bef0099ae1dcb7` | Markdown |

## 4. Reconciliation rules

1. The recursive Git tree at the pinned commit is authoritative for inventory membership.
2. AIR-DOC-AUDIT-002 is authoritative for first-pass observations, not approval.
3. Every new integration head requires a fresh tree inventory and explicit added/removed/renamed-path delta.
4. Record renames as a removal and addition unless a separately evidenced rename mapping is maintained.
5. Files outside the declared Markdown/YAML scope are not silently considered audited.
6. Substantive approval requires full content, dependency, contract, diagram, traceability and verification review.
7. This manifest does not authorize architecture, trading behavior, broker configuration or production changes.

## 5. Limitations and next reconciliation

This manifest resolves the inventory path/count discrepancy for the 142 first-pass records. It does not close AIR-DOC-AUDIT-001/002 findings or reconcile the eight overlapping PR documents. Re-inventory the canonical integration branch after those documents are reconciled and include every newly introduced controlled artifact.

## 6. Revision history

| Version | Date | Change |
|---|---|---|
| 1.0.0-proposed | 2026-12-25 | Created exact path/blob manifest and reconciled first-pass register coverage. |
