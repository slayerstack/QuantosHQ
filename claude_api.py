import requests

api_key="your key"
name = input("Strategy name: ")
win_rate = int(input("Win rate %: "))
drawdown = int(input("Max drawdown %: "))
worst_month = input("Worst_month: ")
best_month = input("Best month: ")
total_trades = int(input("Total trades: "))
backtest= {
"name": name,
    "win_rate": win_rate,
    "drawdown": drawdown,
    "worst_month": worst_month,
    "best_month": best_month,
    "total_trades": total_trades
   }
prompt=f"""
You are a trading coach explaining to a beginner why their strategy failed.

Strategy name: {backtest['name']}
Win rate: {backtest['win_rate']}%
Max drawdown: {backtest['drawdown']}%
Worst_month: {backtest['worst_month']}
Best_month: {backtest['best_month']}
Total_trades: {backtest['total_trades']}

Explain in 3 simple sentences why this strategy likely failed.
Use simple language. No jargon. Like explaining to a friend.
"""
url = "https://api.anthropic.com/v1/messages" 
headers={
    "x-api-key":api_key,
    "anthropic-version":"2023-06-01",
    "content-type":"application/json"
}   
body={
    "model":"claude-sonnet-4-20250514",
    "max_tokens": 1000,
    "messages":[
        {"role":"user","content":prompt}
    ]
}
response = requests.post(
    url,
    headers = headers,
    json=body
)
data=response.json()

if "error" in data:
    print("Error:", data["error"]["message"])
else:
    explanation = data["content"][0]["text"]
    
    print("\n" + "="*50)
    print(f"QUANTONS ANALYSIS — {backtest['name']}")
    print("="*50)
    print(explanation)
    print("="*50 + "\n")
    
    
    with open("results.txt", "a") as f:
     f.write(f"Strategy: {backtest['name']}\n")
    f.write(f"Explanation: {explanation}\n")
    f.write("---\n")
    