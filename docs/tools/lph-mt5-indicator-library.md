# LPH MT5 Indicator Library

> **Native MetaTrader 5 Indicators + MQL5-Safe Include Headers (Fixed `LPH_MacroTechnical_Core.mqh`)**
> Version: `v2.0.0 (Header Fixed)` | Platform: `MT5` | Archive Size: `ZIP • 1.2 MB` | Updated: `Nov 2026`

## Overview & Purpose

Complete compiled `.ex5` and `.mq5` indicator library for MetaTrader 5, including fixed MQL5-native headers (`LPH_MacroTechnical_Core.mqh` and `LPH_MQL4Compat.mqh`) so source compiles cleanly in MetaEditor 5.

- **Target Users:** MetaTrader 5 users running native 64-bit indicators for Zones, Probability Suite, Quant Radar, MacroTechnical, and Tradability.
- **Primary Markets:** FX Majors & Crosses, XAUUSD, XAGUSD, NAS100, US30, Crypto
- **Recommended Timeframes:** M15, H1, H4, D1
- **Execution Safety Classification:** **Non-Trading Decision Support** (Zero `OrderSend`/`CTrade` execution calls verified in source)
- **MetaTrader Install Destinations:** `MQL5/Indicators/`
- **Required WebRequest Whitelist URLs:** `http://127.0.0.1:8080`, `http://127.0.0.1:8787`
- **Required Include Headers (`Include/`):** `../Include/LPH_MQL4Compat.mqh`, `LPH_MacroTechnical_Core.mqh`
- **Shared Data Cache (`FILE_COMMON`):** Reads/writes Terminal `Common/Files/` CSV bridge files.

## Verified Visuals & Chart Examples

![Multi-panel scanner, Quant Radar, MacroTechnical, and Multi-Asset Tradability workflow visualization.](../../assets/screenshots/lph-mt5-indicator-library/all_scanners_radar_tradability.png)
*Multi-panel scanner, Quant Radar, MacroTechnical, and Multi-Asset Tradability workflow visualization.*

## How It Works

- Includes compiled `.ex5` + `.mq5` for Canonical ProbabilitySuite MT5 v4.31, Multi-Pair Quant Radar v3.81, Institutional Zones v1.20_FINAL + StaticProfile + Histogram, MacroTechnical Fade Context v1.20, source-fixed MultiScanner v1, Manual Tradability Advisor/MultiAsset, BB LiquiditySweep, PAXG Walls Fixed, Coach T TDI Filter, Fade Regime Gate, RealTrend, Liquidity Levels, and TrendFib.
- Ships `Include/LPH_MacroTechnical_Core.mqh` (`36,852` B MQL5-safe version) and `Include/LPH_MQL4Compat.mqh` (`21,117` B).
- Cleanly removes old build `.log` files and MQL4 header mixups.

## Included Modules & Compiled Components

| Component File | Platform | Role / Classification | Version | Compiled Binary Included | Inputs Count |
| :--- | :--- | :--- | :--- | :---: | :---: |
| `LPH_Auto_TrendFib_Volume_Confluence_v1.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | 1.00 | Yes (`LPH_Auto_TrendFib_Volume_Confluence_v1.ex5`) | 46 |
| `LPH_BB_LiquiditySweep_Regime_AlertsOnly.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | 1.01 | Yes (`LPH_BB_LiquiditySweep_Regime_AlertsOnly.ex5`) | 30 |
| `LPH_Canonical_ProbabilitySuite_MT5_v4_31.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | 4.31 | Yes (`LPH_Canonical_ProbabilitySuite_MT5_v4_31.ex5`) | 23 |
| `LPH_Fade_Regime_Gate.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | 1.00 | Yes (`LPH_Fade_Regime_Gate.ex5`) | 31 |
| `LPH_Institutional_Derivatives_Map.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_Institutional_Derivatives_Map.ex5`) | 27 |
| `LPH_Institutional_Zones_Histogram.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_Institutional_Zones_Histogram.ex5`) | 87 |
| `LPH_Institutional_Zones_MT5_v1.20_FINAL.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | 1.20 | Yes (`LPH_Institutional_Zones_MT5_v1.20_FINAL.ex5`) | 95 |
| `LPH_Institutional_Zones_Preset_Dark_StaticProfile_Final.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_Institutional_Zones_Preset_Dark_StaticProfile_Final.ex5`) | 87 |
| `LPH_Institutional_Zones_Preset_White_StaticProfile_Final.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_Institutional_Zones_Preset_White_StaticProfile_Final.ex5`) | 81 |
| `LPH_Liquidity_Levels.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_Liquidity_Levels.ex5`) | 26 |
| `LPH_MacroTechnical_Fade_Context_v1.20.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | 1.20 | Yes (`LPH_MacroTechnical_Fade_Context_v1.20.ex5`) | 105 |
| `LPH_MacroTechnical_MultiScanner_v1.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | 1.00 | Yes (`LPH_MacroTechnical_MultiScanner_v1.ex5`) | 20 |
| `LPH_Manual_Tradability_Advisor_v0_10.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | 0.10 | Yes (`LPH_Manual_Tradability_Advisor_v0_10.ex5`) | 8 |
| `LPH_Manual_Tradability_MultiAsset_MT5_v0_20.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | 0.20 | Yes (`LPH_Manual_Tradability_MultiAsset_MT5_v0_20.ex5`) | 14 |
| `LPH_PAXG_OrderBook_Dashboard_PRICE_WALLS_FIXED.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_PAXG_OrderBook_Dashboard_PRICE_WALLS_FIXED.ex5`) | 16 |
| `LPH_RealTrend_Regime.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | 1.00 | Yes (`LPH_RealTrend_Regime.ex5`) | 11 |
| `LPH_Strict_ATR_Stop.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_Strict_ATR_Stop.ex5`) | 2 |
| `LPH_TDI_Coach_T_Filter_v4_STRICT_D1_50EMA_TDI.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_TDI_Coach_T_Filter_v4_STRICT_D1_50EMA_TDI.ex5`) | 20 |
| `LPH_entry_exit_shade_with_pips.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_entry_exit_shade_with_pips.ex5`) | 27 |
| `Multi-Pair_Quant_Radar_MT5_v3_81.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | 3.81 | Yes (`Multi-Pair_Quant_Radar_MT5_v3_81.ex5`) | 26 |
| `SpreadIndicator.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`SpreadIndicator.ex5`) | 1 |

## Verified Configuration Settings & Inputs

### `LPH_Auto_TrendFib_Volume_Confluence_v1.mq5` (MT5 — 46 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| Analysis Settings | `AnalysisTimeframe` | `ENUM_TIMEFRAMES` | `PERIOD_CURRENT` | — |
| Analysis Settings | `LookbackBars` | `int` | `650` | — |
| Analysis Settings | `PivotStrength` | `int` | `5` | — |
| Analysis Settings | `MaxPivotsToScan` | `int` | `35` | — |
| Analysis Settings | `ATRPeriod` | `int` | `14` | — |
| Analysis Settings | `TouchToleranceATR` | `double` | `0.18` | — |
| Analysis Settings | `MinTrendlineSpanBars` | `int` | `35` | — |
| Analysis Settings | `MaxTrendlineBreaks` | `int` | `3` | — |
| Analysis Settings | `RequireSlopeDirection` | `bool` | `true` | — |
| Volume Support | `UseVolumeConfirmation` | `bool` | `true` | — |
| Volume Support | `VolumeAvgPeriod` | `int` | `30` | — |
| Volume Support | `VolumeConfirmMultiplier` | `double` | `1.20` | — |
| Volume Support | `VolumeScoreWeight` | `double` | `2.50` | — |
| Fib Settings | `DrawAutoFibonacci` | `bool` | `true` | — |
| Fib Settings | `UseEMAForFibBias` | `bool` | `true` | — |
| Fib Settings | `BiasEMAPeriod` | `int` | `50` | — |
| Fib Settings | `BiasEMASlopeBars` | `int` | `5` | — |
| Fib Settings | `MinFibRangeATR` | `double` | `1.50` | — |
| Fib Settings | `DrawGoldenPocket` | `bool` | `true` | — |
| Fib Settings | `GoldenPocketA` | `double` | `0.618` | — |
| Fib Settings | `GoldenPocketB` | `double` | `0.650` | — |
| Trendline Settings | `DrawAutoTrendlines` | `bool` | `true` | — |
| Trendline Settings | `DrawSupportTrendline` | `bool` | `true` | — |
| Trendline Settings | `DrawResistanceTrendline` | `bool` | `true` | — |
| Trendline Settings | `ExtendTrendlinesRight` | `bool` | `true` | — |
| Trendline Settings | `DrawTrendlineTouchLabels` | `bool` | `true` | — |
| Alerts | `AlertsEnabled` | `bool` | `false` | — |
| Alerts | `PushNotifications` | `bool` | `false` | — |
| Alerts | `AlertOncePerBar` | `bool` | `true` | — |
| Alerts | `ConfluenceAlertATR` | `double` | `0.25` | — |
| ... | *+16 additional visual/alert inputs in source* | — | — | See `.mq4`/`.mq5` or `.evidence.json` |

### `LPH_BB_LiquiditySweep_Regime_AlertsOnly.mq5` (MT5 — 30 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| General Settings | `InpBBPeriod` | `int` | `20` | SMA period (MT5 iBands) |
| General Settings | `InpBBDeviation` | `double` | `2.0` | Standard deviations |
| General Settings | `InpBBAppliedPrice` | `ENUM_APPLIED_PRICE` | `PRICE_CLOSE` | — |
| General Settings | `InpStructureLookback` | `int` | `20` | Previous completed candles, excludes signal |
| General Settings | `InpStructureBreakATR` | `double` | `0.03` | Minimum structure penetration / prior ATR |
| General Settings | `InpBandBreakATR` | `double` | `0.00` | Minimum prior-band penetration / prior ATR |
| General Settings | `InpRequireLevelReclaim` | `bool` | `true` | Close must reclaim prior structure level |
| General Settings | `InpMinWickFraction` | `double` | `0.35` | Rejection wick / full candle range |
| General Settings | `InpMaxCloseDistanceATR` | `double` | `1.80` | Avoid chasing far from penetrated band |
| General Settings | `InpCooldownBars` | `int` | `4` | Suppress near-duplicate signals |
| General Settings | `InpUseRegimeFilter` | `bool` | `true` | — |
| General Settings | `InpUseBWPercentile` | `bool` | `true` | — |
| General Settings | `InpBWHistoryBars` | `int` | `100` | Older completed bars only |
| General Settings | `InpMinBWPercentile` | `double` | `20.0` | Avoid extremely compressed bands |
| General Settings | `InpMaxBWPercentile` | `double` | `80.0` | Avoid expanded volatility regimes |
| General Settings | `InpUseSlopeGate` | `bool` | `true` | — |
| General Settings | `InpSlopeLookback` | `int` | `5` | BB-middle slope measured over past candles |
| General Settings | `InpMaxSlopeATRPerBar` | `double` | `0.15` | Max abs slope / ATR / bar |
| General Settings | `InpUseExpansionGate` | `bool` | `true` | — |
| General Settings | `InpMaxBWExpansionRatio` | `double` | `1.25` | Prior band width / still-earlier width |
| General Settings | `InpUseADXGate` | `bool` | `true` | — |
| General Settings | `InpADXPeriod` | `int` | `14` | — |
| General Settings | `InpMaxADX` | `double` | `25.0` | — |
| General Settings | `InpATRPeriod` | `int` | `14` | — |
| General Settings | `InpHistorySignalBars` | `int` | `3000` | Historical visual calculation cap |
| General Settings | `InpArrowOffsetATR` | `double` | `0.18` | — |
| General Settings | `InpReferenceSLBufferATR` | `double` | `0.15` | Display-only illustrative stop |
| General Settings | `InpShowStatusLabel` | `bool` | `true` | — |
| General Settings | `InpEnablePopups` | `bool` | `true` | Completed-bar alerts, ON by default |
| General Settings | `InpEnablePush` | `bool` | `false` | Requires MT5 terminal notification setup |

### `LPH_Canonical_ProbabilitySuite_MT5_v4_31.mq5` (MT5 — 23 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| General Settings | `InpShowPanel` | `bool` | `true` | — |
| General Settings | `InpPanelCorner` | `ENUM_BASE_CORNER` | `CORNER_LEFT_UPPER` | — |
| General Settings | `InpPanelX` | `int` | `15` | — |
| General Settings | `InpPanelY` | `int` | `30` | — |
| General Settings | `InpRayLevels` | `bool` | `true` | — |
| General Settings | `InpShowExtTargets` | `bool` | `false` | — |
| General Settings | `InpTriggerColor` | `color` | `C'255` | — |
| General Settings | `InpZoneColor` | `color` | `C'255` | — |
| General Settings | `InpBandColor` | `color` | `C'15` | — |
| General Settings | `InpSLColor` | `color` | `C'255` | — |
| General Settings | `InpTPColor` | `color` | `C'0` | — |
| General Settings | `InpShowTradePlan` | `bool` | `true` | — |
| General Settings | `InpSL_BufferATR` | `double` | `0.25` | — |
| General Settings | `InpTP2_FibRatio` | `double` | `1.618` | — |
| General Settings | `InpSwingLookback` | `int` | `30` | — |
| General Settings | `InpAlertPopup` | `bool` | `true` | — |
| General Settings | `InpAlertPush` | `bool` | `false` | — |
| General Settings | `InpAlertSound` | `bool` | `true` | — |
| General Settings | `InpAlertOnEvent` | `bool` | `true` | — |
| General Settings | `InpAlertOnDeep` | `bool` | `true` | — |
| General Settings | `InpAlertOnRebound` | `bool` | `true` | — |
| General Settings | `InpWriteReport` | `bool` | `false` | — |
| General Settings | `InpReportFolder` | `string` | `"Research"` | — |

### `LPH_Fade_Regime_Gate.mq5` (MT5 — 31 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| Daily Trend Gate | `InpDailyEmaPeriod` | `int` | `50` | Daily EMA period (house 50 EMA) |
| Daily Trend Gate | `InpSlopeAtrFrac` | `double` | `0.15` | Min /EMA slope/ in ATR to call a trend (per bar) |
| Daily Trend Gate | `InpSlopeLookback` | `int` | `5` | Bars back to measure EMA slope |
| Daily Trend Gate | `InpAtrPeriodD1` | `int` | `14` | Daily ATR period for slope normalization |
| Macro Regime Flag | `InpInflationRegime` | `bool` | `false` | TRUE = oil-shock/inflation ON -> disable short-gold reflex |
| Macro Regime Flag | `InpMacroAppliesMetalsOnly` | `bool` | `true` | Macro flag gates XAU/XAG (and oil) only, not all FX |
| Fade Staleness | `InpStaleHours` | `double` | `24.0` | Hrs after which an open fade trade is 'stale' |
| Fade Staleness | `InpWarnHours` | `double` | `12.0` | Hrs after which to pre-warn (amber) |
| Fade Staleness | `InpMagicFilter` | `int` | `0` | 0 = all magics; else only this magic |
| Fade Staleness | `InpThisSymbolOnly` | `bool` | `false` | TRUE = count stale trades for chart symbol only |
| Fade Staleness | `__STACK__` | `string` | `"===== STACK DEPTH (avg-down guard) ====="` | — |
| Fade Staleness | `InpShowStackGate` | `bool` | `true` | Show same-symbol same-direction stack depth |
| Fade Staleness | `InpStackWarnAt` | `int` | `2` | Amber at this depth on chart symbol+dir |
| Fade Staleness | `InpStackOffAt` | `int` | `4` | Red at this depth (the -764 leak lived >=4) |
| Fade Staleness | `InpStackChartDirOnly` | `bool` | `false` | TRUE=only score direction implied by daily trend |
| Tdi Read (Optional) | `InpShowTdi` | `bool` | `true` | Show RSI(price) momentum read |
| Tdi Read (Optional) | `InpTdiRsiPeriod` | `int` | `13` | RSI period (TDI base) |
| Tdi Read (Optional) | `InpTdiTf` | `ENUM_TIMEFRAMES` | `PERIOD_H1` | Timeframe for the TDI read |
| Ny Session (Server Time) | `InpNyOpenHour` | `int` | `13` | NY open (server hour) - context only |
| Ny Session (Server Time) | `InpNyCloseHour` | `int` | `22` | NY close (server hour) - context only |
| Panel | `InpCorner` | `int` | `0` | 0=TL 1=TR 2=BL 3=BR |
| Panel | `InpX` | `int` | `12` | X offset |
| Panel | `InpY` | `int` | `20` | Y offset |
| Panel | `InpFontSize` | `int` | `9` | Font size |
| Panel | `InpFont` | `string` | `"Consolas"` | — |
| Panel | `InpColHead` | `color` | `clrGainsboro` | — |
| Panel | `InpColOn` | `color` | `C'40` | green-ish |
| Panel | `InpColCaution` | `color` | `C'230` | amber |
| Panel | `InpColOff` | `color` | `C'220` | red |
| Panel | `InpColText` | `color` | `clrSilver` | — |
| ... | *+1 additional visual/alert inputs in source* | — | — | See `.mq4`/`.mq5` or `.evidence.json` |

*Full input tables for all 21 modules are stored in `docs/generated/lph-mt5-indicator-library.evidence.json`.*

## Included `.set` Presets & Configuration Examples

- **`HIST_FX_MAJORS.set`** (6 parameters): `InpShowVolumeHistogram=1`, `InpHistogramMaxBars=50`, `InpHistogramWidthBars=25`, `InpHistogramColorEdge=2891794`, `InpHistogramColorPOC=8675374`, `InpHistogramFillWidth=3`
- **`HIST_GOLD_XAUUSD.set`** (93 parameters): `InpSectionGeneral====== General / Performance =====`, `InpDrawVolumeProfiles=true`, `InpDrawSupportResistance=true`, `InpDrawVWAP=true`, `InpDrawEMA50=false`, `InpRefreshSeconds=30`
- **`HIST_GOLD_XAUUSD_WHITE_SUBTLE.set`** (93 parameters): `InpSectionGeneral====== General / Performance =====`, `InpDrawVolumeProfiles=true`, `InpDrawSupportResistance=true`, `InpDrawVWAP=true`, `InpDrawEMA50=false`, `InpRefreshSeconds=30`
- **`HIST_INDICES.set`** (6 parameters): `InpShowVolumeHistogram=1`, `InpHistogramMaxBars=45`, `InpHistogramWidthBars=30`, `InpHistogramColorEdge=2891794`, `InpHistogramColorPOC=10516540`, `InpHistogramFillWidth=3`
- **`HIST_JPY_PAIRS.set`** (6 parameters): `InpShowVolumeHistogram=1`, `InpHistogramMaxBars=50`, `InpHistogramWidthBars=25`, `InpHistogramColorEdge=2891794`, `InpHistogramColorPOC=8675374`, `InpHistogramFillWidth=3`
- **`HIST_MULTI_PROFILE_LIGHT.set`** (6 parameters): `InpShowVolumeHistogram=1`, `InpHistogramMaxBars=25`, `InpHistogramWidthBars=25`, `InpHistogramColorEdge=2891794`, `InpHistogramColorPOC=8675374`, `InpHistogramFillWidth=3`
- **`HIST_SILVER_XAGUSD.set`** (6 parameters): `InpShowVolumeHistogram=1`, `InpHistogramMaxBars=40`, `InpHistogramWidthBars=28`, `InpHistogramColorEdge=2891794`, `InpHistogramColorPOC=8675374`, `InpHistogramFillWidth=3`
- **`Intraday LPH_Institutional_Zones.set`** (80 parameters): `InpSectionGeneral====== General / Performance =====`, `InpDrawVolumeProfiles=true`, `InpDrawSupportResistance=true`, `InpDrawVWAP=true`, `InpDrawEMA50=false`, `InpRefreshSeconds=60`
- **`LPH_FadeGate_CRYPTO.set`** (19 parameters): `InpDailyEmaPeriod=50`, `InpSlopeAtrFrac=0.16`, `InpSlopeLookback=5`, `InpAtrPeriodD1=14`, `InpInflationRegime=false`, `InpMacroAppliesMetalsOnly=true`
- **`LPH_FadeGate_FX_CROSSES.set`** (19 parameters): `InpDailyEmaPeriod=50`, `InpSlopeAtrFrac=0.11`, `InpSlopeLookback=6`, `InpAtrPeriodD1=14`, `InpInflationRegime=false`, `InpMacroAppliesMetalsOnly=true`
- **`LPH_FadeGate_FX_MAJORS.set`** (19 parameters): `InpDailyEmaPeriod=50`, `InpSlopeAtrFrac=0.12`, `InpSlopeLookback=5`, `InpAtrPeriodD1=14`, `InpInflationRegime=false`, `InpMacroAppliesMetalsOnly=true`
- **`LPH_FadeGate_INDICES.set`** (19 parameters): `InpDailyEmaPeriod=50`, `InpSlopeAtrFrac=0.14`, `InpSlopeLookback=5`, `InpAtrPeriodD1=14`, `InpInflationRegime=false`, `InpMacroAppliesMetalsOnly=true`
- **`LPH_FadeGate_JPY_PAIRS.set`** (19 parameters): `InpDailyEmaPeriod=50`, `InpSlopeAtrFrac=0.13`, `InpSlopeLookback=5`, `InpAtrPeriodD1=14`, `InpInflationRegime=false`, `InpMacroAppliesMetalsOnly=true`
- **`LPH_FadeGate_USWTI_OIL.set`** (19 parameters): `InpDailyEmaPeriod=50`, `InpSlopeAtrFrac=0.16`, `InpSlopeLookback=5`, `InpAtrPeriodD1=14`, `InpInflationRegime=false`, `InpMacroAppliesMetalsOnly=true`
- **`LPH_FadeGate_XAGUSD_SILVER.set`** (19 parameters): `InpDailyEmaPeriod=50`, `InpSlopeAtrFrac=0.20`, `InpSlopeLookback=5`, `InpAtrPeriodD1=14`, `InpInflationRegime=false`, `InpMacroAppliesMetalsOnly=true`
- **`LPH_FadeGate_XAUUSD_GOLD.set`** (19 parameters): `InpDailyEmaPeriod=50`, `InpSlopeAtrFrac=0.18`, `InpSlopeLookback=5`, `InpAtrPeriodD1=14`, `InpInflationRegime=false`, `InpMacroAppliesMetalsOnly=true`
- **`LPH_Institutional_Zones_NoAlerts_BlackBG.set`** (87 parameters): `InpSectionGeneral====== General / Performance =====`, `InpDrawVolumeProfiles=true`, `InpDrawSupportResistance=true`, `InpDrawVWAP=true`, `InpDrawEMA50=false`, `InpRefreshSeconds=30`
- **`LPH_MacroTechnical_Fade_Context_Default.set`** (99 parameters): `Inp_Macro=----- Macro -----`, `MinMacroDifferential=20.0`, `MacroConflictTolerance=10.0`, `OverrideBaseCode=`, `OverrideQuoteCode=`, `StaleWarningHours=12`
- **`derivatives map.set`** (27 parameters): `ReadMode=0`, `SymbolOverride=`, `DataFolder=LPH_Derivatives_Map`, `SymbolMapFile=LPH_Derivatives_Map\symbol_map.csv`, `ApiBaseUrl=http://127.0.0.1:8787/derivatives`, `RefreshIntervalSeconds=60`
- **`entry exit shade.set`** (27 parameters): `OnlyCurrentSymbol=true`, `ShowOpenTrades=true`, `ShowHistoryTrades=false`, `HistoryDaysBack=30`, `ExtendOpenBars=80`, `EntryToTpColor=14483420`
- **`lph fade regime gate.set`** (32 parameters): `__TREND__====== DAILY TREND GATE =====`, `InpDailyEmaPeriod=50`, `InpSlopeAtrFrac=0.15`, `InpSlopeLookback=5`, `InpAtrPeriodD1=14`, `__MACRO__====== MACRO REGIME FLAG =====`
- **`lph institutional zones clean.set`** (93 parameters): `InpSectionGeneral====== General / Performance =====`, `InpDrawVolumeProfiles=true`, `InpDrawSupportResistance=false`, `InpDrawVWAP=true`, `InpDrawEMA50=false`, `InpRefreshSeconds=30`
- **`prob suite lower right.set`** (23 parameters): `InpShowPanel=true`, `InpPanelCorner=2`, `InpPanelX=400`, `InpPanelY=20`, `InpRayLevels=true`, `InpShowExtTargets=true`

## Best Practices & Workflow Tips

- ALWAYS copy both `.mqh` files into `MQL5/Include/` first, then copy indicator files into `MQL5/Indicators/`.
- Verify indicators appear under Navigator -> Indicators (never Navigator -> Expert Advisors).
- Note that TrendFib MT5 is a lightweight visual port compared to MT4; use MT4 if you require Minor Fib ratios and full multi-pivot scoring.

## Honest Caveats & Risk Reminders

- CRITICAL FIX: Previous MT5 indicator zip shipped an MQL4 `.mqh` header (`StringGetChar`) causing MetaEditor5 compile errors. This release fixes that with the verified MQL5 header.
- Excluded uncompilable draft `MultiScanner_v2.mq5`; includes compiled `MultiScanner_v1.mq5/.ex5` (`src/mt5/` fix) alongside `Fade_Context_v1.20.mq5/.ex5`.
- Review `[Universal MT4 & MT5 Installation Guide](../guides/UNIVERSAL_MT4_MT5_INSTALLATION_GUIDE.md)` for full MetaTrader folder, WebRequest, and preset loading instructions.
