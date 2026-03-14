import tkinter as tk

# Function to display numbers on screen
def click(event):
    text = event.widget.cget("text")
    
    if text == "=":
        try:
            result = str(eval(screen.get()))
            screen.set(result)
        except:
            screen.set("Error")

    elif text == "C":
        screen.set("")

    elif text == "DEL":
        current = screen.get()
        screen.set(current[:-1])   # remove last character

    else:
        screen.set(screen.get() + text)


# Create main window
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("300x400")

# Screen
screen = tk.StringVar()
entry = tk.Entry(root, textvar=screen, font="Arial 20", justify="right")
entry.pack(fill="both", ipadx=8, ipady=15, padx=10, pady=10)

# Button layout
buttons = [
    ['7','8','9','/'],
    ['4','5','6','*'],
    ['1','2','3','-'],
    ['0','.','=','+'],
    ['C','DEL']
]

for row in buttons:
    frame = tk.Frame(root)
    frame.pack(expand=True, fill="both")
    
    for btn in row:
        b = tk.Button(frame, text=btn, font="Arial 15")
        b.pack(side="left", expand=True, fill="both")
        b.bind("<Button-1>", click)

root.mainloop()       