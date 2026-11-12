# Limitless PH Tutorial Source: LPH MT5 Indicator Library

## 1. Quick Identity Card (What You Are Installing)
- **Tool Name:** LPH MT5 Indicator Library
- **Role:** Native MetaTrader 5 Indicators + MQL5-Safe Include Headers (Fixed `LPH_MacroTechnical_Core.mqh`)
- **Version & Platforms:** `v2.0.0 (Header Fixed)` (`MT5`)
- **Download Package:** `https://raw.githubusercontent.com/limitlessph03/lph-trading-tools/main/files/LPH_MT5_Indicators.zip` (`ZIP • 1.2 MB`)
- **Supported Markets:** FX Majors & Crosses, XAUUSD, XAGUSD, NAS100, US30, Crypto
- **Recommended Timeframes:** M15, H1, H4, D1
- **Safety & Execution Classification:** PURE DECISION SUPPORT / ANALYTICS -- Places ZERO automatic trades or orders.
- **Required MetaTrader Folder(s):** `MQL5/Indicators/`

## 2. Beginner Concept: Why Traders Use This Tool
Complete compiled `.ex5` and `.mq5` indicator library for MetaTrader 5, including fixed MQL5-native headers (`LPH_MacroTechnical_Core.mqh` and `LPH_MQL4Compat.mqh`) so source compiles cleanly in MetaEditor 5.

**Who should use it:** MetaTrader 5 users running native 64-bit indicators for Zones, Probability Suite, Quant Radar, MacroTechnical, and Tradability.

### Core Engine Capabilities (Verified in Source Code)
- Includes compiled `.ex5` + `.mq5` for Canonical ProbabilitySuite MT5 v4.31, Multi-Pair Quant Radar v3.81, Institutional Zones v1.20_FINAL + StaticProfile + Histogram, MacroTechnical Fade Context v1.20, source-fixed MultiScanner v1, Manual Tradability Advisor/MultiAsset, BB LiquiditySweep, PAXG Walls Fixed, Coach T TDI Filter, Fade Regime Gate, RealTrend, Liquidity Levels, and TrendFib.
- Ships `Include/LPH_MacroTechnical_Core.mqh` (`36,852` B MQL5-safe version) and `Include/LPH_MQL4Compat.mqh` (`21,117` B).
- Cleanly removes old build `.log` files and MQL4 header mixups.

## 3. Visual Chart Walkthrough (What Appears on Screen)
### Screen 1: `all_scanners_radar_tradability.png`
- **Visual Focus:** Multi-panel scanner, Quant Radar, MacroTechnical, and Multi-Asset Tradability workflow visualization.
- **Image Reference (included in PDF & screenshots folder):** `screenshots/all_scanners_radar_tradability.png`

## 4. Exact Beginner Installation Steps (MT4 & MT5)
1. Download and extract the ZIP archive on your PC (do not run files from inside a ZIP preview).
2. Open MetaTrader 4 or MetaTrader 5 and click File -> Open Data Folder.
3. FIRST copy required `.mqh` headers (../Include/LPH_MQL4Compat.mqh, LPH_MacroTechnical_Core.mqh) into `Include/` matching your platform (`MQL4/Include` for MT4 or `MQL5/Include` for MT5).
4. Copy the compiled (`.ex4`/`.ex5`) and source (`.mq4`/`.mq5`) files into the exact destination(s): `MQL5/Indicators/`.
5. Copy `.set` preset files (HIST_FX_MAJORS.set, HIST_GOLD_XAUUSD.set, HIST_GOLD_XAUUSD_WHITE_SUBTLE.set, HIST_INDICES.set) into `Presets/` (`MQL4/Presets` or `MQL5/Presets`).
7. Open Tools -> Options -> Expert Advisors, enable 'Allow WebRequest for listed URL', and add: http://127.0.0.1:8080, http://127.0.0.1:8787.
Finally, right-click Navigator -> Refresh (or restart MetaTrader) and drag the tool onto a chart.

## 6. Key Configuration Parameters & Verified Preset Examples
### Configuration Inputs for `LPH_Auto_TrendFib_Volume_Confluence_v1.mq5` (MT5)
Role: Custom Chart / Separate-Window Indicator (Non-Trading) | Total configurable inputs: 46

- `AnalysisTimeframe` (`ENUM_TIMEFRAMES` = `PERIOD_CURRENT`)
- `LookbackBars` (`int` = `650`)
- `PivotStrength` (`int` = `5`)
- `MaxPivotsToScan` (`int` = `35`)
- `ATRPeriod` (`int` = `14`)
- `TouchToleranceATR` (`double` = `0.18`)
- `MinTrendlineSpanBars` (`int` = `35`)
- `MaxTrendlineBreaks` (`int` = `3`)
- `RequireSlopeDirection` (`bool` = `true`)
- `UseVolumeConfirmation` (`bool` = `true`)
- `VolumeAvgPeriod` (`int` = `30`)
- `VolumeConfirmMultiplier` (`double` = `1.20`)
- `VolumeScoreWeight` (`double` = `2.50`)
- `DrawAutoFibonacci` (`bool` = `true`)
- `UseEMAForFibBias` (`bool` = `true`)
- `BiasEMAPeriod` (`int` = `50`)

### Configuration Inputs for `LPH_BB_LiquiditySweep_Regime_AlertsOnly.mq5` (MT5)
Role: Custom Chart / Separate-Window Indicator (Non-Trading) | Total configurable inputs: 30

- `InpBBPeriod` (`int` = `20`) -- SMA period (MT5 iBands)
- `InpBBDeviation` (`double` = `2.0`) -- Standard deviations
- `InpBBAppliedPrice` (`ENUM_APPLIED_PRICE` = `PRICE_CLOSE`)
- `InpStructureLookback` (`int` = `20`) -- Previous completed candles, excludes signal
- `InpStructureBreakATR` (`double` = `0.03`) -- Minimum structure penetration / prior ATR
- `InpBandBreakATR` (`double` = `0.00`) -- Minimum prior-band penetration / prior ATR
- `InpRequireLevelReclaim` (`bool` = `true`) -- Close must reclaim prior structure level
- `InpMinWickFraction` (`double` = `0.35`) -- Rejection wick / full candle range
- `InpMaxCloseDistanceATR` (`double` = `1.80`) -- Avoid chasing far from penetrated band
- `InpCooldownBars` (`int` = `4`) -- Suppress near-duplicate signals
- `InpUseRegimeFilter` (`bool` = `true`)
- `InpUseBWPercentile` (`bool` = `true`)
- `InpBWHistoryBars` (`int` = `100`) -- Older completed bars only
- `InpMinBWPercentile` (`double` = `20.0`) -- Avoid extremely compressed bands
- `InpMaxBWPercentile` (`double` = `80.0`) -- Avoid expanded volatility regimes
- `InpUseSlopeGate` (`bool` = `true`)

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
- ALWAYS copy both `.mqh` files into `MQL5/Include/` first, then copy indicator files into `MQL5/Indicators/`.
- Verify indicators appear under Navigator -> Indicators (never Navigator -> Expert Advisors).
- Note that TrendFib MT5 is a lightweight visual port compared to MT4; use MT4 if you require Minor Fib ratios and full multi-pivot scoring.
- **Honest Note:** CRITICAL FIX: Previous MT5 indicator zip shipped an MQL4 `.mqh` header (`StringGetChar`) causing MetaEditor5 compile errors. This release fixes that with the verified MQL5 header.
- **Honest Note:** Excluded uncompilable draft `MultiScanner_v2.mq5`; includes compiled `MultiScanner_v1.mq5/.ex5` (`src/mt5/` fix) alongside `Fade_Context_v1.20.mq5/.ex5`.
- Never confuse analytical probabilities, zones, or orderbook walls with automatic buy/sell signals or profit guarantees.
