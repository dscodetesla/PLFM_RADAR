# GUIDE — Посібник інженера з доопрацювання CAD, FPGA та STM32

## 1. Робота з EAGLE CAD (`.sch` / `.brd`)
- Редагування `RADAR_Main_Board.{sch,brd}`, `PowerBoard.{sch,brd}` та `Patch_Anetnna_16_8.{sch,brd}` виконувати виключно у нативному Autodesk EAGLE `7.6.0` (або сумісному) із обов'язковим прогоном ERC/DRC (`0` нових помилок) та експортом повного набору Gerber RS-274-X + Excellon `.drd` + `.mnt`/`.mnb`.
- Після будь-якої зміни `.brd` перевіряти парність контактів та відсутність зсувів через `python3 tools/manufacturing/audit.py --strict`.

## 2. Робота з Vivado 2026.1 (`9_Firmware/9_2_FPGA`)
- Повністю виключено використання `CLOCK_DEDICATED_ROUTE FALSE` та зниження `SEVERITY {Warning}` для `BIVC-1/NSTD-1/UCIO-1/PLIO-9`.
- Для `Bank 14` (`VCCO = 3.3 В`) зберігати `DIFF_TERM FALSE` (зовнішня термінація `R2..R12` 100 Ом) та `LVCMOS33` на `adc_pwdn` (`T5`).
- Топ-модуль збірки: `radar_system_top_50t`, який інстанціює ядро як `u_core` — усі винятки XDC (`LOCKED`, `reset_sync*_reg[*]`) мають починатися з `u_core/`.

## 3. Робота з прошивкою STM32 (`9_Firmware/9_1_Microcontroller`)
- При налаштуванні `ADAR1000` завжди використовувати 1-базові функції через перевірений `ADAR1000_Manager` (де виправлено `BIAS_EN=0`, `ADDR {0,2,1,3}`, `(channel-1U)` та `LDTX_OVERRIDE=0x02`).
- Підключати фазову таблицю [`ADAR1000_PcbPhaseLut.h`](9_Firmware/9_1_Microcontroller/9_1_1_C_Cpp_Libraries/ADAR1000_PcbPhaseLut.h) у `setBeamAngle` та виконувати `ADAR1000_BIST::runFullBist()` на старті передавача.
