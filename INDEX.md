# INDEX — Повний навігаційний індекс репозиторію `plfm-radar-rnd` (PLFM_RADAR / AERIS-10N Nexus)

> **Статус збірки:** `Draft / R02 Integrated + Complete Compilation` (`NOT_FOR_MANUFACTURE`, `NOT_FOR_FLASH` до закриття `G06` / `MISS-01..MISS-05`)  
> **Канонічні репозиторії:** [dscodetesla/plfm-radar-rnd (Private Compilation)](https://github.com/dscodetesla/plfm-radar-rnd) · [dscodetesla/PLFM_RADAR (`work/r02-integrated-2026-11-21`)](https://github.com/dscodetesla/PLFM_RADAR/tree/work/r02-integrated-2026-11-21) · [Upstream NawfalMotii79/PLFM_RADAR](https://github.com/NawfalMotii79/PLFM_RADAR)

## 1. Кореневі документи управління та інженерної компіляції (20 файлів)

| № | Файл | Призначення |
| :---: | :--- | :--- |
| 1 | [`README.md`](README.md) | Огляд проєкту AERIS-10N Nexus (10.5 ГГц X-band ФАР), результати R02, статус CI та Vivado 2026.1 |
| 2 | [`INDEX.md`](INDEX.md) | Головний навігаційний індекс усіх документів, підсистем, звітів і скриптів |
| 3 | [`AGENT.md`](AGENT.md) | Правила роботи агентів, політика маркерів `[V]` / `[Proposal]` / `[?]`, анти-дрейф та безпека токенів |
| 4 | [`IDENTITY.md`](IDENTITY.md) | Ідентичність проєкту, зафіксований скоуп (4 плати Nexus), інфраструктура кластера (`desk-tyan`, `X99MG`, `dell-T3500`) |
| 5 | [`PROMPTS.md`](PROMPTS.md) | Каталог перевірених інженерних промптів для Vivado, EAGLE XML-дифу, RF-розрахунків, BIST та Graphify |
| 6 | [`CONTEXT.md`](CONTEXT.md) | Повний технічний контекст усіх ітерацій: Git-історія, знахідки XML `.sch/.brd`, XDC, STM32, RF-метрики |
| 7 | [`MEMORY.md`](MEMORY.md) | Інженерна пам'ять проєкту: даташит-пастки (`RO4350B 4-mil Dk=3.33`, `ADAR1000 0x030 BIAS_EN`), метрологія 10.5 ГГц |
| 8 | [`PLAN.md`](PLAN.md) | Поетапний план від R02 Draft (`NOT_FOR_MANUFACTURE`) до PCBWay PoC, стендового Bring-Up та MVP |
| 9 | [`CHANGELOG.md`](CHANGELOG.md) | Повна хронологія комітів і релізів (`v1.0.0-ft2232h` → `v2.0.2-p0-audit` → `62d4c556` → `a4840b40` → `33017f27` → R02 Compilation) |
| 10 | [`STATE.md`](STATE.md) | Актуальна матриця стану підсистем, гейтів `G01–G11` та дослідів `#9–#14` |
| 11 | [`TASK.md`](TASK.md) | Активні задачі, залежності першої/другої хвилі та критерії приймання |
| 12 | [`MONITOR.md`](MONITOR.md) | Моніторинг хостів, GitHub Actions (`#44890042844`, `#44890042850`), Graphify (`7,464` вузлів) та NotebookLM (`31` джерело) |
| 13 | [`JOB.md`](JOB.md) | Відтворювані пакетні завдання (Vivado 2026.1, `make` MCU, `pytest`, `ruff`, `audit.py`, `verify_repo.py`) |
| 14 | [`SUBAGENTS.md`](SUBAGENTS.md) | Архітектура мультиагентного делегування, ізоляція через `git worktree` та протоколи верифікації |
| 15 | [`TODO.md`](TODO.md) | Пріоритезований беклог `P0..P3` до замовлення PCB, стендового пуску та MVP |
| 16 | [`CHECKLIST.md`](CHECKLIST.md) | Чек-листи перед замовленням PCBWay, безпечного Board-Day Bring-Up та випуску релізу |
| 17 | [`SPEC.md`](SPEC.md) | Зведена технічна специфікація системи AERIS-10N Nexus (RF, антена 8×16, синтез, ПЛІС `XC7A50T`, MCU `STM32F746`, живлення) |
| 18 | [`QUICKSTART.md`](QUICKSTART.md) | Швидкий старт за 5 хвилин на `desk-tyan`: клонування, прогін тестів, перевірка контрольних сум |
| 19 | [`GUIDE.md`](GUIDE.md) | Повний посібник розробника (EAGLE CAD, Vivado 2026.1, `ADAR1000_Manager` + `ADAR1000_BIST`, Python GUI) |
| 20 | [`COOKBOOK.md`](COOKBOOK.md) | Практичні інженерні рецепти (Hammerstad–Jensen 10.5 ГГц, патч `.brd` XML, АЦП `0x032/0x033`, XDC без waivers) |

## 2. Інвентаризація, контрольні суми та верифікація цілісності

- [`SOURCE_INVENTORY.md`](SOURCE_INVENTORY.md) — Повна інвентаризація всіх локальних файлів (`990+`), 28 PDF-даташитів, 12 томів Google Docs, 31 джерела NotebookLM та Git-посилань.
- [`MISSING_MATERIALS.md`](MISSING_MATERIALS.md) — Реєстр відсутніх, застарілих і заблокованих матеріалів (`MISS-01..MISS-10`) із методом закриття.
- [`CHECKSUMS.sha256`](CHECKSUMS.sha256) — Маніфест SHA-256 усіх відстежуваних файлів репозиторію.
- [`verify_repo.py`](verify_repo.py) — Автоматизований верифікатор цілісності репозиторію, контрольних сум та анти-дрейф правил.

## 3. Ключові каталоги системи AERIS-10

- [`4_Schematics and Boards Layout/`](4_Schematics%20and%20Boards%20Layout/) — Схеми EAGLE `.sch/.brd` (4 плати Nexus), стек `Stack_Hybrid.png` та виробничі файли `4_7_Production Files/`.
- [`7_Components Datasheets and Application notes/`](7_Components%20Datasheets%20and%20Application%20notes/) — Первинні PDF-даташити (`ADAR1000`, `ADTR1107`, `ADF4382A`, `AD9484`, `AD9708`, `LTC5552`, `FT2232H`, `RO4350B` тощо).
- [`9_Firmware/9_1_Microcontroller/`](9_Firmware/9_1_Microcontroller/) — Прошивка `STM32F746` (`ADAR1000_Manager`, `ADAR1000_PcbPhaseLut.h`, `ADAR1000_BIST`, `ADAR1000_AGC`) та `25/25` C/C++ тестів.
- [`9_Firmware/9_2_FPGA/`](9_Firmware/9_2_FPGA/) — RTL Verilog під `XC7A50T-2FTG256`, оновлені `xc7a50t_ftg256.xdc`, `adc_clk_mmcm.xdc`, `build_50t.tcl`, `production_gate.tcl`.
- [`tools/manufacturing/`](tools/manufacturing/) — Автоматизований аудит `audit.py`, `check_fpga_clocks.py` та `53/53` юніт-тести.
- [`docs/project-context/`](docs/project-context/) та [`docs/manufacturing/`](docs/manufacturing/) — Детальні докази аудиту (`CAD_DIFF_62D4C55_AND_PATCH_FIX.md`, `HF_HANDOFF.md`, `EMPIRICAL_UNBLOCK.md`).
