# PLFM_RADAR R&D (`AERIS-10N Nexus` — 10.5 GHz X-Band Phased Array Radar)

Приватний інженерний репозиторій повної компіляції, верифікації та підготовки до виробництва **PoC → MVP** відкритої фазованої РЛС **AERIS-10N Nexus** (`10.5 ГГц`, 16-канальна ФАР, дальність 3 км, ПЛІС `XC7A50T-2FTG256`, МК `STM32F746ZGT7`).

> **Попередження про статус випуску:** `Draft / NOT_FOR_MANUFACTURE / NOT_FOR_FLASH` до закриття відкритих фізичних воріт [`MISSING_MATERIALS.md`](MISSING_MATERIALS.md) (`MISS-01..MISS-05`: нативний CAM-експорт `Gerber_Main_Board` і `Gerber_Patch_Antenna`, перетрасування тактів `C13→D13` і `C4→D4` або їх обґрунтування, аудит `XTAL3` / BOM MPNs та `X36` у EAGLE).

## 1. Ключові інженерні результати збірки R02 + Compilation

| Напрям | Верифікований результат (`[V]`) | Посилання на артефакт |
| :--- | :--- | :--- |
| **CAD / PCB Short Fix (`62d4c556`)** | Локалізовано й усунено КЗ `+5V0_0 ↔ GND` у `RADAR_Main_Board.brd` в точці `(54.619828125, 136.469828125)` мм біля `U8` (`AD8352ACPZ-R7`), `R166`, `C353` (`3453 == 3453` pads) | [`CAD_DIFF_62D4C55_AND_PATCH_FIX.md`](docs/manufacturing/CAD_DIFF_62D4C55_AND_PATCH_FIX.md) |
| **Patch 8×16 DFM Alignment** | Вирівняно зсув `-0.0800 мм` на `J9`, `J11`, `J13`, `J15` на точну сітку `15.00 + k·14.34 мм` у `.brd`, `.mnt` і `CPL.xlsx` (`64/64` GND pad parity) | [`Patch_Anetnna_16_8.brd`](4_Schematics%20and%20Boards%20Layout/4_6_Schematics/Antennas/Patch/8x16/Patch_Anetnna_16_8.brd) |
| **MCU `ADAR1000` + `BIST` + Phase LUT** | Виправлено 5 критичних багів (`0x030 BIAS_EN=0`, `ADDR {0,2,1,3}`, `(ch-1)` індексація, `0x028 LDTX_OVERRIDE=0x02`, `AGC uint8_t`), додано 10.5 ГГц RO4350B LUT (`-37.62°..+22.01°`) та BIST `CPLR_OUT→DET1..4` (`25/25` C/C++ тестів під `-Werror`) | [`ADAR1000_BIST.cpp`](9_Firmware/9_1_Microcontroller/9_1_1_C_Cpp_Libraries/ADAR1000_BIST.cpp), [`ADAR1000_PcbPhaseLut.h`](9_Firmware/9_1_Microcontroller/9_1_1_C_Cpp_Libraries/ADAR1000_PcbPhaseLut.h) |
| **FPGA XDC & Vivado 2026.1 Post-Route** | Bank 14 (`DIFF_TERM FALSE` на зовнішніх `R2..R12` + `T5 LVCMOS33`), чисті `D13`/`D4` MRCC, `u_core/` шляхи, `ft_clkout`; живий прогін Vivado 2026.1 на `desk-tyan`: **`WNS = +0.000 ns`, `WHS = +0.053 ns`, `WPWS = +0.361 ns`, `0` DRC Error/CritWarn (`PLFM_POST_ROUTE_GATE_PASS`)** | [`xc7a50t_ftg256.xdc`](9_Firmware/9_2_FPGA/constraints/xc7a50t_ftg256.xdc), [`production_gate.tcl`](9_Firmware/9_2_FPGA/scripts/50t/production_gate.tcl) |
| **CI / Автоматизовані тести** | GitHub Actions `AERIS-10 CI` (`4/4` jobs `PASS`: `ruff 0.17.6`, `pytest 269 passed`, `MCU 25/25`, `iverilog 27/27`) та `53/53` `unittest` аудиту | [`ci-tests.yml`](.github/workflows/ci-tests.yml), [`verify_repo.py`](verify_repo.py) |
| **Інвентаризація та SHA-256** | Повна інвентаризація джерел (`990+` файлів, `28` PDF, `31` NotebookLM джерело), реєстр прогалин `MISS-01..10`, маніфест `CHECKSUMS.sha256` | [`SOURCE_INVENTORY.md`](SOURCE_INVENTORY.md), [`MISSING_MATERIALS.md`](MISSING_MATERIALS.md), [`CHECKSUMS.sha256`](CHECKSUMS.sha256) |

## 2. Швидка навігація

Див. [`INDEX.md`](INDEX.md) для повного переліку всіх 20 документів управління та [`QUICKSTART.md`](QUICKSTART.md) для запуску верифікації на `desk-tyan`.
