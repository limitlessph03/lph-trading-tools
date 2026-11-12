# Limitless PH Tutorial Source: LPH Computational Hedge Guard (v1.00.2 RC)

## 1. Quick Identity Card (What You Are Installing)
- **Tool Name:** LPH Computational Hedge Guard (v1.00.2 RC)
- **Role:** Active Multi-Layer Automated Margin Survival, Drawdown & Computational Hedge Protection EA
- **Version & Platforms:** `v1.00.2 RC` (`MT4 / MT5`)
- **Download Package:** `https://raw.githubusercontent.com/limitlessph03/lph-trading-tools/main/files/LPH%20Computational%20hedge.zip` (`ZIP • 20.8 MB`)
- **Supported Markets:** Symbol attached (primarily XAUUSD / FX pairs) — inspect symbol exposure caps carefully
- **Recommended Timeframes:** H4 / H1 chart attachment (continuous tick/timer risk monitoring)
- **Safety & Execution Classification:** ACTIVE ORDER / HEDGE EXECUTION EA -- verify in Strategy Tester & Demo before enabling AutoTrading on live funds.
- **Required MetaTrader Folder(s):** `MQL4/Experts/, MQL5/Experts/`

## 2. Beginner Concept: Why Traders Use This Tool
An active risk-defense Expert Advisor (Release Candidate) that monitors floating exposure, margin utilization, and structural trend breakdown to execute staged defensive hedges rather than letting runaway drawdown blow the account.

**Who should use it:** Experienced traders/account managers needing mechanical margin-survival protection (test on Demo first).

### Core Engine Capabilities (Verified in Source Code)
- Implements multi-stage hedge activation with hysteresis & Stage 2 latches plus max gross exposure and emergency safety caps.
- Tracks margin level, floating drawdown percentage, net lot exposure, and core vs hedge leg ratios.
- Unlike LPH's read-only dashboards, THIS EA DOES execute/manage hedge orders when armed and safety gates trigger.

## 3. Visual Chart Walkthrough (What Appears on Screen)
### Screen 1: `hedge_guard_hero_banner.png`
- **Visual Focus:** LPH Computational Hedge Guard architecture overview banner illustrating exposure monitoring, margin survival, and active safety gates.
- **Image Reference (included in PDF & screenshots folder):** `screenshots/hedge_guard_hero_banner.png`

## 4. Exact Beginner Installation Steps (MT4 & MT5)
1. Download and extract the ZIP archive on your PC (do not run files from inside a ZIP preview).
2. Open MetaTrader 4 or MetaTrader 5 and click File -> Open Data Folder.
3. Open your target `MQL4/` or `MQL5/` subfolder inside the opened Data Folder.
4. Copy the compiled (`.ex4`/`.ex5`) and source (`.mq4`/`.mq5`) files into the exact destination(s): `MQL4/Experts/, MQL5/Experts/`.
Finally, right-click Navigator -> Refresh (or restart MetaTrader) and drag the tool onto a chart.

## 6. Key Configuration Parameters & Verified Preset Examples
### Configuration Inputs for `LPH_ComputationalHedgeGuard_MT4_v1_00_2_RC.mq4` (MT4)
Role: Expert Advisor (Active Order / Trade Protection Utility) | Total configurable inputs: 13

- `InpManagedSymbol` (`string` = `""`) -- Blank = chart symbol
- `InpCoreScope` (`ENUM_CORE_SCOPE` = `CORE_ALL_EXCEPT_SELF`)
- `InpCoreMagic` (`int` = `0`)
- `InpHedgeMagic` (`int` = `26091701`)
- `InpHedgeMode` (`ENUM_HEDGE_MODE` = `HEDGE_MODE_NEUTRAL`)
- `InpEnableAutoTrading` (`bool` = `false`) -- Recommended default: advisory only
- `InpHighVolatilityMode` (`bool` = `false`) -- Set true manually for FOMC/CPI/NFP
- `InpMaxHedgeLots` (`double` = `0.00`) -- 0.00 = uncapped
- `InpInvalidationTimeframe` (`ENUM_TIMEFRAMES` = `PERIOD_CURRENT`) -- Explicitly select H1/H4/D1 in Leaning mode
- `InpRequireTDIConfirm` (`bool` = `false`) -- Stub until TDI file/buffer is supplied
- `InpDashboardCorner` (`ENUM_BASE_CORNER` = `CORNER_LEFT_UPPER`)
- `InpDashboardX` (`int` = `8`)
- `InpDashboardY` (`int` = `24`)

### Configuration Inputs for `LPH_ComputationalHedgeGuard_MT5_v1_00_2_RC.mq5` (MT5)
Role: Expert Advisor (Active Order / Trade Protection Utility) | Total configurable inputs: 13

- `InpManagedSymbol` (`string` = `""`) -- Blank = chart symbol
- `InpCoreScope` (`ENUM_CORE_SCOPE` = `CORE_ALL_EXCEPT_SELF`)
- `InpCoreMagic` (`long` = `0`)
- `InpHedgeMagic` (`long` = `26091701`)
- `InpHedgeMode` (`ENUM_HEDGE_MODE` = `HEDGE_MODE_NEUTRAL`)
- `InpEnableAutoTrading` (`bool` = `false`) -- Recommended default: advisory only
- `InpHighVolatilityMode` (`bool` = `false`) -- Set true manually for FOMC/CPI/NFP
- `InpMaxHedgeLots` (`double` = `0.00`) -- 0.00 = uncapped (current behavior)
- `InpInvalidationTimeframe` (`ENUM_TIMEFRAMES` = `PERIOD_CURRENT`) -- REQUIRED: explicitly select H1/H4/D1 per scoped branch
- `InpRequireTDIConfirm` (`bool` = `false`) -- TODO: wire only after indicator file/buffer is supplied
- `InpDashboardCorner` (`ENUM_BASE_CORNER` = `CORNER_LEFT_UPPER`)
- `InpDashboardX` (`int` = `8`)
- `InpDashboardY` (`int` = `24`)

## 7. Best Practices & Common Beginner Mistakes to Avoid
- READ the included 'READ ME - computational hedge.pdf' completely before attaching to any live account.
- Validate all lot scaling, max gross cap, and emergency buffer inputs in Strategy Tester and on a Demo account first.
- Do not stack multiple conflicting trade/hedge EAs on the same Magic Number or symbol without explicit isolation.
- **Honest Note:** RELEASE CANDIDATE (v1.00.2 RC): Active order execution EA — verify on Demo first. Per internal audit notes (HedgeGuard-Safety-Report), check `TDIConfirmsAgainstCore` gate configuration carefully before unattended live deployment.
- **Honest Note:** Includes compiled binaries for BOTH MT4 (`.ex4` added in this update) and MT5 (`.ex5`), plus PDF safety guide and visual overview banner.
- Never confuse analytical probabilities, zones, or orderbook walls with automatic buy/sell signals or profit guarantees.
