# LPH MT5 Analysis & Risk Utilities (EAs)

> **Native MT5 Expert-Format Risk Dashboards, OrderBook API EA, MacroBridge & Trade Manager**
> Version: `v2.0.0 (Clean MT5)` | Platform: `MT5` | Archive Size: `ZIP • 578 KB` | Updated: `Nov 2026`

## Overview & Purpose

Compiled MT5 Expert-format toolkit combining read-only analytics/risk EAs (Pain Risk Dashboard v4.4, Gold Retrace v2.50, Extension Probability Map, PAXG Cluster Mode OrderBook, MacroBridge) with manual trade/pending helpers (TradeManager Panel, Weekend Open Pending).

- **Target Users:** MetaTrader 5 traders running native 64-bit account-risk triage dashboards, Binance PAXG live walls, or trade management panels.
- **Primary Markets:** Account-wide multi-symbol monitoring, XAUUSD, PAXGUSDT, FX
- **Recommended Timeframes:** H1 / H4 / D1 depending on module
- **Execution Safety Classification:** **Active Order Execution Utility / Hedge EA** (Verify in Strategy Tester & Demo before live use)
- **MetaTrader Install Destinations:** `MQL5/Experts/`
- **Required WebRequest Whitelist URLs:** `https://api.binance.com`
- **Required Include Headers (`Include/`):** `LPH_MacroTechnical_Core.mqh`
- **Shared Data Cache (`FILE_COMMON`):** Reads/writes Terminal `Common/Files/` CSV bridge files.

## Verified Visuals & Chart Examples

![LPH Open Positions Pain Risk Dashboard fullscreen layout showing per-ticket pain scores and symbol exposure triage.](../../assets/screenshots/lph-mt5-tools/pain_risk_dashboard_fullscreen.jpg)
*LPH Open Positions Pain Risk Dashboard fullscreen layout showing per-ticket pain scores and symbol exposure triage.*

![Tradability state filter companion output (`ORDERLY / CAUTION / CHAOTIC`) paired with MT5 account risk workflow.](../../assets/screenshots/lph-mt5-tools/manual_tradability_usdchf.png)
*Tradability state filter companion output (`ORDERLY / CAUTION / CHAOTIC`) paired with MT5 account risk workflow.*

## How It Works

- Cleanly strips accidental `.ex4` binary that slipped into the earlier MT5 EA zip.
- Adds compiled `.ex5` binaries for `LPH_TradeManager_Panel` and `LPH_Dynamic_PL_Audit_Patch 1.2`, plus upgrades `LPH_GoldRetrace_Context_MT5` to v2.50.
- Omits broken/uncompilable `LPH_Hedge_Recovery_Planner_v2_1_MT5.mq5` (19 MetaEditor5 errors) until fixed.

## Included Modules & Compiled Components

| Component File | Platform | Role / Classification | Version | Compiled Binary Included | Inputs Count |
| :--- | :--- | :--- | :--- | :---: | :---: |
| `LPH_Dynamic_PL_Audit_Patch 1.2.mq5` | MT5 | Read-Only Expert Advisor Dashboard — Places NO Orders | 2.11 | Yes (`LPH_Dynamic_PL_Audit_Patch 1.2.ex5`) | 14 |
| `LPH_ExtensionProbabilityMap_EA.mq5` | MT5 | Read-Only Expert Advisor Dashboard — Places NO Orders | 1.20 | Yes (`LPH_ExtensionProbabilityMap_EA.ex5`) | 16 |
| `LPH_GoldRetrace_Context_MT5.mq5` | MT5 | Read-Only Expert Advisor Dashboard — Places NO Orders | 2.50 | Yes (`LPH_GoldRetrace_Context_MT5.ex5`) | 41 |
| `LPH_MacroBridge_EA.mq5` | MT5 | Expert Advisor Utility — Places NO Orders | 1.00 | Yes (`LPH_MacroBridge_EA.ex5`) | 10 |
| `LPH_Open_Position_Pain_Risk_Dashboard_v4_4_ADAPTIVE.mq5` | MT5 | Read-Only Expert Advisor Dashboard — Places NO Orders | unspecified | Yes (`LPH_Open_Position_Pain_Risk_Dashboard_v4_4_ADAPTIVE.ex5`) | 74 |
| `LPH_TradeManager_Panel.mq5` | MT5 | Expert Advisor (Active Order / Trade Protection Utility) | 1.10 | Yes (`LPH_TradeManager_Panel.ex5`) | 14 |
| `LPH_Weekend_Open_Pending.mq5` | MT5 | Expert Advisor (Active Order / Trade Protection Utility) | 1.00 | Yes (`LPH_Weekend_Open_Pending.ex5`) | 24 |
| `PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE.mq5` | MT5 | Read-Only Expert Advisor Dashboard — Places NO Orders | 1.05 | Yes (`PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE.ex5`) | 41 |
| `PAXG_Dashboard.mq5` | MT5 | Expert Advisor Utility — Places NO Orders | unspecified | Yes (`PAXG_Dashboard.ex5`) | 5 |

## Verified Configuration Settings & Inputs

### `LPH_Dynamic_PL_Audit_Patch 1.2.mq5` (MT5 — 14 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| Input Parameters | `AtrPeriod` | `int` | `14` | — |
| Input Parameters | `AtrMultiplier` | `double` | `0.15` | — |
| Input Parameters | `AuditTimeframe` | `ENUM_TIMEFRAMES` | `PERIOD_CURRENT` | — |
| Input Parameters | `MinimumCashTolerance` | `double` | `0.02` | — |
| Input Parameters | `SystemToleranceFactor` | `double` | `1.00` | — |
| Input Parameters | `IncludeSwapCommission` | `bool` | `true` | — |
| Input Parameters | `MaxRowsOnChart` | `int` | `30` | — |
| Input Parameters | `EnableTimerRefresh` | `bool` | `true` | — |
| Input Parameters | `TimerRefreshSeconds` | `int` | `2` | — |
| Input Parameters | `ClearCommentOnRemove` | `bool` | `true` | — |
| Input Parameters | `UseAtrTolerance` | `bool` | `false` | — |
| Input Parameters | `RateDriftPercent` | `double` | `0.20` | — |
| Input Parameters | `MaxCommissionPerLot` | `double` | `8.0` | — |
| Input Parameters | `MaxSwapPerLotPerDay` | `double` | `25.0` | — |

### `LPH_ExtensionProbabilityMap_EA.mq5` (MT5 — 16 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| General Settings | `InpATRPeriod` | `int` | `14` | D1 ATR period |
| General Settings | `InpMinMoveATR` | `double` | `1.00` | event: /close-close[prev]/ >= this * ATR |
| General Settings | `InpMinRangeATR` | `double` | `1.50` | event: daily range >= this * ATR (big candle) |
| General Settings | `InpMaxFwdDays` | `int` | `5` | forward window (days) for extension stats |
| General Settings | `InpMinEvents` | `int` | `20` | minimum events per bucket for a valid % (else '--') |
| General Settings | `InpVolMA_Period` | `int` | `20` | D1 Volume MA Period |
| General Settings | `InpHighVolRatio` | `double` | `1.25` | High Volume Threshold (e.g. 1.25x of 20-day Avg) |
| General Settings | `InpShowPanel` | `bool` | `true` | show HUD panel on chart |
| General Settings | `InpSimpleMode` | `bool` | `true` | trader view: big verdict + key numbers (false = full grid) |
| General Settings | `InpEvalBar` | `ENUM_EVAL_BAR` | `EVAL_AUTO_SWITCH` | Evaluation Context (Today / Yesterday / Auto) |
| General Settings | `InpPanelCorner` | `ENUM_BASE_CORNER` | `CORNER_LEFT_UPPER` | — |
| General Settings | `InpPanelX` | `int` | `15` | — |
| General Settings | `InpPanelY` | `int` | `30` | — |
| General Settings | `InpWriteReport` | `bool` | `true` | write the Markdown report |
| General Settings | `InpReportFolder` | `string` | `"Research"` | subfolder under MQL5\Files |
| General Settings | `InpWriteEventLog` | `bool` | `true` | include per-event log in the report |

### `LPH_GoldRetrace_Context_MT5.mq5` (MT5 — 41 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| Inputs | `InpSymbol` | `string` | `""` | blank = chart symbol |
| Inputs | `InpATRPeriod` | `int` | `14` | — |
| Inputs | `InpPriorRunBars` | `int` | `20` | — |
| Inputs | `InpMinRunUpPct` | `double` | `5.0` | — |
| Inputs | `InpMinBodyATR` | `double` | `0.40` | — |
| Inputs | `InpModerateMaxATR` | `double` | `1.00` | — |
| Inputs | `InpMediumMaxATR` | `double` | `2.00` | — |
| Inputs | `InpForward3Days` | `int` | `3` | — |
| Inputs | `InpForward5Days` | `int` | `5` | — |
| Inputs | `InpMaxHistoryBars` | `int` | `20000` | scan cap; 0 = all available |
| Inputs | `InpMinBucketEvents` | `int` | `30` | fallback to ALL below this N |
| Inputs | `InpModernStartYear` | `int` | `2020` | modern Gold era |
| Inputs | `InpRecentStartYear` | `int` | `2022` | recent Gold era |
| Inputs | `InpRegimeEMAPeriod` | `int` | `50` | D1 structural trend classifier |
| Inputs | `InpRegimeSlopeBars` | `int` | `20` | EMA slope lookback in D1 bars |
| Inputs | `InpRegimeHalfLifeYears` | `double` | `4.0` | recency half-life for event weighting |
| Inputs | `InpSameRegimeBoost` | `double` | `1.50` | extra weight for same structural regime |
| Inputs | `InpMinWeightedEffectiveN` | `double` | `20.0` | weighted historical read falls back below this N |
| Inputs | `InpUseRegimeWeightedAction` | `bool` | `true` | retain legacy input; selects historical P5 display |
| Inputs | `InpRecoveryUsesClose` | `bool` | `true` | closed reclaim, not intraday high |
| Inputs | `InpUseVolumeContext` | `bool` | `true` | — |
| Inputs | `InpVolMAPeriod` | `int` | `20` | — |
| Inputs | `InpHighVolRatio` | `double` | `1.25` | initial estimate from canonical suite |
| Inputs | `InpMinVolumeEvents` | `int` | `30` | fallback to body bucket below this N |
| Inputs | `InpUseDecay` | `bool` | `true` | — |
| Inputs | `InpDecayStepATR` | `double` | `0.25` | P(next +0.25 ATR / already reached X) |
| Inputs | `InpDecayMaxATR` | `double` | `2.00` | — |
| Inputs | `InpDecayStrongPct` | `double` | `60.0` | legacy input retained; no action classification |
| Inputs | `InpDecayWeakPct` | `double` | `45.0` | legacy input retained; no action classification |
| Inputs | `InpActiveWindowDays` | `int` | `5` | — |
| ... | *+11 additional visual/alert inputs in source* | — | — | See `.mq4`/`.mq5` or `.evidence.json` |

### `LPH_MacroBridge_EA.mq5` (MT5 — 10 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| General Settings | `MacroAPIUrl` | `string` | `""` | Full URL, e.g. https://host/api/mt5/macro-heatmap |
| General Settings | `ReadOnlyAPIToken` | `string` | `""` | Optional read-only token (never logged) |
| General Settings | `FetchIntervalSeconds` | `int` | `120` | Normal poll interval |
| General Settings | `RequestTimeoutMilliseconds` | `int` | `5000` | WebRequest timeout |
| General Settings | `StaleWarningHours` | `int` | `12` | AGING threshold (panel) |
| General Settings | `DisableSignalsAfterHours` | `int` | `36` | STALE threshold (panel) |
| General Settings | `MaxResponseBytes` | `int` | `262144` | Reject oversized responses |
| General Settings | `MaxBackoffSeconds` | `int` | `900` | Cap for retry backoff |
| General Settings | `EnableBridgeLogging` | `bool` | `true` | Print status transitions to Experts log |
| General Settings | `ShowBridgePanel` | `bool` | `true` | Draw a small status panel / Comment |

*Full input tables for all 9 modules are stored in `docs/generated/lph-mt5-tools.evidence.json`.*

## Included `.set` Presets & Configuration Examples

- **`LPH_MacroBridge_Default.set`** (10 parameters): `MacroAPIUrl=https://limitless-ph-heatmap.onrender.com/api/mt4/macro-heatmap`, `ReadOnlyAPIToken=`, `FetchIntervalSeconds=120`, `RequestTimeoutMilliseconds=5000`, `StaleWarningHours=12`, `DisableSignalsAfterHours=36`
- **`LPH_v4_4_FX_Majors.set`** (79 parameters): `Section_Display=----- DISPLAY -----`, `Show_Dashboard=1`, `RefreshSeconds=5`, `FullscreenDashboard=1`, `CleanBlankChartMode=1`, `AutoScaleInterface=1`
- **`LPH_v4_4_XAUUSD_Gold.set`** (79 parameters): `Section_Display=----- DISPLAY -----`, `Show_Dashboard=1`, `RefreshSeconds=3`, `FullscreenDashboard=1`, `CleanBlankChartMode=1`, `AutoScaleInterface=1`
- **`PAXG-Binance orderbook price walls.set`** (42 parameters): `ApiBaseUrl=https://api.binance.com`, `BinanceSymbol=PAXGUSDT`, `DepthLimit=2000`, `RefreshSeconds=20`, `RequestTimeoutMs=5000`, `ShowPanel=true`

## Best Practices & Workflow Tips

- Install everything inside `MT5/Experts/` into `MQL5/Experts/`, and copy `MT5/Include/*.mqh` into `MQL5/Include/`.
- Check each EA's banner before enabling Algo Trading: Pain Dashboard, GoldRetrace, ExtensionMap, MacroBridge, and PAXG OrderBook EA place ZERO orders even though they run in Experts.
- Enable WebRequest URLs before launching PAXG Cluster Mode or MacroBridge.

## Honest Caveats & Risk Reminders

- Clean `.ex5` compilation verified across every shipped `.mq5` file in this bundle.
- Distinguish read-only dashboards from optional active execution tools (`LPH_TradeManager_Panel`, `LPH_Weekend_Open_Pending`) before clicking Algo Trading.
- Review `[Universal MT4 & MT5 Installation Guide](../guides/UNIVERSAL_MT4_MT5_INSTALLATION_GUIDE.md)` for full MetaTrader folder, WebRequest, and preset loading instructions.
