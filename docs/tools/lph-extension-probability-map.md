# LPH Canonical Probability Suite (MT4 v4.31 / MT5 v4.31)

> **Non-Trading Statistical Pullback & D1 Extension Probability Indicator**
> Version: `v4.31` | Platform: `MT4 / MT5` | Archive Size: `ZIP • 595 KB` | Updated: `Nov 2026`

## Overview & Purpose

Measures whether today's price expansion is statistically normal or over-extended using multi-year ATR-bucketed historical candles, volume pace, and pullback survival rates across 24 forward H4/D1 bars.

- **Target Users:** Beginner to intermediate Gold, FX, and index traders learning not to chase extended moves.
- **Primary Markets:** XAUUSD (Gold), FX Majors/Crosses (EURUSD, GBPUSD, USDJPY, AUDUSD, USDCAD, USDCHF, NZDUSD), US30, NAS100, BTCUSD
- **Recommended Timeframes:** D1 (Extension Context) and H4 (Canonical Pullback Probability Map)
- **Execution Safety Classification:** **Non-Trading Decision Support** (Zero `OrderSend`/`CTrade` execution calls verified in source)
- **MetaTrader Install Destinations:** `MQL4/Indicators/, MQL5/Indicators/`

## Verified Visuals & Chart Examples

![LPH Canonical Probability Suite on XAUUSD D1 showing EXT VERDICT, Volume Pace 1.06x, Pullback Map (Clean Revert vs Base Deep), and plotted EXT ATR target levels.](../../assets/screenshots/lph-extension-probability-map/canonical_probability_suite_xauusd_d1.png)
*LPH Canonical Probability Suite on XAUUSD D1 showing EXT VERDICT, Volume Pace 1.06x, Pullback Map (Clean Revert vs Base Deep), and plotted EXT ATR target levels.*

![XAUUSDzero M30 reaction inside Zone 1 (1.5x ATR) after Trigger (0.5x ATR), with historical Zone 2 Avg Deep and Stop Loss context.](../../assets/screenshots/lph-extension-probability-map/pullback_zone_xauusd_m30.jpg)
*XAUUSDzero M30 reaction inside Zone 1 (1.5x ATR) after Trigger (0.5x ATR), with historical Zone 2 Avg Deep and Stop Loss context.*

![NAS100 H4 Quant & Probability Suite overlay displaying DEEP PATH zone boundaries and risk-to-reward reference levels.](../../assets/screenshots/lph-extension-probability-map/probability_suite_nas100_h4.png)
*NAS100 H4 Quant & Probability Suite overlay displaying DEEP PATH zone boundaries and risk-to-reward reference levels.*

## How It Works

- Combines Engine 1 (Intraday Pullback Map, 24-bar survival baseline) and Engine 2 (D1 Extension & Volume Probability) in one custom Indicator (`MT4 v4.31` & `MT5 v4.31`).
- Preserves verified completed-bar regime/latched-event statistics on both MT4 and MT5 (`v4.31`); the experimental `MT5 v4.32 UI Candidate` compact HUD build is quarantined in `candidates/` until live chart UI verification passes.
- Pullback Map separates Clean Reverts from Deep Corrections (Trigger 0.5x ATR, Zone 1 at 1.5x ATR, Zone 2 Avg Deep), showing exact sample counts and baseline lift.
- Places ZERO automatic trades — pure statistical decision support.

## Included Modules & Compiled Components

| Component File | Platform | Role / Classification | Version | Compiled Binary Included | Inputs Count |
| :--- | :--- | :--- | :--- | :---: | :---: |
| `LPH_Canonical_ProbabilitySuite_MT4_v4_31.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 4.31 | Yes (`LPH_Canonical_ProbabilitySuite_MT4_v4_31.ex4`) | 23 |
| `LPH_Canonical_ProbabilitySuite_MT5_v4_31.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | 4.31 | Yes (`LPH_Canonical_ProbabilitySuite_MT5_v4_31.ex5`) | 23 |

## Verified Configuration Settings & Inputs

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

## Included `.set` Presets & Configuration Examples

- **`prob suite lower right.set`** (23 parameters): `InpShowPanel=true`, `InpPanelCorner=2`, `InpPanelX=400`, `InpPanelY=20`, `InpRayLevels=true`, `InpShowExtTargets=true`

## Best Practices & Workflow Tips

- Install `MT4/Indicators/` (v4.31) or `MT5/Indicators/` (v4.31) — both run cleanly inside the Indicators folder.
- Check sample size n before trusting any bucket verdict; treat n < 30 (`MIN_MAP_SAMPLE`) as low-confidence context.
- Optionally pair with standalone Multi-Pair Quant Radar v3.81 (`LPH_MultiPair_Quant_Radar.zip`) or Complete Suites when scanning multiple symbols.

## Honest Caveats & Risk Reminders

- MT4 and MT5 production releases ship verified `v4.31` (`.ex4`/`.mq4` and `.ex5`/`.mq5`). Unverified `MT5 v4.32 UI Candidate` stays quarantined under `candidates/lph-extension-probability-map/MT5/` until live chart visual layout verification completes.
- Optional separate tools (`Multi-Pair Quant Radar v3.81` and legacy `LPH_ExtensionProbabilityMap_EA`) are separated into their own standalone ZIPs and grouped suites.
- All statistical probabilities describe historical sample frequencies, not guaranteed future outcomes.
- Review `[Universal MT4 & MT5 Installation Guide](../guides/UNIVERSAL_MT4_MT5_INSTALLATION_GUIDE.md)` for full MetaTrader folder, WebRequest, and preset loading instructions.
