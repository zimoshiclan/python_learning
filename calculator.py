import tkinter as tk
from tkinter import ttk

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Calculator")
        
        # This is our 'Backpack' (State)
        self.first_number = None
        self.operation = None

        # 1. Create the Display
        self.display = ttk.Entry(root, font=("Arial", 18), justify='right')
        self.display.grid(row=0, column=0, columnspan=4, sticky="nsew")

        # 2. Create the Buttons
        self.create_buttons()

    def create_buttons(self):
        # We can use a list to define our button labels
        buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            'C', '0', '=', '+'
        ]
        
        row = 1
        col = 0
        for button in buttons:
            # We use lambda so we can pass the specific button text to the function
            ttk.Button(self.root, text=button, 
                       command=lambda b=button: self.on_click(b)).grid(row=row, column=col, sticky="nsew")
            col += 1
            if col > 3:
                col = 0
                row += 1

    def on_click(self, char):
        if char == 'C':
            self.display.delete(0, tk.END)
        elif char == '=':
            self.calculate_result()
        elif char in ['+', '-', '*', '/']:
            self.first_number = float(self.display.get())
            self.operation = char
            self.display.delete(0, tk.END)
        else:
            self.display.insert(tk.END, char)

    def calculate_result(self):
        second_number = float(self.display.get())
        if self.operation == '+':
            result = self.first_number + second_number
        # ... add other math operations here ...
        
        self.display.delete(0, tk.END)
        self.display.insert(0, str(result))

# Run the app
root = tk.Tk()
app = Calculator(root)
root.mainloop()