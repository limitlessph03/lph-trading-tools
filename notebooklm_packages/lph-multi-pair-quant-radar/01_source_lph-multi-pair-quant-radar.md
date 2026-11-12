# Limitless PH Tutorial Source: Multi-Pair Quant Radar v3.81 (MT4 & MT5)

## 1. Quick Identity Card (What You Are Installing)
- **Tool Name:** Multi-Pair Quant Radar v3.81 (MT4 & MT5)
- **Role:** 16–24 Symbol Real-Time Pullback & Deep-Path Probability Scanner (Standalone & Suite Module)
- **Version & Platforms:** `v3.81` (`MT4 / MT5`)
- **Download Package:** `https://raw.githubusercontent.com/limitlessph03/lph-trading-tools/main/files/LPH_MultiPair_Quant_Radar.zip` (`ZIP • 133 KB`)
- **Supported Markets:** Up to 24 configurable symbols (FX Majors/Crosses, XAUUSD, US30, NAS100, BTCUSD)
- **Recommended Timeframes:** H4 default (configurable)
- **Safety & Execution Classification:** PURE DECISION SUPPORT / ANALYTICS -- Places ZERO automatic trades or orders.
- **Required MetaTrader Folder(s):** `MQL4/Indicators/, MQL5/Indicators/`

## 2. Beginner Concept: Why Traders Use This Tool
Scans up to 24 currency pairs, Gold, Indices, and Crypto simultaneously on H4 to spot which symbols have reached their statistically validated Trigger (0.5x ATR), Value Zone (Zone 1), or Deep Path correction zones.

**Who should use it:** Traders monitoring many instruments who only want to open charts that are currently in statistical value zones.

### Core Engine Capabilities (Verified in Source Code)
- Computes Clean Revert P(CLEAN) vs Deep Correction P(DEEP), exact TRIGGER price, TARGET ZONE range, and empirical sample count per symbol.
- Automatically handles broker symbol prefixes/suffixes (e.g., `zero`, `.a`, `m`) and renders `[SH]` symbol history notices when needed.
- Clicks/glances tell you whether a pair is `MONITORING`, `TRIGGER HIT`, `IN VALUE ZONE`, or `DEEP PATH` — places zero orders.

## 3. Visual Chart Walkthrough (What Appears on Screen)
### Screen 1: `quant_radar_and_scanners.png`
- **Visual Focus:** Multi-Pair Quant Radar top-left table showing MONITORING, DEEP PATH, IN VALUE ZONE, SHALLOW BOUNCE, P(CLEAN), P(DEEP), and Target Zones.
- **Image Reference (included in PDF & screenshots folder):** `screenshots/quant_radar_and_scanners.png`

### Screen 2: `quant_radar_h4_table.png`
- **Visual Focus:** Multi-Pair Quant Radar paired with LPH MacroTechnical Multi-Scanner and LPH4 H4/D1 Multi-Scanner.
- **Image Reference (included in PDF & screenshots folder):** `screenshots/quant_radar_h4_table.png`

## 4. Exact Beginner Installation Steps (MT4 & MT5)
1. Download and extract the ZIP archive on your PC (do not run files from inside a ZIP preview).
2. Open MetaTrader 4 or MetaTrader 5 and click File -> Open Data Folder.
3. Open your target `MQL4/` or `MQL5/` subfolder inside the opened Data Folder.
4. Copy the compiled (`.ex4`/`.ex5`) and source (`.mq4`/`.mq5`) files into the exact destination(s): `MQL4/Indicators/, MQL5/Indicators/`.
Finally, right-click Navigator -> Refresh (or restart MetaTrader) and drag the tool onto a chart.

## 6. Key Configuration Parameters & Verified Preset Examples
### Configuration Inputs for `Multi-Pair_Quant_Radar_MT4_v3_81.mq4` (MT4)
Role: Custom Chart / Separate-Window Indicator (Non-Trading) | Total configurable inputs: 26

- `InpSymbolsList` (`string` = `"XAUUSD,EURUSD,GBPUSD,USDJPY,AUDUSD,USDCAD,USDCHF,NZDUSD,BTCUSD,US30,NAS100"`) -- 1. Watchlist (comma-separated)
- `InpScanTF` (`int` = `PERIOD_H4`) -- Timeframe to scan (M15..MN1 values, e.g. PERIOD_H4)
- `InpTimerSeconds` (`int` = `5`) -- Refresh interval (seconds)
- `InpAutoResolveSymbols` (`bool` = `true`) -- Auto-resolve broker suffix/prefix symbols (must be in Market Watch)
- `InpHistoryBars` (`int` = `3000`) -- History bars per symbol (min 500)
- `InpEMA8` (`int` = `8`) -- 2. Strategy & filter settings
- `InpEMA20` (`int` = `20`)
- `InpEMA50` (`int` = `50`)
- `InpATR` (`int` = `14`)
- `InpDeepATR` (`double` = `0.50`) -- Deep trigger (x ATR below event)
- `InpZone1ATR` (`double` = `1.50`) -- Zone 1 (x ATR below event)
- `InpZone2ATR` (`double` = `2.60`) -- Zone 2 (x ATR below event)
- `InpSurvBars` (`int` = `12`) -- Survival lookahead bars
- `InpMaxEventAgeBars` (`int` = `24`) -- Max event age to display
- `InpUseSlopeFilter` (`bool` = `true`) -- Filter by EMA50 slope
- `InpMinSlopeATR` (`double` = `0.05`)

### Configuration Inputs for `Multi-Pair_Quant_Radar_MT5_v3_81.mq5` (MT5)
Role: Custom Chart / Separate-Window Indicator (Non-Trading) | Total configurable inputs: 26

- `InpSymbolsList` (`string` = `"XAUUSD,EURUSD,GBPUSD,USDJPY,AUDUSD,USDCAD,USDCHF,NZDUSD,BTCUSD,US30,NAS100"`) -- Comma-separated Symbol List
- `InpScanTF` (`ENUM_TIMEFRAMES` = `PERIOD_H4`) -- Timeframe to Scan (H4, D1, H1)
- `InpTimerSeconds` (`int` = `5`) -- Refresh Interval (Seconds)
- `InpAutoResolveSymbols` (`bool` = `true`) -- Auto-resolve broker suffix/prefix symbols
- `InpHistoryBars` (`int` = `3000`) -- History bars per symbol (min 500) - small windows give meaningless %
- `InpEMA8` (`int` = `8`)
- `InpEMA20` (`int` = `20`)
- `InpEMA50` (`int` = `50`)
- `InpATR` (`int` = `14`)
- `InpDeepATR` (`double` = `0.50`) -- Deep Trigger (x ATR below event)
- `InpZone1ATR` (`double` = `1.50`) -- Zone 1 (x ATR below event)
- `InpZone2ATR` (`double` = `2.60`) -- Zone 2 (x ATR below event)
- `InpSurvBars` (`int` = `12`) -- Survival lookahead bars
- `InpMaxEventAgeBars` (`int` = `24`) -- Max event age to display
- `InpUseSlopeFilter` (`bool` = `true`) -- Filter by EMA50 slope
- `InpMinSlopeATR` (`double` = `0.05`)

## 7. Best Practices & Common Beginner Mistakes to Avoid
- Keep Market Watch populated with your target symbols before loading the indicator so `SymbolSelect` finds every pair immediately.
- Check `SAMPLE` count (`40–72 ev`) before prioritizing a Deep Path alert.
- Keep only one heavy scanner per terminal on slower VPS instances.
- **Honest Note:** Packaged cleanly as a standalone download (`files/LPH_MultiPair_Quant_Radar.zip`) and included inside the MT4 Complete Suite & MT5 Indicator Library bundles.
- **Honest Note:** Read-only scanner — does not execute orders.
- Never confuse analytical probabilities, zones, or orderbook walls with automatic buy/sell signals or profit guarantees.
