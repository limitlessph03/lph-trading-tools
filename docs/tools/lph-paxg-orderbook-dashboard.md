# LPH PAXG OrderBook & Price Walls Dashboard

> **Live Binance PAXG/USDT Order Book Imbalance, Bid/Ask Liquidity Walls & Gold Proxy Terminal**
> Version: `v1.05 Cluster / Fixed Walls` | Platform: `MT4 / MT5` | Archive Size: `ZIP • 241 KB` | Updated: `Nov 2026`

## Overview & Purpose

Streams Binance PAXGUSDT depth-of-market liquidity (top 1,000–2,000 levels) directly onto your MetaTrader Gold chart to visualize Bid vs Ask volume delta, largest Bid/Ask walls, and weekend Gold proxy liquidity.

- **Target Users:** XAUUSD traders seeking real exchange orderbook bid/ask walls and weekend liquidity visibility.
- **Primary Markets:** XAUUSD (Gold CFDs), PAXGUSDT (Binance spot orderbook proxy)
- **Recommended Timeframes:** M15, H1, H4, D1 (real-time depth updates independent of chart timeframe)
- **Execution Safety Classification:** **Non-Trading Decision Support** (Zero `OrderSend`/`CTrade` execution calls verified in source)
- **MetaTrader Install Destinations:** `MQL4/Experts/, MQL4/Indicators/, MQL5/Experts/, MQL5/Indicators/`
- **Required WebRequest Whitelist URLs:** `https://api.binance.com`
- **Shared Data Cache (`FILE_COMMON`):** Reads/writes Terminal `Common/Files/` CSV bridge files.

## Verified Visuals & Chart Examples

![PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE running on XAUUSDzero H1 displaying Bid/Ask volume delta, Liquidity Bias: BULLISH, and mapped Bid/Ask walls.](../../assets/screenshots/lph-paxg-orderbook-dashboard/paxg_binance_orderbook_xauusd_h1.png)
*PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE running on XAUUSDzero H1 displaying Bid/Ask volume delta, Liquidity Bias: BULLISH, and mapped Bid/Ask walls.*

![Detailed view of BINANCE PAXG ORDER BOOK panel highlighting Largest Ask wall (4223.66) against chart structure.](../../assets/screenshots/lph-paxg-orderbook-dashboard/paxg_orderbook_price_walls.jpg)
*Detailed view of BINANCE PAXG ORDER BOOK panel highlighting Largest Ask wall (4223.66) against chart structure.*

## How It Works

- Ships in two complementary modes: PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE (EA that calls Binance REST API via MT4/MT5 WebRequest and draws Clustered Liquidity Bias & Largest Bid/Ask Walls) and LPH_PAXG_OrderBook_Dashboard_PRICE_WALLS_FIXED (Indicator reading local FILE_COMMON/paxg_data.csv).
- Computes live Bid Volume, Ask Volume, Delta, Largest Bid Wall, Largest Ask Wall, #2 walls, and BULLISH/BEARISH Liquidity Bias.
- Places zero orders — pure liquidity visualization overlay.

## Included Modules & Compiled Components

| Component File | Platform | Role / Classification | Version | Compiled Binary Included | Inputs Count |
| :--- | :--- | :--- | :--- | :---: | :---: |
| `LPH_PAXG_OrderBook_Dashboard_PRICE_WALLS_FIXED.mq4` | MT4 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_PAXG_OrderBook_Dashboard_PRICE_WALLS_FIXED.ex4`) | 16 |
| `LPH_PAXG_OrderBook_Dashboard_PRICE_WALLS_FIXED.mq5` | MT5 | Custom Chart / Separate-Window Indicator (Non-Trading) | unspecified | Yes (`LPH_PAXG_OrderBook_Dashboard_PRICE_WALLS_FIXED.ex5`) | 16 |
| `PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE.mq4` | MT4 | Read-Only Expert Advisor Dashboard — Places NO Orders | 1.05 | Yes (`PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE.ex4`) | 41 |
| `PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE.mq5` | MT5 | Read-Only Expert Advisor Dashboard — Places NO Orders | 1.05 | Yes (`PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE.ex5`) | 41 |
| `PAXG_Dashboard.mq4` | MT4 | Expert Advisor Utility — Places NO Orders | unspecified | Yes (`PAXG_Dashboard.ex4`) | 5 |
| `PAXG_Dashboard.mq5` | MT5 | Expert Advisor Utility — Places NO Orders | unspecified | Yes (`PAXG_Dashboard.ex5`) | 5 |

## MT4 vs MT5 Parity Notes

- MT4 components: LPH_PAXG_OrderBook_Dashboard_PRICE_WALLS_FIXED.mq4 (unspecified), PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE.mq4 (1.05), PAXG_Dashboard.mq4 (unspecified); MT5 components: LPH_PAXG_OrderBook_Dashboard_PRICE_WALLS_FIXED.mq5 (unspecified), PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE.mq5 (1.05), PAXG_Dashboard.mq5 (unspecified).

## Verified Configuration Settings & Inputs

### `LPH_PAXG_OrderBook_Dashboard_PRICE_WALLS_FIXED.mq4` (MT4 — 16 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| General Settings | `RefreshSeconds` | `int` | `5` | — |
| General Settings | `PanelX` | `int` | `20` | — |
| General Settings | `PanelY` | `int` | `20` | — |
| General Settings | `PanelWidth` | `int` | `320` | — |
| General Settings | `PanelHeight` | `int` | `250` | — |
| General Settings | `FontName` | `string` | `"Arial"` | — |
| General Settings | `TitleSize` | `int` | `12` | — |
| General Settings | `TextSize` | `int` | `11` | — |
| Price Wall Display | `Show_Wall_Price_Levels` | `bool` | `true` | Draw largest bid/ask walls on chart price levels |
| Price Wall Display | `Wall_Line_Bars_Left` | `int` | `35` | How far left the wall line starts |
| Price Wall Display | `Wall_Label_Bars_Right` | `int` | `8` | Label placement into right-side chart shift |
| Price Wall Display | `Wall_Max_Line_Width` | `int` | `4` | Wall line gets thicker when wall volume is larger |
| Price Wall Display | `Wall_Label_Font_Size` | `int` | `9` | — |
| Price Wall Display | `Show_OffChart_Warning` | `bool` | `true` | Warn if PAXG/XAU levels are outside current chart scale |
| Price Wall Display | `Auto_Enable_Chart_Shift` | `bool` | `true` | Makes right-side price labels visible |
| Price Wall Display | `Chart_Shift_Size_Percent` | `int` | `25` | — |

### `LPH_PAXG_OrderBook_Dashboard_PRICE_WALLS_FIXED.mq5` (MT5 — 16 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| General Settings | `RefreshSeconds` | `int` | `5` | — |
| General Settings | `PanelX` | `int` | `20` | — |
| General Settings | `PanelY` | `int` | `20` | — |
| General Settings | `PanelWidth` | `int` | `320` | — |
| General Settings | `PanelHeight` | `int` | `250` | — |
| General Settings | `FontName` | `string` | `"Arial"` | — |
| General Settings | `TitleSize` | `int` | `12` | — |
| General Settings | `TextSize` | `int` | `11` | — |
| Price Wall Display | `Show_Wall_Price_Levels` | `bool` | `true` | Draw largest bid/ask walls on chart price levels |
| Price Wall Display | `Wall_Line_Bars_Left` | `int` | `35` | How far left the wall line starts |
| Price Wall Display | `Wall_Label_Bars_Right` | `int` | `8` | Label placement into right-side chart shift |
| Price Wall Display | `Wall_Max_Line_Width` | `int` | `4` | Wall line gets thicker when wall volume is larger |
| Price Wall Display | `Wall_Label_Font_Size` | `int` | `9` | — |
| Price Wall Display | `Show_OffChart_Warning` | `bool` | `true` | Warn if PAXG/XAU levels are outside current chart scale |
| Price Wall Display | `Auto_Enable_Chart_Shift` | `bool` | `true` | Makes right-side price labels visible |
| Price Wall Display | `Chart_Shift_Size_Percent` | `int` | `25` | — |

### `PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE.mq4` (MT4 — 41 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| General Settings | `ApiBaseUrl` | `string` | `"https://api.binance.com"` | alternatives: https://data-api.binance.vision or https://api-gcp.binance.com |
| General Settings | `BinanceSymbol` | `string` | `"PAXGUSDT"` | — |
| General Settings | `DepthLimit` | `int` | `1000` | Binance supported: 5,10,20,50,100,500,1000,5000. Higher = farther walls |
| General Settings | `RefreshSeconds` | `int` | `10` | use slower refresh when DepthLimit is high |
| General Settings | `RequestTimeoutMs` | `int` | `5000` | — |
| General Settings | `ShowPanel` | `bool` | `true` | — |
| General Settings | `PanelX` | `int` | `20` | — |
| General Settings | `PanelY` | `int` | `20` | — |
| General Settings | `PanelWidth` | `int` | `330` | — |
| General Settings | `PanelHeight` | `int` | `245` | — |
| General Settings | `FontName` | `string` | `"Arial"` | — |
| General Settings | `TitleSize` | `int` | `12` | — |
| General Settings | `TextSize` | `int` | `10` | — |
| General Settings | `DrawPriceWalls` | `bool` | `true` | — |
| General Settings | `TopWallsPerSide` | `int` | `3` | draw top N bid and ask walls after filtering |
| General Settings | `DrawLargestOnly` | `bool` | `false` | true = biggest bid + biggest ask only |
| General Settings | `AlwaysDrawLargestBidAsk` | `bool` | `true` | force largest bid and largest ask to show even if % filter would hide one side |
| General Settings | `MinimumWallQuantity` | `double` | `0.0` | 0 = no absolute minimum filter |
| General Settings | `ShowOnlyMajorWalls` | `bool` | `true` | true = hide small orders and show only the biggest walls |
| General Settings | `MinWallPercentOfLargest` | `double` | `40.0` | draw only walls >= this % of the largest qty in the fetched book, except forced largest bid/ask |
| General Settings | `WallLineStartBarsRight` | `int` | `4` | start farther right so candles stay clean |
| General Settings | `WallLineEndBarsRight` | `int` | `22` | — |
| General Settings | `WallLabelBarsRight` | `int` | `24` | — |
| General Settings | `WallLabelFontSize` | `int` | `9` | — |
| General Settings | `ScaleWallLineWidth` | `bool` | `false` | false = all wall lines stay thin |
| General Settings | `WallLineWidth` | `int` | `1` | recommended 1 |
| General Settings | `MaxScaledWallLineWidth` | `int` | `2` | only used if ScaleWallLineWidth=true |
| General Settings | `WallLabelOffsetPoints` | `int` | `55` | label below line by this many points |
| General Settings | `WallLabelStackStepPoints` | `int` | `25` | extra offset for #2/#3 labels |
| Cluster Mode | `UseClusterMode` | `bool` | `true` | combine nearby overlapping walls into one clean label |
| ... | *+11 additional visual/alert inputs in source* | — | — | See `.mq4`/`.mq5` or `.evidence.json` |

### `PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE.mq5` (MT5 — 41 inputs)

| Section | Input Parameter | Type | Default Value | Source Note |
| :--- | :--- | :--- | :--- | :--- |
| General Settings | `ApiBaseUrl` | `string` | `"https://api.binance.com"` | alternatives: https://data-api.binance.vision or https://api-gcp.binance.com |
| General Settings | `BinanceSymbol` | `string` | `"PAXGUSDT"` | — |
| General Settings | `DepthLimit` | `int` | `1000` | Binance supported: 5,10,20,50,100,500,1000,5000. Higher = farther walls |
| General Settings | `RefreshSeconds` | `int` | `10` | use slower refresh when DepthLimit is high |
| General Settings | `RequestTimeoutMs` | `int` | `5000` | — |
| General Settings | `ShowPanel` | `bool` | `true` | — |
| General Settings | `PanelX` | `int` | `20` | — |
| General Settings | `PanelY` | `int` | `20` | — |
| General Settings | `PanelWidth` | `int` | `330` | — |
| General Settings | `PanelHeight` | `int` | `245` | — |
| General Settings | `FontName` | `string` | `"Arial"` | — |
| General Settings | `TitleSize` | `int` | `12` | — |
| General Settings | `TextSize` | `int` | `10` | — |
| General Settings | `DrawPriceWalls` | `bool` | `true` | — |
| General Settings | `TopWallsPerSide` | `int` | `3` | draw top N bid and ask walls after filtering |
| General Settings | `DrawLargestOnly` | `bool` | `false` | true = biggest bid + biggest ask only |
| General Settings | `AlwaysDrawLargestBidAsk` | `bool` | `true` | force largest bid and largest ask to show even if % filter would hide one side |
| General Settings | `MinimumWallQuantity` | `double` | `0.0` | 0 = no absolute minimum filter |
| General Settings | `ShowOnlyMajorWalls` | `bool` | `true` | true = hide small orders and show only the biggest walls |
| General Settings | `MinWallPercentOfLargest` | `double` | `40.0` | draw only walls >= this % of the largest qty in the fetched book, except forced largest bid/ask |
| General Settings | `WallLineStartBarsRight` | `int` | `4` | start farther right so candles stay clean |
| General Settings | `WallLineEndBarsRight` | `int` | `22` | — |
| General Settings | `WallLabelBarsRight` | `int` | `24` | — |
| General Settings | `WallLabelFontSize` | `int` | `9` | — |
| General Settings | `ScaleWallLineWidth` | `bool` | `false` | false = all wall lines stay thin |
| General Settings | `WallLineWidth` | `int` | `1` | recommended 1 |
| General Settings | `MaxScaledWallLineWidth` | `int` | `2` | only used if ScaleWallLineWidth=true |
| General Settings | `WallLabelOffsetPoints` | `int` | `55` | label below line by this many points |
| General Settings | `WallLabelStackStepPoints` | `int` | `25` | extra offset for #2/#3 labels |
| Cluster Mode | `UseClusterMode` | `bool` | `true` | combine nearby overlapping walls into one clean label |
| ... | *+11 additional visual/alert inputs in source* | — | — | See `.mq4`/`.mq5` or `.evidence.json` |

*Full input tables for all 6 modules are stored in `docs/generated/lph-paxg-orderbook-dashboard.evidence.json`.*

## Included `.set` Presets & Configuration Examples

- **`PAXG-Binance orderbook price walls 2.set`** (42 parameters): `ApiBaseUrl=https://api.binance.com`, `BinanceSymbol=PAXGUSDT`, `DepthLimit=2000`, `RefreshSeconds=20`, `RequestTimeoutMs=5000`, `ShowPanel=false`
- **`PAXG-Binance orderbook price walls.set`** (42 parameters): `ApiBaseUrl=https://api.binance.com`, `BinanceSymbol=PAXGUSDT`, `DepthLimit=2000`, `RefreshSeconds=20`, `RequestTimeoutMs=5000`, `ShowPanel=true`

## Best Practices & Workflow Tips

- To use live API mode: open MetaTrader Tools -> Options -> Expert Advisors -> Allow WebRequest and add https://api-gcp.binance.com, https://api.binance.com, and https://data-api.binance.vision.
- Install PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE in Experts, OR install LPH_PAXG_OrderBook_Dashboard_PRICE_WALLS_FIXED in Indicators when feeding FILE_COMMON/paxg_data.csv.
- Use Binance endpoint failover settings in the Cluster Mode EA inputs if one mirror is rate-limited.

## Honest Caveats & Risk Reminders

- Requires MetaTrader WebRequest URL whitelist AND 'Allow Automated Trading' / EA enabled on the chart for OnTick/WebRequest polling in Cluster Mode EA (though it places zero trades).
- PAXGUSDT crypto-gold pricing can carry a small basis offset vs spot XAUUSD; use the built-in basis offset / price wall comparison context.
- Review `[Universal MT4 & MT5 Installation Guide](../guides/UNIVERSAL_MT4_MT5_INSTALLATION_GUIDE.md)` for full MetaTrader folder, WebRequest, and preset loading instructions.
