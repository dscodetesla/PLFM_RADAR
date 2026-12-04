# Звірка джерел PLFM_RADAR — 2026-12-04

Цей документ є частковим доповненням до [індексу](INDEX.md) та [реєстру пропусків](MISSING.md), а не повною компіляцією всіх джерел. Видима історія чату неповна; контрольні суми архівів під час цього проходу повторно не обчислювалися: cloud executor повідомив про помилку запуску. Жодних виміряних характеристик радара не заявлено.

## Зафіксовані джерела

| Джерело | Ревізія / ідентифікація | Підтвердження і межі |
|---|---|---|
| GitHub main | 749bd0f86a07a28a86347d8ce9c141e601057c40 | Історичний Nexus baseline та main на момент перевірки. |
| docs/project-compilation-2026-12-03 | 82fc2211c88453b6b5ba8c80e9b92a57295a3a74 | Попередня часткова компіляція, source-inventory.json та набір документів у цій папці. |
| work/r02-integrated-2026-11-21 | 24e4727e95867faaa6865348afc48bc50f9b4cb0 | Пізніша гілка, у HEAD повідомлено про 20 документів, SOURCE_INVENTORY, MISSING_MATERIALS, CHECKSUMS.sha256, verify_repo.py. Повне зіставлення не виконане. |
| checkpoint/rnd-2026-10-24 | a4840b40f7d517669fc556e179da79f4877ced2f | R&D checkpoint; повідомлення commit не є самостійним доказом виробничої готовності. |
| Library Nexus R0.1 DRAFT | libfile_a4e46ac524008191a5228dfa9818fdad, version 2, 17123861 bytes | Метадані перевірено 2026-12-04. Історично обчислений SHA-256: 7e4ba1190cbc67c29c8c90bc0606d2a1b138da71415309cf8d1559723504b67b; повторна байтова перевірка NOT_RUN. |
| Library HF Audit 2026-10-20 | libfile_12c1718fe5e88191b6349b2a3c4ce0dc | Історичний звіт; локальна ревізія 64877de7cea0f52e71b084edea66969bdc0f9f96. Звіт описує host/simulation тести та відкриті native CAD/Vivado/ARM gates. |
| Library handoff | libfile_7f1a118e8e708191906e4c7fcf4e6700, 18378025 bytes | Метадані знайдено; байти та SHA-256 NOT_RUN. |
| Library OpenProject review | libfile_d02a88857c9881918c7532f6a1982042 | Історичний review 26–30 жовтня, Draft/NOT_FOR_MANUFACTURE/NOT_FOR_FLASH; не поточний live status. |
| Library cloud pilot | libfile_900f279274188191a7c2c084c0266073 | Пілотний commit 13120d2ee25fe8f3ca375e5b23c05973806799c7; історичний patch SHA-256 a16a10cd2db47a0794f288221dd5fb2e96c6391bb06846b19f7698ecbe47d4e2, повторна перевірка NOT_RUN. |

## Історичний Nexus checkpoint

Склад: MainBoard, Frequency Synthesizer, Power Supply, Patch 8×16; PA/QPA та Extended waveguide виключені з цього checkpoint. Target: XC7A50T-2FTG256I, FT2232HQ у FT2232H mode, STM32F746ZGT7. У жовтневому CAD XML інвентарі зафіксовано 10/6/2/4 copper layers відповідно, 462 opaque saved approvals без об'єктного mapping, конфлікти IC1 і XTAL3, board-only X36 і потребу розрахунку Bank14/PWDN. Це історичні висновки, які треба звірити з новішими гілками.

## Реєстр незакритого

1. Отримати повні доступні джерела, включно з оригінальною історією, і встановити права та provenance; не обходити обмеження доступу.
2. Порівняти всі релевантні гілки, їхні source trees, release artifacts, checksums та наявні зміни; новіша назва гілки не доводить інтеграцію.
3. Матеріалізувати Library-архіви через підтримуваний маршрут, перерахувати SHA-256, CRC і звірити manifests. Для кожного результату зберегти джерело, timestamp і факт реального виконання.
4. Перевірити native EAGLE/Fusion ERC/DRC, mapping approvals, CAM/stackup, BOM/CPL; потім Vivado/ARM target evidence і окремо фізичні випробування. Жоден із цих gate не вважається пройденим на підставі цього документа.
5. Розширити кожен документ у [INDEX](INDEX.md) після звірки джерел; інтеграцію в основну гілку робити лише після review.

Credentials не зберігати в документах, logs, prompts чи commits.
