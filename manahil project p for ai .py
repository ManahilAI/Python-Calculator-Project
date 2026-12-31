import tkinter as tk

root = tk.Tk()
root.title("Calculator")
root.configure(bg="#f0f0f0")


equation = tk.StringVar()

def button_click(num):
    current = equation.get()
    new_equation = current + str(num)
    equation.set(new_equation)

def calculate():
    try:
        result = eval(equation.get())
        equation.set(result)
    except:
        equation.set("Error")

def clear():
    equation.set("")

display = tk.Entry(root, textvariable=equation, font=('Segoe UI', 24), bd=5, relief='flat', 
                   justify='right', bg='white', fg='#212121')
display.grid(row=0, column=0, columnspan=4, ipadx=8, ipady=20, padx=10, pady=10)

buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('+', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('-', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('×', 3, 3),
    ('(', 4, 0), ('0', 4, 1), (')', 4, 2), ('÷', 4, 3),
]

for (text, row, col) in buttons:
    if text in {'+', '-', '×', '÷'}:
        bg = '#009688'
        fg = '#ffffff'
    else:
        bg = '#e0f7fa'
        fg = '#212121'

    button = tk.Button(root, text=text, fg=fg, bg=bg, font=('Segoe UI', 18), 
                       width=5, height=2, 
                       command=lambda t=text: button_click(t.replace('×', '*').replace('÷', '/')))
    button.grid(row=row, column=col, padx=5, pady=5)

clear_button = tk.Button(root, text='Clear', fg='#000000', bg='#ffc107', 
                         font=('Segoe UI', 18), width=11, height=2, command=clear)
clear_button.grid(row=5, column=0, columnspan=2, padx=5, pady=5)

equal_button = tk.Button(root, text='=', fg='#ffffff', bg='#3f51b5', 
                         font=('Segoe UI', 18, 'bold'), width=11, height=2, command=calculate)
equal_button.grid(row=5, column=2, columnspan=2, padx=5, pady=5)

footer_label = tk.Label(root, text="Muhammad Umair Waseem & Muhammad Sabeeh", 
                        font=('Segoe UI', 10), bg='#f0f0f0')
footer_label.grid(row=6, column=0, columnspan=4, pady=5)

root.mainloop()
