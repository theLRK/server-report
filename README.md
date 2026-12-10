# Server Report

Reads `servers.json`, prints a server fleet inventory summary (running/stopped counts, servers missing an `owner` tag, and servers at 80%+ CPU), and exports flagged high-CPU servers to `report.csv`.

## Requirements

- Python 3.10 or newer (standard library only, no external packages required)

## How to Run

```powershell
python inventory.py
```
