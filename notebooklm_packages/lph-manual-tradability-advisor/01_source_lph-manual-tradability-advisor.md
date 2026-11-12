# Limitless PH Tutorial Source: LPH Manual Tradability Advisor & Multi-Asset Filter (v0.10 / v0.20)

## 1. Quick Identity Card (What You Are Installing)
- **Tool Name:** LPH Manual Tradability Advisor & Multi-Asset Filter (v0.10 / v0.20)
- **Role:** Regime Orderliness, Chop & Spread-Cost Gatekeeper (Included in Risk Utilities & Indicator Libraries)
- **Version & Platforms:** `v0.10 / v0.20` (`MT4 / MT5`)
- **Download Package:** `https://raw.githubusercontent.com/limitlessph03/lph-trading-tools/main/files/MT4_LPH_Institutional_Indicators_and_EAs.zip` (`ZIP • 5.1 MB`)
- **Supported Markets:** Single-chart (`v0_10`) or 20-asset scanner (`MultiAsset v0_20`) across FX, Gold, and Indices
- **Recommended Timeframes:** H1 closed bars (2-bar regime confirmation)
- **Safety & Execution Classification:** PURE DECISION SUPPORT / ANALYTICS -- Places ZERO automatic trades or orders.
- **Required MetaTrader Folder(s):** `MQL4/Indicators/, MQL5/Indicators/`

## 2. Beginner Concept: Why Traders Use This Tool
Prevents forced trades in choppy or expensive spreads by grading market regime orderliness 0–100 using Efficiency Ratio (ER20), moving average cross count (Cross16), ATR volatility ratio, and Spread/ATR% cost.

**Who should use it:** Discretionary trend and pullback traders who struggle with losing streaks in sideways chop.

### Core Engine Capabilities (Verified in Source Code)
- Labels market regime as `ORDERLY` (clean directional structure), `CAUTION` (mixed/elevated cost), or `CHAOTIC` (excess chop / high crosses / extreme cost).
- `v0_20 MultiAsset` scans 20 instruments in one right-hand table displaying State, Score/100, ER20, X16, ATRx, and Cost%.
- Displays explicit safety footer: `NEWS / PROP FLOOR: MANUAL CHECK — ADVISORY ONLY. NOT A TRADE SIGNAL.`

## 3. Visual Chart Walkthrough (What Appears on Screen)
### Screen 1: `manual_tradability_usdchf.png`
- **Visual Focus:** LPH Manual Tradability single-chart panel showing ORDERLY Score 90/100, ER20 0.37, Cross16 0, ATR ratio 1.44x, Spread/ATR 2.8%.
- **Image Reference (included in PDF & screenshots folder):** `screenshots/manual_tradability_usdchf.png`

### Screen 2: `multi_asset_tradability_table.png`
- **Visual Focus:** Bottom-right Multi-Asset Tradability table ranking 20 pairs (ORDERLY 7, CAUTION 13, CHAOTIC 0) alongside LPH scanners.
- **Image Reference (included in PDF & screenshots folder):** `screenshots/multi_asset_tradability_table.png`

## 4. Exact Beginner Installation Steps (MT4 & MT5)
1. Download and extract the ZIP archive on your PC (do not run files from inside a ZIP preview).
2. Open MetaTrader 4 or MetaTrader 5 and click File -> Open Data Folder.
3. Open your target `MQL4/` or `MQL5/` subfolder inside the opened Data Folder.
4. Copy the compiled (`.ex4`/`.ex5`) and source (`.mq4`/`.mq5`) files into the exact destination(s): `MQL4/Indicators/, MQL5/Indicators/`.
5. Copy `.set` preset files (lph multiasset tradability 2.set, lph multiasset tradability.set) into `Presets/` (`MQL4/Presets` or `MQL5/Presets`).
Finally, right-click Navigator -> Refresh (or restart MetaTrader) and drag the tool onto a chart.

## 5. MT4 vs MT5 Parity Differences (Important Honest Disclosure)
- MT4 components: LPH_Manual_Tradability_Advisor_v0_10_MT4.mq4 (0.10), LPH_Manual_Tradability_MultiAsset_MT4_v0_20.mq4 (0.20); MT5 components: LPH_Manual_Tradability_Advisor_v0_10.mq5 (0.10), LPH_Manual_Tradability_MultiAsset_MT5_v0_20.mq5 (0.20).

## 6. Key Configuration Parameters & Verified Preset Examples
### Configuration Inputs for `LPH_Manual_Tradability_Advisor_v0_10.mq5` (MT5)
Role: Custom Chart / Separate-Window Indicator (Non-Trading) | Total configurable inputs: 8

- `InpEvaluationTF` (`ENUM_TIMEFRAMES` = `PERIOD_H1`)
- `InpHistoryBars` (`int` = `240`)
- `InpRefreshSeconds` (`int` = `20`)
- `InpStaleQuoteSeconds` (`int` = `180`)
- `InpPanelCorner` (`ENUM_BASE_CORNER` = `CORNER_RIGHT_UPPER`)
- `InpPanelX` (`int` = `20`)
- `InpPanelY` (`int` = `35`)
- `InpWriteResearchLog` (`bool` = `false`)

### Configuration Inputs for `LPH_Manual_Tradability_Advisor_v0_10_MT4.mq4` (MT4)
Role: Custom Chart / Separate-Window Indicator (Non-Trading) | Total configurable inputs: 9

- `InpEvaluationTF` (`ENUM_TIMEFRAMES` = `PERIOD_H1`)
- `InpHistoryBars` (`int` = `240`)
- `InpRefreshSeconds` (`int` = `20`)
- `InpStaleQuoteSeconds` (`int` = `180`)
- `InpPanelCorner` (`ENUM_BASE_CORNER` = `CORNER_RIGHT_UPPER`)
- `InpPanelX` (`int` = `20`)
- `InpPanelY` (`int` = `35`)
- `InpWriteResearchLog` (`bool` = `false`)
- `InpPriorSpreadFallback` (`bool` = `true`)

### Verified `.set` Presets Ready to Load
- **`lph multiasset tradability 2.set`**: InpSymbolsCSV=XAUUSDzero,EURUSDzero,EURCHFzero,USDCADzero,USDCHFzero,BTCUSD,GBPUSDzero,XAGUSDzero,NAS100,SP500,AUDUSDzero,NZDUSDzero, InpScanMarketWatch=false, InpMaxAssets=12, InpEvaluationTF=60, InpHistoryBars=240
- **`lph multiasset tradability.set`**: InpSymbolsCSV=EURUSDzero,GBPUSDzero,AUDUSDzero,USDCADzero,USDCHFzero,USDJPYzero,XAUUSD,BTCUSD,NAS100,SP500,CADJPYzero,USWTIzero, InpScanMarketWatch=false, InpMaxAssets=23, InpEvaluationTF=60, InpHistoryBars=240

## 7. Best Practices & Common Beginner Mistakes to Avoid
- Use `ORDERLY` as a pre-trade permission filter before looking for entries with TrendFib, Zones, or MacroTechnical.
- Respect the `Cost%` (Spread-to-ATR) column during rollover/Asian hours so spread friction does not eat expected edge.
- Never mistake an `ORDERLY` score for direction — it measures *tradability/structure quality*, not Bullish vs Bearish.
- **Honest Note:** Does NOT automatically check economic news calendar or prop-firm daily loss floor — always verify those manually as reminded on-screen.
- **Honest Note:** Installed under `MQL4/Indicators` or `MQL5/Indicators` (non-trading indicator).
- Never confuse analytical probabilities, zones, or orderbook walls with automatic buy/sell signals or profit guarantees.
