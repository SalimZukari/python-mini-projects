# Python Mini Projects

Small Python programs I wrote for fun and practice: two command-line tools that save their data in CSV
files, and a fireworks animation.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=flat-square)
![pygame](https://img.shields.io/badge/pygame-2E7D32?style=flat-square)

## 💸 Expense Tracker (`expense-tracker/expenses.py`)

A menu-driven tool for keeping track of what you spend.

- Add expenses with a date, category, description and amount (saved to `expenses.csv`)
- See the total per category
- Plot spending per category as a bar chart or a pie chart with Matplotlib
- Search expenses on one date or in a date range, with the total for that period

## ✅ Task Manager (`task-manager-cli/tasks.py`)

A to-do list in the terminal: add tasks, list them, mark one as done and delete tasks. Tasks are kept in
`task.csv`, so they are still there next time.

## 🎆 Circle Fireworks (`circle-fireworks/fireworks.py`)

A pygame animation. Click anywhere to launch a firework from the middle of a big circle. It flies off in
a random direction and bursts into particles after a few seconds. The particles fall with a little
gravity and bounce off the inside of the circle until they fade out.

## Run them

```bash
pip install -r requirements.txt
python expense-tracker/expenses.py
python task-manager-cli/tasks.py
python circle-fireworks/fireworks.py
```

Run the tools from their own folder if you want the CSV file next to the script.
