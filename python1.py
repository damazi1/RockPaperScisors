"""
Create a Rock Paper Scissors GUI using Tkinter with a CLI fallback.

Run without arguments to start the GUI (Tkinter required).
Run with `cli` argument or if Tkinter is unavailable to use the text CLI:
    python python1.py cli
"""

import random
import sys

try:
    import tkinter as tk
    from tkinter import messagebox
    import matplotlib.pyplot as plt
    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
except Exception:
    tk = None


def get_computer_choice():
    choices = ['rock', 'paper', 'scissors']
    return random.choice(choices)


def determine_winner(player, computer):
    if player == computer:
        return 'tie'
    wins = {
        'rock': 'scissors',
        'paper': 'rock',
        'scissors': 'paper'
    }
    if wins.get(player) == computer:
        return 'player'
    return 'computer'


def run_cli():
    choice_map = {'r': 'rock', 'p': 'paper', 's': 'scissors'}
    player_score = 0
    computer_score = 0
    ties = 0
    while True:
        player_input = input("Enter r for rock, p for paper, s for scissors, or quit to exit: ").lower()
        player_choice = choice_map.get(player_input, player_input)
        if player_choice == 'quit':
            print('Goodbye!')
            break
        if player_choice not in ('rock', 'paper', 'scissors'):
            print('Invalid choice, try again.')
            continue
        computer_choice = get_computer_choice()
        print(f"Computer chose: {computer_choice}")
        result = determine_winner(player_choice, computer_choice)
        if result == 'tie':
            print("It's a tie!")
            ties += 1
        elif result == 'player':
            print('You win!')
            player_score += 1
        else:
            print('Computer wins!')
            computer_score += 1
        print(f"Player: {player_score} | Computer: {computer_score} | Ties: {ties}")


class RPSApp:
    def __init__(self, root):
        self.root = root
        root.title('Rock Paper Scissors')
        root.geometry('600x500')

        self.player_score = 0
        self.computer_score = 0
        self.ties = 0
        self.computer_choices = {'rock': 0, 'paper': 0, 'scissors': 0}

        self.title_label = tk.Label(root, text='Rock Paper Scissors', font=('Segoe UI', 14, 'bold'))
        self.title_label.pack(pady=(8, 6))

        # Detailed scoreboard display
        scoreboard_frame = tk.Frame(root, relief=tk.SUNKEN, borderwidth=2, bg='#f0f0f0')
        scoreboard_frame.pack(pady=6, padx=10, fill=tk.X)

        tk.Label(scoreboard_frame, text='Your Wins:', font=('Segoe UI', 10), bg='#f0f0f0').grid(row=0, column=0, padx=8, pady=4, sticky='w')
        self.player_label = tk.Label(scoreboard_frame, text='0', font=('Segoe UI', 12, 'bold'), fg='green', bg='#f0f0f0')
        self.player_label.grid(row=0, column=1, padx=8, pady=4, sticky='w')

        tk.Label(scoreboard_frame, text='Computer Wins:', font=('Segoe UI', 10), bg='#f0f0f0').grid(row=1, column=0, padx=8, pady=4, sticky='w')
        self.computer_label_score = tk.Label(scoreboard_frame, text='0', font=('Segoe UI', 12, 'bold'), fg='red', bg='#f0f0f0')
        self.computer_label_score.grid(row=1, column=1, padx=8, pady=4, sticky='w')

        tk.Label(scoreboard_frame, text='Ties:', font=('Segoe UI', 10), bg='#f0f0f0').grid(row=2, column=0, padx=8, pady=4, sticky='w')
        self.ties_label = tk.Label(scoreboard_frame, text='0', font=('Segoe UI', 12, 'bold'), fg='blue', bg='#f0f0f0')
        self.ties_label.grid(row=2, column=1, padx=8, pady=4, sticky='w')

        self.result_label = tk.Label(root, text='Make your move', font=('Segoe UI', 10), height=2)
        self.result_label.pack(pady=4)

        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=6)

        tk.Button(btn_frame, text='Rock', width=10, command=lambda: self.play('rock')).grid(row=0, column=0, padx=4)
        tk.Button(btn_frame, text='Paper', width=10, command=lambda: self.play('paper')).grid(row=0, column=1, padx=4)
        tk.Button(btn_frame, text='Scissors', width=10, command=lambda: self.play('scissors')).grid(row=0, column=2, padx=4)

        self.computer_choice_label = tk.Label(root, text='Computer chose: -', font=('Segoe UI', 9))
        self.computer_choice_label.pack(pady=4)

        button_frame = tk.Frame(root)
        button_frame.pack(pady=6)
        tk.Button(button_frame, text='Reset Scores', font=('Segoe UI', 9), command=self.reset_scores).pack(side=tk.LEFT, padx=4)
        tk.Button(button_frame, text='Show Chart', font=('Segoe UI', 9), command=self.show_chart).pack(side=tk.LEFT, padx=4)
        tk.Button(button_frame, text='Quit', font=('Segoe UI', 9), command=root.destroy).pack(side=tk.LEFT, padx=4)

        # Chart frame (hidden by default)
        self.chart_frame = tk.Frame(root)
        self.chart_frame.pack(pady=6, padx=10, fill=tk.BOTH, expand=True)
        self.canvas_widget = None

    def _update_display(self):
        self.player_label.config(text=str(self.player_score))
        self.computer_label_score.config(text=str(self.computer_score))
        self.ties_label.config(text=str(self.ties))

    def reset_scores(self):
        self.player_score = 0
        self.computer_score = 0
        self.ties = 0
        self.computer_choices = {'rock': 0, 'paper': 0, 'scissors': 0}
        self._update_display()
        self.result_label.config(text='Scores reset! Make your move')
        if self.canvas_widget:
            self.canvas_widget.get_tk_widget().destroy()
            self.canvas_widget = None

    def show_chart(self):
        if not self.canvas_widget:
            fig, ax = plt.subplots(figsize=(5, 3), dpi=100)
            choices = list(self.computer_choices.keys())
            counts = list(self.computer_choices.values())
            colors = ['#ff9999', '#66b3ff', '#99ff99']
            ax.bar(choices, counts, color=colors, edgecolor='black', linewidth=1.5)
            ax.set_ylabel('Frequency', fontsize=11, fontweight='bold')
            ax.set_title('Computer Choice Distribution', fontsize=12, fontweight='bold')
            ax.set_ylim(0, max(counts) + 2 if max(counts) > 0 else 5)
            fig.tight_layout()
            self.canvas_widget = FigureCanvasTkAgg(fig, master=self.chart_frame)
            self.canvas_widget.draw()
            self.canvas_widget.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        else:
            self.canvas_widget.get_tk_widget().destroy()
            self.canvas_widget = None

    def play(self, choice):
        computer_choice = get_computer_choice()
        self.computer_choices[computer_choice] += 1
        self.computer_choice_label.config(text=f'Computer chose: {computer_choice}')
        result = determine_winner(choice, computer_choice)
        if result == 'tie':
            self.ties += 1
            self.result_label.config(text="It's a tie!")
        elif result == 'player':
            self.player_score += 1
            self.result_label.config(text='You win! ✓')
        else:
            self.computer_score += 1
            self.result_label.config(text='Computer wins!')
        self._update_display()


if __name__ == '__main__':
    if 'cli' in sys.argv or tk is None:
        run_cli()
    else:
        root = tk.Tk()
        app = RPSApp(root)
        root.mainloop()