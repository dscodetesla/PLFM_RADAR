# PLAN — Дорожня карта від R02 Compilation до PoC та MVP

| Фаза | Зміст робіт | Вхідний гейт | Вихідний критерій приймання |
| :--- | :--- | :--- | :--- |
| **Фаза 0 (Виконано в R02)** | Інтеграція фіксів `MCU/BIST`, `CAD 62d4c556` + `Patch J9..J15`, `FPGA XDC/TCL`, `Vivado 2026.1` post-route, `Graphify 7,464`, `NotebookLM 31`, повна 20-док компіляція | `a4840b40` | `verify_repo.py PASS`, `CHECKSUMS.sha256 OK`, `GitHub CI PASS`, `Vivado WNS >= 0` |
| **Фаза 1 (Pre-Fab Blocker Gate)** | Досліди `#9` (`C13 vs D13`), `#10` (`C4 vs D4`), `#13` (`PowerBoard X36`), `#14` (`XTAL3` + BOM MPN `#175/#209`), фінальний `Vivado 2026.1` після ECO, свіжий EAGLE CAM (`G06`) | Фаза 0 | `0` DRC у нативному EAGLE, `check_fpga_clocks.py --require-pcb-match` = `0`, свіжі `Gerber_Main_Board` та `Gerber_Patch_Antenna` |
| **Фаза 2 (Замовлення PoC)** | Замовлення 4 плат Nexus на PCBWay Advanced HF (`RO4350B 0.102 мм`, Immersion Silver, імпедансні купони); рекомендована поетапна запайка 1-Quad → 16-Ch (`AERIS-10N`) | Фаза 1 | Отримання плат, вимір купонів `50 Ом / 100 Ом`, рентген LGA-88 `ADAR1000` |
| **Фаза 3 (Bench Bring-Up & HIL)** | Збірка `.elf/.bin` STM32 (`arm-none-eabi-gcc`), запуск `PowerBoard` → `-5V`/`-2.5V` → `+5V` → `ADF4382A LKDET` → `XC7A50T` → `ADAR1000_BIST`, тест на кутниковому відбивачі (300–500 м → 3 км) | Фаза 2 | `ADAR1000_BIST` spread `<= 0.5 дБ`, підтверджені R-D карти в `GUI_V65_Tk` |
| **Фаза 4 (Розвиток до MVP)** | Заголовок кадру USB з кутом/часом (`Issue #201`), апаратний таймер пачок (`PR #183`), калібрувальна таблиця в `AT93C46A` (`Issue #75`), інтеграція з ОПУ (`AAT-Tracker` / `P06`) | Фаза 3 | Стабільне азимутальне сканування ±45°, похибка кута `< 0.5°` |
