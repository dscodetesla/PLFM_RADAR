# JOB — Відтворювані пакетні завдання та команди перевірки

| Назва завдання | Команда запуску | Очікуваний результат |
| :--- | :--- | :--- |
| **Верифікація репозиторію** | `python3 verify_repo.py` | Перевірка всіх 20 документів, `state.json`, `0` входжень `Rev-ECO1`, `CHECKSUMS.sha256` |
| **Аудит виробництва (Strict)** | `python3 tools/manufacturing/audit.py --strict --output /tmp/audit.json` | Перевірка 4 плат Nexus; повертає `1`, доки відкритий `G06` (`gerber_stale`) |
| **Аудит тактування FPGA** | `python3 tools/manufacturing/check_fpga_clocks.py --verify-xdc` | `PASS` (`0`) на валідних XDC; `--require-pcb-match` повертає `1` до закриття `#9/#10` |
| **Юніт-тести виробництва** | `python3 -m unittest discover -s tools/manufacturing/tests -v` | `53/53 OK` |
| **MCU C/C++ тести** | `make -C 9_Firmware/9_1_Microcontroller/tests clean test` | `25/25 PASS` під `-Wall -Wextra -Werror` |
| **Python GUI & Contracts** | `uv run pytest 9_Firmware/9_3_GUI/test_GUI_V65_Tk.py 9_Firmware/9_3_GUI/test_v7.py 9_Firmware/tests/cross_layer/test_cross_layer_contract.py -v` | `269 passed, 3 skipped` |
| **FPGA iverilog регресія** | `cd 9_Firmware/9_2_FPGA && bash run_regression.sh` | `27/27 PASS` |
| **Vivado 2026.1 Post-Route** | `/home/user/AMDDesignTools/2026.1/Vivado/bin/vivado -mode batch -source 9_Firmware/9_2_FPGA/scripts/50t/build_50t.tcl` | `WNS >= 0`, `WHS >= 0`, `0 DRC Error/CritWarn`, `PLFM_POST_ROUTE_GATE_PASS` |
