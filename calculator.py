import tkinter as tk
from tkinter import ttk
import math
import logging
from datetime import datetime

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("300x400")
        self.root.resizable(False, False)
        
        # Setup logging
        self.setup_logging()
        
        # Calculator state
        self.current = "0"
        self.total = 0
        self.input_value = True
        self.operator = ""
        self.result = False
        
        # Create display
        self.create_display()
        
        # Create buttons
        self.create_buttons()
        
        # Configure grid weights
        for i in range(6):
            self.root.grid_rowconfigure(i, weight=1)
        for i in range(5):
            self.root.grid_columnconfigure(i, weight=1)
    
    def setup_logging(self):
        """Setup logging configuration for debugging button clicks"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('calculator_debug.log'),
                logging.StreamHandler()  # Also print to console
            ]
        )
        self.logger = logging.getLogger(__name__)
        self.logger.info("Calculator initialized - logging started")
    
    def create_display(self):
        # Display frame
        display_frame = tk.Frame(self.root, bg='black', height=80)
        display_frame.grid(row=0, column=0, columnspan=5, sticky='ew', padx=5, pady=5)
        display_frame.grid_propagate(False)
        
        # Display label
        self.display_var = tk.StringVar()
        self.display_var.set("0")
        self.display = tk.Label(
            display_frame,
            textvariable=self.display_var,
            font=('Arial', 20, 'bold'),
            bg='black',
            fg='white',
            anchor='e',
            padx=10,
            pady=10
        )
        self.display.pack(fill='both', expand=True)
    
    def create_buttons(self):
        # Button configuration
        buttons = [
            ('C', 1, 0, 'clear'),
            ('±', 1, 1, 'sign'),
            ('%', 1, 2, 'percent'),
            ('÷', 1, 3, 'operator'),
            ('7', 2, 0, 'number'),
            ('8', 2, 1, 'number'),
            ('9', 2, 2, 'number'),
            ('×', 2, 3, 'operator'),
            ('4', 3, 0, 'number'),
            ('5', 3, 1, 'number'),
            ('6', 3, 2, 'number'),
            ('-', 3, 3, 'operator'),
            ('1', 4, 0, 'number'),
            ('2', 4, 1, 'number'),
            ('3', 4, 2, 'number'),
            ('+', 4, 3, 'operator'),
            ('0', 5, 0, 'number_zero'),
            ('.', 5, 1, 'decimal'),
            ('=', 5, 2, 'equals'),
        ]
        
        # Create buttons
        for text, row, col, btn_type in buttons:
            if btn_type == 'number_zero':
                btn = tk.Button(
                    self.root,
                    text=text,
                    font=('Arial', 14, 'bold'),
                    bg='#4A4A4A',
                    fg='white',
                    relief='raised',
                    bd=2,
                    command=lambda t=text: self.button_click(t)
                )
                btn.grid(row=row, column=col, columnspan=2, sticky='nsew', padx=2, pady=2)
            else:
                btn = tk.Button(
                    self.root,
                    text=text,
                    font=('Arial', 14, 'bold'),
                    bg=self.get_button_color(btn_type),
                    fg='white',
                    relief='raised',
                    bd=2,
                    command=lambda t=text: self.button_click(t)
                )
                btn.grid(row=row, column=col, sticky='nsew', padx=2, pady=2)
    
    def get_button_color(self, btn_type):
        colors = {
            'clear': '#FF6B6B',
            'sign': '#4A4A4A',
            'percent': '#4A4A4A',
            'operator': '#FF9500',
            'number': '#4A4A4A',
            'decimal': '#4A4A4A',
            'equals': '#FF9500'
        }
        return colors.get(btn_type, '#4A4A4A')
    
    def button_click(self, value):
        """Handle button clicks with logging"""
        self.logger.info(f"Button clicked: '{value}' | Current display: '{self.current}' | Operator: '{self.operator}' | Total: {self.total}")
        
        if value.isdigit():
            self.number_input(value)
        elif value == '.':
            self.decimal_input()
        elif value in ['+', '-', '×', '÷']:
            self.operator_input(value)
        elif value == '=':
            self.calculate()
        elif value == 'C':
            self.clear()
        elif value == '±':
            self.toggle_sign()
        elif value == '%':
            self.percent()
        
        self.logger.info(f"After processing '{value}' | New display: '{self.current}' | Input_value: {self.input_value} | Result: {self.result}")
    
    def number_input(self, num):
        if self.result:
            self.current = "0"
            self.result = False
        
        if self.current == "0" or not self.input_value:
            self.current = num
        else:
            self.current += num
        
        self.update_display()
        self.input_value = True
    
    def decimal_input(self):
        if self.result:
            self.current = "0"
            self.result = False
        
        if not self.input_value:
            self.current = "0."
        elif '.' not in self.current:
            self.current += '.'
        
        self.update_display()
        self.input_value = True
    
    def operator_input(self, op):
        if self.input_value:
            if self.operator and not self.result:
                self.calculate()
            else:
                self.total = float(self.current)
        
        # Check for division by zero when setting operator
        if op == '÷' and float(self.current) == 0 and self.total != 0:
            self.display_var.set("Undefined")
            self.logger.warning("Division by zero attempted")
            return
        
        self.operator = op
        self.input_value = False
        self.result = False
    
    def calculate(self):
        if self.operator and self.input_value:
            try:
                if self.operator == '+':
                    self.total += float(self.current)
                elif self.operator == '-':
                    self.total -= float(self.current)
                elif self.operator == '×':
                    self.total *= float(self.current)
                elif self.operator == '÷':
                    if float(self.current) != 0:
                        self.total /= float(self.current)
                    else:
                        self.display_var.set("Undefined")
                        self.logger.warning("Division by zero attempted")
                        return
                
                # Format result
                if self.total == int(self.total):
                    self.current = str(int(self.total))
                else:
                    self.current = str(self.total)
                
                self.update_display()
                self.operator = ""
                self.input_value = False
                self.result = True
                
            except:
                self.display_var.set("Error")
    
    def clear(self):
        self.current = "0"
        self.total = 0
        self.operator = ""
        self.input_value = True
        self.result = False
        self.update_display()
        self.logger.info("Calculator cleared")
    
    def toggle_sign(self):
        if self.current != "0":
            if self.current.startswith('-'):
                self.current = self.current[1:]
            else:
                self.current = '-' + self.current
            self.update_display()
    
    def percent(self):
        try:
            self.current = str(float(self.current) / 100)
            self.update_display()
        except:
            self.display_var.set("Error")
    
    def update_display(self):
        """Update the display and log the change"""
        # Limit display length
        if len(self.current) > 12:
            self.current = self.current[:12]
        
        self.display_var.set(self.current)
        self.logger.info(f"Display updated to: '{self.current}'")

def main():
    root = tk.Tk()
    calculator = Calculator(root)
    root.mainloop()

if __name__ == "__main__":
    main()
