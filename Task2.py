import tkinter as tk
import random

PLAYER_PIECE = "X"
COMPUTER_PIECE = "O"

COLOR_BG = "#B0A1E7"           
COLOR_BOARD = "#2C2640"        
COLOR_CELL = "#EFEDF3"        
COLOR_CELL_HOVER = "#EEEDF4"   
COLOR_WIN_GLOW = "#83DEE8"     
COLOR_TEXT = "#F4F1FA"
COLOR_ACCENT_PLAYER = "#360ED3"   
COLOR_ACCENT_COMPUTER = "#E7048C"
COLOR_BUTTON = "#270DEC"
COLOR_BUTTON_HOVER = "#9489F0"

WIN_LINES = [
    [(0, 0), (0, 1), (0, 2)], [(1, 0), (1, 1), (1, 2)], [(2, 0), (2, 1), (2, 2)],  
    [(0, 0), (1, 0), (2, 0)], [(0, 1), (1, 1), (2, 1)], [(0, 2), (1, 2), (2, 2)],  
    [(0, 0), (1, 1), (2, 2)], [(0, 2), (1, 1), (2, 0)],                            
]

board = [["" for _ in range(3)] for _ in range(3)]
buttons = [[None for _ in range(3)] for _ in range(3)]
game_over = False
score = {"player": 0, "computer": 0, "draw": 0}

def check_winner(player):
    """Returns the winning line (list of (row, col) tuples) or None."""
    for line in WIN_LINES:
        if all(board[i][j] == player for i, j in line):
            return line
    return None


def empty_cells():
    return [(i, j) for i in range(3) for j in range(3) if board[i][j] == ""]


def smart_computer_move():
    """
    Priority: 1) win if possible, 2) block player's win, 3) take center,
    4) random remaining cell. Falling back through these in order means
    the computer only loses when it genuinely has no better option.
    """
    empty = empty_cells()

    for i, j in empty:
        board[i][j] = COMPUTER_PIECE
        if check_winner(COMPUTER_PIECE):
            board[i][j] = ""
            return (i, j)
        board[i][j] = ""

    for i, j in empty:
        board[i][j] = PLAYER_PIECE
        if check_winner(PLAYER_PIECE):
            board[i][j] = ""
            return (i, j)
        board[i][j] = ""

    if (1, 1) in empty:
        return (1, 1)

    return random.choice(empty)


def highlight_winning_line(line):
    for i, j in line:
        buttons[i][j].config(bg=COLOR_WIN_GLOW, fg="#E6E5EB")


def disable_all_buttons():
    global game_over
    game_over = True
    for i in range(3):
        for j in range(3):
            buttons[i][j].config(state="disabled")


def update_score_label():
    score_label.config(
        text=f"X {score['player']}   ·   🤝 {score['draw']}   ·   O {score['computer']}"
    )


def reset_board():
    global board, game_over
    board = [["" for _ in range(3)] for _ in range(3)]
    game_over = False
    for i in range(3):
        for j in range(3):
            buttons[i][j].config(
                text="", state="normal", bg=COLOR_CELL, fg=COLOR_TEXT
            )
    status_label.config(text=f"Your turn  {PLAYER_PIECE}", fg=COLOR_ACCENT_PLAYER)

def computer_move():
    if game_over:
        return
    i, j = smart_computer_move()
    board[i][j] = COMPUTER_PIECE
    buttons[i][j].config(text=COMPUTER_PIECE, state="disabled", fg=COLOR_ACCENT_COMPUTER)

    line = check_winner(COMPUTER_PIECE)
    if line:
        highlight_winning_line(line)
        status_label.config(text=f"{COMPUTER_PIECE} Computer wins! Better luck next time", fg=COLOR_ACCENT_COMPUTER)
        score["computer"] += 1
        update_score_label()
        disable_all_buttons()
    elif not empty_cells():
        status_label.config(text="🤝 It's a draw — well matched!", fg=COLOR_TEXT)
        score["draw"] += 1
        update_score_label()
    else:
        status_label.config(text=f"Your turn  {PLAYER_PIECE}", fg=COLOR_ACCENT_PLAYER)


def player_move(i, j):
    if board[i][j] != "" or game_over:
        return

    board[i][j] = PLAYER_PIECE
    buttons[i][j].config(text=PLAYER_PIECE, state="disabled", fg=COLOR_ACCENT_PLAYER)

    line = check_winner(PLAYER_PIECE)
    if line:
        highlight_winning_line(line)
        status_label.config(text=f"🎉 You win! {PLAYER_PIECE} reigns supreme", fg=COLOR_ACCENT_PLAYER)
        score["player"] += 1
        update_score_label()
        disable_all_buttons()
    elif not empty_cells():
        status_label.config(text="🤝 It's a draw — well matched!", fg=COLOR_TEXT)
        score["draw"] += 1
        update_score_label()
    else:
        status_label.config(text=f"{COMPUTER_PIECE} Computer is thinking…", fg=COLOR_ACCENT_COMPUTER)
        window.after(450, computer_move)

def on_enter(btn):
    if btn["state"] == "normal":
        btn.config(bg=COLOR_CELL_HOVER)


def on_leave(btn):
    if btn["state"] == "normal":
        btn.config(bg=COLOR_CELL)


def on_button_enter(event):
    event.widget.config(bg=COLOR_BUTTON_HOVER)


def on_button_leave(event):
    event.widget.config(bg=COLOR_BUTTON)

window = tk.Tk()
window.title(f"{PLAYER_PIECE} Tic Tac Toe vs {COMPUTER_PIECE}")
window.geometry("360x480")
window.configure(bg=COLOR_BG)
window.resizable(False, False)

title_label = tk.Label(
    window, text=f"{PLAYER_PIECE}  TIC · TAC · TOE  {COMPUTER_PIECE}",
    font=("Segoe UI Emoji", 16, "bold"), bg=COLOR_BG, fg=COLOR_TEXT
)
title_label.pack(pady=(16, 4))

status_label = tk.Label(
    window, text=f"Your turn  {PLAYER_PIECE}",
    font=("Segoe UI Emoji", 13), bg=COLOR_BG, fg=COLOR_ACCENT_PLAYER
)
status_label.pack(pady=(0, 12))

board_frame = tk.Frame(window, bg=COLOR_BOARD, padx=10, pady=10)
board_frame.pack()

for i in range(3):
    for j in range(3):
        btn = tk.Button(
            board_frame, text="", font=("Segoe UI Emoji", 22), width=3, height=1,
            bg=COLOR_CELL, fg=COLOR_TEXT, activebackground=COLOR_CELL_HOVER,
            relief="flat", bd=0,
            command=lambda i=i, j=j: player_move(i, j),
        )
        btn.grid(row=i, column=j, padx=6, pady=6)
        btn.bind("<Enter>", lambda e, b=btn: on_enter(b))
        btn.bind("<Leave>", lambda e, b=btn: on_leave(b))
        buttons[i][j] = btn

score_label = tk.Label(
    window, text=f"🦄 0   ·   🤝 0   ·   🤖 0",
    font=("Segoe UI Emoji", 12), bg=COLOR_BG, fg=COLOR_TEXT
)
score_label.pack(pady=(16, 6))

restart_btn = tk.Button(
    window, text="🔄  New Round", font=("Segoe UI Emoji", 11, "bold"),
    bg=COLOR_BUTTON, fg=COLOR_TEXT, activebackground=COLOR_BUTTON_HOVER,
    relief="flat", bd=0, padx=14, pady=6,
    command=reset_board,
)
restart_btn.pack(pady=(4, 16))
restart_btn.bind("<Enter>", on_button_enter)
restart_btn.bind("<Leave>", on_button_leave)

window.mainloop()