# LPH MT4 Indicator Library

> **Complete Compiled Library of Limitless PH Custom Chart Indicators, Presets & Regimes (MT4)**
> Version: `v2.0.0 (Clean MT4)` | Platform: `MT4` | Archive Size: `ZIP • 5.1 MB` | Updated: `Nov 2026`

## Overview & Purpose

Single clean archive of every verified LPH custom MT4 indicator — Institutional Zones, Auto TrendFib, Canonical Probability Suite v4.31, Multi-Pair Quant Radar v3.81, MacroTechnical Suite, PAXG Walls, TDI Coach T Filter, and more.

- **Target Users:** MT4 traders setting up a fresh terminal with all LPH indicators and verified `.set` presets in one install.
- **Primary Markets:** FX, Metals (XAUUSD, XAGUSD), Indices (NAS100, US30), Crypto
- **Recommended Timeframes:** M5 through W1 depending on indicator module
- **Execution Safety Classification:** **Non-Trading Decision Support** (Zero `OrderSend`/`CTrade` execution calls verified in source)
- **MetaTrader Install Destinations:** `MQL4/Indicators/`
- **Required WebRequest Whitelist URLs:** `http://127.0.0.1:8080`, `http://127.0.0.1:8787`
- **Required Include Headers (`Include/`):** `LPH_MacroTechnical_Core.mqh`
- **Shared Data Cache (`FILE_COMMON`):** Reads/writes Terminal `Common/Files/` CSV bridge files.

## Verified Visuals & Chart Examples

![Full MT4 analytical workspace running Multi-Pair Quant Radar, LPH4 Multi-Scanner, MacroTechnical, and Multi-Asset Tradability together.](../../assets/screenshots/lph-mt4-indicator-library/all_scanners_radar_tradability.png)
*Full MT4 analytical workspace running Multi-Pair Quant Radar, LPH4 Multi-Scanner, MacroTechnical, and Multi-Asset Tradability together.*

![Example chart overlay combining Institutional Zones, VWAP, and Open Position Pain Risk triage on EURUSDzero H4.](../../assets/screenshots/lph-mt4-indicator-library/pain_risk_dashboard_eurusd_h4.jpg)
*Example chart overlay combining Institutional Zones, VWAP, and Open Position Pain Risk triage on EURUSDzero H4.*

## How It Works

- Drops directly into `MQL4/Indicators/`, `MQL4/Include/`, and `MQL4/Presets/` with compiled `.ex4` binaries alongside `.mq4` source.
- Zero `- Copy` duplicates; includes `LPH_MacroTechnical_Core.mqh` and verified `.set` presets per asset class.
- Every indicator included is non-trading visual/analytical support.

## Included Modules & Compiled Components

| Component File | Platform | Role / Classification | Version | Compiled Binary Included | Inputs Count |
| :--- | :--- | :--- | :--- | :---: | :---: |
| `LPH4_H4_D1_Alert_MultiScan_v2.11_DASHBOARD_FIX.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 2.11 | Yes (`LPH4_H4_D1_Alert_MultiScan_v2.11_DASHBOARD_FIX.ex4`) | 62 |
| `LPH_Auto_TrendFib_Volume_Confluence_v1.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 1.00 | Yes (`LPH_Auto_TrendFib_Volume_Confluence_v1.ex4`) | 47 |
| `LPH_Canonical_ProbabilitySuite_MT4_v4_31.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 4.31 | Yes (`LPH_Canonical_ProbabilitySuite_MT4_v4_31.ex4`) | 23 |
| `LPH_Fade_Regime_Gate.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 1.00 | Yes (`LPH_Fade_Regime_Gate.ex4`) | 31 |
| `LPH_Hedge_Risk_Manager_MT4_v1.00.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_Hedge_Risk_Manager_MT4_v1.00.ex4`) | 26 |
| `LPH_Institutional_Derivatives_Map.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_Institutional_Derivatives_Map.ex4`) | 27 |
| `LPH_Institutional_Zones_Histogram.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_Institutional_Zones_Histogram.ex4`) | 87 |
| `LPH_Institutional_Zones_MT4_v1.20_FINAL_VERIFIED.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 1.20 | Yes (`LPH_Institutional_Zones_MT4_v1.20_FINAL_VERIFIED.ex4`) | 95 |
| `LPH_Institutional_Zones_NoAlerts.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_Institutional_Zones_NoAlerts.ex4`) | 52 |
| `LPH_Institutional_Zones_Preset_Dark_StaticProfile_Final.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 1.10 | Yes (`LPH_Institutional_Zones_Preset_Dark_StaticProfile_Final.ex4`) | 89 |
| `LPH_Institutional_Zones_Preset_White_StaticProfile_Final.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_Institutional_Zones_Preset_White_StaticProfile_Final.ex4`) | 81 |
| `LPH_IntradaySwing_H4_Alert.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 1.00 | Yes (`LPH_IntradaySwing_H4_Alert.ex4`) | 45 |
| `LPH_IntradaySwing_TDI_HTF_Alert.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 1.11 | Yes (`LPH_IntradaySwing_TDI_HTF_Alert.ex4`) | 50 |
| `LPH_Liquidity_Levels.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_Liquidity_Levels.ex4`) | 26 |
| `LPH_MacroTechnical_Fade_Context_v1.20.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 1.20 | Yes (`LPH_MacroTechnical_Fade_Context_v1.20.ex4`) | 93 |
| `LPH_MacroTechnical_MultiScanner_v1.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_MacroTechnical_MultiScanner_v1.ex4`) | 23 |
| `LPH_Manual_Tradability_Advisor_v0_10_MT4.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 0.10 | Yes (`LPH_Manual_Tradability_Advisor_v0_10_MT4.ex4`) | 9 |
| `LPH_Manual_Tradability_MultiAsset_MT4_v0_20.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 0.20 | Yes (`LPH_Manual_Tradability_MultiAsset_MT4_v0_20.ex4`) | 14 |
| `LPH_Open_TP_SL_Percent_Compact.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_Open_TP_SL_Percent_Compact.ex4`) | 23 |
| `LPH_Open_TP_SL_Percent_Compact_NET_MT4.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_Open_TP_SL_Percent_Compact_NET_MT4.ex4`) | 23 |
| `LPH_PAXG_OrderBook_Dashboard.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_PAXG_OrderBook_Dashboard.ex4`) | 8 |
| `LPH_PAXG_OrderBook_Dashboard_PRICE_WALLS_FIXED.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_PAXG_OrderBook_Dashboard_PRICE_WALLS_FIXED.ex4`) | 16 |
| `LPH_RealTrend_Regime.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 1.00 | Yes (`LPH_RealTrend_Regime.ex4`) | 11 |
| `LPH_Strict_ATR_Stop.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_Strict_ATR_Stop.ex4`) | 2 |
| `LPH_TDI_Coach T Filter_v4_STRICT_D1_50EMA_TDI.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_TDI_Coach T Filter_v4_STRICT_D1_50EMA_TDI.ex4`) | 45 |
| `LPH_TP1_Recommender.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_TP1_Recommender.ex4`) | 21 |
| `LPH_XAU_Liquidity_Levels.ex4.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_XAU_Liquidity_Levels.ex4.ex4`) | 26 |
| `LPH_entry_exit_shade_with_pips.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_entry_exit_shade_with_pips.ex4`) | 27 |
| `MarketProfile.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 1.25 | Yes (`MarketProfile.ex4`) | 98 |
| `MarketProfile_CoachT_Preset.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 1.25 | Yes (`MarketProfile_CoachT_Preset.ex4`) | 98 |
| `Multi-Pair_Quant_Radar_MT4_v3_81.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 3.81 | Yes (`Multi-Pair_Quant_Radar_MT4_v3_81.ex4`) | 26 |
| `SpreadIndicator.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`SpreadIndicator.ex4`) | 1 |

## Verified Configuration Settings & Inputs

### `LPH4_H4_D1_Alert_MultiScan_v2.11_DASHBOARD_FIX.mq4` (MT4 — 62 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| Scan inputs | `InpSignalTF` | `ENUM_TIMEFRAMES` | `PERIOD_H4` | — |
| Scan inputs | `InpScanMarketWatch` | `bool` | `false` | KEEP: true = scan all Market Watch symbols |
| Scan inputs | `InpSymbols` | `string` | `""` | comma list; blank = current chart symbol |
| Scan inputs | `InpTimerSeconds` | `int` | `20` | — |
| LPH4 core filters | `InpEMAFast` | `int` | `8` | — |
| LPH4 core filters | `InpEMASlow` | `int` | `20` | — |
| LPH4 core filters | `InpEMAFilter` | `int` | `50` | — |
| LPH4 core filters | `InpATRPeriod` | `int` | `14` | — |
| LPH4 core filters | `InpSlopeLookback` | `int` | `5` | — |
| LPH4 core filters | `InpUseATRGapFilter` | `bool` | `true` | — |
| LPH4 core filters | `InpMinEMAGapATR` | `double` | `0.20` | — |
| LPH4 core filters | `InpMinWickPercent` | `double` | `0.40` | — |
| LPH4 core filters | `InpTouchToleranceATR` | `double` | `0.05` | — |
| LPH4 core filters | `InpUseEMA50SafetyFilter` | `bool` | `true` | — |
| LPH4 core filters | `InpUseDailyEMAFilter` | `bool` | `true` | — |
| LPH4 core filters | `InpDailyEMAFilterPeriod` | `int` | `50` | — |
| LPH4 core filters | `InpDailyEMAUseClosedCandle` | `bool` | `true` | — |
| Canonical TDI | `InpUseTDIFilter` | `bool` | `true` | — |
| Canonical TDI | `InpTDIMode` | `int` | `1` | — |
| Canonical TDI | `InpTDIRSIPeriod` | `int` | `14` | — |
| Canonical TDI | `InpTDIPriceLine` | `int` | `2` | — |
| Canonical TDI | `InpTDISignalLine` | `int` | `7` | — |
| Canonical TDI | `InpTDIPrice` | `int` | `PRICE_CLOSE` | — |
| Canonical TDI | `InpTDIConfirmLookback` | `int` | `3` | — |
| Canonical TDI | `InpUseTDIExhaustionFilter` | `bool` | `true` | — |
| Canonical TDI | `InpTDIUpper` | `double` | `68.0` | — |
| Canonical TDI | `InpTDILower` | `double` | `32.0` | — |
| Canonical TDI | `InpMaxTDIExtremeBars` | `int` | `5` | — |
| Canonical TDI | `InpUseTDIHardExtremeBlock` | `bool` | `true` | — |
| Canonical TDI | `InpTDIExtremeUpper` | `double` | `80.0` | — |
| ... | *+32 additional visual/alert inputs in source* | — | — | See `.mq4`/`.mq5` or `.evidence.json` |

### `LPH_Auto_TrendFib_Volume_Confluence_v1.mq4` (MT4 — 47 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| Analysis Settings | `AnalysisTimeframe` | `int` | `0` | 0 = current chart timeframe |
| Analysis Settings | `LookbackBars` | `int` | `650` | — |
| Analysis Settings | `PivotStrength` | `int` | `5` | — |
| Analysis Settings | `MaxPivotsToScan` | `int` | `35` | — |
| Analysis Settings | `ATRPeriod` | `int` | `14` | — |
| Analysis Settings | `TouchToleranceATR` | `double` | `0.18` | — |
| Analysis Settings | `MinTrendlineSpanBars` | `int` | `35` | — |
| Analysis Settings | `MaxTrendlineBreaks` | `int` | `3` | — |
| Analysis Settings | `RequireSlopeDirection` | `bool` | `true` | rising support / falling resistance |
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
| Fib Settings | `ShowMinorFibLevels` | `bool` | `true` | — |
| Trendline Settings | `DrawAutoTrendlines` | `bool` | `true` | — |
| Trendline Settings | `DrawSupportTrendline` | `bool` | `true` | — |
| Trendline Settings | `DrawResistanceTrendline` | `bool` | `true` | — |
| Trendline Settings | `ExtendTrendlinesRight` | `bool` | `true` | — |
| Trendline Settings | `DrawTrendlineTouchLabels` | `bool` | `true` | — |
| Alerts | `AlertsEnabled` | `bool` | `false` | — |
| Alerts | `PushNotifications` | `bool` | `false` | — |
| Alerts | `AlertOncePerBar` | `bool` | `true` | — |
| ... | *+17 additional visual/alert inputs in source* | — | — | See `.mq4`/`.mq5` or `.evidence.json` |

### `LPH_Canonical_ProbabilitySuite_MT4_v4_31.mq4` (MT4 — 23 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| General Settings | `InpShowPanel` | `bool` | `true` | 1. Panel / UI |
| General Settings | `InpPanelCorner` | `int` | `CORNER_LEFT_UPPER` | — |
| General Settings | `InpPanelX` | `int` | `15` | — |
| General Settings | `InpPanelY` | `int` | `30` | — |
| General Settings | `InpRayLevels` | `bool` | `true` | — |
| General Settings | `InpShowExtTargets` | `bool` | `false` | — |
| General Settings | `InpTriggerColor` | `color` | `C'255` | — |
| General Settings | `InpZoneColor` | `color` | `C'255` | — |
| General Settings | `InpBandColor` | `color` | `C'15` | — |
| General Settings | `InpSLColor` | `color` | `C'255` | — |
| General Settings | `InpTPColor` | `color` | `C'0` | — |
| General Settings | `InpShowTradePlan` | `bool` | `true` | 2. Trade plan (display only) |
| General Settings | `InpSL_BufferATR` | `double` | `0.25` | — |
| General Settings | `InpTP2_FibRatio` | `double` | `1.618` | — |
| General Settings | `InpSwingLookback` | `int` | `30` | — |
| General Settings | `InpAlertPopup` | `bool` | `true` | 3. Alerts |
| General Settings | `InpAlertPush` | `bool` | `false` | — |
| General Settings | `InpAlertSound` | `bool` | `true` | — |
| General Settings | `InpAlertOnEvent` | `bool` | `true` | — |
| General Settings | `InpAlertOnDeep` | `bool` | `true` | — |
| General Settings | `InpAlertOnRebound` | `bool` | `true` | — |
| General Settings | `InpWriteReport` | `bool` | `false` | 4. Research report |
| General Settings | `InpReportFile` | `string` | `"LPH_Canonical_Report"` | written to MQL4\Files |

### `LPH_Fade_Regime_Gate.mq4` (MT4 — 31 inputs)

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

*Full input tables for all 32 modules are stored in `docs/generated/lph-mt4-indicator-library.evidence.json`.*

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
- **`LPH_Institutional_Zones CLEAN.set`** (95 parameters): `InpSectionGeneral====== General / Performance =====`, `InpDrawVolumeProfiles=true`, `InpDrawSupportResistance=false`, `InpDrawVWAP=true`, `InpDrawEMA50=false`, `InpRefreshSeconds=30`
- **`LPH_Institutional_Zones_FX.set`** (95 parameters): `InpSectionGeneral====== General / Performance =====`, `InpDrawVolumeProfiles=true`, `InpDrawSupportResistance=true`, `InpDrawVWAP=true`, `InpDrawEMA50=false`, `InpRefreshSeconds=30`
- **`LPH_Institutional_Zones_METALS INDICES.set`** (95 parameters): `InpSectionGeneral====== General / Performance =====`, `InpDrawVolumeProfiles=true`, `InpDrawSupportResistance=true`, `InpDrawVWAP=true`, `InpDrawEMA50=false`, `InpRefreshSeconds=30`
- **`LPH_Institutional_Zones_NoAlerts_Balanced.set`** (58 parameters): `InpSectionGeneral====== General / Performance =====`, `InpDrawVolumeProfiles=true`, `InpDrawSupportResistance=true`, `InpDrawVWAP=true`, `InpDrawEMA50=true`, `InpRefreshSeconds=15`
- **`LPH_Institutional_Zones_NoAlerts_BlackBG.set`** (87 parameters): `InpSectionGeneral====== General / Performance =====`, `InpDrawVolumeProfiles=true`, `InpDrawSupportResistance=true`, `InpDrawVWAP=true`, `InpDrawEMA50=false`, `InpRefreshSeconds=30`
- **`LPH_Institutional_Zones_NoAlerts_LightBG.set`** (58 parameters): `InpSectionGeneral====== General / Performance =====`, `InpDrawVolumeProfiles=true`, `InpDrawSupportResistance=true`, `InpDrawVWAP=true`, `InpDrawEMA50=true`, `InpRefreshSeconds=15`
- **`LPH_MacroBridge_Default.set`** (10 parameters): `MacroAPIUrl=https://limitless-ph-heatmap.onrender.com/api/mt4/macro-heatmap`, `ReadOnlyAPIToken=`, `FetchIntervalSeconds=120`, `RequestTimeoutMilliseconds=5000`, `StaleWarningHours=12`, `DisableSignalsAfterHours=36`
- **`LPH_MacroTechnical_ActiveTrader.set`** (59 parameters): `Inp_Macro=----- Macro -----`, `MinMacroDifferential=20.0`, `MacroConflictTolerance=10.0`, `OverrideBaseCode=`, `OverrideQuoteCode=`, `StaleWarningHours=12`
- **`LPH_MacroTechnical_Default.set`** (59 parameters): `Inp_Macro=----- Macro -----`, `MinMacroDifferential=20.0`, `MacroConflictTolerance=10.0`, `OverrideBaseCode=`, `OverrideQuoteCode=`, `StaleWarningHours=12`
- **`LPH_MacroTechnical_Fade_Context_Default.set`** (99 parameters): `Inp_Macro=----- Macro -----`, `MinMacroDifferential=20.0`, `MacroConflictTolerance=10.0`, `OverrideBaseCode=`, `OverrideQuoteCode=`, `StaleWarningHours=12`
- **`LPH_v4_4_FX_Majors.set`** (79 parameters): `Section_Display=----- DISPLAY -----`, `Show_Dashboard=1`, `RefreshSeconds=5`, `FullscreenDashboard=1`, `CleanBlankChartMode=1`, `AutoScaleInterface=1`
- **`LPH_v4_4_XAUUSD_Gold.set`** (79 parameters): `Section_Display=----- DISPLAY -----`, `Show_Dashboard=1`, `RefreshSeconds=3`, `FullscreenDashboard=1`, `CleanBlankChartMode=1`, `AutoScaleInterface=1`
- **`Macrotechnical_Multiscanner.set`** (28 parameters): `Section_Scanner_Config====== MULTI-PAIR SCANNER CONFIG =====`, `Symbol_List=EURUSD,GBPUSD,AUDUSD,NZDUSD,USDCAD,USDCHF,USDJPY,XAUUSD,AUDCHF,AUDNZD,GBPNZD,NZDCAD,NAS100,CADJPY,CHFJPY,NZDCHF,AUDCAD,AUDJPY,EURNZD,EURAUD,EURCHF,GBPJPY,GBPCAD,NZDJPY,CADCHF,EURGBP,EURCAD,EURJPY`, `Scan_Interval_Seconds=60`, `Section_TDI_Settings====== TDI PARAMETERS =====`, `RSI_Period=14`, `RSI_Price_Line_MA=2`
- **`PAXG-Binance orderbook price walls 2.set`** (42 parameters): `ApiBaseUrl=https://api.binance.com`, `BinanceSymbol=PAXGUSDT`, `DepthLimit=2000`, `RefreshSeconds=20`, `RequestTimeoutMs=5000`, `ShowPanel=false`
- **`PAXG-Binance orderbook price walls.set`** (42 parameters): `ApiBaseUrl=https://api.binance.com`, `BinanceSymbol=PAXGUSDT`, `DepthLimit=2000`, `RefreshSeconds=20`, `RequestTimeoutMs=5000`, `ShowPanel=true`
- **`auto trendfib_volume fx.set`** (53 parameters): `Section_Analysis=----- ANALYSIS SETTINGS -----`, `AnalysisTimeframe=0`, `LookbackBars=500`, `PivotStrength=7`, `MaxPivotsToScan=20`, `ATRPeriod=14`
- **`auto trendfib_volume gold silver.set`** (53 parameters): `Section_Analysis=----- ANALYSIS SETTINGS -----`, `AnalysisTimeframe=0`, `LookbackBars=600`, `PivotStrength=9`, `MaxPivotsToScan=16`, `ATRPeriod=14`
- **`auto trendfib_volume gold.set`** (53 parameters): `Section_Analysis=----- ANALYSIS SETTINGS -----`, `AnalysisTimeframe=0`, `LookbackBars=600`, `PivotStrength=9`, `MaxPivotsToScan=16`, `ATRPeriod=14`
- **`auto trendfib_volume index.set`** (53 parameters): `Section_Analysis=----- ANALYSIS SETTINGS -----`, `AnalysisTimeframe=0`, `LookbackBars=450`, `PivotStrength=9`, `MaxPivotsToScan=16`, `ATRPeriod=14`
- **`custom indicator - coach TDI Macro filter.set`** (40 parameters): `Section_TDI_Settings=----- TDI SETTINGS -----`, `RSI_Period=14`, `Volatility_Band_Period=40`, `RSI_Price_Line_MA=2`, `Trade_Signal_Line_MA=7`, `Market_Base_Line_MA=50`
- **`derivatives map.set`** (27 parameters): `ReadMode=0`, `SymbolOverride=`, `DataFolder=LPH_Derivatives_Map`, `SymbolMapFile=LPH_Derivatives_Map\symbol_map.csv`, `ApiBaseUrl=http://127.0.0.1:8787/derivatives`, `RefreshIntervalSeconds=60`
- **`entry exit shade.set`** (27 parameters): `OnlyCurrentSymbol=true`, `ShowOpenTrades=true`, `ShowHistoryTrades=false`, `HistoryDaysBack=30`, `ExtendOpenBars=80`, `EntryToTpColor=14483420`
- **`hedge recovery 1.set`** (38 parameters): `Section_Scan=----- SCAN SETTINGS -----`, `UseOnlyLosingTrades=true`, `CloseAllUsesAllSymbolTrades=true`, `MagicNumberFilter=-1`, `IncludeManualTrades=true`, `RefreshSeconds=5`
- **`hedge recovery gold.silver.set`** (35 parameters): `Section_Scan=----- SCAN SETTINGS -----`, `UseOnlyLosingTrades=true`, `CloseAllUsesAllSymbolTrades=true`, `MagicNumberFilter=-1`, `IncludeManualTrades=true`, `RefreshSeconds=5`
- **`intraday swing alert h4.set`** (45 parameters): `InpSignalTF=240`, `InpScanMarketWatch=true`, `InpSymbols=`, `InpTimerSeconds=20`, `InpEMAFast=8`, `InpEMASlow=20`
- **`lph fade regime gate.set`** (32 parameters): `__TREND__====== DAILY TREND GATE =====`, `InpDailyEmaPeriod=50`, `InpSlopeAtrFrac=0.15`, `InpSlopeLookback=5`, `InpAtrPeriodD1=14`, `__MACRO__====== MACRO REGIME FLAG =====`
- **`lph institutional zones clean.set`** (93 parameters): `InpSectionGeneral====== General / Performance =====`, `InpDrawVolumeProfiles=true`, `InpDrawSupportResistance=false`, `InpDrawVWAP=true`, `InpDrawEMA50=false`, `InpRefreshSeconds=30`
- **`lph multiasset tradability 2.set`** (14 parameters): `InpSymbolsCSV=XAUUSDzero,EURUSDzero,EURCHFzero,USDCADzero,USDCHFzero,BTCUSD,GBPUSDzero,XAGUSDzero,NAS100,SP500,AUDUSDzero,NZDUSDzero`, `InpScanMarketWatch=false`, `InpMaxAssets=12`, `InpEvaluationTF=60`, `InpHistoryBars=240`, `InpRefreshSeconds=60`
- **`lph multiasset tradability.set`** (14 parameters): `InpSymbolsCSV=EURUSDzero,GBPUSDzero,AUDUSDzero,USDCADzero,USDCHFzero,USDJPYzero,XAUUSD,BTCUSD,NAS100,SP500,CADJPYzero,USWTIzero`, `InpScanMarketWatch=false`, `InpMaxAssets=23`, `InpEvaluationTF=60`, `InpHistoryBars=240`, `InpRefreshSeconds=60`
- **`open sl tp percentage A.set`** (23 parameters): `CurrentSymbolOnly=true`, `MagicNumberFilter=-1`, `UseEquityAsBase=true`, `IncludeCommissionSwap=false`, `CustomPipSize=0.0`, `ShowPips=true`

## Best Practices & Workflow Tips

- Install `MQL4/Include/` files FIRST before loading or recompiling MacroTechnical indicators.
- Apply indicators selectively via provided `.set` presets or `.tpl` templates rather than stacking everything onto one chart.
- Restart MT4 or click Navigator -> Refresh after copying `.ex4`/`.mq4` files.

## Honest Caveats & Risk Reminders

- Contains Indicators + Include headers + Presets inside the complete MT4 library archive; use our universal install guide for folder placement.
- Includes legacy filenames referenced by LPH templates (`TGT. 1..3*.tpl`) alongside latest `v1.20` / `v4.31` / `v3.81` builds.
- Review `[Universal MT4 & MT5 Installation Guide](../guides/UNIVERSAL_MT4_MT5_INSTALLATION_GUIDE.md)` for full MetaTrader folder, WebRequest, and preset loading instructions.
