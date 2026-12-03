# PROMPTS — Каталог відтворюваних інженерних промптів

## 1. Нативний Vivado 2026.1 Batch Gate (без waivers)
```text
На хості desk-tyan у ізольованій директорії /tmp/plfm_vivado_r02_run/ запусти /home/user/AMDDesignTools/2026.1/Vivado/bin/vivado -mode batch під xc7a50tftg256-2 з production_gate.tcl, Bank 14 (DIFF_TERM FALSE + T5 LVCMOS33) і перевір WNS/WHS/WPWS та 0 DRC Error/CritWarn.
```

## 2. Геометричний аудит `.brd` та фазовий баланс 10.5 ГГц
```text
Розпарсь XML <signal>/<wire layer="1"> у RADAR_Main_Board.brd та Patch_Anetnna_16_8.brd, обчисли довжини L_k (мм), lambda_g за Hammerstad-Jensen (RO4350B h=0.102 мм), фазовий розбаланс на 10.5 ГГц і згенеруй 6/7-бітні коди компенсації ADAR1000.
```

## 3. Запит до мультимодального графа знань Graphify (`desk-tyan`)
```bash
/home/user/.local/bin/graphify query "G01 G08 C13 D13 Bank14 X36 ADAR1000_BIST" --budget 800 --graph /home/user/projects/PLFM_RADAR-rnd-20261024/graphify-out/graph.json
```

## 4. Запит до Gemini Notebook (`RF Hardware Design`) щодо регістрів і стеку
```text
Звір за повним даташитом ADAR1000 (0x00-0x4F) та ADTR1107 послідовність запирання VGG_PA=-2.5V (0x85) перед подачею +5V VDD_PA і перевір 4-mil RO4350B Process Dk=3.33 ± 0.05 для купонів PCBWay.
```
