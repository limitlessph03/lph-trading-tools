# Limitless PH Tutorial Source: LPH MT4 Indicator Library

## 1. Quick Identity Card (What You Are Installing)
- **Tool Name:** LPH MT4 Indicator Library
- **Role:** Complete Compiled Library of Limitless PH Custom Chart Indicators, Presets & Regimes (MT4)
- **Version & Platforms:** `v2.0.0 (Clean MT4)` (`MT4`)
- **Download Package:** `https://raw.githubusercontent.com/limitlessph03/lph-trading-tools/main/files/MT4_LPH_Institutional_Indicators_and_EAs.zip` (`ZIP • 5.1 MB`)
- **Supported Markets:** FX, Metals (XAUUSD, XAGUSD), Indices (NAS100, US30), Crypto
- **Recommended Timeframes:** M5 through W1 depending on indicator module
- **Safety & Execution Classification:** PURE DECISION SUPPORT / ANALYTICS -- Places ZERO automatic trades or orders.
- **Required MetaTrader Folder(s):** `MQL4/Indicators/`

## 2. Beginner Concept: Why Traders Use This Tool
Single clean archive of every verified LPH custom MT4 indicator — Institutional Zones, Auto TrendFib, Canonical Probability Suite v4.31, Multi-Pair Quant Radar v3.81, MacroTechnical Suite, PAXG Walls, TDI Coach T Filter, and more.

**Who should use it:** MT4 traders setting up a fresh terminal with all LPH indicators and verified `.set` presets in one install.

### Core Engine Capabilities (Verified in Source Code)
- Drops directly into `MQL4/Indicators/`, `MQL4/Include/`, and `MQL4/Presets/` with compiled `.ex4` binaries alongside `.mq4` source.
- Zero `- Copy` duplicates; includes `LPH_MacroTechnical_Core.mqh` and verified `.set` presets per asset class.
- Every indicator included is non-trading visual/analytical support.

## 3. Visual Chart Walkthrough (What Appears on Screen)
### Screen 1: `all_scanners_radar_tradability.png`
- **Visual Focus:** Full MT4 analytical workspace running Multi-Pair Quant Radar, LPH4 Multi-Scanner, MacroTechnical, and Multi-Asset Tradability together.
- **Image Reference (included in PDF & screenshots folder):** `screenshots/all_scanners_radar_tradability.png`

### Screen 2: `pain_risk_dashboard_eurusd_h4.jpg`
- **Visual Focus:** Example chart overlay combining Institutional Zones, VWAP, and Open Position Pain Risk triage on EURUSDzero H4.
- **Image Reference (included in PDF & screenshots folder):** `screenshots/pain_risk_dashboard_eurusd_h4.jpg`

## 4. Exact Beginner Installation Steps (MT4 & MT5)
1. Download and extract the ZIP archive on your PC (do not run files from inside a ZIP preview).
2. Open MetaTrader 4 or MetaTrader 5 and click File -> Open Data Folder.
3. FIRST copy required `.mqh` headers (LPH_MacroTechnical_Core.mqh) into `Include/` matching your platform (`MQL4/Include` for MT4 or `MQL5/Include` for MT5).
4. Copy the compiled (`.ex4`/`.ex5`) and source (`.mq4`/`.mq5`) files into the exact destination(s): `MQL4/Indicators/`.
5. Copy `.set` preset files (HIST_FX_MAJORS.set, HIST_GOLD_XAUUSD.set, HIST_GOLD_XAUUSD_WHITE_SUBTLE.set, HIST_INDICES.set) into `Presets/` (`MQL4/Presets` or `MQL5/Presets`).
7. Open Tools -> Options -> Expert Advisors, enable 'Allow WebRequest for listed URL', and add: http://127.0.0.1:8080, http://127.0.0.1:8787.
Finally, right-click Navigator -> Refresh (or restart MetaTrader) and drag the tool onto a chart.

## 6. Key Configuration Parameters & Verified Preset Examples
### Configuration Inputs for `LPH4_H4_D1_Alert_MultiScan_v2.11_DASHBOARD_FIX.mq4` (MT4)
Role: Custom Chart / Separate-Window Indicator (Non-Trading) | Total configurable inputs: 62

- `InpSignalTF` (`ENUM_TIMEFRAMES` = `PERIOD_H4`)
- `InpScanMarketWatch` (`bool` = `false`) -- KEEP: true = scan all Market Watch symbols
- `InpSymbols` (`string` = `""`) -- comma list; blank = current chart symbol
- `InpTimerSeconds` (`int` = `20`)
- `InpEMAFast` (`int` = `8`)
- `InpEMASlow` (`int` = `20`)
- `InpEMAFilter` (`int` = `50`)
- `InpATRPeriod` (`int` = `14`)
- `InpSlopeLookback` (`int` = `5`)
- `InpUseATRGapFilter` (`bool` = `true`)
- `InpMinEMAGapATR` (`double` = `0.20`)
- `InpMinWickPercent` (`double` = `0.40`)
- `InpTouchToleranceATR` (`double` = `0.05`)
- `InpUseEMA50SafetyFilter` (`bool` = `true`)
- `InpUseDailyEMAFilter` (`bool` = `true`)
- `InpDailyEMAFilterPeriod` (`int` = `50`)

### Configuration Inputs for `LPH_Auto_TrendFib_Volume_Confluence_v1.mq4` (MT4)
Role: Custom Chart / Separate-Window Indicator (Non-Trading) | Total configurable inputs: 47

- `AnalysisTimeframe` (`int` = `0`) -- 0 = current chart timeframe
- `LookbackBars` (`int` = `650`)
- `PivotStrength` (`int` = `5`)
- `MaxPivotsToScan` (`int` = `35`)
- `ATRPeriod` (`int` = `14`)
- `TouchToleranceATR` (`double` = `0.18`)
- `MinTrendlineSpanBars` (`int` = `35`)
- `MaxTrendlineBreaks` (`int` = `3`)
- `RequireSlopeDirection` (`bool` = `true`) -- rising support / falling resistance
- `UseVolumeConfirmation` (`bool` = `true`)
- `VolumeAvgPeriod` (`int` = `30`)
- `VolumeConfirmMultiplier` (`double` = `1.20`)
- `VolumeScoreWeight` (`double` = `2.50`)
- `DrawAutoFibonacci` (`bool` = `true`)
- `UseEMAForFibBias` (`bool` = `true`)
- `BiasEMAPeriod` (`int` = `50`)

### Verified `.set` Presets Ready to Load
- **`HIST_FX_MAJORS.set`**: InpShowVolumeHistogram=1, InpHistogramMaxBars=50, InpHistogramWidthBars=25, InpHistogramColorEdge=2891794, InpHistogramColorPOC=8675374
- **`HIST_GOLD_XAUUSD.set`**: InpSectionGeneral====== General / Performance =====, InpDrawVolumeProfiles=true, InpDrawSupportResistance=true, InpDrawVWAP=true, InpDrawEMA50=false
- **`HIST_GOLD_XAUUSD_WHITE_SUBTLE.set`**: InpSectionGeneral====== General / Performance =====, InpDrawVolumeProfiles=true, InpDrawSupportResistance=true, InpDrawVWAP=true, InpDrawEMA50=false
- **`HIST_INDICES.set`**: InpShowVolumeHistogram=1, InpHistogramMaxBars=45, InpHistogramWidthBars=30, InpHistogramColorEdge=2891794, InpHistogramColorPOC=10516540
- **`HIST_JPY_PAIRS.set`**: InpShowVolumeHistogram=1, InpHistogramMaxBars=50, InpHistogramWidthBars=25, InpHistogramColorEdge=2891794, InpHistogramColorPOC=8675374
- **`HIST_MULTI_PROFILE_LIGHT.set`**: InpShowVolumeHistogram=1, InpHistogramMaxBars=25, InpHistogramWidthBars=25, InpHistogramColorEdge=2891794, InpHistogramColorPOC=8675374
- **`HIST_SILVER_XAGUSD.set`**: InpShowVolumeHistogram=1, InpHistogramMaxBars=40, InpHistogramWidthBars=28, InpHistogramColorEdge=2891794, InpHistogramColorPOC=8675374
- **`Intraday LPH_Institutional_Zones.set`**: InpSectionGeneral====== General / Performance =====, InpDrawVolumeProfiles=true, InpDrawSupportResistance=true, InpDrawVWAP=true, InpDrawEMA50=false
- **`LPH_FadeGate_CRYPTO.set`**: InpDailyEmaPeriod=50, InpSlopeAtrFrac=0.16, InpSlopeLookback=5, InpAtrPeriodD1=14, InpInflationRegime=false
- **`LPH_FadeGate_FX_CROSSES.set`**: InpDailyEmaPeriod=50, InpSlopeAtrFrac=0.11, InpSlopeLookback=6, InpAtrPeriodD1=14, InpInflationRegime=false

## 7. Best Practices & Common Beginner Mistakes to Avoid
- Install `MQL4/Include/` files FIRST before loading or recompiling MacroTechnical indicators.
- Apply indicators selectively via provided `.set` presets or `.tpl` templates rather than stacking everything onto one chart.
- Restart MT4 or click Navigator -> Refresh after copying `.ex4`/`.mq4` files.
- **Honest Note:** Contains Indicators + Include headers + Presets inside the complete MT4 library archive; use our universal install guide for folder placement.
- **Honest Note:** Includes legacy filenames referenced by LPH templates (`TGT. 1..3*.tpl`) alongside latest `v1.20` / `v4.31` / `v3.81` builds.
- Never confuse analytical probabilities, zones, or orderbook walls with automatic buy/sell signals or profit guarantees.
