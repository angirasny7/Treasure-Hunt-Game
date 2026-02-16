# 🏆 Treasure Hunt Game

A Python-based **grid adventure game** built using **Tkinter GUI**, where the player collects treasures strategically within limited moves.  
The project also uses a **Greedy Algorithm** to calculate the best possible path and compare it with the player's performance.


## 🎮 Project Overview

Treasure Hunt Game is an interactive 5×5 grid-based game in which:

- The player starts from the top-left corner.
- Multiple treasures appear randomly on the grid.
- Each treasure has a different score value.
- The player has limited moves to collect maximum points.
- At the end, the system calculates the **optimal path** using a greedy strategy and compares it with the player's choices.


## ✨ Features

- Interactive GUI using Tkinter
- Random treasure generation
- Score-based gameplay
- Limited move strategy system
- Greedy algorithm for best path calculation
- Real-time score updates
- Replay option


## 🧠 Algorithm Used

### Greedy Algorithm

The system selects treasures based on the best **value-to-distance ratio**: value / distance

This helps estimate the best possible score within available moves.


## 🧩 Technologies Used

- Python
- Tkinter (GUI)
- Heap Queue (`heapq`)
- Random module

## ▶️ How to Run

### 1️⃣ Install Python
Make sure Python 3.x is installed.

### 2️⃣ Run the game

```bash
python treasure_hunt.py


