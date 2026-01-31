"""
Modern Animated Calculator
A beautiful GUI calculator with smooth animations and modern design
"""

import tkinter as tk
from tkinter import font
import math

class ModernCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Modern Calculator")
        self.root.geometry("400x600")
        self.root.resizable(False, False)
        self.root.configure(bg='#1a1a2e')
        
        # Variables
        self.expression = ""
        self.result_var = tk.StringVar()
        self.result_var.set("0")
        self.history_var = tk.StringVar()
        self.history_var.set("")
        
        # Animation variables
        self.button_animations = {}
        
        # Create UI
        self.create_display()
        self.create_buttons()
        
        # Bind keyboard
        self.root.bind('<Key>', self.key_press)
        self.root.bind('<Return>', lambda e: self.calculate())
        self.root.bind('<BackSpace>', lambda e: self.backspace())
        self.root.bind('<Escape>', lambda e: self.clear())
        
    def create_display(self):
        """Create the display area"""
        display_frame = tk.Frame(self.root, bg='#1a1a2e', pady=20)
        display_frame.pack(fill=tk.BOTH, expand=False)
        
        # History display
        history_label = tk.Label(
            display_frame,
            textvariable=self.history_var,
            bg='#1a1a2e',
            fg='#6c757d',
            font=('Segoe UI', 14),
            anchor='e',
            padx=20
        )
        history_label.pack(fill=tk.BOTH)
        
        # Main display
        self.display = tk.Label(
            display_frame,
            textvariable=self.result_var,
            bg='#1a1a2e',
            fg='#ffffff',
            font=('Segoe UI', 36, 'bold'),
            anchor='e',
            padx=20,
            pady=10
        )
        self.display.pack(fill=tk.BOTH)
        
    def create_buttons(self):
        """Create calculator buttons"""
        button_frame = tk.Frame(self.root, bg='#1a1a2e')
        button_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Button layout
        buttons = [
            ['C', '⌫', '%', '/'],
            ['7', '8', '9', '*'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['±', '0', '.', '=']
        ]
        
        # Button colors
        operator_color = '#ff6b6b'
        operator_hover = '#ff5252'
        number_color = '#2d3250'
        number_hover = '#3d4260'
        special_color = '#16213e'
        special_hover = '#1f2c4a'
        equals_color = '#4ecdc4'
        equals_hover = '#45b8b0'
        
        for i, row in enumerate(buttons):
            for j, button_text in enumerate(row):
                # Determine button color
                if button_text in ['/', '*', '-', '+']:
                    bg_color = operator_color
                    hover_color = operator_hover
                elif button_text == '=':
                    bg_color = equals_color
                    hover_color = equals_hover
                elif button_text in ['C', '⌫', '%', '±']:
                    bg_color = special_color
                    hover_color = special_hover
                else:
                    bg_color = number_color
                    hover_color = number_hover
                
                btn = tk.Button(
                    button_frame,
                    text=button_text,
                    bg=bg_color,
                    fg='white',
                    font=('Segoe UI', 18, 'bold'),
                    border=0,
                    cursor='hand2',
                    activebackground=hover_color,
                    activeforeground='white'
                )
                
                btn.grid(row=i, column=j, sticky='nsew', padx=3, pady=3)
                
                # Bind events
                btn.bind('<Button-1>', lambda e, t=button_text: self.on_button_click(t))
                btn.bind('<Enter>', lambda e, b=btn, hc=hover_color: self.on_hover(b, hc))
                btn.bind('<Leave>', lambda e, b=btn, bc=bg_color: self.on_leave(b, bc))
                
                # Configure grid
                button_frame.grid_rowconfigure(i, weight=1)
                button_frame.grid_columnconfigure(j, weight=1)
    
    def on_hover(self, button, color):
        """Animate button on hover"""
        button.config(bg=color)
        self.animate_scale(button, 1.05)
    
    def on_leave(self, button, color):
        """Animate button on leave"""
        button.config(bg=color)
        self.animate_scale(button, 1.0)
    
    def animate_scale(self, widget, scale):
        """Simple scale animation effect"""
        # This creates a visual "pop" effect
        current_font = widget.cget('font')
        if scale > 1.0:
            widget.config(font=('Segoe UI', 19, 'bold'))
        else:
            widget.config(font=('Segoe UI', 18, 'bold'))
    
    def on_button_click(self, char):
        """Handle button click"""
        self.animate_button_press()
        
        if char == 'C':
            self.clear()
        elif char == '⌫':
            self.backspace()
        elif char == '=':
            self.calculate()
        elif char == '±':
            self.toggle_sign()
        else:
            self.append_to_expression(char)
    
    def animate_button_press(self):
        """Animate display on button press"""
        self.display.config(fg='#4ecdc4')
        self.root.after(100, lambda: self.display.config(fg='#ffffff'))
    
    def append_to_expression(self, char):
        """Add character to expression"""
        if self.expression == "0" or self.expression == "Error":
            self.expression = ""
        
        self.expression += str(char)
        self.result_var.set(self.expression)
    
    def clear(self):
        """Clear the display"""
        self.expression = ""
        self.result_var.set("0")
        self.history_var.set("")
        self.animate_clear()
    
    def animate_clear(self):
        """Animate clear action"""
        self.display.config(fg='#ff6b6b')
        self.root.after(100, lambda: self.display.config(fg='#ffffff'))
    
    def backspace(self):
        """Remove last character"""
        if self.expression and self.expression != "Error":
            self.expression = self.expression[:-1]
            if not self.expression:
                self.result_var.set("0")
            else:
                self.result_var.set(self.expression)
    
    def toggle_sign(self):
        """Toggle positive/negative"""
        if self.expression and self.expression != "Error":
            try:
                value = float(self.expression)
                value = -value
                self.expression = str(value)
                self.result_var.set(self.expression)
            except:
                pass
    
    def calculate(self):
        """Calculate the expression"""
        if not self.expression or self.expression == "Error":
            return
        
        try:
            # Store history
            self.history_var.set(self.expression)
            
            # Replace symbols for evaluation
            expression = self.expression.replace('×', '*').replace('÷', '/')
            
            # Calculate
            result = eval(expression)
            
            # Format result
            if isinstance(result, float):
                if result.is_integer():
                    result = int(result)
                else:
                    result = round(result, 8)
            
            self.expression = str(result)
            self.result_var.set(self.expression)
            self.animate_result()
            
        except ZeroDivisionError:
            self.result_var.set("Cannot divide by 0")
            self.expression = "Error"
            self.animate_error()
        except Exception as e:
            self.result_var.set("Error")
            self.expression = "Error"
            self.animate_error()
    
    def animate_result(self):
        """Animate successful calculation"""
        colors = ['#4ecdc4', '#45b8b0', '#ffffff']
        self.cycle_colors(colors, 0)
    
    def animate_error(self):
        """Animate error"""
        colors = ['#ff6b6b', '#ff5252', '#ffffff']
        self.cycle_colors(colors, 0)
    
    def cycle_colors(self, colors, index):
        """Cycle through colors for animation"""
        if index < len(colors):
            self.display.config(fg=colors[index])
            self.root.after(150, lambda: self.cycle_colors(colors, index + 1))
    
    def key_press(self, event):
        """Handle keyboard input"""
        key = event.char
        if key.isdigit() or key in ['+', '-', '*', '/', '.', '%']:
            self.append_to_expression(key)

def main():
    root = tk.Tk()
    calculator = ModernCalculator(root)
    root.mainloop()

if __name__ == "__main__":
    main()
