# Limitless PH Tutorial Source: LPH PAXG OrderBook & Price Walls Dashboard

## 1. Quick Identity Card (What You Are Installing)
- **Tool Name:** LPH PAXG OrderBook & Price Walls Dashboard
- **Role:** Live Binance PAXG/USDT Order Book Imbalance, Bid/Ask Liquidity Walls & Gold Proxy Terminal
- **Version & Platforms:** `v1.05 Cluster / Fixed Walls` (`MT4 / MT5`)
- **Download Package:** `https://raw.githubusercontent.com/limitlessph03/lph-trading-tools/main/files/LPH_PAXG_OrderBook_Dashboard.zip` (`ZIP • 241 KB`)
- **Supported Markets:** XAUUSD (Gold CFDs), PAXGUSDT (Binance spot orderbook proxy)
- **Recommended Timeframes:** M15, H1, H4, D1 (real-time depth updates independent of chart timeframe)
- **Safety & Execution Classification:** PURE DECISION SUPPORT / ANALYTICS -- Places ZERO automatic trades or orders.
- **Required MetaTrader Folder(s):** `MQL4/Experts/, MQL4/Indicators/, MQL5/Experts/, MQL5/Indicators/`

## 2. Beginner Concept: Why Traders Use This Tool
Streams Binance PAXGUSDT depth-of-market liquidity (top 1,000–2,000 levels) directly onto your MetaTrader Gold chart to visualize Bid vs Ask volume delta, largest Bid/Ask walls, and weekend Gold proxy liquidity.

**Who should use it:** XAUUSD traders seeking real exchange orderbook bid/ask walls and weekend liquidity visibility.

### Core Engine Capabilities (Verified in Source Code)
- Ships in two complementary modes: PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE (EA that calls Binance REST API via MT4/MT5 WebRequest and draws Clustered Liquidity Bias & Largest Bid/Ask Walls) and LPH_PAXG_OrderBook_Dashboard_PRICE_WALLS_FIXED (Indicator reading local FILE_COMMON/paxg_data.csv).
- Computes live Bid Volume, Ask Volume, Delta, Largest Bid Wall, Largest Ask Wall, #2 walls, and BULLISH/BEARISH Liquidity Bias.
- Places zero orders — pure liquidity visualization overlay.

## 3. Visual Chart Walkthrough (What Appears on Screen)
### Screen 1: `paxg_binance_orderbook_xauusd_h1.png`
- **Visual Focus:** PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE running on XAUUSDzero H1 displaying Bid/Ask volume delta, Liquidity Bias: BULLISH, and mapped Bid/Ask walls.
- **Image Reference (included in PDF & screenshots folder):** `screenshots/paxg_binance_orderbook_xauusd_h1.png`

### Screen 2: `paxg_orderbook_price_walls.jpg`
- **Visual Focus:** Detailed view of BINANCE PAXG ORDER BOOK panel highlighting Largest Ask wall (4223.66) against chart structure.
- **Image Reference (included in PDF & screenshots folder):** `screenshots/paxg_orderbook_price_walls.jpg`

## 4. Exact Beginner Installation Steps (MT4 & MT5)
1. Download and extract the ZIP archive on your PC (do not run files from inside a ZIP preview).
2. Open MetaTrader 4 or MetaTrader 5 and click File -> Open Data Folder.
3. Open your target `MQL4/` or `MQL5/` subfolder inside the opened Data Folder.
4. Copy the compiled (`.ex4`/`.ex5`) and source (`.mq4`/`.mq5`) files into the exact destination(s): `MQL4/Experts/, MQL4/Indicators/, MQL5/Experts/, MQL5/Indicators/`.
5. Copy `.set` preset files (PAXG-Binance orderbook price walls 2.set, PAXG-Binance orderbook price walls.set) into `Presets/` (`MQL4/Presets` or `MQL5/Presets`).
7. Open Tools -> Options -> Expert Advisors, enable 'Allow WebRequest for listed URL', and add: https://api.binance.com.
Finally, right-click Navigator -> Refresh (or restart MetaTrader) and drag the tool onto a chart.

## 5. MT4 vs MT5 Parity Differences (Important Honest Disclosure)
- MT4 components: LPH_PAXG_OrderBook_Dashboard_PRICE_WALLS_FIXED.mq4 (unspecified), PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE.mq4 (1.05), PAXG_Dashboard.mq4 (unspecified); MT5 components: LPH_PAXG_OrderBook_Dashboard_PRICE_WALLS_FIXED.mq5 (unspecified), PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE.mq5 (1.05), PAXG_Dashboard.mq5 (unspecified).

## 6. Key Configuration Parameters & Verified Preset Examples
### Configuration Inputs for `LPH_PAXG_OrderBook_Dashboard_PRICE_WALLS_FIXED.mq4` (MT4)
Role: Custom Chart / Separate-Window Indicator (Non-Trading) | Total configurable inputs: 16

- `RefreshSeconds` (`int` = `5`)
- `PanelX` (`int` = `20`)
- `PanelY` (`int` = `20`)
- `PanelWidth` (`int` = `320`)
- `PanelHeight` (`int` = `250`)
- `FontName` (`string` = `"Arial"`)
- `TitleSize` (`int` = `12`)
- `TextSize` (`int` = `11`)
- `Show_Wall_Price_Levels` (`bool` = `true`) -- Draw largest bid/ask walls on chart price levels
- `Wall_Line_Bars_Left` (`int` = `35`) -- How far left the wall line starts
- `Wall_Label_Bars_Right` (`int` = `8`) -- Label placement into right-side chart shift
- `Wall_Max_Line_Width` (`int` = `4`) -- Wall line gets thicker when wall volume is larger
- `Wall_Label_Font_Size` (`int` = `9`)
- `Show_OffChart_Warning` (`bool` = `true`) -- Warn if PAXG/XAU levels are outside current chart scale
- `Auto_Enable_Chart_Shift` (`bool` = `true`) -- Makes right-side price labels visible
- `Chart_Shift_Size_Percent` (`int` = `25`)

### Configuration Inputs for `LPH_PAXG_OrderBook_Dashboard_PRICE_WALLS_FIXED.mq5` (MT5)
Role: Custom Chart / Separate-Window Indicator (Non-Trading) | Total configurable inputs: 16

- `RefreshSeconds` (`int` = `5`)
- `PanelX` (`int` = `20`)
- `PanelY` (`int` = `20`)
- `PanelWidth` (`int` = `320`)
- `PanelHeight` (`int` = `250`)
- `FontName` (`string` = `"Arial"`)
- `TitleSize` (`int` = `12`)
- `TextSize` (`int` = `11`)
- `Show_Wall_Price_Levels` (`bool` = `true`) -- Draw largest bid/ask walls on chart price levels
- `Wall_Line_Bars_Left` (`int` = `35`) -- How far left the wall line starts
- `Wall_Label_Bars_Right` (`int` = `8`) -- Label placement into right-side chart shift
- `Wall_Max_Line_Width` (`int` = `4`) -- Wall line gets thicker when wall volume is larger
- `Wall_Label_Font_Size` (`int` = `9`)
- `Show_OffChart_Warning` (`bool` = `true`) -- Warn if PAXG/XAU levels are outside current chart scale
- `Auto_Enable_Chart_Shift` (`bool` = `true`) -- Makes right-side price labels visible
- `Chart_Shift_Size_Percent` (`int` = `25`)

### Verified `.set` Presets Ready to Load
- **`PAXG-Binance orderbook price walls 2.set`**: ApiBaseUrl=https://api.binance.com, BinanceSymbol=PAXGUSDT, DepthLimit=2000, RefreshSeconds=20, RequestTimeoutMs=5000
- **`PAXG-Binance orderbook price walls.set`**: ApiBaseUrl=https://api.binance.com, BinanceSymbol=PAXGUSDT, DepthLimit=2000, RefreshSeconds=20, RequestTimeoutMs=5000

## 7. Best Practices & Common Beginner Mistakes to Avoid
- To use live API mode: open MetaTrader Tools -> Options -> Expert Advisors -> Allow WebRequest and add https://api-gcp.binance.com, https://api.binance.com, and https://data-api.binance.vision.
- Install PAXG_Binance_OrderBook_Panel_EA_v105_CLUSTER_MODE in Experts, OR install LPH_PAXG_OrderBook_Dashboard_PRICE_WALLS_FIXED in Indicators when feeding FILE_COMMON/paxg_data.csv.
- Use Binance endpoint failover settings in the Cluster Mode EA inputs if one mirror is rate-limited.
- **Honest Note:** Requires MetaTrader WebRequest URL whitelist AND 'Allow Automated Trading' / EA enabled on the chart for OnTick/WebRequest polling in Cluster Mode EA (though it places zero trades).
- **Honest Note:** PAXGUSDT crypto-gold pricing can carry a small basis offset vs spot XAUUSD; use the built-in basis offset / price wall comparison context.
- Never confuse analytical probabilities, zones, or orderbook walls with automatic buy/sell signals or profit guarantees.
