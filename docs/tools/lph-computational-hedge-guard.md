# LPH Computational Hedge Guard (v1.00.2 RC)

> **Active Multi-Layer Automated Margin Survival, Drawdown & Computational Hedge Protection EA**
> Version: `v1.00.2 RC` | Platform: `MT4 / MT5` | Archive Size: `ZIP • 20.8 MB` | Updated: `Nov 2026`

## Overview & Purpose

An active risk-defense Expert Advisor (Release Candidate) that monitors floating exposure, margin utilization, and structural trend breakdown to execute staged defensive hedges rather than letting runaway drawdown blow the account.

- **Target Users:** Experienced traders/account managers needing mechanical margin-survival protection (test on Demo first).
- **Primary Markets:** Symbol attached (primarily XAUUSD / FX pairs) — inspect symbol exposure caps carefully
- **Recommended Timeframes:** H4 / H1 chart attachment (continuous tick/timer risk monitoring)
- **Execution Safety Classification:** **Active Order Execution Utility / Hedge EA** (Verify in Strategy Tester & Demo before live use)
- **MetaTrader Install Destinations:** `MQL4/Experts/, MQL5/Experts/`

## Verified Visuals & Chart Examples

![LPH Computational Hedge Guard architecture overview banner illustrating exposure monitoring, margin survival, and active safety gates.](../../assets/screenshots/lph-computational-hedge-guard/hedge_guard_hero_banner.png)
*LPH Computational Hedge Guard architecture overview banner illustrating exposure monitoring, margin survival, and active safety gates.*

## How It Works

- Implements multi-stage hedge activation with hysteresis & Stage 2 latches plus max gross exposure and emergency safety caps.
- Tracks margin level, floating drawdown percentage, net lot exposure, and core vs hedge leg ratios.
- Unlike LPH's read-only dashboards, THIS EA DOES execute/manage hedge orders when armed and safety gates trigger.

## Included Modules & Compiled Components

| Component File | Platform | Role / Classification | Version | Compiled Binary Included | Inputs Count |
| :--- | :--- | :--- | :--- | :---: | :---: |
| `LPH_ComputationalHedgeGuard_MT4_v1_00_2_RC.mq4` | MT4 | Expert Advisor (Active Order / Trade Protection Utility) | 1.002 | Yes (`LPH_ComputationalHedgeGuard_MT4_v1_00_2_RC.ex4`) | 13 |
| `LPH_ComputationalHedgeGuard_MT5_v1_00_2_RC.mq5` | MT5 | Expert Advisor (Active Order / Trade Protection Utility) | 1.002 | Yes (`LPH_ComputationalHedgeGuard_MT5_v1_00_2_RC.ex5`) | 13 |

## Verified Configuration Settings & Inputs

### `LPH_ComputationalHedgeGuard_MT4_v1_00_2_RC.mq4` (MT4 — 13 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| Operational Inputs | `InpManagedSymbol` | `string` | `""` | Blank = chart symbol |
| Operational Inputs | `InpCoreScope` | `ENUM_CORE_SCOPE` | `CORE_ALL_EXCEPT_SELF` | — |
| Operational Inputs | `InpCoreMagic` | `int` | `0` | — |
| Operational Inputs | `InpHedgeMagic` | `int` | `26091701` | — |
| Operational Inputs | `InpHedgeMode` | `ENUM_HEDGE_MODE` | `HEDGE_MODE_NEUTRAL` | — |
| Operational Inputs | `InpEnableAutoTrading` | `bool` | `false` | Recommended default: advisory only |
| Operational Inputs | `InpHighVolatilityMode` | `bool` | `false` | Set true manually for FOMC/CPI/NFP |
| Operational Inputs | `InpMaxHedgeLots` | `double` | `0.00` | 0.00 = uncapped |
| Operational Inputs | `InpInvalidationTimeframe` | `ENUM_TIMEFRAMES` | `PERIOD_CURRENT` | Explicitly select H1/H4/D1 in Leaning mode |
| Operational Inputs | `InpRequireTDIConfirm` | `bool` | `false` | Stub until TDI file/buffer is supplied |
| Operational Inputs | `InpDashboardCorner` | `ENUM_BASE_CORNER` | `CORNER_LEFT_UPPER` | — |
| Operational Inputs | `InpDashboardX` | `int` | `8` | — |
| Operational Inputs | `InpDashboardY` | `int` | `24` | — |

### `LPH_ComputationalHedgeGuard_MT5_v1_00_2_RC.mq5` (MT5 — 13 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| Operational Inputs | `InpManagedSymbol` | `string` | `""` | Blank = chart symbol |
| Operational Inputs | `InpCoreScope` | `ENUM_CORE_SCOPE` | `CORE_ALL_EXCEPT_SELF` | — |
| Operational Inputs | `InpCoreMagic` | `long` | `0` | — |
| Operational Inputs | `InpHedgeMagic` | `long` | `26091701` | — |
| Operational Inputs | `InpHedgeMode` | `ENUM_HEDGE_MODE` | `HEDGE_MODE_NEUTRAL` | — |
| Operational Inputs | `InpEnableAutoTrading` | `bool` | `false` | Recommended default: advisory only |
| Operational Inputs | `InpHighVolatilityMode` | `bool` | `false` | Set true manually for FOMC/CPI/NFP |
| Operational Inputs | `InpMaxHedgeLots` | `double` | `0.00` | 0.00 = uncapped (current behavior) |
| Operational Inputs | `InpInvalidationTimeframe` | `ENUM_TIMEFRAMES` | `PERIOD_CURRENT` | REQUIRED: explicitly select H1/H4/D1 per scoped branch |
| Operational Inputs | `InpRequireTDIConfirm` | `bool` | `false` | TODO: wire only after indicator file/buffer is supplied |
| Operational Inputs | `InpDashboardCorner` | `ENUM_BASE_CORNER` | `CORNER_LEFT_UPPER` | — |
| Operational Inputs | `InpDashboardX` | `int` | `8` | — |
| Operational Inputs | `InpDashboardY` | `int` | `24` | — |

## Best Practices & Workflow Tips

- READ the included 'READ ME - computational hedge.pdf' completely before attaching to any live account.
- Validate all lot scaling, max gross cap, and emergency buffer inputs in Strategy Tester and on a Demo account first.
- Do not stack multiple conflicting trade/hedge EAs on the same Magic Number or symbol without explicit isolation.

## Honest Caveats & Risk Reminders

- RELEASE CANDIDATE (v1.00.2 RC): Active order execution EA — verify on Demo first. Per internal audit notes (HedgeGuard-Safety-Report), check `TDIConfirmsAgainstCore` gate configuration carefully before unattended live deployment.
- Includes compiled binaries for BOTH MT4 (`.ex4` added in this update) and MT5 (`.ex5`), plus PDF safety guide and visual overview banner.
- Review `[Universal MT4 & MT5 Installation Guide](../guides/UNIVERSAL_MT4_MT5_INSTALLATION_GUIDE.md)` for full MetaTrader folder, WebRequest, and preset loading instructions.
