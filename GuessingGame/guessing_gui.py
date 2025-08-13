import tkinter as tk
from random import randint

class GuessingGame:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Guessing Game")
        self.window.geometry("400x300")
        
        self.number = randint(1, 100)
        self.guesses = [0]
        self.count = 0
        
        # Title
        tk.Label(self.window, text="Guessing Game", font=("Arial", 16)).pack(pady=10)
        
        # Instructions
        tk.Label(self.window, text="Guess a number between 1-100").pack()
        
        # Entry
        self.entry = tk.Entry(self.window, font=("Arial", 14))
        self.entry.pack(pady=10)
        
        # Button
        tk.Button(self.window, text="Guess", command=self.make_guess).pack(pady=5)
        
        # Result
        self.result_label = tk.Label(self.window, text="", font=("Arial", 12))
        self.result_label.pack(pady=10)
        
        # Reset button
        tk.Button(self.window, text="New Game", command=self.reset_game).pack(pady=5)
        
        self.entry.bind('<Return>', lambda e: self.make_guess())
    
    def make_guess(self):
        try:
            guess = int(self.entry.get())
            self.count += 1
            self.guesses.append(guess)
            
            if guess == self.number:
                self.result_label.config(text=f"Congratulations! You got it in {self.count} guesses!", fg="green")
            elif guess < 1 or guess > 100:
                self.result_label.config(text="OUT OF BOUNDS", fg="red")
            elif len(self.guesses) == 2:
                if abs(guess - self.number) <= 10:
                    self.result_label.config(text="WARM!", fg="orange")
                else:
                    self.result_label.config(text="COLD!", fg="blue")
            else:
                if abs(guess - self.number) < abs(self.guesses[-2] - self.number):
                    self.result_label.config(text="WARMER!", fg="orange")
                else:
                    self.result_label.config(text="COLDER!", fg="blue")
            
            self.entry.delete(0, tk.END)
        except ValueError:
            self.result_label.config(text="Please enter a valid number", fg="red")
    
    def reset_game(self):
        self.number = randint(1, 100)
        self.guesses = [0]
        self.count = 0
        self.result_label.config(text="")
        self.entry.delete(0, tk.END)
    
    def run(self):
        self.window.mainloop()

if __name__ == "__main__":
    game = GuessingGame()
    game.run()