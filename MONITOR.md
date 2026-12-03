# MONITOR — Стан хостів, CI/CD, Graphify та бази знань

| Контур моніторингу | Ідентифікатор / Шлях | Стан | Метрики |
| :--- | :--- | :---: | :--- |
| **Хост `desk-tyan`** | `100.114.101.40` (DC `739c694f-...`) | **Online** | `Vivado 2026.1` (`xc7a50tftg256-2`), `gh` CLI OK (`dscodetesla`), `graphify 0.9.108` |
| **Хост `X99MG`** | `100.64.169.22` (DC `9afcea53-...`) | **Online** | `Python 3.14.4`, `pytest 9.2.0`, `ruff 0.17.6`, `Verilator 5.054` (токен `gh` потребує оновлення) |
| **Хост `dell-T3500`** | `100.64.169.99` (DC `6b41447b-...`) | **Online** | `Python 3.14.4`, `pytest 9.2.0`, `ruff 0.17.6`, `Verilator 5.054`, `gemini-notebook-mcp` |
| **GitHub Actions CI** | `dscodetesla/PLFM_RADAR` (`33017f27`) | **PASS** | Run `#44890042844` (`4/4` jobs `success`), Run `#44890042850` (`success`) |
| **Graphify (`desk-tyan`)** | `.../PLFM_RADAR-rnd-20261024/graphify-out/` | **Synced** | `graph.json` (`8.7 МБ`, `7,464` вузлів, `16,211` ребер, `286` спільнот Leiden) |
| **Gemini Notebook** | `RF Hardware Design` (`notebooks/077cf4df-...`) | **Synced** | `31` активне джерело (`~890 тис.` токенів, 12 томів повних PDF-даташитів) |
