# STATE — Поточний інженерний стан проєкту (`2026-12-03`)

- **Загальний статус:** `Draft / R02 Integrated + Compilation Verified` | **`NOT_FOR_MANUFACTURE`** | **`NOT_FOR_FLASH`**

| Підсистема / Гейт | Статус | Доказ `[V]` / Причина блокування |
| :--- | :---: | :--- |
| **Scope Lock (`G01`: 4 плати Nexus)** | **PASS** `[V]` | Main 10L, Synth 6L, Power 2L, Patch 8×16 4L (`QPA2962` PA і `Waveguide` виключено) |
| **BOM / CPL Cardinality (`G02`)** | **PASS** `[V]` | `audit.py` перевіряє `791/709` Main, `184/174` Synth, `313/276` Power, `16/16` Patch |
| **CAD Short & Patch DFM (`G03`)** | **PASS** `[V]` | `62d4c556` у `.brd` (`+0.200 мм` зазор `+5V0_0`); `J9..J15` на сітці `14.340 мм` (`64/64` GND) |
| **Python, Ruff & CI (`G04`)** | **PASS** `[V]` | GitHub Actions `#44890042844` (`4/4` jobs), `#44890042850`; `ruff 0` помилок, `269 pytest`, `53 unittest` |
| **MCU Firmware & BIST (`G05`)** | **PASS** `[V]` | `ADAR1000_Manager` (5 фіксів), `ADAR1000_PcbPhaseLut.h`, `ADAR1000_BIST` (`25/25` під `-Werror`) |
| **FPGA XDC & Vivado 2026.1 (`G07/G10/G11`)** | **PASS (RTL/XDC)** `[V]` | `WNS = +0.000 ns`, `WHS = +0.053 ns`, `WPWS = +0.361 ns`, `112/120 DSP`, `0` DRC Error/CritWarn |
| **Fresh CAM Gerbers (`G06` / `G08`)** | **BLOCKED** `[?]` | `Gerber_Main_Board` (`17.06.2026`) містить старе КЗ; `Gerber_Patch_Antenna` не оновлено після фіксу `J9..J15` |
| **PCB Clock Pins (`G09`: `#9/#10`)** | **BLOCKED** `[Proposal]` | XDC використовує чисті `D13`/`D4`, але в `RADAR_Main_Board.brd` досі розведені `C13`/`C4` (`MISS-03`) |
| **Native CAD `X36` & `XTAL3`/MPNs (`#13/#14`)** | **BLOCKED** `[?]` | Потрібен нативний EAGLE ERC/DRC для `PowerBoard X36`, `XTAL3` (`NX3215SA` vs `NX3225GD`) та фікс BOM `#175/#209` |
