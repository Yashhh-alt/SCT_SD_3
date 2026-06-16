import tkinter as tk
from tkinter import messagebox

# Logic

def find_empty(board):
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                return row, col
    return None


def is_valid(board, num, pos):
    row, col = pos

    # Row check
    for i in range(9):
        if board[row][i] == num and i != col:
            return False

    # Column check
    for i in range(9):
        if board[i][col] == num and i != row:
            return False

    # 3x3 box check
    box_x = col // 3
    box_y = row // 3

    for i in range(box_y * 3, box_y * 3 + 3):
        for j in range(box_x * 3, box_x * 3 + 3):
            if board[i][j] == num and (i, j) != pos:
                return False

    return True


def solve(board):
    empty = find_empty(board)

    if not empty:
        return True

    row, col = empty

    for num in range(1, 10):
        if is_valid(board, num, (row, col)):
            board[row][col] = num

            if solve(board):
                return True

            board[row][col] = 0

    return False



def get_board():
    board = []

    for row in range(9):
        current_row = []

        for col in range(9):
            value = entries[row][col].get()

            if value == "":
                current_row.append(0)
            else:
                try:
                    num = int(value)

                    if num < 0 or num > 9:
                        raise ValueError

                    current_row.append(num)

                except ValueError:
                    messagebox.showerror(
                        "Invalid Input",
                        "Only numbers 1-9 are allowed."
                    )
                    return None

        board.append(current_row)

    return board


def display_board(board):
    for row in range(9):
        for col in range(9):
            entries[row][col].delete(0, tk.END)
            entries[row][col].insert(0, str(board[row][col]))


def solve_sudoku():
    board = get_board()

    if board is None:
        return

    if solve(board):
        display_board(board)
        status_label.config(text="Sudoku Solved ✅")
    else:
        messagebox.showinfo("Result", "No solution exists.")
        status_label.config(text="No Solution ❌")


def clear_board():
    for row in range(9):
        for col in range(9):
            entries[row][col].delete(0, tk.END)

    status_label.config(text="")

# UI


root = tk.Tk()
root.title("Sudoku Solver")
root.geometry("520x650")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Sudoku Solver",
    font=("Segoe UI", 22, "bold")
)
title.pack(pady=15)

grid_frame = tk.Frame(root)
grid_frame.pack()

entries = []

for row in range(9):
    row_entries = []

    for col in range(9):

        entry = tk.Entry(
            grid_frame,
            width=3,
            font=("Segoe UI", 18),
            justify="center"
        )

        padx = (3, 3)
        pady = (3, 3)

        entry.grid(
            row=row,
            column=col,
            padx=padx,
            pady=pady,
            ipady=6
        )

        row_entries.append(entry)

    entries.append(row_entries)

button_frame = tk.Frame(root)
button_frame.pack(pady=20)

solve_btn = tk.Button(
    button_frame,
    text="Solve Sudoku",
    font=("Segoe UI", 12, "bold"),
    command=solve_sudoku,
    width=15
)
solve_btn.grid(row=0, column=0, padx=10)

clear_btn = tk.Button(
    button_frame,
    text="Clear",
    font=("Segoe UI", 12),
    command=clear_board,
    width=10
)
clear_btn.grid(row=0, column=1, padx=10)

status_label = tk.Label(
    root,
    text="",
    font=("Segoe UI", 12, "bold")
)
status_label.pack(pady=10)

root.mainloop()