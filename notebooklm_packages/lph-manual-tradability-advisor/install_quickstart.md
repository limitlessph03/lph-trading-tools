# Universal Installation & Configuration Guide (MT4 & MT5)

Limitless PH tools fall into **four distinct MetaTrader file categories**. Putting an Expert Advisor into `Indicators/` (or an Indicator into `Experts/`) is the #1 reason tools fail to attach or appear greyed out. Always follow the folder rules inside each tool's `INSTALL_README.txt`.

---

## 1. Know Where Each File Belongs

| Package Subfolder / Extension | MetaTrader 4 Destination | MetaTrader 5 Destination | Purpose |
| :--- | :--- | :--- | :--- |
| `Indicators/` (`.mq4`, `.ex4`, `.mq5`, `.ex5`) | `<MT4 Data Folder>/MQL4/Indicators/` | `<MT5 Data Folder>/MQL5/Indicators/` | Custom chart overlays, oscillators, Zones, TrendFib, Multi-Scanners |
| `Experts/` (`.mq4`, `.ex4`, `.mq5`, `.ex5`) | `<MT4 Data Folder>/MQL4/Experts/` | `<MT5 Data Folder>/MQL5/Experts/` | Dashboards using `OnTick()` (GoldRetrace, Pain Risk, PAXG OrderBook EA, Hedge Guard) |
| `Include/` (`.mqh`) | `<MT4 Data Folder>/MQL4/Include/` | `<MT5 Data Folder>/MQL5/Include/` | Shared libraries (`LPH_MacroTechnical_Core.mqh`, `LPH_MQL4Compat.mqh`) |
| `Presets/` (`.set`) | `<MT4 Data Folder>/MQL4/Presets/` | `<MT5 Data Folder>/MQL5/Presets/` | Saved input configurations tuned by asset class |
| `Templates/` (`.tpl`) | `<MT4 Data Folder>/templates/` | `<MT5 Data Folder>/Profiles/Templates/` | Saved chart layouts (**NOTE: MT4 & MT5 `.tpl` files are NOT interchangeable**) |

> **Important Rule on Non-Trading Expert Advisors (`Experts/`):**
> Several Limitless PH tools (`LPH_GoldRetrace_Context`, `LPH_Open_Position_Pain_Risk_Dashboard`, `LPH_ExtensionProbabilityMap_EA`, `LPH_MacroBridge_EA`, `PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE`) are packaged in `Experts/` because they use MetaTrader's timer/tick loop or `WebRequest`. **They place ZERO trades.** Only `LPH_ComputationalHedgeGuard`, `LPH_TradeManager_Panel`, and `LPH_Weekend_Open_Pending` execute/manage orders when enabled.

---

## 2. Step-by-Step Installation (Beginner Checklist)

1. **Download and extract** the `.zip` archive to a normal desktop/Downloads folder first (do not open files directly inside the compressed ZIP preview).
2. Inside MetaTrader 4 or MetaTrader 5, click **File -> Open Data Folder**.
3. If the ZIP contains an **`Include/`** folder (`.mqh` files), copy those `.mqh` files into `MQL4/Include/` or `MQL5/Include/` **FIRST**. Never copy MT4 headers into MT5 or vice versa.
4. Copy **`.ex4` + `.mq4`** (or **`.ex5` + `.mq5`**) from `Indicators/` into `MQL4/Indicators/` (or `MQL5/Indicators/`).
5. Copy files from `Experts/` into `MQL4/Experts/` (or `MQL5/Experts/`).
6. Copy **`.set`** preset files into `MQL4/Presets/` (or `MQL5/Presets/`).
7. On MT4, copy **`.tpl`** template files into `<MT4 Data Folder>/templates/` (the top-level folder beside `MQL4/`, **not** inside `MQL4/`).
8. In MetaTrader, right-click **Indicators** (and **Expert Advisors**) in the **Navigator** panel (`Ctrl+N`) and click **Refresh** — or restart MetaTrader cleanly.

---

## 3. Enabling `WebRequest` URLs (Required Only for Live Feed EAs)

Only EAs that fetch external HTTP feeds require URL whitelisting (`PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE` and live `LPH_MacroBridge_EA` API mode). Pure indicators never require `WebRequest`.

1. Open **Tools -> Options -> Expert Advisors**.
2. Check **Allow algorithmic trading** (if using an EA dashboard) and **Allow WebRequest for listed URL**.
3. Add required hosts explicitly, for example:
   - `https://api-gcp.binance.com`
   - `https://api.binance.com`
   - `https://data-api.binance.vision`
4. Click **OK** and re-attach the EA to your chart.

---

## 4. Loading `.set` Presets & Recompiling Safely in MetaEditor

- **Loading a `.set` Preset:** Drag the indicator/EA onto your chart -> open the **Inputs** tab -> click **Load** -> select the `.set` preset file (e.g., `auto trendfib_volume gold.set` or `LPH_Institutional_Zones_FX.set`) -> click **OK**.
- **Compiling Source (Only Needed If Modifying Inputs):** Every updated package ships precompiled `.ex4`/`.ex5` binaries. If you edit source, press **F4** in MetaTrader to launch MetaEditor -> open the `.mq4`/`.mq5` file -> press **F7 (Compile)** and confirm `0 errors` in the Errors tab before refreshing Navigator.

---

## 5. Common Setup Mistakes & Quick Fixes

- **"Indicator not showing in Navigator -> Indicators":** Check if the tool is an EA (`OnTick()` — e.g., Gold Retrace, Pain Dashboard, PAXG OrderBook EA) and move it to `MQL4/Experts` or `MQL5/Experts`.
- **"Compile error on `LPH_MacroTechnical_Core.mqh` in MT5":** You have the older MT4 header in `MQL5/Include/`. Replace it with the verified MQL5-safe `LPH_MacroTechnical_Core.mqh` (`36.8 KB`) shipped in our updated MT5 ZIPs.
- **"Empty probabilities / small `n` sample counts":** Scroll left on the chart or open **Tools -> Options -> Charts** and increase *Max bars in chart*, then ensure target symbols are visible in **Market Watch (`Ctrl+M`)** for multi-pair scanners.
- **"PAXG Dashboard CSV indicator shows waiting":** Switch to `PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE` (live Binance API EA) unless an external script writes `Common/Files/paxg_data.csv`.
