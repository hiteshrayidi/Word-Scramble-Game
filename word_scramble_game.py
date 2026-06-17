import tkinter as tk
from tkinter import messagebox
import random
class WordScrambleGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Word Scramble Game")
        self.root.geometry("500x350")
        self.root.resizable(False, False)
        self.words = [
            "python", "computer", "programming", "keyboard",
            "internet", "developer", "software",
            "database", "network", "algorithm"
        ]
        self.score = 0
        tk.Label(
            root,
            text="Word Scramble Game",
            font=("Arial", 20, "bold")
        ).pack(pady=10)
        self.score_label = tk.Label(
            root,
            text="Score: 0",
            font=("Arial", 14)
        )
        self.score_label.pack()
        self.word_label = tk.Label(
            root,
            text="",
            font=("Arial", 24, "bold")
        )
        self.word_label.pack(pady=2)
        self.entry = tk.Entry(
            root,
            font=("Arial", 16),
            justify="center"
        )
        self.entry.pack(pady=10)
        tk.Button(
            root,
            text="Check Answer",
            font=("Arial", 12),
            command=self.check_answer
        ).pack(pady=5)
        tk.Button(
            root,
            text="New Word",
            font=("Arial", 12),
            command=self.new_word
        ).pack(pady=5)
        self.result_label = tk.Label(
            root,
            text="",
            font=("Arial", 12)
        )
        self.result_label.pack(pady=10)
        self.new_word()
    def scramble_word(self, word):
        letters = list(word)
        while True:
            random.shuffle(letters)
            scrambled = "".join(letters)
            if scrambled != word:
                return scrambled
    def new_word(self):
        self.current_word = random.choice(self.words)
        scrambled = self.scramble_word(self.current_word)
        self.word_label.config(text=scrambled)
        self.entry.delete(0, tk.END)
        self.result_label.config(text="")
    def check_answer(self):
        guess = self.entry.get().lower().strip()
        if guess == self.current_word:
            self.score += 1
            self.score_label.config(text=f"Score: {self.score}")
            self.result_label.config(
                text="Correct!",
                fg="green"
            )
            self.root.after(1000, self.new_word)
        else:
            self.result_label.config(
                text=f"Wrong! Correct word: {self.current_word}",
                fg="red"
            )
root = tk.Tk()
game = WordScrambleGame(root)
root.mainloop()