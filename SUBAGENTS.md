# SUBAGENTS — Архітектура делегування та ізоляції робочих потоків

## Принципи делегування
1. **Ізоляція файлової системи:** Кожен потік змін працює у власному `git worktree` або в ізольованій гілці; базове дерево `/home/user/projects/PLFM_RADAR-rnd-20261024` (`checkpoint/rnd-2026-10-24`) ніколи не модифікується напряму.
2. **Розподіл ролей на кластері:**
   - **CAD / CAM Auditor (`desk-tyan`):** XML-парсинг `.sch/.brd`, розрахунок зазорів і довжин НВЧ-трас, перевірка `CPL.xlsx` та `.mnt`.
   - **FPGA / Vivado Runner (`desk-tyan`):** `Vivado 2026.1` синтез/трасування без waivers, аудит XDC/CDC, `Verilator` lint на `X99MG`/`dell-T3500`.
   - **MCU / RF BIST Architect (`desk-tyan`):** драйвери `ADAR1000`, `ADF4382A`, `ADAR1000_BIST`, `ADAR1000_PcbPhaseLut`, хост-тести `-Werror`.
   - **Knowledge & Graph Maintainer:** екстракція PDF-даташитів у `Gemini Notebook` (`RF Hardware Design`) та збагачення `graphify-out/graph.json`.
3. **Захист від петель (Anti-Loop):** Будь-яка виявлена розбіжність фіксується як окремий артефакт/дослід, а не ховається через повторні ретраї або ослаблення перевірок.
