# LPH Auto TrendFib + Volume Confluence

> **Automated Multi-Pivot Trendline, Fibonacci & Volume Confluence Indicator**
> Version: `MT4 v1.00 (Fixed) / MT5` | Platform: `MT4 / MT5` | Archive Size: `ZIP • 136 KB` | Updated: `Nov 2026`

## Overview & Purpose

Automatically draws highest-scoring swing trendlines (3–5+ touches), anchors valid swing Fibonacci levels (23.6% to 88.6%), and scores institutional zone confluence with tick-volume expansion confirmation.

- **Target Users:** FX, Gold/Silver, and Index swing/intraday traders who want objective structure without subjective line drawing.
- **Primary Markets:** FX Majors & Crosses, XAUUSD / XAGUSD (Metals), US30 / NAS100 / SPX500 (Indices)
- **Recommended Timeframes:** M15, H1, H4, D1
- **Execution Safety Classification:** **Non-Trading Decision Support** (Zero `OrderSend`/`CTrade` execution calls verified in source)
- **MetaTrader Install Destinations:** `MQL4/Indicators/, MQL5/Indicators/`

## Verified Visuals & Chart Examples

![LPH Auto TrendFib Volume Confluence plotted on a chart showing automatic trendline, Fibonacci levels (23.6%–78.6%), and zone confluence.](../../assets/screenshots/lph-trendfib-volume-confluence/trendfib_volume_confluence_chart.jpg)
*LPH Auto TrendFib Volume Confluence plotted on a chart showing automatic trendline, Fibonacci levels (23.6%–78.6%), and zone confluence.*

![Verified asset-class parameter tuning matrix across FX Majors, Metals (XAU/XAG), and Indices.](../../assets/screenshots/lph-trendfib-volume-confluence/recommended_settings_matrix.png)
*Verified asset-class parameter tuning matrix across FX Majors, Metals (XAU/XAG), and Indices.*

## How It Works

- Scans swing highs and lows using configurable PivotStrength, tests trendline touches with ATR-normalized tolerance (TouchToleranceATR), and ranks lines by touch count.
- Anchors Fibonacci retracement ratios above MinFibRangeATR and highlights overlapping Trendline + Fib Zones with volume spikes exceeding VolumeConfirmMultiplier.
- Ships with 4 verified MT4 presets (.set) tuned separately for FX, Gold, Gold+Silver, and Indices plus the included PDF optimization guide.

## Included Modules & Compiled Components

| Component File | Platform | Role / Classification | Version | Compiled Binary Included | Inputs Count |
| :--- | :--- | :--- | :--- | :---: | :---: |
| `LPH_Auto_TrendFib_Volume_Confluence_v1.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | 1.00 | Yes (`LPH_Auto_TrendFib_Volume_Confluence_v1.ex4`) | 47 |
| `LPH_Auto_TrendFib_Volume_Confluence_v1.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | 1.00 | Yes (`LPH_Auto_TrendFib_Volume_Confluence_v1.ex5`) | 46 |

## MT4 vs MT5 Parity Notes

- Implementation / parity difference: MT4 `LPH_Auto_TrendFib_Volume_Confluence_v1.mq4` (898 lines, 47 inputs) vs MT5 `LPH_Auto_TrendFib_Volume_Confluence_v1.mq5` (52 lines, 46 inputs).
- Simplified MT5 port detected: MT5 `LPH_Auto_TrendFib_Volume_Confluence_v1.mq5` omits MT4 input(s): ShowMinorFibLevels.

## Verified Configuration Settings & Inputs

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

## Included `.set` Presets & Configuration Examples

- **`auto trendfib_volume fx.set`** (53 parameters): `Section_Analysis=----- ANALYSIS SETTINGS -----`, `AnalysisTimeframe=0`, `LookbackBars=500`, `PivotStrength=7`, `MaxPivotsToScan=20`, `ATRPeriod=14`
- **`auto trendfib_volume gold silver.set`** (53 parameters): `Section_Analysis=----- ANALYSIS SETTINGS -----`, `AnalysisTimeframe=0`, `LookbackBars=600`, `PivotStrength=9`, `MaxPivotsToScan=16`, `ATRPeriod=14`
- **`auto trendfib_volume gold.set`** (53 parameters): `Section_Analysis=----- ANALYSIS SETTINGS -----`, `AnalysisTimeframe=0`, `LookbackBars=600`, `PivotStrength=9`, `MaxPivotsToScan=16`, `ATRPeriod=14`
- **`auto trendfib_volume index.set`** (53 parameters): `Section_Analysis=----- ANALYSIS SETTINGS -----`, `AnalysisTimeframe=0`, `LookbackBars=450`, `PivotStrength=9`, `MaxPivotsToScan=16`, `ATRPeriod=14`

## Best Practices & Workflow Tips

- Use the asset-class preset table: FX Majors (PivotStrength 4–5, TouchToleranceATR 0.15–0.20); Metals XAU/XAG (PivotStrength 6–7, TouchToleranceATR 0.22–0.26, VolumeConfirmMultiplier 1.5–1.8); Indices (PivotStrength 6–8).
- Enable alerts only on H1/H4 to avoid noisy M5 intraday confluence popups.
- On MT4, load one of the 4 included .set presets directly from MQL4/Presets/.

## Honest Caveats & Risk Reminders

- PLATFORM PARITY NOTE: The MT4 build (29,905 B) contains the full multi-pivot touch counter, ShowMinorFibLevels toggle, conditional UseVolumeConfirmation scoring, and DrawZone startTime logic. The native MT5 build (5,958 B) is a simplified lightweight visual port omitting minor Fib toggles and multi-pivot scoring.
- Pure chart indicator — places zero orders.
- Review `[Universal MT4 & MT5 Installation Guide](../guides/UNIVERSAL_MT4_MT5_INSTALLATION_GUIDE.md)` for full MetaTrader folder, WebRequest, and preset loading instructions.
