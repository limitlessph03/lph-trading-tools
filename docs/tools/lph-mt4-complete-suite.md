# LPH MT4 Complete Suite (Indicators, EAs, Presets & Templates)

> **All-in-One Cleaned MT4 Institutional Package (Everything Compiled & De-duplicated)**
> Version: `v2.0.0 (Clean MT4)` | Platform: `MT4` | Archive Size: `ZIP • 5.1 MB` | Updated: `Nov 2026`

## Overview & Purpose

The master all-in-one MT4 distribution bundling all LPH indicators, read-only context EAs, risk/triage panels, `.mqh` includes, `.set` presets, and `TGT. 1–3` ready-to-load chart templates.

- **Target Users:** Limitless PH members installing the full ecosystem onto a fresh MT4 terminal from scratch.
- **Primary Markets:** All MT4 symbols (FX, Gold, Silver, Indices, Crypto)
- **Recommended Timeframes:** All timeframes (M15–D1)
- **Execution Safety Classification:** **Active Order Execution Utility / Hedge EA** (Verify in Strategy Tester & Demo before live use)
- **MetaTrader Install Destinations:** `MQL4/Experts/, MQL4/Indicators/`
- **Required WebRequest Whitelist URLs:** `http://127.0.0.1:8080`, `http://127.0.0.1:8787`, `https://api.binance.com`, `https://query1.finance.yahoo.com`
- **Required Include Headers (`Include/`):** `LPH_MacroTechnical_Core.mqh`
- **Shared Data Cache (`FILE_COMMON`):** Reads/writes Terminal `Common/Files/` CSV bridge files.

## Verified Visuals & Chart Examples

![Multi-panel MT4 institutional workspace running Quant Radar, LPH4 Scanner, MacroTechnical, and Multi-Asset Tradability.](../../assets/screenshots/lph-mt4-complete-suite/all_scanners_radar_tradability.png)
*Multi-panel MT4 institutional workspace running Quant Radar, LPH4 Scanner, MacroTechnical, and Multi-Asset Tradability.*

![XAUUSD Daily Liquidity Flow Terminal template combining Volume Profile, PDH/PDL, Daily VWAP, and Binance PAXG OrderBook.](../../assets/screenshots/lph-mt4-complete-suite/xauusd_d1_liquidity_flow_terminal.jpg)
*XAUUSD Daily Liquidity Flow Terminal template combining Volume Profile, PDH/PDL, Daily VWAP, and Binance PAXG OrderBook.*

## How It Works

- Four cleanly organized subfolders: `LPH Institutional Indicators/`, `LPH Institutional EAs/`, `Include/`, `LPH Institutional Presets/`, and `LPH Institutional Templates/`.
- Copies directly to `MQL4/Indicators`, `MQL4/Experts`, `MQL4/Include`, `MQL4/Presets`, and `<MT4 Data Folder>/templates/`.
- Templates immediately bind indicators and presets with matching verified filenames.

## Included Modules & Compiled Components

| Component File | Platform | Role / Classification | Version | Compiled Binary Included | Inputs Count |
| :--- | :--- | :--- | :--- | :---: | :---: |
| `H1_FVG_Regime_StrategyTester_EA_v1_AllSymbols.mq4` | MT4 | Expert Advisor (Active Order / Trade Protection Utility) | 1.00 | Yes (`H1_FVG_Regime_StrategyTester_EA_v1_AllSymbols.ex4`) | 61 |
| `LPH4_H4_D1_Alert_MultiScan_v2.11_DASHBOARD_FIX.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 2.11 | Yes (`LPH4_H4_D1_Alert_MultiScan_v2.11_DASHBOARD_FIX.ex4`) | 62 |
| `LPH_Auto_TrendFib_Volume_Confluence_v1.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 1.00 | Yes (`LPH_Auto_TrendFib_Volume_Confluence_v1.ex4`) | 47 |
| `LPH_Canonical_ProbabilitySuite_MT4_v4_31.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 4.31 | Yes (`LPH_Canonical_ProbabilitySuite_MT4_v4_31.ex4`) | 23 |
| `LPH_Dynamic_PL_Audit_Patch 1.2.mq4` | MT4 | Read-Only Expert Advisor Dashboard — Places NO Orders | 2.11 | Yes (`LPH_Dynamic_PL_Audit_Patch 1.2.ex4`) | 14 |
| `LPH_ExtensionProbabilityMap_EA.mq4` | MT4 | Read-Only Expert Advisor Dashboard — Places NO Orders | 1.21 | Yes (`LPH_ExtensionProbabilityMap_EA.ex4`) | 16 |
| `LPH_Fade_Regime_Gate.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 1.00 | Yes (`LPH_Fade_Regime_Gate.ex4`) | 31 |
| `LPH_GoldRetrace_Context_MT4_v2.40_FINAL.mq4` | MT4 | Read-Only Expert Advisor Dashboard — Places NO Orders | 2.40 | Yes (`LPH_GoldRetrace_Context_MT4_v2.40_FINAL.ex4`) | 41 |
| `LPH_Hedge_Recovery_Planner_v1_8_ADAPTIVE.mq4` | MT4 | Read-Only Expert Advisor Dashboard — Places NO Orders | 1.80 | Yes (`LPH_Hedge_Recovery_Planner_v1_8_ADAPTIVE.ex4`) | 40 |
| `LPH_Hedge_Recovery_Planner_v2_0_DUAL_OUTCOME.mq4` | MT4 | Read-Only Expert Advisor Dashboard — Places NO Orders | 2.00 | Yes (`LPH_Hedge_Recovery_Planner_v2_0_DUAL_OUTCOME.ex4`) | 43 |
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
| `LPH_MacroBridge_EA.mq4` | MT4 | Expert Advisor Utility — Places NO Orders | 1.00 | Yes (`LPH_MacroBridge_EA.ex4`) | 10 |
| `LPH_MacroTechnical_Fade_Context_v1.20.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 1.20 | Yes (`LPH_MacroTechnical_Fade_Context_v1.20.ex4`) | 93 |
| `LPH_MacroTechnical_MultiScanner_v1.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_MacroTechnical_MultiScanner_v1.ex4`) | 23 |
| `LPH_Manual_Tradability_Advisor_v0_10_MT4.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 0.10 | Yes (`LPH_Manual_Tradability_Advisor_v0_10_MT4.ex4`) | 9 |
| `LPH_Manual_Tradability_MultiAsset_MT4_v0_20.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 0.20 | Yes (`LPH_Manual_Tradability_MultiAsset_MT4_v0_20.ex4`) | 14 |
| `LPH_Open_Position_Pain_Risk_Dashboard_v4_3_RECOVERY.mq4` | MT4 | Read-Only Expert Advisor Dashboard — Places NO Orders | unspecified | Yes (`LPH_Open_Position_Pain_Risk_Dashboard_v4_3_RECOVERY.ex4`) | 67 |
| `LPH_Open_Position_Pain_Risk_Dashboard_v4_4_ADAPTIVE.mq4` | MT4 | Read-Only Expert Advisor Dashboard — Places NO Orders | unspecified | Yes (`LPH_Open_Position_Pain_Risk_Dashboard_v4_4_ADAPTIVE.ex4`) | 74 |
| `LPH_Open_TP_SL_Percent_Compact.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_Open_TP_SL_Percent_Compact.ex4`) | 23 |
| `LPH_Open_TP_SL_Percent_Compact_NET_MT4.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_Open_TP_SL_Percent_Compact_NET_MT4.ex4`) | 23 |
| `LPH_PAXG_OrderBook_Dashboard.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_PAXG_OrderBook_Dashboard.ex4`) | 8 |
| `LPH_PAXG_OrderBook_Dashboard_PRICE_WALLS_FIXED.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_PAXG_OrderBook_Dashboard_PRICE_WALLS_FIXED.ex4`) | 16 |
| `LPH_Portfolio_Pain_Hedge_Planner_v1_0.mq4` | MT4 | Read-Only Expert Advisor Dashboard — Places NO Orders | 1.00 | Yes (`LPH_Portfolio_Pain_Hedge_Planner_v1_0.ex4`) | 27 |
| `LPH_RealTrend_Regime.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 1.00 | Yes (`LPH_RealTrend_Regime.ex4`) | 11 |
| `LPH_Strict_ATR_Stop.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_Strict_ATR_Stop.ex4`) | 2 |
| `LPH_TDI_Basic_Signal_Backtest_EA.mq4` | MT4 | Read-Only Expert Advisor Dashboard — Places NO Orders | unspecified | Yes (`LPH_TDI_Basic_Signal_Backtest_EA.ex4`) | 39 |
| `LPH_TDI_Coach T Filter_v4_STRICT_D1_50EMA_TDI.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_TDI_Coach T Filter_v4_STRICT_D1_50EMA_TDI.ex4`) | 45 |
| `LPH_TP1_Recommender.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_TP1_Recommender.ex4`) | 21 |
| `LPH_TradeManager_Panel.mq4` | MT4 | Expert Advisor (Active Order / Trade Protection Utility) | 1.10 | Yes (`LPH_TradeManager_Panel.ex4`) | 14 |
| `LPH_Weekend_Open_Pending.mq4` | MT4 | Expert Advisor (Active Order / Trade Protection Utility) | 1.00 | Yes (`LPH_Weekend_Open_Pending.ex4`) | 24 |
| `LPH_XAU_Liquidity_Levels.ex4.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_XAU_Liquidity_Levels.ex4.ex4`) | 26 |
| `LPH_entry_exit_shade_with_pips.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_entry_exit_shade_with_pips.ex4`) | 27 |
| `MarketProfile.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 1.25 | Yes (`MarketProfile.ex4`) | 98 |
| `MarketProfile_CoachT_Preset.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 1.25 | Yes (`MarketProfile_CoachT_Preset.ex4`) | 98 |
| `Multi-Pair_Quant_Radar_MT4_v3_81.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 3.81 | Yes (`Multi-Pair_Quant_Radar_MT4_v3_81.ex4`) | 26 |
| `PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE.mq4` | MT4 | Read-Only Expert Advisor Dashboard — Places NO Orders | 1.05 | Yes (`PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE.ex4`) | 41 |
| `PAXG_Dashboard.mq4` | MT4 | Expert Advisor Utility — Places NO Orders | unspecified | Yes (`PAXG_Dashboard.ex4`) | 5 |
| `SpreadIndicator.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`SpreadIndicator.ex4`) | 1 |
| `US10Y_Dashboard.mq4` | MT4 | Expert Advisor Utility — Places NO Orders | unspecified | Yes (`US10Y_Dashboard.ex4`) | 1 |
| `V1 LPH_PAXG_OrderBook_Dashboard.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`V1 LPH_PAXG_OrderBook_Dashboard.ex4`) | 8 |
| `V2 LPH_PAXG_Binance_OrderBook_Panel_EA_PRICE_WALLS_LIVE.mq4` | MT4 | Read-Only Expert Advisor Dashboard — Places NO Orders | 1.04 | Yes (`V2 LPH_PAXG_Binance_OrderBook_Panel_EA_PRICE_WALLS_LIVE.ex4`) | 37 |

## Verified Configuration Settings & Inputs

### `H1_FVG_Regime_StrategyTester_EA_v1_AllSymbols.mq4` (MT4 — 61 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| Safety | `AllowLiveTrading` | `bool` | `false` | — |
| Safety | `ConfirmLiveTrading` | `bool` | `false` | — |
| Safety | `DrawChartObjects` | `bool` | `true` | — |
| Safety | `DebugMode` | `bool` | `true` | — |
| Symbol / timeframe | `AllowAllSymbols` | `bool` | `true` | — |
| Symbol / timeframe | `AllowedSymbols` | `string` | `"XAUUSDzero,XAGUSDzero,NAS100,DJ30,SP500,GBPNZDzero,EURNZDzero,NZDCHFzero,NZDUSDzero,AUDNZDzero,AUDCHFzero,AUDUSDzero,EURUSDzero,USDCHFzero,USDCADzero,GBPUSDzero"` | — |
| Symbol / timeframe | `InpSignalTimeframe` | `int` | `PERIOD_H1` | — |
| FVG model settings | `InpATRPeriod` | `int` | `14` | — |
| FVG model settings | `InpMinATRMultiple` | `double` | `1.0` | — |
| FVG model settings | `InpEntryMitigation` | `double` | `0.50` | — |
| FVG model settings | `InpPendingExpiryCandles` | `int` | `10` | — |
| FVG model settings | `InpOneSetupPerDirection` | `bool` | `false` | — |
| FVG model settings | `InpMaxActiveSetupsPerDirection` | `int` | `10` | — |
| FVG model settings | `InpSL1_ATR_Multiple` | `double` | `1.5` | — |
| FVG model settings | `InpSL2_ATR_Multiple` | `double` | `2.5` | — |
| FVG model settings | `InpTP1_ATR_Multiple` | `double` | `2.0` | — |
| FVG model settings | `InpTP2_ATR_Multiple` | `double` | `3.0` | — |
| FVG model settings | `InpTradeManagement` | `int` | `0` | — |
| Risk / execution | `InpMagicBase` | `int` | `920100` | — |
| Risk / execution | `InpSlippagePoints` | `int` | `30` | — |
| Risk / execution | `UseRiskPercent` | `bool` | `true` | — |
| Risk / execution | `RiskPercent` | `double` | `2.0` | — |
| Risk / execution | `RiskEquityOverride` | `double` | `1000.0` | 0 = use AccountEquity. Useful when MT4 ignores tester deposit. |
| Risk / execution | `FixedLot` | `double` | `0.10` | interpreted as total position if UseRiskPercent=false |
| Risk / execution | `FixedLotIsTotalPosition` | `bool` | `true` | — |
| Risk / execution | `MaxSpreadPoints` | `int` | `0` | 0 = off |
| Session filter | `UseSessionFilter` | `bool` | `false` | — |
| Session filter | `SessionStartHour` | `int` | `0` | — |
| Session filter | `SessionEndHour` | `int` | `24` | — |
| Regime filters | `UseH4FVGConfirmation` | `bool` | `true` | — |
| ... | *+31 additional visual/alert inputs in source* | — | — | See `.mq4`/`.mq5` or `.evidence.json` |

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

*Full input tables for all 50 modules are stored in `docs/generated/lph-mt4-complete-suite.evidence.json`.*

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

## Included `.tpl` Chart Templates

- **`TGT. 1 A1 fx trend.tpl`**: `Moving Average` + Expert ``LPH_Institutional_Zones_Preset_Dark_StaticProfile_Final`, `LPH_Open_TP_SL_Percent_Compact`, `LPH_TDI_Coach T Filter_v4_STRICT_D1_50EMA_TDI`, `LPH_RealTrend_Regime``
- **`TGT. 1 A1 fx.tpl`**: `Moving Average` + Expert ``LPH_Institutional_Zones_Preset_Dark_StaticProfile_Final`, `SpreadIndicator`, `LPH_Open_TP_SL_Percent_Compact`, `LPH_TDI_Coach T Filter_v4_STRICT_D1_50EMA_TDI``
- **`TGT. 1 A2 metals, index.tpl`**: `Moving Average` + Expert ``LPH_Auto_TrendFib_Volume_Confluence_v1`, `LPH_Open_TP_SL_Percent_Compact`, `LPH_Institutional_Zones_Preset_Dark_StaticProfile_Final`, `SpreadIndicator`, `LPH_TDI_Coach T Filter_v4_STRICT_D1_50EMA_TDI``
- **`TGT. 1 A3 Macro-Technical w multiscan.tpl`**: `Moving Average` + Expert ``LPH_Institutional_Zones_Preset_Dark_StaticProfile_Final`, `SpreadIndicator`, `LPH_Open_TP_SL_Percent_Compact`, `LPH_MacroTechnical_Fade_Context_v1.20`, `LPH_MacroTechnical_MultiScanner_v1``
- **`TGT. 1 A3 gold zones, walls, derivatives map.tpl`**: `Moving Average` + Expert ``Market\LT Watermark MT4`, `LPH_MacroTechnical_Fade_Context_v1.20``
- **`TGT. 1 FVG VWAP Bands Liquidity zones.tpl`**: `Moving Average` + Expert ``SpreadIndicator`, `LPH_Institutional_Zones_Preset_Dark_StaticProfile_Final`, `Market\WH Fair Value Gap MT4`, `LPH_TDI_Coach T Filter_v4_STRICT_D1_50EMA_TDI``
- **`TGT. 1 Gold PAXG Orderbook.tpl`**: `Moving Average` + Expert ``LPH_Institutional_Zones_Preset_Dark_StaticProfile_Final`, `PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE``
- **`TGT. 1 fx AvolumeTrendFib.tpl`**: `Moving Average` + Expert ``LPH_Auto_TrendFib_Volume_Confluence_v1`, `SpreadIndicator`, `LPH_Open_TP_SL_Percent_Compact_NET_MT4`, `LPH_Institutional_Zones_MT4_v1.20_FINAL_VERIFIED`, `LPH_TDI_Coach T Filter_v4_STRICT_D1_50EMA_TDI``
- **`TGT. 2 Hedge Recovery.tpl`**: `Moving Average` + Expert ``FXSSI.TradingSessions`, `PivotPoints.All-In-One`, `Market\VWAP Level`, `Market\LT Watermark MT4`, `LPH_Open_TP_SL_Percent_Compact`, `LPH_Hedge_Recovery_Planner_v1_8_ADAPTIVE``
- **`TGT. 2 LPH COT Market Intelligence.tpl`**: `Moving Average` + Expert ``SpreadIndicator`, `FXSSI.TradingSessions`, `Support&Resistance`, `PivotPoints.All-In-One`, `Market\VWAP Level`, `LPH_Liquidity_Levels`, `Market\LT Watermark MT4`, `FXSSI.COT`, `Market\Ziwox COT report``
- **`TGT. 2 LPH COT,oi, nc,cm, retail positioning.tpl`**: `Moving Average` + Expert ``SpreadIndicator`, `FXSSI.TradingSessions`, `Support&Resistance`, `PivotPoints.All-In-One`, `Market\VWAP Level`, `LPH_Liquidity_Levels`, `Market\LT Watermark MT4`, `FXSSI.COT`, `Market\Ziwox COT report``
- **`TGT. 2 PAXG Gold Weekend Liquidity.tpl`**: Built-in overlays only + Expert ``FXSSI.TradingSessions`, `PivotPoints.All-In-One`, `PAXG_Dashboard``
- **`TGT. 3 LPH Retail Orderbook Contrarian.tpl`**: `Moving Average` + Expert ``SpreadIndicator`, `FXSSI.TradingSessions`, `Support&Resistance`, `PivotPoints.All-In-One`, `Market\VWAP Level`, `LPH_Liquidity_Levels`, `Market\LT Watermark MT4`, `FXSSI.com\FXSSI.CurrentRatio`, `FXSSI.com\FXSSI.OrderBook`, `FXSSI.com\FXSSI.StopLossClusters`, `FXSSI.com\FXSSI.ProfitRatio`, `FXSSI.com\FXSSI.TradingActivity``
- **`TGT. 3 LPH Retail Orderbook.tpl`**: `Moving Average` + Expert ``SpreadIndicator`, `FXSSI.TradingSessions`, `Support&Resistance`, `PivotPoints.All-In-One`, `Market\VWAP Level`, `LPH_Liquidity_Levels`, `Market\LT Watermark MT4`, `FXSSI.com\FXSSI.CurrentRatio`, `FXSSI.com\FXSSI.OrderBook`, `FXSSI.com\FXSSI.StopLossClusters`, `FXSSI.com\FXSSI.ProfitRatio`, `FXSSI.com\FXSSI.TradingActivity``
- **`TGT. 3 LPH_Open Positions Pain Dashboard whole page.tpl`**: Built-in overlays only + Expert ``LPH_Open_Position_Pain_Risk_Dashboard_v4_3_RECOVERY``
- **`TGT. 3 derivatives,optionswall,cot.tpl`**: `Moving Average` + Expert ``Support&Resistance`, `Market\LT Watermark MT4`, `LPH_Institutional_Derivatives_Map`, `FXSSI.COT`, `Market\Ziwox COT report``

## Best Practices & Workflow Tips

- Always copy `.tpl` files into the root `<MT4 Data Folder>/templates/` folder (NOT inside `MQL4/`).
- Whitelist Binance & MacroBridge URLs in Tools -> Options -> Expert Advisors ONLY if you run PAXG OrderBook EA or live MacroBridge.
- Start with `TGT. 1 A1 fx.tpl` or `TGT. 1 A2 metals, index.tpl` before opening multi-chart scanner workspaces.

## Honest Caveats & Risk Reminders

- Rebuilt cleanly to purge 10+ `- Copy` duplicate files and compile previously uncompiled `.mq4` utilities (`0 errors`).
- Contains both non-trading dashboards/indicators and optional manual/hedge EAs (`TradeManager_Panel`, `Weekend_Open_Pending`).
- Review `[Universal MT4 & MT5 Installation Guide](../guides/UNIVERSAL_MT4_MT5_INSTALLATION_GUIDE.md)` for full MetaTrader folder, WebRequest, and preset loading instructions.
