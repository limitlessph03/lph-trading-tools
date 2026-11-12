# Limitless PH Tutorial Source: LPH MT5 Analysis & Risk Utilities (EAs)

## 1. Quick Identity Card (What You Are Installing)
- **Tool Name:** LPH MT5 Analysis & Risk Utilities (EAs)
- **Role:** Native MT5 Expert-Format Risk Dashboards, OrderBook API EA, MacroBridge & Trade Manager
- **Version & Platforms:** `v2.0.0 (Clean MT5)` (`MT5`)
- **Download Package:** `https://raw.githubusercontent.com/limitlessph03/lph-trading-tools/main/files/LPH_MT5_Analysis_and_Risk_Utilities.zip` (`ZIP • 578 KB`)
- **Supported Markets:** Account-wide multi-symbol monitoring, XAUUSD, PAXGUSDT, FX
- **Recommended Timeframes:** H1 / H4 / D1 depending on module
- **Safety & Execution Classification:** ACTIVE ORDER / HEDGE EXECUTION EA -- verify in Strategy Tester & Demo before enabling AutoTrading on live funds.
- **Required MetaTrader Folder(s):** `MQL5/Experts/`

## 2. Beginner Concept: Why Traders Use This Tool
Compiled MT5 Expert-format toolkit combining read-only analytics/risk EAs (Pain Risk Dashboard v4.4, Gold Retrace v2.50, Extension Probability Map, PAXG Cluster Mode OrderBook, MacroBridge) with manual trade/pending helpers (TradeManager Panel, Weekend Open Pending).

**Who should use it:** MetaTrader 5 traders running native 64-bit account-risk triage dashboards, Binance PAXG live walls, or trade management panels.

### Core Engine Capabilities (Verified in Source Code)
- Cleanly strips accidental `.ex4` binary that slipped into the earlier MT5 EA zip.
- Adds compiled `.ex5` binaries for `LPH_TradeManager_Panel` and `LPH_Dynamic_PL_Audit_Patch 1.2`, plus upgrades `LPH_GoldRetrace_Context_MT5` to v2.50.
- Omits broken/uncompilable `LPH_Hedge_Recovery_Planner_v2_1_MT5.mq5` (19 MetaEditor5 errors) until fixed.

## 3. Visual Chart Walkthrough (What Appears on Screen)
### Screen 1: `pain_risk_dashboard_fullscreen.jpg`
- **Visual Focus:** LPH Open Positions Pain Risk Dashboard fullscreen layout showing per-ticket pain scores and symbol exposure triage.
- **Image Reference (included in PDF & screenshots folder):** `screenshots/pain_risk_dashboard_fullscreen.jpg`

### Screen 2: `manual_tradability_usdchf.png`
- **Visual Focus:** Tradability state filter companion output (`ORDERLY / CAUTION / CHAOTIC`) paired with MT5 account risk workflow.
- **Image Reference (included in PDF & screenshots folder):** `screenshots/manual_tradability_usdchf.png`

## 4. Exact Beginner Installation Steps (MT4 & MT5)
1. Download and extract the ZIP archive on your PC (do not run files from inside a ZIP preview).
2. Open MetaTrader 4 or MetaTrader 5 and click File -> Open Data Folder.
3. FIRST copy required `.mqh` headers (LPH_MacroTechnical_Core.mqh) into `Include/` matching your platform (`MQL4/Include` for MT4 or `MQL5/Include` for MT5).
4. Copy the compiled (`.ex4`/`.ex5`) and source (`.mq4`/`.mq5`) files into the exact destination(s): `MQL5/Experts/`.
5. Copy `.set` preset files (LPH_MacroBridge_Default.set, LPH_v4_4_FX_Majors.set, LPH_v4_4_XAUUSD_Gold.set, PAXG-Binance orderbook price walls.set) into `Presets/` (`MQL4/Presets` or `MQL5/Presets`).
7. Open Tools -> Options -> Expert Advisors, enable 'Allow WebRequest for listed URL', and add: https://api.binance.com.
Finally, right-click Navigator -> Refresh (or restart MetaTrader) and drag the tool onto a chart.

## 6. Key Configuration Parameters & Verified Preset Examples
### Configuration Inputs for `LPH_Dynamic_PL_Audit_Patch 1.2.mq5` (MT5)
Role: Read-Only Expert Advisor Dashboard — Places NO Orders | Total configurable inputs: 14

- `AtrPeriod` (`int` = `14`)
- `AtrMultiplier` (`double` = `0.15`)
- `AuditTimeframe` (`ENUM_TIMEFRAMES` = `PERIOD_CURRENT`)
- `MinimumCashTolerance` (`double` = `0.02`)
- `SystemToleranceFactor` (`double` = `1.00`)
- `IncludeSwapCommission` (`bool` = `true`)
- `MaxRowsOnChart` (`int` = `30`)
- `EnableTimerRefresh` (`bool` = `true`)
- `TimerRefreshSeconds` (`int` = `2`)
- `ClearCommentOnRemove` (`bool` = `true`)
- `UseAtrTolerance` (`bool` = `false`)
- `RateDriftPercent` (`double` = `0.20`)
- `MaxCommissionPerLot` (`double` = `8.0`)
- `MaxSwapPerLotPerDay` (`double` = `25.0`)

### Configuration Inputs for `LPH_ExtensionProbabilityMap_EA.mq5` (MT5)
Role: Read-Only Expert Advisor Dashboard — Places NO Orders | Total configurable inputs: 16

- `InpATRPeriod` (`int` = `14`) -- D1 ATR period
- `InpMinMoveATR` (`double` = `1.00`) -- event: |close-close[prev]| >= this * ATR
- `InpMinRangeATR` (`double` = `1.50`) -- event: daily range >= this * ATR (big candle)
- `InpMaxFwdDays` (`int` = `5`) -- forward window (days) for extension stats
- `InpMinEvents` (`int` = `20`) -- minimum events per bucket for a valid % (else '--')
- `InpVolMA_Period` (`int` = `20`) -- D1 Volume MA Period
- `InpHighVolRatio` (`double` = `1.25`) -- High Volume Threshold (e.g. 1.25x of 20-day Avg)
- `InpShowPanel` (`bool` = `true`) -- show HUD panel on chart
- `InpSimpleMode` (`bool` = `true`) -- trader view: big verdict + key numbers (false = full grid)
- `InpEvalBar` (`ENUM_EVAL_BAR` = `EVAL_AUTO_SWITCH`) -- Evaluation Context (Today / Yesterday / Auto)
- `InpPanelCorner` (`ENUM_BASE_CORNER` = `CORNER_LEFT_UPPER`)
- `InpPanelX` (`int` = `15`)
- `InpPanelY` (`int` = `30`)
- `InpWriteReport` (`bool` = `true`) -- write the Markdown report
- `InpReportFolder` (`string` = `"Research"`) -- subfolder under MQL5\Files
- `InpWriteEventLog` (`bool` = `true`) -- include per-event log in the report

### Verified `.set` Presets Ready to Load
- **`LPH_MacroBridge_Default.set`**: MacroAPIUrl=https://limitless-ph-heatmap.onrender.com/api/mt4/macro-heatmap, ReadOnlyAPIToken=, FetchIntervalSeconds=120, RequestTimeoutMilliseconds=5000, StaleWarningHours=12
- **`LPH_v4_4_FX_Majors.set`**: Section_Display=----- DISPLAY -----, Show_Dashboard=1, RefreshSeconds=5, FullscreenDashboard=1, CleanBlankChartMode=1
- **`LPH_v4_4_XAUUSD_Gold.set`**: Section_Display=----- DISPLAY -----, Show_Dashboard=1, RefreshSeconds=3, FullscreenDashboard=1, CleanBlankChartMode=1
- **`PAXG-Binance orderbook price walls.set`**: ApiBaseUrl=https://api.binance.com, BinanceSymbol=PAXGUSDT, DepthLimit=2000, RefreshSeconds=20, RequestTimeoutMs=5000

## 7. Best Practices & Common Beginner Mistakes to Avoid
- Install everything inside `MT5/Experts/` into `MQL5/Experts/`, and copy `MT5/Include/*.mqh` into `MQL5/Include/`.
- Check each EA's banner before enabling Algo Trading: Pain Dashboard, GoldRetrace, ExtensionMap, MacroBridge, and PAXG OrderBook EA place ZERO orders even though they run in Experts.
- Enable WebRequest URLs before launching PAXG Cluster Mode or MacroBridge.
- **Honest Note:** Clean `.ex5` compilation verified across every shipped `.mq5` file in this bundle.
- **Honest Note:** Distinguish read-only dashboards from optional active execution tools (`LPH_TradeManager_Panel`, `LPH_Weekend_Open_Pending`) before clicking Algo Trading.
- Never confuse analytical probabilities, zones, or orderbook walls with automatic buy/sell signals or profit guarantees.
