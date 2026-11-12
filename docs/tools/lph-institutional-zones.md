# LPH Institutional Zones v1.20

> **Volume Profile (POC/HVN/LVN), Daily/Weekly VWAP, Liquidity Levels & Structure Zone Map**
> Version: `v1.20 FINAL` | Platform: `MT4 / MT5` | Archive Size: `ZIP • 1002 KB` | Updated: `Nov 2026`

## Overview & Purpose

Combines composite/session Volume Profile (Point of Control, High/Low Volume Nodes), Daily & Weekly VWAP, previous day/week highs and lows (PDH/PDL), and supply/demand zones into one unified institutional structure map.

- **Target Users:** Price-action, orderflow, and smart-money concept traders needing clean objective S/R levels on MT4 & MT5.
- **Primary Markets:** XAUUSD, NAS100, US30, EURUSD, GBPUSD, USDJPY, FX Crosses, Crypto CFDs
- **Recommended Timeframes:** M15, H1, H4, D1 (Volume Profile computes from intrabar lookback data)
- **Execution Safety Classification:** **Non-Trading Decision Support** (Zero `OrderSend`/`CTrade` execution calls verified in source)
- **MetaTrader Install Destinations:** `MQL4/Indicators/, MQL5/Indicators/`

## Verified Visuals & Chart Examples

![Authentic XAUUSD Daily chart showing LPH Institutional Zones Volume Profile histogram, PDH/PDL levels, and Daily VWAP.](../../assets/screenshots/lph-institutional-zones/xauusd_d1_liquidity_flow_terminal.jpg)
*Authentic XAUUSD Daily chart showing LPH Institutional Zones Volume Profile histogram, PDH/PDL levels, and Daily VWAP.*

![NAS100 H4 chart view with Weekly POC (W POC), Daily POC (D POC), Daily VWAP, PDH/PDL, Pivot levels, and amber/blue zone bands.](../../assets/screenshots/lph-institutional-zones/institutional_zones_nas100_h4_banner.png)
*NAS100 H4 chart view with Weekly POC (W POC), Daily POC (D POC), Daily VWAP, PDH/PDL, Pivot levels, and amber/blue zone bands.*

![Institutional Zones v1.20 Volume Profile Engine overview highlighting POC/HVN/LVN zones and structure-map usage rule.](../../assets/screenshots/lph-institutional-zones/institutional_zones_patch_overview.png)
*Institutional Zones v1.20 Volume Profile Engine overview highlighting POC/HVN/LVN zones and structure-map usage rule.*

## How It Works

- Calculates static/dynamic Volume Profile histograms (POC, HVN, LVN) plus Daily/Weekly VWAP and Standard Deviation Bands.
- Marks PDH, PDL, Previous Week High/Low, and institutional rejection zones with optional alert modes or distraction-free NoAlerts/BlackBG/LightBG presets.
- Includes Dark StaticProfile, White StaticProfile, Histogram edition, and v1.20_FINAL_VERIFIED MT4/MT5 builds.

## Included Modules & Compiled Components

| Component File | Platform | Role / Classification | Version | Compiled Binary Included | Inputs Count |
| :--- | :--- | :--- | :--- | :---: | :---: |
| `LPH_Institutional_Zones_Histogram.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_Institutional_Zones_Histogram.ex4`) | 87 |
| `LPH_Institutional_Zones_Histogram.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_Institutional_Zones_Histogram.ex5`) | 87 |
| `LPH_Institutional_Zones_MT4_v1.20_FINAL_VERIFIED.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 1.20 | Yes (`LPH_Institutional_Zones_MT4_v1.20_FINAL_VERIFIED.ex4`) | 95 |
| `LPH_Institutional_Zones_MT5_v1.20_FINAL.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | 1.20 | Yes (`LPH_Institutional_Zones_MT5_v1.20_FINAL.ex5`) | 95 |
| `LPH_Institutional_Zones_NoAlerts.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_Institutional_Zones_NoAlerts.ex4`) | 52 |
| `LPH_Institutional_Zones_Preset_Dark_StaticProfile_Final.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 1.10 | Yes (`LPH_Institutional_Zones_Preset_Dark_StaticProfile_Final.ex4`) | 89 |
| `LPH_Institutional_Zones_Preset_Dark_StaticProfile_Final.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_Institutional_Zones_Preset_Dark_StaticProfile_Final.ex5`) | 87 |
| `LPH_Institutional_Zones_Preset_White_StaticProfile_Final.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_Institutional_Zones_Preset_White_StaticProfile_Final.ex4`) | 81 |
| `LPH_Institutional_Zones_Preset_White_StaticProfile_Final.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_Institutional_Zones_Preset_White_StaticProfile_Final.ex5`) | 81 |

## MT4 vs MT5 Parity Notes

- MT4 components: LPH_Institutional_Zones_Histogram.mq4 (unspecified), LPH_Institutional_Zones_MT4_v1.20_FINAL_VERIFIED.mq4 (1.20), LPH_Institutional_Zones_NoAlerts.mq4 (unspecified), LPH_Institutional_Zones_Preset_Dark_StaticProfile_Final.mq4 (1.10), LPH_Institutional_Zones_Preset_White_StaticProfile_Final.mq4 (unspecified); MT5 components: LPH_Institutional_Zones_Histogram.mq5 (unspecified), LPH_Institutional_Zones_MT5_v1.20_FINAL.mq5 (1.20), LPH_Institutional_Zones_Preset_Dark_StaticProfile_Final.mq5 (unspecified), LPH_Institutional_Zones_Preset_White_StaticProfile_Final.mq5 (unspecified).

## Verified Configuration Settings & Inputs

### `LPH_Institutional_Zones_Histogram.mq4` (MT4 — 87 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| General / Performance | `InpDrawVolumeProfiles` | `bool` | `true` | — |
| General / Performance | `InpDrawSupportResistance` | `bool` | `true` | — |
| General / Performance | `InpDrawVWAP` | `bool` | `true` | — |
| General / Performance | `InpDrawEMA50` | `bool` | `false` | — |
| General / Performance | `InpRefreshSeconds` | `int` | `30` | — |
| General / Performance | `InpProjectionBars` | `int` | `45` | — |
| General / Performance | `InpMaxBarsToScan` | `int` | `1200` | — |
| General / Performance | `InpLineLabelOffsetBars` | `int` | `4` | — |
| General / Performance | `InpLineLabelFontSize` | `int` | `8` | — |
| General / Performance | `InpDrawLabels` | `bool` | `true` | — |
| Volume Profile Zones | `InpDrawDailyProfile` | `bool` | `true` | — |
| Volume Profile Zones | `InpDrawWeeklyProfile` | `bool` | `true` | — |
| Volume Profile Zones | `InpDrawMonthlyProfile` | `bool` | `false` | — |
| Volume Profile Zones | `InpProfilePreset` | `int` | `0` | 0 Custom, 1 FX_M30_Clean, 2 FX_M30_Volatile, 3 XAU_Indices_M30 |
| Volume Profile Zones | `InpProfileBinMode` | `int` | `0` | 0 Fixed, 1 Adaptive, 2 MultiResolution |
| Volume Profile Zones | `InpDailyFallbackBars` | `int` | `96` | — |
| Volume Profile Zones | `InpWeeklyFallbackBars` | `int` | `320` | — |
| Volume Profile Zones | `InpMonthlyFallbackBars` | `int` | `1000` | — |
| Volume Profile Zones | `InpProfileBins` | `int` | `24` | — |
| Volume Profile Zones | `InpProfileBinsFixed` | `int` | `24` | — |
| Volume Profile Zones | `InpMaxHVNZonesEach` | `int` | `1` | — |
| Volume Profile Zones | `InpMaxLVNZonesEach` | `int` | `1` | — |
| Volume Profile Zones | `InpHVNPercentOfPOC` | `double` | `0.55` | — |
| Volume Profile Zones | `InpLVNPercentOfPOC` | `double` | `0.35` | — |
| Volume Profile Zones | `InpPOCConsensusATR` | `double` | `0.15` | — |
| Volume Profile Zones | `InpDrawPOCZone` | `bool` | `true` | — |
| Volume Profile Zones | `InpShowVolumeHistogram` | `bool` | `false` | draw real horizontal volume-profile bars from the left edge |
| Volume Profile Zones | `InpHistogramMaxBars` | `int` | `60` | performance cap: max histogram bars drawn per profile (D/W/M) |
| Volume Profile Zones | `InpHistogramWidthBars` | `int` | `30` | how many chart-bars wide the longest (POC) volume bar extends |
| Volume Profile Zones | `InpHistogramColorEdge` | `color` | `C'18` | light shade at thin (low-volume) edges |
| ... | *+57 additional visual/alert inputs in source* | — | — | See `.mq4`/`.mq5` or `.evidence.json` |

### `LPH_Institutional_Zones_Histogram.mq5` (MT5 — 87 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| General / Performance | `InpDrawVolumeProfiles` | `bool` | `true` | — |
| General / Performance | `InpDrawSupportResistance` | `bool` | `true` | — |
| General / Performance | `InpDrawVWAP` | `bool` | `true` | — |
| General / Performance | `InpDrawEMA50` | `bool` | `false` | — |
| General / Performance | `InpRefreshSeconds` | `int` | `30` | — |
| General / Performance | `InpProjectionBars` | `int` | `45` | — |
| General / Performance | `InpMaxBarsToScan` | `int` | `1200` | — |
| General / Performance | `InpLineLabelOffsetBars` | `int` | `4` | — |
| General / Performance | `InpLineLabelFontSize` | `int` | `8` | — |
| General / Performance | `InpDrawLabels` | `bool` | `true` | — |
| Volume Profile Zones | `InpDrawDailyProfile` | `bool` | `true` | — |
| Volume Profile Zones | `InpDrawWeeklyProfile` | `bool` | `true` | — |
| Volume Profile Zones | `InpDrawMonthlyProfile` | `bool` | `false` | — |
| Volume Profile Zones | `InpProfilePreset` | `int` | `0` | 0 Custom, 1 FX_M30_Clean, 2 FX_M30_Volatile, 3 XAU_Indices_M30 |
| Volume Profile Zones | `InpProfileBinMode` | `int` | `0` | 0 Fixed, 1 Adaptive, 2 MultiResolution |
| Volume Profile Zones | `InpDailyFallbackBars` | `int` | `96` | — |
| Volume Profile Zones | `InpWeeklyFallbackBars` | `int` | `320` | — |
| Volume Profile Zones | `InpMonthlyFallbackBars` | `int` | `1000` | — |
| Volume Profile Zones | `InpProfileBins` | `int` | `24` | — |
| Volume Profile Zones | `InpProfileBinsFixed` | `int` | `24` | — |
| Volume Profile Zones | `InpMaxHVNZonesEach` | `int` | `1` | — |
| Volume Profile Zones | `InpMaxLVNZonesEach` | `int` | `1` | — |
| Volume Profile Zones | `InpHVNPercentOfPOC` | `double` | `0.55` | — |
| Volume Profile Zones | `InpLVNPercentOfPOC` | `double` | `0.35` | — |
| Volume Profile Zones | `InpPOCConsensusATR` | `double` | `0.15` | — |
| Volume Profile Zones | `InpDrawPOCZone` | `bool` | `true` | — |
| Volume Profile Zones | `InpShowVolumeHistogram` | `bool` | `false` | draw real horizontal volume-profile bars from the left edge |
| Volume Profile Zones | `InpHistogramMaxBars` | `int` | `60` | performance cap: max histogram bars drawn per profile (D/W/M) |
| Volume Profile Zones | `InpHistogramWidthBars` | `int` | `30` | how many chart-bars wide the longest (POC) volume bar extends |
| Volume Profile Zones | `InpHistogramColorEdge` | `color` | `C'18` | light shade at thin (low-volume) edges |
| ... | *+57 additional visual/alert inputs in source* | — | — | See `.mq4`/`.mq5` or `.evidence.json` |

### `LPH_Institutional_Zones_MT4_v1.20_FINAL_VERIFIED.mq4` (MT4 — 95 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| General / Performance | `InpDrawVolumeProfiles` | `bool` | `true` | — |
| General / Performance | `InpDrawSupportResistance` | `bool` | `true` | — |
| General / Performance | `InpDrawVWAP` | `bool` | `true` | — |
| General / Performance | `InpDrawEMA50` | `bool` | `false` | — |
| General / Performance | `InpRefreshSeconds` | `int` | `30` | — |
| General / Performance | `InpProjectionBars` | `int` | `45` | — |
| General / Performance | `InpMaxBarsToScan` | `int` | `1200` | — |
| General / Performance | `InpLineLabelOffsetBars` | `int` | `4` | — |
| General / Performance | `InpLineLabelFontSize` | `int` | `8` | — |
| General / Performance | `InpDrawLabels` | `bool` | `true` | — |
| Volume Profile Zones | `InpDrawDailyProfile` | `bool` | `true` | — |
| Volume Profile Zones | `InpDrawWeeklyProfile` | `bool` | `true` | — |
| Volume Profile Zones | `InpDrawMonthlyProfile` | `bool` | `false` | — |
| Volume Profile Zones | `InpProfilePreset` | `int` | `0` | 0 Custom, 1 FX_M30_Clean, 2 FX_M30_Volatile, 3 XAU_Indices_M30 |
| Volume Profile Zones | `InpProfileBinMode` | `int` | `0` | 0 Fixed, 1 Adaptive, 2 MultiResolution |
| Volume Profile Zones | `InpDailyFallbackBars` | `int` | `96` | — |
| Volume Profile Zones | `InpWeeklyFallbackBars` | `int` | `320` | — |
| Volume Profile Zones | `InpMonthlyFallbackBars` | `int` | `1000` | — |
| Volume Profile Zones | `InpProfileBins` | `int` | `24` | — |
| Volume Profile Zones | `InpProfileBinsFixed` | `int` | `24` | — |
| Volume Profile Zones | `InpMaxHVNZonesEach` | `int` | `1` | — |
| Volume Profile Zones | `InpMaxLVNZonesEach` | `int` | `1` | — |
| Volume Profile Zones | `InpHVNPercentOfPOC` | `double` | `0.55` | — |
| Volume Profile Zones | `InpLVNPercentOfPOC` | `double` | `0.35` | — |
| Volume Profile Zones | `InpPOCConsensusATR` | `double` | `0.15` | — |
| Volume Profile Zones | `InpDrawPOCZone` | `bool` | `true` | — |
| Volume Profile Zones | `InpShowVolumeHistogram` | `bool` | `false` | — |
| Volume Profile Zones | `InpHistogramMaxBars` | `int` | `60` | — |
| Volume Profile Zones | `InpHistogramWidthBars` | `int` | `30` | — |
| Volume Profile Zones | `InpHistogramColorEdge` | `color` | `C'18` | — |
| ... | *+65 additional visual/alert inputs in source* | — | — | See `.mq4`/`.mq5` or `.evidence.json` |

### `LPH_Institutional_Zones_MT5_v1.20_FINAL.mq5` (MT5 — 95 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| General / Performance | `InpDrawVolumeProfiles` | `bool` | `true` | — |
| General / Performance | `InpDrawSupportResistance` | `bool` | `true` | — |
| General / Performance | `InpDrawVWAP` | `bool` | `true` | — |
| General / Performance | `InpDrawEMA50` | `bool` | `false` | — |
| General / Performance | `InpRefreshSeconds` | `int` | `30` | — |
| General / Performance | `InpProjectionBars` | `int` | `45` | — |
| General / Performance | `InpMaxBarsToScan` | `int` | `1200` | — |
| General / Performance | `InpLineLabelOffsetBars` | `int` | `4` | — |
| General / Performance | `InpLineLabelFontSize` | `int` | `8` | — |
| General / Performance | `InpDrawLabels` | `bool` | `true` | — |
| Volume Profile Zones | `InpDrawDailyProfile` | `bool` | `true` | — |
| Volume Profile Zones | `InpDrawWeeklyProfile` | `bool` | `true` | — |
| Volume Profile Zones | `InpDrawMonthlyProfile` | `bool` | `false` | — |
| Volume Profile Zones | `InpProfilePreset` | `int` | `0` | 0 Custom, 1 FX_M30_Clean, 2 FX_M30_Volatile, 3 XAU_Indices_M30 |
| Volume Profile Zones | `InpProfileBinMode` | `int` | `0` | 0 Fixed, 1 Adaptive, 2 MultiResolution |
| Volume Profile Zones | `InpDailyFallbackBars` | `int` | `96` | — |
| Volume Profile Zones | `InpWeeklyFallbackBars` | `int` | `320` | — |
| Volume Profile Zones | `InpMonthlyFallbackBars` | `int` | `1000` | — |
| Volume Profile Zones | `InpProfileBins` | `int` | `24` | — |
| Volume Profile Zones | `InpProfileBinsFixed` | `int` | `24` | — |
| Volume Profile Zones | `InpMaxHVNZonesEach` | `int` | `1` | — |
| Volume Profile Zones | `InpMaxLVNZonesEach` | `int` | `1` | — |
| Volume Profile Zones | `InpHVNPercentOfPOC` | `double` | `0.55` | — |
| Volume Profile Zones | `InpLVNPercentOfPOC` | `double` | `0.35` | — |
| Volume Profile Zones | `InpPOCConsensusATR` | `double` | `0.15` | — |
| Volume Profile Zones | `InpDrawPOCZone` | `bool` | `true` | — |
| Volume Profile Zones | `InpShowVolumeHistogram` | `bool` | `false` | — |
| Volume Profile Zones | `InpHistogramMaxBars` | `int` | `60` | — |
| Volume Profile Zones | `InpHistogramWidthBars` | `int` | `30` | — |
| Volume Profile Zones | `InpHistogramColorEdge` | `color` | `C'18` | — |
| ... | *+65 additional visual/alert inputs in source* | — | — | See `.mq4`/`.mq5` or `.evidence.json` |

*Full input tables for all 9 modules are stored in `docs/generated/lph-institutional-zones.evidence.json`.*

## Included `.set` Presets & Configuration Examples

- **`HIST_FX_MAJORS.set`** (6 parameters): `InpShowVolumeHistogram=1`, `InpHistogramMaxBars=50`, `InpHistogramWidthBars=25`, `InpHistogramColorEdge=2891794`, `InpHistogramColorPOC=8675374`, `InpHistogramFillWidth=3`
- **`HIST_GOLD_XAUUSD.set`** (93 parameters): `InpSectionGeneral====== General / Performance =====`, `InpDrawVolumeProfiles=true`, `InpDrawSupportResistance=true`, `InpDrawVWAP=true`, `InpDrawEMA50=false`, `InpRefreshSeconds=30`
- **`HIST_GOLD_XAUUSD_WHITE_SUBTLE.set`** (93 parameters): `InpSectionGeneral====== General / Performance =====`, `InpDrawVolumeProfiles=true`, `InpDrawSupportResistance=true`, `InpDrawVWAP=true`, `InpDrawEMA50=false`, `InpRefreshSeconds=30`
- **`HIST_INDICES.set`** (6 parameters): `InpShowVolumeHistogram=1`, `InpHistogramMaxBars=45`, `InpHistogramWidthBars=30`, `InpHistogramColorEdge=2891794`, `InpHistogramColorPOC=10516540`, `InpHistogramFillWidth=3`
- **`HIST_JPY_PAIRS.set`** (6 parameters): `InpShowVolumeHistogram=1`, `InpHistogramMaxBars=50`, `InpHistogramWidthBars=25`, `InpHistogramColorEdge=2891794`, `InpHistogramColorPOC=8675374`, `InpHistogramFillWidth=3`
- **`HIST_MULTI_PROFILE_LIGHT.set`** (6 parameters): `InpShowVolumeHistogram=1`, `InpHistogramMaxBars=25`, `InpHistogramWidthBars=25`, `InpHistogramColorEdge=2891794`, `InpHistogramColorPOC=8675374`, `InpHistogramFillWidth=3`
- **`HIST_SILVER_XAGUSD.set`** (6 parameters): `InpShowVolumeHistogram=1`, `InpHistogramMaxBars=40`, `InpHistogramWidthBars=28`, `InpHistogramColorEdge=2891794`, `InpHistogramColorPOC=8675374`, `InpHistogramFillWidth=3`
- **`Intraday LPH_Institutional_Zones.set`** (80 parameters): `InpSectionGeneral====== General / Performance =====`, `InpDrawVolumeProfiles=true`, `InpDrawSupportResistance=true`, `InpDrawVWAP=true`, `InpDrawEMA50=false`, `InpRefreshSeconds=60`
- **`LPH_Institutional_Zones CLEAN.set`** (95 parameters): `InpSectionGeneral====== General / Performance =====`, `InpDrawVolumeProfiles=true`, `InpDrawSupportResistance=false`, `InpDrawVWAP=true`, `InpDrawEMA50=false`, `InpRefreshSeconds=30`
- **`LPH_Institutional_Zones_FX.set`** (95 parameters): `InpSectionGeneral====== General / Performance =====`, `InpDrawVolumeProfiles=true`, `InpDrawSupportResistance=true`, `InpDrawVWAP=true`, `InpDrawEMA50=false`, `InpRefreshSeconds=30`
- **`LPH_Institutional_Zones_METALS INDICES.set`** (95 parameters): `InpSectionGeneral====== General / Performance =====`, `InpDrawVolumeProfiles=true`, `InpDrawSupportResistance=true`, `InpDrawVWAP=true`, `InpDrawEMA50=false`, `InpRefreshSeconds=30`
- **`LPH_Institutional_Zones_NoAlerts_Balanced.set`** (58 parameters): `InpSectionGeneral====== General / Performance =====`, `InpDrawVolumeProfiles=true`, `InpDrawSupportResistance=true`, `InpDrawVWAP=true`, `InpDrawEMA50=true`, `InpRefreshSeconds=15`
- **`LPH_Institutional_Zones_NoAlerts_BlackBG.set`** (87 parameters): `InpSectionGeneral====== General / Performance =====`, `InpDrawVolumeProfiles=true`, `InpDrawSupportResistance=true`, `InpDrawVWAP=true`, `InpDrawEMA50=false`, `InpRefreshSeconds=30`
- **`LPH_Institutional_Zones_NoAlerts_LightBG.set`** (58 parameters): `InpSectionGeneral====== General / Performance =====`, `InpDrawVolumeProfiles=true`, `InpDrawSupportResistance=true`, `InpDrawVWAP=true`, `InpDrawEMA50=true`, `InpRefreshSeconds=15`
- **`lph institutional zones clean.set`** (93 parameters): `InpSectionGeneral====== General / Performance =====`, `InpDrawVolumeProfiles=true`, `InpDrawSupportResistance=false`, `InpDrawVWAP=true`, `InpDrawEMA50=false`, `InpRefreshSeconds=30`

## Best Practices & Workflow Tips

- Treat Zones, POC, and VWAP strictly as context/reaction locations — not standalone buy/sell arrows.
- Pick one preset matching your chart theme (LPH_Institutional_Zones_NoAlerts_BlackBG.set or LightBG.set) or use LPH_Institutional_Zones_FX.set vs METALS INDICES.set.
- Allow MT4/MT5 a few seconds to load M5/M15 history when computing multi-day composite volume profiles.

## Honest Caveats & Risk Reminders

- Both MT4 (v1.20_FINAL_VERIFIED) and MT5 (v1.20_FINAL) builds are custom Indicators — install under MQL4/Indicators or MQL5/Indicators.
- Heavy composite profile lookbacks can increase initial load time on slow VPS instances; reduce lookback bars via presets on M5 charts.
- Review `[Universal MT4 & MT5 Installation Guide](../guides/UNIVERSAL_MT4_MT5_INSTALLATION_GUIDE.md)` for full MetaTrader folder, WebRequest, and preset loading instructions.
