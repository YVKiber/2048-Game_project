import random
import tkinter as tk
from tkinter import messagebox


GRID = 4
CHANCE_4 = 0.1

grid = [[0] * GRID for _ in range(GRID)]
score = 0

def empty_cells(grid):
    cells = []
    for r in range(GRID):
        for c in range(GRID):
            if grid[r][c] == 0:
                cells.append((r, c))
    return cells

def spawn_tile(grid):
    cells = empty_cells(grid)
    if not cells:
        return False
    r, c = random.choice(cells)
    grid[r][c] = 4 if random.random() < CHANCE_4 else 2
    return True

def merge_row_left(row):
    non_zero = [x for x in row if x!= 0]

    merged = []
    gained = 0
    i = 0
    while i < len(non_zero):
        if i + 1 < len(non_zero) and non_zero [i] == non_zero[i + 1]:
            v = non_zero[i] * 2
            merged.append(v)
            gained += v
            i += 2
        else:
            merged.append(non_zero[i])
            i += 1

    merged += [0] * (GRID - len(merged))
    return merged, gained

def move_left(grid):
    moved = False
    gained_total = 0
    new_grid = []

    for row in grid:
        new_row, gained = merge_row_left(row)
        new_grid.append(new_row)
        gained_total += gained
        if new_row != row:
            moved = True

    return new_grid, moved, gained_total

def reverse_rows(grid):
    return [list(reversed(row)) for row in grid]

def move_right(grid):
    g = reverse_rows(grid)
    g, moved, gained = move_left(g)
    g = reverse_rows(g)
    return g, moved, gained

def transpose(grid):
    return [list(row) for row in zip(*grid) ]

def move_up(grid):
    g = transpose(grid)
    g, moved, gained = move_left(g)
    g = transpose(g)
    return g, moved, gained

def move_down(grid):
    g = transpose(grid)
    g, moved, gained = move_right(g)
    g = transpose(g)
    return g, moved, gained

def has_2048(grid):
    return any(2048 in row for row in grid)

def can_move(grid):
    if any(0 in row for row in grid):
        return True

    for r in range(GRID):
        for c in range(GRID):
            v = grid[r][c]
            if c + 1 < GRID and grid[r][c + 1] == v:
                return True
            if r + 1 < GRID and grid[r + 1][c] == v:
                return True
    return False

root = tk.Tk()
root.title("2048")

board = tk.Frame(root, bg = "#bbada0")
board.pack(padx=10, pady=10)

cells = [[None] * GRID for _ in range(GRID)]
for r in range(GRID):
    for c in range(GRID):
        lbl = tk.Label(
            board, text="", width=4, height=2,
            font=("Arial", 24, "bold"),
            bg="#cdc1b4", fg="#776e65",
            relief="ridge", bd=4
        )
        lbl.grid(row=r, column=c, padx=6, pady=6)
        cells[r][c] = lbl

COLORS = {
    0:  ("#cdc1b4", "#776e65"),
    2:  ("#eee4da", "#776e65"),
    4:  ("#ede0c8", "#776e65"),
    8:  ("#f2b179", "#f9f6f2"),
    16: ("#f59563", "#f9f6f2"),
    32: ("#f67c02", "#f9f6f2"),
    64: ("#f65e3a", "#f9f6f2"),
    128: ("#f67529", "#f9f6f2"),
    256: ("#f6c008", "#f9f6f2"),
    512: ("#f6f729", "#f9f6f2"),
    1024: ("#f6f729", "#f9f6f2"),
    2048: ("#f6f729", "#f9f6f2"),
}

def redraw(grid):
    for r in range(GRID):
        for c in range(GRID):
            v = grid[r][c]
            bg, fg = COLORS.get(v, ("#3c3a32", "#f9f6f2"))
            cells[r][c].config(
                text="" if v == 0 else str(v),
                bg=bg, fg=fg
            )

def on_key(event):
    global grid, score

    key = event.keysym.lower()

    if key == "left":
        new_grid, moved, gained = move_left(grid)
    elif key == "right":
        new_grid, moved, gained = move_right(grid)
    elif key == "up":
        new_grid, moved, gained = move_up(grid)
    elif key == "down":
        new_grid, moved, gained = move_down(grid)
    else:
        return

    if moved:
        grid = new_grid
        score += gained
        spawn_tile(grid)
        redraw(grid)

        if has_2048(grid):
            messagebox.showinfo("2048", "You reached 2048!")
        elif not can_move(grid):
            messagebox.showinfo("Game Over", f"Score: {score}")

root.bind("<Key>", on_key)
spawn_tile(grid)
spawn_tile(grid)
redraw(grid)
root.mainloop()