# Limitless PH Tutorial Source: LPH Institutional Zones v1.20

## 1. Quick Identity Card (What You Are Installing)
- **Tool Name:** LPH Institutional Zones v1.20
- **Role:** Volume Profile (POC/HVN/LVN), Daily/Weekly VWAP, Liquidity Levels & Structure Zone Map
- **Version & Platforms:** `v1.20 FINAL` (`MT4 / MT5`)
- **Download Package:** `https://raw.githubusercontent.com/limitlessph03/lph-trading-tools/main/files/LPH_Institutional_Zones.zip` (`ZIP • 1002 KB`)
- **Supported Markets:** XAUUSD, NAS100, US30, EURUSD, GBPUSD, USDJPY, FX Crosses, Crypto CFDs
- **Recommended Timeframes:** M15, H1, H4, D1 (Volume Profile computes from intrabar lookback data)
- **Safety & Execution Classification:** PURE DECISION SUPPORT / ANALYTICS -- Places ZERO automatic trades or orders.
- **Required MetaTrader Folder(s):** `MQL4/Indicators/, MQL5/Indicators/`

## 2. Beginner Concept: Why Traders Use This Tool
Combines composite/session Volume Profile (Point of Control, High/Low Volume Nodes), Daily & Weekly VWAP, previous day/week highs and lows (PDH/PDL), and supply/demand zones into one unified institutional structure map.

**Who should use it:** Price-action, orderflow, and smart-money concept traders needing clean objective S/R levels on MT4 & MT5.

### Core Engine Capabilities (Verified in Source Code)
- Calculates static/dynamic Volume Profile histograms (POC, HVN, LVN) plus Daily/Weekly VWAP and Standard Deviation Bands.
- Marks PDH, PDL, Previous Week High/Low, and institutional rejection zones with optional alert modes or distraction-free NoAlerts/BlackBG/LightBG presets.
- Includes Dark StaticProfile, White StaticProfile, Histogram edition, and v1.20_FINAL_VERIFIED MT4/MT5 builds.

## 3. Visual Chart Walkthrough (What Appears on Screen)
### Screen 1: `xauusd_d1_liquidity_flow_terminal.jpg`
- **Visual Focus:** Authentic XAUUSD Daily chart showing LPH Institutional Zones Volume Profile histogram, PDH/PDL levels, and Daily VWAP.
- **Image Reference (included in PDF & screenshots folder):** `screenshots/xauusd_d1_liquidity_flow_terminal.jpg`

### Screen 2: `institutional_zones_nas100_h4_banner.png`
- **Visual Focus:** NAS100 H4 chart view with Weekly POC (W POC), Daily POC (D POC), Daily VWAP, PDH/PDL, Pivot levels, and amber/blue zone bands.
- **Image Reference (included in PDF & screenshots folder):** `screenshots/institutional_zones_nas100_h4_banner.png`

### Screen 3: `institutional_zones_patch_overview.png`
- **Visual Focus:** Institutional Zones v1.20 Volume Profile Engine overview highlighting POC/HVN/LVN zones and structure-map usage rule.
- **Image Reference (included in PDF & screenshots folder):** `screenshots/institutional_zones_patch_overview.png`

## 4. Exact Beginner Installation Steps (MT4 & MT5)
1. Download and extract the ZIP archive on your PC (do not run files from inside a ZIP preview).
2. Open MetaTrader 4 or MetaTrader 5 and click File -> Open Data Folder.
3. Open your target `MQL4/` or `MQL5/` subfolder inside the opened Data Folder.
4. Copy the compiled (`.ex4`/`.ex5`) and source (`.mq4`/`.mq5`) files into the exact destination(s): `MQL4/Indicators/, MQL5/Indicators/`.
5. Copy `.set` preset files (HIST_FX_MAJORS.set, HIST_GOLD_XAUUSD.set, HIST_GOLD_XAUUSD_WHITE_SUBTLE.set, HIST_INDICES.set) into `Presets/` (`MQL4/Presets` or `MQL5/Presets`).
Finally, right-click Navigator -> Refresh (or restart MetaTrader) and drag the tool onto a chart.

## 5. MT4 vs MT5 Parity Differences (Important Honest Disclosure)
- MT4 components: LPH_Institutional_Zones_Histogram.mq4 (unspecified), LPH_Institutional_Zones_MT4_v1.20_FINAL_VERIFIED.mq4 (1.20), LPH_Institutional_Zones_NoAlerts.mq4 (unspecified), LPH_Institutional_Zones_Preset_Dark_StaticProfile_Final.mq4 (1.10), LPH_Institutional_Zones_Preset_White_StaticProfile_Final.mq4 (unspecified); MT5 components: LPH_Institutional_Zones_Histogram.mq5 (unspecified), LPH_Institutional_Zones_MT5_v1.20_FINAL.mq5 (1.20), LPH_Institutional_Zones_Preset_Dark_StaticProfile_Final.mq5 (unspecified), LPH_Institutional_Zones_Preset_White_StaticProfile_Final.mq5 (unspecified).

## 6. Key Configuration Parameters & Verified Preset Examples
### Configuration Inputs for `LPH_Institutional_Zones_Histogram.mq4` (MT4)
Role: Custom Chart / Separate-Window Indicator (Non-Trading) | Total configurable inputs: 87

- `InpDrawVolumeProfiles` (`bool` = `true`)
- `InpDrawSupportResistance` (`bool` = `true`)
- `InpDrawVWAP` (`bool` = `true`)
- `InpDrawEMA50` (`bool` = `false`)
- `InpRefreshSeconds` (`int` = `30`)
- `InpProjectionBars` (`int` = `45`)
- `InpMaxBarsToScan` (`int` = `1200`)
- `InpLineLabelOffsetBars` (`int` = `4`)
- `InpLineLabelFontSize` (`int` = `8`)
- `InpDrawLabels` (`bool` = `true`)
- `InpDrawDailyProfile` (`bool` = `true`)
- `InpDrawWeeklyProfile` (`bool` = `true`)
- `InpDrawMonthlyProfile` (`bool` = `false`)
- `InpProfilePreset` (`int` = `0`) -- 0 Custom, 1 FX_M30_Clean, 2 FX_M30_Volatile, 3 XAU_Indices_M30
- `InpProfileBinMode` (`int` = `0`) -- 0 Fixed, 1 Adaptive, 2 MultiResolution
- `InpDailyFallbackBars` (`int` = `96`)

### Configuration Inputs for `LPH_Institutional_Zones_Histogram.mq5` (MT5)
Role: Custom Chart / Separate-Window Indicator (Non-Trading) | Total configurable inputs: 87

- `InpDrawVolumeProfiles` (`bool` = `true`)
- `InpDrawSupportResistance` (`bool` = `true`)
- `InpDrawVWAP` (`bool` = `true`)
- `InpDrawEMA50` (`bool` = `false`)
- `InpRefreshSeconds` (`int` = `30`)
- `InpProjectionBars` (`int` = `45`)
- `InpMaxBarsToScan` (`int` = `1200`)
- `InpLineLabelOffsetBars` (`int` = `4`)
- `InpLineLabelFontSize` (`int` = `8`)
- `InpDrawLabels` (`bool` = `true`)
- `InpDrawDailyProfile` (`bool` = `true`)
- `InpDrawWeeklyProfile` (`bool` = `true`)
- `InpDrawMonthlyProfile` (`bool` = `false`)
- `InpProfilePreset` (`int` = `0`) -- 0 Custom, 1 FX_M30_Clean, 2 FX_M30_Volatile, 3 XAU_Indices_M30
- `InpProfileBinMode` (`int` = `0`) -- 0 Fixed, 1 Adaptive, 2 MultiResolution
- `InpDailyFallbackBars` (`int` = `96`)

### Verified `.set` Presets Ready to Load
- **`HIST_FX_MAJORS.set`**: InpShowVolumeHistogram=1, InpHistogramMaxBars=50, InpHistogramWidthBars=25, InpHistogramColorEdge=2891794, InpHistogramColorPOC=8675374
- **`HIST_GOLD_XAUUSD.set`**: InpSectionGeneral====== General / Performance =====, InpDrawVolumeProfiles=true, InpDrawSupportResistance=true, InpDrawVWAP=true, InpDrawEMA50=false
- **`HIST_GOLD_XAUUSD_WHITE_SUBTLE.set`**: InpSectionGeneral====== General / Performance =====, InpDrawVolumeProfiles=true, InpDrawSupportResistance=true, InpDrawVWAP=true, InpDrawEMA50=false
- **`HIST_INDICES.set`**: InpShowVolumeHistogram=1, InpHistogramMaxBars=45, InpHistogramWidthBars=30, InpHistogramColorEdge=2891794, InpHistogramColorPOC=10516540
- **`HIST_JPY_PAIRS.set`**: InpShowVolumeHistogram=1, InpHistogramMaxBars=50, InpHistogramWidthBars=25, InpHistogramColorEdge=2891794, InpHistogramColorPOC=8675374
- **`HIST_MULTI_PROFILE_LIGHT.set`**: InpShowVolumeHistogram=1, InpHistogramMaxBars=25, InpHistogramWidthBars=25, InpHistogramColorEdge=2891794, InpHistogramColorPOC=8675374
- **`HIST_SILVER_XAGUSD.set`**: InpShowVolumeHistogram=1, InpHistogramMaxBars=40, InpHistogramWidthBars=28, InpHistogramColorEdge=2891794, InpHistogramColorPOC=8675374
- **`Intraday LPH_Institutional_Zones.set`**: InpSectionGeneral====== General / Performance =====, InpDrawVolumeProfiles=true, InpDrawSupportResistance=true, InpDrawVWAP=true, InpDrawEMA50=false
- **`LPH_Institutional_Zones CLEAN.set`**: InpSectionGeneral====== General / Performance =====, InpDrawVolumeProfiles=true, InpDrawSupportResistance=false, InpDrawVWAP=true, InpDrawEMA50=false
- **`LPH_Institutional_Zones_FX.set`**: InpSectionGeneral====== General / Performance =====, InpDrawVolumeProfiles=true, InpDrawSupportResistance=true, InpDrawVWAP=true, InpDrawEMA50=false

## 7. Best Practices & Common Beginner Mistakes to Avoid
- Treat Zones, POC, and VWAP strictly as context/reaction locations — not standalone buy/sell arrows.
- Pick one preset matching your chart theme (LPH_Institutional_Zones_NoAlerts_BlackBG.set or LightBG.set) or use LPH_Institutional_Zones_FX.set vs METALS INDICES.set.
- Allow MT4/MT5 a few seconds to load M5/M15 history when computing multi-day composite volume profiles.
- **Honest Note:** Both MT4 (v1.20_FINAL_VERIFIED) and MT5 (v1.20_FINAL) builds are custom Indicators — install under MQL4/Indicators or MQL5/Indicators.
- **Honest Note:** Heavy composite profile lookbacks can increase initial load time on slow VPS instances; reduce lookback bars via presets on M5 charts.
- Never confuse analytical probabilities, zones, or orderbook walls with automatic buy/sell signals or profit guarantees.
