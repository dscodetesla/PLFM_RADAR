# CHANGELOG — Історія ревізій та змін проєкту `PLFM_RADAR`

## `[2026-12-03]` — Повна R&D компіляція та приватний репозиторій `dscodetesla/plfm-radar-rnd`
- Створено/актуалізовано повний пакет із 20 кореневих документів (`INDEX.md`, `README.md`, `AGENT.md`, `IDENTITY.md`, `PROMPTS.md`, `CONTEXT.md`, `MEMORY.md`, `PLAN.md`, `CHANGELOG.md`, `STATE.md`, `TASK.md`, `MONITOR.md`, `JOB.md`, `SUBAGENTS.md`, `TODO.md`, `CHECKLIST.md`, `SPEC.md`, `QUICKSTART.md`, `GUIDE.md`, `COOKBOOK.md`).
- Додано [`SOURCE_INVENTORY.md`](SOURCE_INVENTORY.md), [`MISSING_MATERIALS.md`](MISSING_MATERIALS.md) (`MISS-01..MISS-10`), [`CHECKSUMS.sha256`](CHECKSUMS.sha256) та [`verify_repo.py`](verify_repo.py).

## `[2026-11-21]` — Інтегрована гілка `work/r02-integrated-2026-11-21` (`33017f27`, `dscodetesla/PLFM_RADAR`)
- `c5780cfe`: Виправлено 5 багів `ADAR1000_Manager` / `ADAR1000_AGC`, додано `ADAR1000_PcbPhaseLut.h` та `ADAR1000_BIST.{h,cpp}` (`25/25` C/C++ тестів під `-Werror`).
- `d7121b60`: Перенесено `RADAR_Main_Board.brd` із `62d4c556` (усунення КЗ `+5V0_0 ↔ GND`), вирівняно `J9, J11, J13, J15` на `-0.0800 мм` у `Patch_Anetnna_16_8.{brd,mnt}` і `CPL.xlsx`.
- `a5c19974`: Оновлено `xc7a50t_ftg256.xdc` (Bank 14 `DIFF_TERM FALSE` + `T5 LVCMOS33`, `D13`/`D4`, `u_core/`, `3.500 ns` FT2232H), `adc_clk_mmcm.xdc`, `build_50t.tcl`, `pre_bitstream_gate.tcl`, `check_fpga_clocks.py` (`53/53` тестів + `ruff 0.17.6`).
- `33017f27`: Додано 10 файлів `docs/project-context/` і тригери `work/**` у GitHub Actions (`#44890042844` `4/4 PASS`, `#44890042850` `PASS`).
- На `desk-tyan` фізично оновлено `graphify-out/graph.json` (`7,464` вузли, `16,211` ребер) та виконано нативний прогін `Vivado 2026.1` (`WNS=+0.000 ns`, `WHS=+0.053 ns`, `0` DRC Error/CritWarn).

## `[2026-10-24]` — Базова контрольна точка `checkpoint/rnd-2026-10-24` (`a4840b40` поверх `749bd0f8`)
- Очищення BOM/CPL, відновлення `PowerBoard X36`, створення `audit.py`, `check_fpga_clocks.py` та `production_gate.tcl`.

## `[2026-04-20 .. 2026-10-14]` — Upstream `NawfalMotii79/PLFM_RADAR`
- `v2.0.2-p0-audit` (`ca8c586`): передналагоджувальний реліз FPGA `2048-pt FFT` (512 бінів × 6 м = 3072 м) + `FT2232H` за замовчуванням (`PR #89`).
- `62d4c556`: усунення КЗ Layer-1 у `RADAR_Main_Board.brd` (без оновлення Gerber-архівів).
