# QUICKSTART — Швидке розгортання та перевірка за 5 хвилин

## 1. Клонування та перевірка цілісності (на `desk-tyan` або Linux-станції)
```bash
git clone https://github.com/dscodetesla/plfm-radar-rnd.git
cd plfm-radar-rnd
sha256sum -c CHECKSUMS.sha256
python3 verify_repo.py
```

## 2. Запуск усіх автоматизованих тестів
```bash
# 1. Виробничий аудит і перевірка XDC/такти
python3 -m unittest discover -s tools/manufacturing/tests -v
python3 tools/manufacturing/check_fpga_clocks.py --verify-xdc

# 2. Хост-тести прошивки STM32 (C11/C++17 з -Wall -Wextra -Werror)
make -C 9_Firmware/9_1_Microcontroller/tests clean test

# 3. Python лінтер і тести GUI / контрактів
ruff check .
pytest 9_Firmware/9_3_GUI/test_GUI_V65_Tk.py 9_Firmware/9_3_GUI/test_v7.py 9_Firmware/tests/cross_layer/test_cross_layer_contract.py -v

# 4. RTL-симуляція (якщо встановлено iverilog)
cd 9_Firmware/9_2_FPGA && bash run_regression.sh
```
