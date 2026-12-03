# SOURCE_INVENTORY — Повна інвентаризація джерел проєкту `PLFM_RADAR`

## 1. Репозиторії Git та контрольні гілки

| ID | Репозиторій / Гілка | SHA / Обсяг | Статус |
| :--- | :--- | :--- | :--- |
| `GIT-01` | [`dscodetesla/plfm-radar-rnd`](https://github.com/dscodetesla/plfm-radar-rnd) (`main`) | Повна збірка R02 + 20 док + `CHECKSUMS.sha256` | Канонічний приватний R&D-репозиторій |
| `GIT-02` | [`dscodetesla/PLFM_RADAR`](https://github.com/dscodetesla/PLFM_RADAR/tree/work/r02-integrated-2026-11-21) (`work/r02-integrated-2026-11-21`) | `33017f27` (`976` файлів, CI `#44890042844` `4/4 PASS`) | Публічний форк інтеграції R02 |
| `GIT-03` | `checkpoint/rnd-2026-10-24` (`desk-tyan`) | `a4840b40` (`951` файл) поверх `749bd0f8` | Заморожена архівна база |
| `GIT-04` | [`NawfalMotii79/PLFM_RADAR`](https://github.com/NawfalMotii79/PLFM_RADAR) | `v2.0.2-p0-audit` (`ca8c586`), `main` (`62d4c556`), `develop` (`2a9f716`), `feat/dual-range-v2` (`1342ce7`) | Первинний upstream |
| `GIT-05` | [`gitlab.com/dscodetesla/plfm-radar-rnd`](https://gitlab.com/dscodetesla/plfm-radar-rnd) | Архівне часткове відгалуження (`cb70cb34`, `ba350989`, `d73a441b`) | Не використовувати як джерело істини |

## 2. Локальні підсистеми репозиторію та даташити (`7_Components Datasheets...`)

- **Загальна кількість відстежуваних файлів:** див. повний пофайловий список із SHA-256 у [`CHECKSUMS.sha256`](CHECKSUMS.sha256).
- **28+ PDF-даташитів та апноутів на диску:** `ADAR1000.pdf` (79 стор.), `adtr1107.pdf` (27 стор.), `ADF4382A.pdf` (82 стор.), `eval_adf4382a_ug_2185-3392420.pdf` (22 стор.), `AD9484.pdf` (24 стор.), `AD9434_AD9484_Schematic.pdf`, `UG-290.pdf` (28 стор.), `ad8352.pdf` (19 стор.), `AD9708.pdf` (16 стор.), `LTC6419fa.pdf` (24 стор.), `LTC5552f.pdf` (18 стор.), `MAX1449-3468915.pdf` (22 стор.), `dac7578.pdf` (60 стор.), `ads7830.pdf` (27 стор.), `DS_FT2232H.pdf` (69 стор.), `DS_FT232RN.pdf` (40 стор.), `AT93C46A.pdf` (14 стор.), `ina241a.pdf` (44 стор.), `opa703.pdf` (36 стор.), `tmp35_36_37.pdf` (19 стор.), `ADM7151.pdf`, `tps7a8300.pdf`, `tps562201.pdf`, `lm2663.pdf`, `max20029-max20029d.pdf`, `QPA2962 Data Sheet.pdf` (+ `.s2p` файли при 25/85/-40°C), `QPA1013D`, `QPM1021`, `TGA2623`, `RO4000 Laminates RO4350B` (`PUB# 92-004`), пасивні RF/міксери/підсилювачі (`MTH801C-20`, `FR2-SMA`, `HR2220P601R-10`, `M3SWA2-34DR+`, `MTX2-143+`, `PMA2-123LNW+`, `PMA5-123-3W+`, `SMIQ-5143H+`, `STUW81300TR`, `EP4RKU+`).

## 3. Хмарні бази знань та локальні аналітичні індекси

- **Gemini Notebook `RF Hardware Design`** (`notebooks/077cf4df-9686-42e3-909c-d0341e310a18`): **31 активне джерело** (`~890k` токенів), включно з 12 повнотекстовими томами Google Docs по всіх 28 PDF.
- **Граф знань Graphify (`desk-tyan`)**: `/home/user/projects/PLFM_RADAR-rnd-20261024/graphify-out/graph.json` (`9.08 МБ`, **`7,464` вузли**, **`16,211` ребер**, **`286` спільнот Leiden**), `GRAPH_REPORT.md` (`53 КБ`), `GRAPH_TREE.html` (`392 КБ`), `graph.html` (`7.8 МБ`).
- **Реєстр Google Sheets:** `Спеціалізований реєстр R&D: РЛС, ППО та Зв'язок (2026)` (`1Nl7Gr-HY03vJQhkPGDnBBEki-sNZTwPLqykJGwY9K1A`).
