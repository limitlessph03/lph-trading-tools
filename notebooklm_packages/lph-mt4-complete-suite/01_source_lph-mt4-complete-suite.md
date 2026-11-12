# Limitless PH Tutorial Source: LPH MT4 Complete Suite (Indicators, EAs, Presets & Templates)

## 1. Quick Identity Card (What You Are Installing)
- **Tool Name:** LPH MT4 Complete Suite (Indicators, EAs, Presets & Templates)
- **Role:** All-in-One Cleaned MT4 Institutional Package (Everything Compiled & De-duplicated)
- **Version & Platforms:** `v2.0.0 (Clean MT4)` (`MT4`)
- **Download Package:** `https://raw.githubusercontent.com/limitlessph03/lph-trading-tools/main/files/MT4_LPH_Institutional_Indicators_and_EAs.zip` (`ZIP • 5.1 MB`)
- **Supported Markets:** All MT4 symbols (FX, Gold, Silver, Indices, Crypto)
- **Recommended Timeframes:** All timeframes (M15–D1)
- **Safety & Execution Classification:** ACTIVE ORDER / HEDGE EXECUTION EA -- verify in Strategy Tester & Demo before enabling AutoTrading on live funds.
- **Required MetaTrader Folder(s):** `MQL4/Experts/, MQL4/Indicators/`

## 2. Beginner Concept: Why Traders Use This Tool
The master all-in-one MT4 distribution bundling all LPH indicators, read-only context EAs, risk/triage panels, `.mqh` includes, `.set` presets, and `TGT. 1–3` ready-to-load chart templates.

**Who should use it:** Limitless PH members installing the full ecosystem onto a fresh MT4 terminal from scratch.

### Core Engine Capabilities (Verified in Source Code)
- Four cleanly organized subfolders: `LPH Institutional Indicators/`, `LPH Institutional EAs/`, `Include/`, `LPH Institutional Presets/`, and `LPH Institutional Templates/`.
- Copies directly to `MQL4/Indicators`, `MQL4/Experts`, `MQL4/Include`, `MQL4/Presets`, and `<MT4 Data Folder>/templates/`.
- Templates immediately bind indicators and presets with matching verified filenames.

## 3. Visual Chart Walkthrough (What Appears on Screen)
### Screen 1: `all_scanners_radar_tradability.png`
- **Visual Focus:** Multi-panel MT4 institutional workspace running Quant Radar, LPH4 Scanner, MacroTechnical, and Multi-Asset Tradability.
- **Image Reference (included in PDF & screenshots folder):** `screenshots/all_scanners_radar_tradability.png`

### Screen 2: `xauusd_d1_liquidity_flow_terminal.jpg`
- **Visual Focus:** XAUUSD Daily Liquidity Flow Terminal template combining Volume Profile, PDH/PDL, Daily VWAP, and Binance PAXG OrderBook.
- **Image Reference (included in PDF & screenshots folder):** `screenshots/xauusd_d1_liquidity_flow_terminal.jpg`

## 4. Exact Beginner Installation Steps (MT4 & MT5)
1. Download and extract the ZIP archive on your PC (do not run files from inside a ZIP preview).
2. Open MetaTrader 4 or MetaTrader 5 and click File -> Open Data Folder.
3. FIRST copy required `.mqh` headers (LPH_MacroTechnical_Core.mqh) into `Include/` matching your platform (`MQL4/Include` for MT4 or `MQL5/Include` for MT5).
4. Copy the compiled (`.ex4`/`.ex5`) and source (`.mq4`/`.mq5`) files into the exact destination(s): `MQL4/Experts/, MQL4/Indicators/`.
5. Copy `.set` preset files (HIST_FX_MAJORS.set, HIST_GOLD_XAUUSD.set, HIST_GOLD_XAUUSD_WHITE_SUBTLE.set, HIST_INDICES.set) into `Presets/` (`MQL4/Presets` or `MQL5/Presets`).
6. For `.tpl` templates (MT4 only), copy `.tpl` files into `<MT4 Data Folder>/templates/` (NOT inside `MQL4/`).
7. Open Tools -> Options -> Expert Advisors, enable 'Allow WebRequest for listed URL', and add: http://127.0.0.1:8080, http://127.0.0.1:8787, https://api.binance.com, https://query1.finance.yahoo.com.
Finally, right-click Navigator -> Refresh (or restart MetaTrader) and drag the tool onto a chart.

## 6. Key Configuration Parameters & Verified Preset Examples
### Configuration Inputs for `H1_FVG_Regime_StrategyTester_EA_v1_AllSymbols.mq4` (MT4)
Role: Expert Advisor (Active Order / Trade Protection Utility) | Total configurable inputs: 61

- `AllowLiveTrading` (`bool` = `false`)
- `ConfirmLiveTrading` (`bool` = `false`)
- `DrawChartObjects` (`bool` = `true`)
- `DebugMode` (`bool` = `true`)
- `AllowAllSymbols` (`bool` = `true`)
- `AllowedSymbols` (`string` = `"XAUUSDzero,XAGUSDzero,NAS100,DJ30,SP500,GBPNZDzero,EURNZDzero,NZDCHFzero,NZDUSDzero,AUDNZDzero,AUDCHFzero,AUDUSDzero,EURUSDzero,USDCHFzero,USDCADzero,GBPUSDzero"`)
- `InpSignalTimeframe` (`int` = `PERIOD_H1`)
- `InpATRPeriod` (`int` = `14`)
- `InpMinATRMultiple` (`double` = `1.0`)
- `InpEntryMitigation` (`double` = `0.50`)
- `InpPendingExpiryCandles` (`int` = `10`)
- `InpOneSetupPerDirection` (`bool` = `false`)
- `InpMaxActiveSetupsPerDirection` (`int` = `10`)
- `InpSL1_ATR_Multiple` (`double` = `1.5`)
- `InpSL2_ATR_Multiple` (`double` = `2.5`)
- `InpTP1_ATR_Multiple` (`double` = `2.0`)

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
- Always copy `.tpl` files into the root `<MT4 Data Folder>/templates/` folder (NOT inside `MQL4/`).
- Whitelist Binance & MacroBridge URLs in Tools -> Options -> Expert Advisors ONLY if you run PAXG OrderBook EA or live MacroBridge.
- Start with `TGT. 1 A1 fx.tpl` or `TGT. 1 A2 metals, index.tpl` before opening multi-chart scanner workspaces.
- **Honest Note:** Rebuilt cleanly to purge 10+ `- Copy` duplicate files and compile previously uncompiled `.mq4` utilities (`0 errors`).
- **Honest Note:** Contains both non-trading dashboards/indicators and optional manual/hedge EAs (`TradeManager_Panel`, `Weekend_Open_Pending`).
- Never confuse analytical probabilities, zones, or orderbook walls with automatic buy/sell signals or profit guarantees.
