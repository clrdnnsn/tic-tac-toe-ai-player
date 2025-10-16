import tkinter as tk
import random

WHITE = "#FBF5E5"
PINK1 = "#C890A7"
PINK2 = "#A35C7A"
BLACK = "#212121"

class TicTacToe:
    def __init__(self):
        self.window = tk.Tk()
        self.buttons = []
        self.total_x_pressed = []
        self.total_o_pressed = []
        self.labels = [[None for _ in range(3)] for _ in range(3)]
        self.board = [[" " for _ in range(3)] for _ in range(3)]
        self.current_player = random.choice(["human", "computer"])
        if self.current_player == "human":
            self.human_symbol = "X"
            self.computer_symbol = "O"
        else:
            self.human_symbol = "O"
            self.computer_symbol = "X"

        self.winner = None
        self.game_over = False
        self.win_states = [
            ((0, 0), (0, 1), (0, 2)),
            ((1, 0), (1, 1), (1, 2)),
            ((2, 0), (2, 1), (2, 2)),
            ((0, 0), (1, 0), (2, 0)),
            ((0, 1), (1, 1), (2, 1)),
            ((0, 2), (1, 2), (2, 2)),
            ((0, 0), (1, 1), (2, 2)),
            ((0, 2), (1, 1), (2, 0)),
        ]

    def print_board(self):
        self.window.title("Tic Tac Toe")
        self.window.geometry("600x600")
        self.window.config(padx=90, pady=90, background=PINK1)
        self.frame1 = tk.Frame(self.window)
        self.frame1.place(relheight=1, relwidth=1)

        self.background_image = tk.PhotoImage(file="bg.png")
        self.background_label = tk.Label(self.frame1, image=self.background_image)
        self.background_label.place(relwidth=1, relheight=1)

        for row in range(3):
            row_buttons = []
            for col in range(3):
                button = tk.Button(
                    self.frame1,
                    text=" ",
                    font=("Arial", 24),
                    width=6, height=3,
                    bd=0,
                    background=PINK1,
                    activebackground=PINK2,
                    command=lambda r=row, c=col: self.on_click(r, c)
                )
                button.grid(row=row, column=col, padx=5, pady=6)
                row_buttons.append(button)
            self.buttons.append(row_buttons)

        if self.current_player == "computer":
            self.label = tk.Label(self.window, text="Computer's turn", font=("Arial", 20), background=PINK1)
            self.label.place(x=100, y=50)
            self.window.after(2000, self.label.destroy)
            self.window.after(2000, self.computer_turn)
        else:
            self.label = tk.Label(self.window, text="Your turn", font=("Arial", 20), background=PINK1)
            self.label.place(x=135, y=50)
            self.window.after(2000, self.label.destroy)

    def display_tie(self):
        # Make sure frame2 exists before you use it
        self.frame2 = tk.Frame(self.window, background=PINK1)
        self.frame2.place(relwidth=1, relheight=1)

        self.label = tk.Label(self.frame2, text="It's a tie!", font=("Arial", 25), background=PINK1)
        self.label.place(x=145, y=100)

        self.create_replay_button()

    def display_winner(self):
        # Make sure frame2 exists before you use it
        self.frame2 = tk.Frame(self.window, background=PINK1)
        self.frame2.place(relwidth=1, relheight=1)

        if self.check_win_state(self.total_x_pressed if self.human_symbol == "X" else self.total_o_pressed):
            self.label = tk.Label(self.frame2, text="You won!", font=("Arial", 25), background=PINK1)
            self.label.place(x=95, y=100)
        else:
            self.label = tk.Label(self.frame2, text="Computer won!", font=("Arial", 25), background=PINK1)
            self.label.place(x=95, y=100)

        self.create_replay_button()

    def create_replay_button(self):
        # Separate button creation from frame creation
        self.replay_button_widget = tk.Button(
            self.frame2,
            text="Play Again",
            font=("Verdana", 20),
            background=PINK2,
            command=self.replay_game
        )
        self.replay_button_widget.place(x=120, y=200)

    def replay_game(self):
        if hasattr(self, 'frame2') and self.frame2 is not None:
            self.frame2.destroy()
            self.frame2 = None

        self.total_x_pressed = []
        self.total_o_pressed = []
        self.game_over = False
        self.board = [[" " for _ in range(3)] for _ in range(3)]

        self.current_player = random.choice(["human", "computer"])
        if self.current_player == "human":
            self.human_symbol = "X"
            self.computer_symbol = "O"
        else:
            self.human_symbol = "O"
            self.computer_symbol = "X"

        for row in range(3):
            for col in range(3):
                if self.labels[row][col] is not None:
                    self.labels[row][col].destroy()
                    self.labels[row][col] = None

                self.buttons[row][col].config(state=tk.NORMAL, text=" ")

        self.print_board()

    def on_click(self, row, col):
        if self.game_over or self.labels[row][col] is not None:
            return

        self.labels[row][col] = tk.Label(self.frame1, text=self.human_symbol, font=("Verdana", 70), bg=PINK1, fg=BLACK)
        self.labels[row][col].grid(row=row, column=col)
        self.buttons[row][col].config(state=tk.DISABLED)
        self.total_x_pressed.append((row, col)) if self.human_symbol == "X" else self.total_o_pressed.append((row, col))
        self.board[row][col] = self.human_symbol

        if self.check_win_state(self.total_x_pressed if self.human_symbol == "X" else self.total_o_pressed):
            self.game_over = True
            self.display_winner()
            return

        if self.board_full():
            return

        self.current_player = "computer"
        self.computer_turn()

    def computer_turn(self):
        if self.game_over:
            return

        move = self.get_best_move()
        if move is None:
            return

        row, col = move
        self.labels[row][col] = tk.Label(self.frame1, text=self.computer_symbol, font=("Verdana", 70), bg=PINK1,
                                         fg=BLACK)
        self.labels[row][col].grid(row=row, column=col)
        self.buttons[row][col].config(state=tk.DISABLED)
        (self.total_o_pressed if self.computer_symbol == "O" else self.total_x_pressed).append(move)
        self.board[row][col] = self.computer_symbol

        if self.check_win_state(self.total_o_pressed if self.computer_symbol == "O" else self.total_x_pressed):
            self.game_over = True
            self.display_winner()

        if self.board_full():
            return

        self.current_player = "human"

    def check_win_state(self, player_moves):
        for combo in self.win_states:
            if all(pos in player_moves for pos in combo):
                return True
        return False

    def available_moves(self):
        return [(r, c) for r in range(3) for c in range(3) if self.board[r][c] == " "]

    def board_full(self):
        if self.available_moves() == []:
            self.game_over = True
            return self.display_tie()
        return False

    def run(self):
        self.print_board()
        self.window.mainloop()

    # ---------------- Minimax AI ----------------
    def minimax(self, depth, is_maximizing):
        if self.check_win_state(
                [(r, c) for r in range(3) for c in range(3) if self.board[r][c] == self.computer_symbol]):
            return 1
        if self.check_win_state([(r, c) for r in range(3) for c in range(3) if self.board[r][c] == self.human_symbol]):
            return -1
        if not any(" " in row for row in self.board):
            return 0

        if is_maximizing:
            best_score = float("-inf")
            for move in self.available_moves():
                r, c = move
                self.board[r][c] = self.computer_symbol
                score = self.minimax(depth + 1, False)
                self.board[r][c] = " "
                best_score = max(score, best_score)
            return best_score
        else:
            best_score = float("inf")
            for move in self.available_moves():
                r, c = move
                self.board[r][c] = self.human_symbol
                score = self.minimax(depth + 1, True)
                self.board[r][c] = " "
                best_score = min(score, best_score)
            return best_score

    def get_best_move(self):
        best_score = float("-inf")
        best_move = None
        for move in self.available_moves():
            r, c = move
            self.board[r][c] = self.computer_symbol
            score = self.minimax(0, False)
            self.board[r][c] = " "
            if score > best_score:
                best_score = score
                best_move = move
        return best_move


if __name__ == "__main__":
    game = TicTacToe()
    game.run()

