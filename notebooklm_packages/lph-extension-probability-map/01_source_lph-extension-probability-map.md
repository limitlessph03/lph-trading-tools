# Limitless PH Tutorial Source: LPH Canonical Probability Suite (MT4 v4.31 / MT5 v4.31)

## 1. Quick Identity Card (What You Are Installing)
- **Tool Name:** LPH Canonical Probability Suite (MT4 v4.31 / MT5 v4.31)
- **Role:** Non-Trading Statistical Pullback & D1 Extension Probability Indicator
- **Version & Platforms:** `v4.31` (`MT4 / MT5`)
- **Download Package:** `https://raw.githubusercontent.com/limitlessph03/lph-trading-tools/main/files/LPH_ProbabilitySuite.zip` (`ZIP • 595 KB`)
- **Supported Markets:** XAUUSD (Gold), FX Majors/Crosses (EURUSD, GBPUSD, USDJPY, AUDUSD, USDCAD, USDCHF, NZDUSD), US30, NAS100, BTCUSD
- **Recommended Timeframes:** D1 (Extension Context) and H4 (Canonical Pullback Probability Map)
- **Safety & Execution Classification:** PURE DECISION SUPPORT / ANALYTICS -- Places ZERO automatic trades or orders.
- **Required MetaTrader Folder(s):** `MQL4/Indicators/, MQL5/Indicators/`

## 2. Beginner Concept: Why Traders Use This Tool
Measures whether today's price expansion is statistically normal or over-extended using multi-year ATR-bucketed historical candles, volume pace, and pullback survival rates across 24 forward H4/D1 bars.

**Who should use it:** Beginner to intermediate Gold, FX, and index traders learning not to chase extended moves.

### Core Engine Capabilities (Verified in Source Code)
- Combines Engine 1 (Intraday Pullback Map, 24-bar survival baseline) and Engine 2 (D1 Extension & Volume Probability) in one custom Indicator (`MT4 v4.31` & `MT5 v4.31`).
- Preserves verified completed-bar regime/latched-event statistics on both MT4 and MT5 (`v4.31`); the experimental `MT5 v4.32 UI Candidate` compact HUD build is quarantined in `candidates/` until live chart UI verification passes.
- Pullback Map separates Clean Reverts from Deep Corrections (Trigger 0.5x ATR, Zone 1 at 1.5x ATR, Zone 2 Avg Deep), showing exact sample counts and baseline lift.
- Places ZERO automatic trades — pure statistical decision support.

## 3. Visual Chart Walkthrough (What Appears on Screen)
### Screen 1: `canonical_probability_suite_xauusd_d1.png`
- **Visual Focus:** LPH Canonical Probability Suite on XAUUSD D1 showing EXT VERDICT, Volume Pace 1.06x, Pullback Map (Clean Revert vs Base Deep), and plotted EXT ATR target levels.
- **Image Reference (included in PDF & screenshots folder):** `screenshots/canonical_probability_suite_xauusd_d1.png`

### Screen 2: `pullback_zone_xauusd_m30.jpg`
- **Visual Focus:** XAUUSDzero M30 reaction inside Zone 1 (1.5x ATR) after Trigger (0.5x ATR), with historical Zone 2 Avg Deep and Stop Loss context.
- **Image Reference (included in PDF & screenshots folder):** `screenshots/pullback_zone_xauusd_m30.jpg`

### Screen 3: `probability_suite_nas100_h4.png`
- **Visual Focus:** NAS100 H4 Quant & Probability Suite overlay displaying DEEP PATH zone boundaries and risk-to-reward reference levels.
- **Image Reference (included in PDF & screenshots folder):** `screenshots/probability_suite_nas100_h4.png`

## 4. Exact Beginner Installation Steps (MT4 & MT5)
1. Download and extract the ZIP archive on your PC (do not run files from inside a ZIP preview).
2. Open MetaTrader 4 or MetaTrader 5 and click File -> Open Data Folder.
3. Open your target `MQL4/` or `MQL5/` subfolder inside the opened Data Folder.
4. Copy the compiled (`.ex4`/`.ex5`) and source (`.mq4`/`.mq5`) files into the exact destination(s): `MQL4/Indicators/, MQL5/Indicators/`.
5. Copy `.set` preset files (prob suite lower right.set) into `Presets/` (`MQL4/Presets` or `MQL5/Presets`).
Finally, right-click Navigator -> Refresh (or restart MetaTrader) and drag the tool onto a chart.

## 6. Key Configuration Parameters & Verified Preset Examples
### Configuration Inputs for `LPH_Canonical_ProbabilitySuite_MT4_v4_31.mq4` (MT4)
Role: Custom Chart / Separate-Window Indicator (Non-Trading) | Total configurable inputs: 23

- `InpShowPanel` (`bool` = `true`) -- 1. Panel / UI
- `InpPanelCorner` (`int` = `CORNER_LEFT_UPPER`)
- `InpPanelX` (`int` = `15`)
- `InpPanelY` (`int` = `30`)
- `InpRayLevels` (`bool` = `true`)
- `InpShowExtTargets` (`bool` = `false`)
- `InpTriggerColor` (`color` = `C'255`)
- `InpZoneColor` (`color` = `C'255`)
- `InpBandColor` (`color` = `C'15`)
- `InpSLColor` (`color` = `C'255`)
- `InpTPColor` (`color` = `C'0`)
- `InpShowTradePlan` (`bool` = `true`) -- 2. Trade plan (display only)
- `InpSL_BufferATR` (`double` = `0.25`)
- `InpTP2_FibRatio` (`double` = `1.618`)
- `InpSwingLookback` (`int` = `30`)
- `InpAlertPopup` (`bool` = `true`) -- 3. Alerts

### Configuration Inputs for `LPH_Canonical_ProbabilitySuite_MT5_v4_31.mq5` (MT5)
Role: Custom Chart / Separate-Window Indicator (Non-Trading) | Total configurable inputs: 23

- `InpShowPanel` (`bool` = `true`)
- `InpPanelCorner` (`ENUM_BASE_CORNER` = `CORNER_LEFT_UPPER`)
- `InpPanelX` (`int` = `15`)
- `InpPanelY` (`int` = `30`)
- `InpRayLevels` (`bool` = `true`)
- `InpShowExtTargets` (`bool` = `false`)
- `InpTriggerColor` (`color` = `C'255`)
- `InpZoneColor` (`color` = `C'255`)
- `InpBandColor` (`color` = `C'15`)
- `InpSLColor` (`color` = `C'255`)
- `InpTPColor` (`color` = `C'0`)
- `InpShowTradePlan` (`bool` = `true`)
- `InpSL_BufferATR` (`double` = `0.25`)
- `InpTP2_FibRatio` (`double` = `1.618`)
- `InpSwingLookback` (`int` = `30`)
- `InpAlertPopup` (`bool` = `true`)

### Verified `.set` Presets Ready to Load
- **`prob suite lower right.set`**: InpShowPanel=true, InpPanelCorner=2, InpPanelX=400, InpPanelY=20, InpRayLevels=true

## 7. Best Practices & Common Beginner Mistakes to Avoid
- Install `MT4/Indicators/` (v4.31) or `MT5/Indicators/` (v4.31) — both run cleanly inside the Indicators folder.
- Check sample size n before trusting any bucket verdict; treat n < 30 (`MIN_MAP_SAMPLE`) as low-confidence context.
- Optionally pair with standalone Multi-Pair Quant Radar v3.81 (`LPH_MultiPair_Quant_Radar.zip`) or Complete Suites when scanning multiple symbols.
- **Honest Note:** MT4 and MT5 production releases ship verified `v4.31` (`.ex4`/`.mq4` and `.ex5`/`.mq5`). Unverified `MT5 v4.32 UI Candidate` stays quarantined under `candidates/lph-extension-probability-map/MT5/` until live chart visual layout verification completes.
- **Honest Note:** Optional separate tools (`Multi-Pair Quant Radar v3.81` and legacy `LPH_ExtensionProbabilityMap_EA`) are separated into their own standalone ZIPs and grouped suites.
- **Honest Note:** All statistical probabilities describe historical sample frequencies, not guaranteed future outcomes.
- Never confuse analytical probabilities, zones, or orderbook walls with automatic buy/sell signals or profit guarantees.
