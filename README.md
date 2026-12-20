# Development Portfolio

Web applications, browser games, and Python exercises. Each project includes an example of what it does and how to try it.

## Investor AI

A Next.js and TypeScript prototype for looking up public companies by ticker. The dashboard displays financial figures and trends from SEC filings and explains a rule-based financial health score. The watchlist is stored in the browser. The company dashboard and API were checked offline with synthetic filings.

[Download the Investor AI source](investor-ai-source.zip). The archive includes a README, setup commands, and a configuration template. Live filing data requires a local SEC contact setting. The AI analysis panel is a prototype placeholder.

## Skill Arena

A browser arcade with a 13-track solo campaign, keyboard and touch controls, and separate Reaction and Memory games. The Node.js server replays ranked inputs to calculate scores, and SQLite stores the leaderboard. In-memory mode starts a clean instance for trying the guest games.

[Download the Skill Arena source](skill-arena-source.zip). The archive includes the browser game, the server, seven automated tests, and startup instructions. The tests passed against the published source snapshot.

## Meadow Ranch

A browser ranch simulation with a Russian-language interface. Drive a pickup, buy supplies, unload cargo into the warehouse, build a chicken coop, and grow crops. Sell eggs and produce at the market and use browser saves to continue later.

[Open the Meadow Ranch file on GitHub](meadow-ranch.html) and use **Download raw file**. Open the downloaded `.html` in a browser. The game runs locally without installation. Move with **WASD**, the **arrow keys**, or a click on the map. Press **E** or use **Действие** to interact.

## Python exercises

### Ticket Total Calculator

[`ticket_calculator.py`](ticket_calculator.py) asks for the price per ticket and the number of tickets, validates both inputs, and displays the total.

```text
> python ticket_calculator.py
Price per ticket? 120
How many tickets? 5
Total cost: 600.00
```

### CSV Expense Summary

[`csv_expenses.py`](csv_expenses.py) totals expenses by category. The UTF-8 input uses the header `category,amount`. Try it with the fictional [`sample_expenses.csv`](sample_expenses.csv).

```text
> python csv_expenses.py sample_expenses.csv
Groceries: 25.90
Supplies: 12.00
Transit: 6.50
Grand total: 44.40
```

Run the commands without the `>` prompt. If your Windows Python installation uses `py`, replace `python` with `py`.
