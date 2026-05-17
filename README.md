# QuantosHQ
AI tool that explains why your trading strategy failed in plain English
## The Problem
Every backtesting platform shows you WHAT happened.
Win rate: 43%. Drawdown: 31%. Nobody tells you WHY.

## What Quantos Does
Takes your backtest results → sends to Claude AI → 
explains in plain English why your strategy failed.

## Example Output
"Your RSI strategy failed in February because the market 
was in a strong uptrend. Your buy signal never triggered 
because RSI stayed above 30 the entire month. This strategy 
works best in sideways markets."

## Built With
- Python
- Anthropic Claude API
- REST APIs

## How to Run
1. Clone this repo
2. Install requests: pip install requests
3. Add your Claude API key
4. Run: python claude_api.py

## About
Built by Shivanjali Vishwakarma — first year B.Tech student.
Validated with 15+ real traders before writing any code.
