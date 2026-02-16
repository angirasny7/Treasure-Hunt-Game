import tkinter as tk
import random
import heapq

# Game settings
GRID_SIZE = 5
TREASURE_COUNT = 8  
MAX_MOVES = 12

# Initialize game variables
def initialize_game():
    global player_pos, moves_left, total_score, player_moves, treasures, game_over
    player_pos = [0, 0]
    moves_left = MAX_MOVES
    total_score = 0
    player_moves = []  
    game_over = False  

    treasures.clear()
    while len(treasures) < TREASURE_COUNT:
        x, y = random.randint(0, GRID_SIZE - 1), random.randint(0, GRID_SIZE - 1)
        value = random.randint(10, 50)  
        if (x, y) != (0, 0) and (x, y, value) not in treasures:  
            treasures.append((x, y, value))

    update_grid()
    status_label.config(text=f"Moves Left: {moves_left}", fg="black")
    replay_button.grid_remove()  

# Greedy Algorithm: Find best possible path
def greedy_best_path():
    temp_pos = [0, 0]
    temp_treasures = treasures[:]
    heap = []
    best_path = []
    best_score = 0
    temp_moves = MAX_MOVES

    while temp_treasures and temp_moves > 0:
        heap = []
        for x, y, value in temp_treasures:
            distance = abs(temp_pos[0] - x) + abs(temp_pos[1] - y)
            if distance > 0:
                heapq.heappush(heap, (-value / distance, value, x, y))

        if heap:
            _, value, x, y = heapq.heappop(heap)
            distance = abs(temp_pos[0] - x) + abs(temp_pos[1] - y)
            if temp_moves < distance:
                break
            temp_pos = [x, y]
            temp_moves -= distance
            best_score += value
            best_path.append((x, y, value))
            temp_treasures = [t for t in temp_treasures if t[:2] != (x, y)]

    return best_score, best_path

# Move player to a selected treasure
def move_to_selected_treasure(x, y, value):
    global moves_left, player_pos, total_score, player_moves, treasures, game_over

    if game_over:
        return

    distance = abs(player_pos[0] - x) + abs(player_pos[1] - y)

    if moves_left >= distance:
        player_pos = [x, y]
        moves_left -= distance
        total_score += value
        treasures = [t for t in treasures if t[:2] != (x, y)]
        player_moves.append((x, y, value))
        status_label.config(text=f"✅ Collected {value} points! Moves left: {moves_left}", fg="green")
    else:
        status_label.config(text="❌ Not enough moves to reach this treasure!", fg="red")

    update_grid()

    if moves_left == 0 or not treasures:
        show_final_result()

# Update the grid display
def update_grid():
    for i in range(GRID_SIZE):
        for j in range(GRID_SIZE):
            cell_text = ""
            cell_color = "white"

            if [i, j] == player_pos:
                cell_text = "P"  
                cell_color = "lightblue"
            else:
                for x, y, value in treasures:
                    if (x, y) == (i, j):
                        cell_text = f"T{value}"  
                        cell_color = "gold"

            labels[i][j].config(text=cell_text, bg=cell_color)
            labels[i][j].unbind("<Button-1>")  

    for x, y, value in treasures:
        labels[x][y].bind("<Button-1>", lambda event, x=x, y=y, value=value: move_to_selected_treasure(x, y, value))

# Show final results
def show_final_result():
    global game_over
    game_over = True  

    best_score, best_path = greedy_best_path()
    player_path_score = sum([v for _, _, v in player_moves])

    if player_path_score < best_score:
        result_text = f"🏁 Game Over! Final Score: {total_score}. Best Score Possible: {best_score}.\n"
        result_text += "💡 You could have chosen a better path: " + " → ".join([f"({x},{y})" for x, y, _ in best_path])
    else:
        result_text = f"🎉 Game Over! You found the best path! Final Score: {total_score}"

    status_label.config(text=result_text, fg="blue")
    replay_button.grid(row=GRID_SIZE + 3, column=0, columnspan=GRID_SIZE)  

# Restart the game
def restart_game():
    initialize_game()

# Adjust layout when window is resized
def on_resize(event):
    frame.place(relx=0.5, rely=0.5, anchor="center")

# Create GUI
root = tk.Tk()
root.title("Treasure Hunt Game")
root.geometry("800x850")  
root.configure(bg="grey")

# Game title
title_label = tk.Label(root, text="🏆 Treasure Hunt Game 🏆", font=("Arial", 20, "bold"), fg="black", bg="grey", pady=80)
title_label.pack()

# Frame to center the grid
frame = tk.Frame(root, bg="grey")
frame.place(relx=0.5, rely=0.5, anchor="center")  

# Store treasure positions
treasures = []

# Create grid labels with colors
labels = [[tk.Label(frame, text="", width=6, height=3, font=("Arial", 14), borderwidth=2, relief="solid", bg="white") 
           for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]

for i in range(GRID_SIZE):
    for j in range(GRID_SIZE):
        labels[i][j].grid(row=i, column=j, padx=5, pady=5)

status_label = tk.Label(frame, text=f"Moves Left: {MAX_MOVES}", font=("Arial", 14), fg="black", bg="grey", pady=10)
status_label.grid(row=GRID_SIZE, column=0, columnspan=GRID_SIZE)

# Replay Button (Hidden initially)
replay_button = tk.Button(frame, text="🔄 Replay", font=("Arial", 14), command=restart_game, bg="lightgray", fg="black")
replay_button.grid(row=GRID_SIZE + 1, column=0, columnspan=GRID_SIZE)
replay_button.grid_remove()  

# Resize binding to center the game
root.bind("<Configure>", on_resize)

initialize_game()
root.mainloop()
