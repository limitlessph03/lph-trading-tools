# Limitless PH Tutorial Source: LPH Analysis & Risk Utilities Suite (MT4)

## 1. Quick Identity Card (What You Are Installing)
- **Tool Name:** LPH Analysis & Risk Utilities Suite (MT4)
- **Role:** Open-Position Pain Triage, Hedge Recovery Planning, Trade Manager & Tradability Filtering
- **Version & Platforms:** `v2.0.0 (Clean MT4)` (`MT4`)
- **Download Package:** `https://raw.githubusercontent.com/limitlessph03/lph-trading-tools/main/files/MT4_LPH_Institutional_Indicators_and_EAs.zip` (`ZIP • 5.1 MB`)
- **Supported Markets:** Account-wide multi-symbol monitoring (FX, Gold, Indices, Crypto)
- **Recommended Timeframes:** Any chart timeframe (Pain Dashboard monitors all open positions across the terminal)
- **Safety & Execution Classification:** ACTIVE ORDER / HEDGE EXECUTION EA -- verify in Strategy Tester & Demo before enabling AutoTrading on live funds.
- **Required MetaTrader Folder(s):** `MQL4/Experts/, MQL4/Indicators/`

## 2. Beginner Concept: Why Traders Use This Tool
A risk-control toolkit featuring the Open Position Pain/Risk Dashboard v4.4, Hedge Recovery Planners (v1.8/v2.0), Portfolio Pain Hedge Planner, Manual Tradability Filter (FX/Multi-Asset), and Manual Trade Manager Panel.

**Who should use it:** Traders managing open drawdown, multi-pair exposure, lot-sizing risk, or messy range markets.

### Core Engine Capabilities (Verified in Source Code)
- Open Position Pain Risk Dashboard v4.4 ranks every open ticket and symbol by composite 'Pain Score' (P/L, adverse ATR distance, volatility) and recommends REDUCE / HEDGE WAIT / MAIN DD DRIVER actions without placing any orders.
- Manual Tradability Advisor v0.10 / MultiAsset v0.20 classifies market state as ORDERLY / CAUTION / CHAOTIC using efficiency ratio (ER20), EMA crosses, and spread/ATR cost.
- Hedge Recovery Planner v2.0 DUAL_OUTCOME & TradeManager Panel assist manual recovery zone visualization and structured risk management.

## 3. Visual Chart Walkthrough (What Appears on Screen)
### Screen 1: `pain_risk_dashboard_fullscreen.jpg`
- **Visual Focus:** LPH Open Positions Pain Dashboard fullscreen triage view ranking worst tickets by Pain Score, symbol exposure summary, and action guide.
- **Image Reference (included in PDF & screenshots folder):** `screenshots/pain_risk_dashboard_fullscreen.jpg`

### Screen 2: `pain_risk_dashboard_eurusd_h4.jpg`
- **Visual Focus:** In-chart compact view of LPH Open Position Pain / Risk Dashboard overlaid cleanly in the upper right of EURUSDzero H4.
- **Image Reference (included in PDF & screenshots folder):** `screenshots/pain_risk_dashboard_eurusd_h4.jpg`

### Screen 3: `manual_tradability_usdchf.png`
- **Visual Focus:** LPH Manual Tradability Advisor showing ORDERLY regime (Score 90/100, ER20 0.37, Cross16 0, Spread/ATR 2.8%) on USDCHF.
- **Image Reference (included in PDF & screenshots folder):** `screenshots/manual_tradability_usdchf.png`

## 4. Exact Beginner Installation Steps (MT4 & MT5)
1. Download and extract the ZIP archive on your PC (do not run files from inside a ZIP preview).
2. Open MetaTrader 4 or MetaTrader 5 and click File -> Open Data Folder.
3. Open your target `MQL4/` or `MQL5/` subfolder inside the opened Data Folder.
4. Copy the compiled (`.ex4`/`.ex5`) and source (`.mq4`/`.mq5`) files into the exact destination(s): `MQL4/Experts/, MQL4/Indicators/`.
5. Copy `.set` preset files (lph multiasset tradability 2.set, lph multiasset tradability.set) into `Presets/` (`MQL4/Presets` or `MQL5/Presets`).
Finally, right-click Navigator -> Refresh (or restart MetaTrader) and drag the tool onto a chart.

## 6. Key Configuration Parameters & Verified Preset Examples
### Configuration Inputs for `LPH_Dynamic_PL_Audit_Patch 1.2.mq4` (MT4)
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

### Configuration Inputs for `LPH_Hedge_Recovery_Planner_v1_8_ADAPTIVE.mq4` (MT4)
Role: Read-Only Expert Advisor Dashboard — Places NO Orders | Total configurable inputs: 40

- `UseOnlyLosingTrades` (`bool` = `true`) -- true = average losing trades only
- `CloseAllUsesAllSymbolTrades` (`bool` = `true`) -- true = close-all projection includes winning/open trades too
- `MagicNumberFilter` (`int` = `-1`) -- -1 = all magic numbers
- `IncludeManualTrades` (`bool` = `true`) -- include magic number 0
- `RefreshSeconds` (`int` = `5`)
- `ProfitBufferMoney` (`double` = `5.0`) -- target close-all profit after recovery
- `UseBasketBasedTPSL` (`bool` = `true`) -- true = TP/SL based on close-all basket P/L, not pure ATR
- `HedgeSL_CloseAllLossMoney` (`double` = `-100.0`) -- close-all loss target if hedge fails at SL
- `MaxBasketTargetATR` (`double` = `4.00`) -- flag target as too far if BE/profit target is beyond this ATR distance
- `ATRTimeframe` (`int` = `PERIOD_H1`)
- `ATRPeriod` (`int` = `14`)
- `ConservativeTargetATR` (`double` = `0.50`)
- `BalancedTargetATR` (`double` = `1.00`)
- `ExtendedTargetATR` (`double` = `1.50`)
- `HedgeSL_ATR_Multiple` (`double` = `0.75`)
- `WorstGuardSL_ATR_Multiple` (`double` = `0.50`)

### Verified `.set` Presets Ready to Load
- **`lph multiasset tradability 2.set`**: InpSymbolsCSV=XAUUSDzero,EURUSDzero,EURCHFzero,USDCADzero,USDCHFzero,BTCUSD,GBPUSDzero,XAGUSDzero,NAS100,SP500,AUDUSDzero,NZDUSDzero, InpScanMarketWatch=false, InpMaxAssets=12, InpEvaluationTF=60, InpHistoryBars=240
- **`lph multiasset tradability.set`**: InpSymbolsCSV=EURUSDzero,GBPUSDzero,AUDUSDzero,USDCADzero,USDCHFzero,USDJPYzero,XAUUSD,BTCUSD,NAS100,SP500,CADJPYzero,USWTIzero, InpScanMarketWatch=false, InpMaxAssets=23, InpEvaluationTF=60, InpHistoryBars=240

## 7. Best Practices & Common Beginner Mistakes to Avoid
- Dedicate a clean blank chart (or load `TGT. 3 LPH_Open Positions Pain Dashboard whole page.tpl`) for full-screen Pain Dashboard triage.
- Use Manual Tradability BEFORE taking discretionary setups — avoid entering during CHAOTIC / high spread-to-ATR conditions.
- Keep analytics dashboards (no trading) separate from optional execution helpers (`LPH_TradeManager_Panel`).
- **Honest Note:** Collection contains BOTH read-only triage dashboards (`Open_Position_Pain_Risk_Dashboard`, `Hedge_Recovery_Planner`, `Manual_Tradability`) AND optional manual execution utilities (`TradeManager_Panel`).
- **Honest Note:** Cleaned in this update to remove all duplicate `- Copy` artifacts and compile missing `.ex4` binaries.
- Never confuse analytical probabilities, zones, or orderbook walls with automatic buy/sell signals or profit guarantees.
