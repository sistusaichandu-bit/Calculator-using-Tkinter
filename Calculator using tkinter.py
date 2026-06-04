from tkinter import *

# WINDOW
window = Tk()
window.title("Calculator")
window.geometry("400x420")
window.resizable(False, False)

# ENTRY BOX
e = Entry(window, width=25, borderwidth=5, font=("Arial", 18))
e.grid(row=0, column=0, columnspan=3, padx=10, pady=10)

# FUNCTIONS
def click(num):
    current = e.get()
    e.delete(0, END)
    e.insert(0, str(current) + str(num))

def clear():
    e.delete(0, END)

def add():
    global first_num, operation
    first_num = int(e.get())
    operation = "add"
    e.delete(0, END)

def subtract():
    global first_num, operation
    first_num = int(e.get())
    operation = "sub"
    e.delete(0, END)

def multiply():
    global first_num, operation
    first_num = int(e.get())
    operation = "mul"
    e.delete(0, END)

def divide():
    global first_num, operation
    first_num = int(e.get())
    operation = "div"
    e.delete(0, END)

def equal():
    try:
        second_num = int(e.get())
        e.delete(0, END)

        if operation == "add":
            result = first_num + second_num
        elif operation == "sub":
            result = first_num - second_num
        elif operation == "mul":
            result = first_num * second_num
        elif operation == "div":
            result = first_num / second_num

        e.insert(0, result)

    except Exception:
        e.delete(0, END)
        e.insert(0, "Error")

# NUMBER BUTTONS
Button(window, text="1", width=10, command=lambda: click(1)).grid(row=1, column=0)
Button(window, text="2", width=10, command=lambda: click(2)).grid(row=1, column=1)
Button(window, text="3", width=10, command=lambda: click(3)).grid(row=1, column=2)

Button(window, text="4", width=10, command=lambda: click(4)).grid(row=2, column=0)
Button(window, text="5", width=10, command=lambda: click(5)).grid(row=2, column=1)
Button(window, text="6", width=10, command=lambda: click(6)).grid(row=2, column=2)

Button(window, text="7", width=10, command=lambda: click(7)).grid(row=3, column=0)
Button(window, text="8", width=10, command=lambda: click(8)).grid(row=3, column=1)
Button(window, text="9", width=10, command=lambda: click(9)).grid(row=3, column=2)

Button(window, text="0", width=10, command=lambda: click(0)).grid(row=4, column=1)

# ---------------- OPERATION BUTTONS ---------------- #
Button(window, text="+", width=10, command=add).grid(row=4, column=0)
Button(window, text="-", width=10, command=subtract).grid(row=4, column=2)

Button(window, text="*", width=10, command=multiply).grid(row=5, column=0)
Button(window, text="/", width=10, command=divide).grid(row=5, column=1)

Button(window, text="=", width=10, command=equal).grid(row=5, column=2)

# CLEAR BUTTON 
Button(window, text="Clear", width=32, command=clear).grid(
    row=6, column=0, columnspan=3, pady=10
)

# MAIN LOOP
window.mainloop()