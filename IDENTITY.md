# IDENTITY — Ідентичність проєкту та інженерного кластера

- **Назва проєкту:** `PLFM_RADAR` — **AERIS-10N Nexus** (`10.5 ГГц` X-Band PLFM фазована РЛС, 3 км)
- **Власник:** Дмитро (`dscodetesla@gmail.com`, GitHub `dscodetesla`)
- **Канонічний приватний R&D репозиторій:** `https://github.com/dscodetesla/plfm-radar-rnd` (`main`)
- **Інтеграційний форк-репозиторій:** `https://github.com/dscodetesla/PLFM_RADAR` (гілка `work/r02-integrated-2026-11-21` @ `33017f27`, заморожена база `checkpoint/rnd-2026-10-24` @ `a4840b40`)
- **Upstream джерело:** `https://github.com/NawfalMotii79/PLFM_RADAR` (`v2.0.2-p0-audit` @ `ca8c586`, `main` @ `62d4c556`, `develop` @ `2a9f716`, `feat/dual-range-v2` @ `1342ce7`)
- **База знань (Gemini Notebook):** `RF Hardware Design` (`notebooks/077cf4df-9686-42e3-909c-d0341e310a18`, 31 активне джерело)

## Фіксований апаратний скоуп (`AERIS-10N Nexus R0.1`)

| Включені в скоуп плати (4 шт.) | Шари / Матеріал | Виключені з PoC-скоупу (`AERIS-10E`) |
| :--- | :--- | :--- |
| `MainBoard` (`RADAR_Main_Board`) | 10L гібрид (`RO4350B 0.102 мм` + `FR-4` + `RO4450F`) | `10W GaN PA Board` (`16× QPA2962`, 591 Вт спокою, потрібен Copper Coin) |
| `Frequency Synthesizer` (`Clocks_Freq_Synth_board`) | 6L гібрид (`RO4350B` + `FR-4` + `RO4450F`) | `Slotted Waveguide 32×16` (`DFSWA.dwg`, ЧПК ±25 мкм + кварц/Al₂O₃) |
| `PowerBoard` (`PowerBoard`) | 2L `FR-4 1.5 мм`, мідь `4 oz` (`0.14 мм`) | — |
| `Patch Antenna Array 8×16` (`Patch_Anetnna_16_8`) | 4L (`RO4350B 0.508 мм` + `RO4450F 1.2 мм` + `RO4350B 0.11 мм`) | — |

## Інженерний кластер (Tailscale Mesh)

| Хост | Роль у проєкті | Ключовий інструментарій (`[V]`) |
| :--- | :--- | :--- |
| **`desk-tyan`** (`100.114.101.40`) | Основний вузол FPGA/CAD/GitHub/Graphify | `Vivado 2026.1` (`xc7a50tftg256-2`), `gh` CLI (`dscodetesla`), `graphify 0.9.108` (`7,464` вузлів), `g++`, `pytest` |
| **`X99MG`** (`100.64.169.22`) | Валідація Python/Lint/Verilator | `Python 3.14.4`, `pytest 9.2.0`, `uv 0.12.6`, `ruff 0.17.6`, `Verilator 5.054` (Vivado 2025.2 не має Artix-7) |
| **`dell-T3500`** (`100.64.169.99`) | Резервний Linux-вузол + `gemini-notebook-mcp` | `Python 3.14.4`, `pytest 9.2.0`, `ruff 0.17.6`, `Verilator 5.054` |
