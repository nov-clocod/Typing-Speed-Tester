from tkinter import *
import random
import time

window = Tk()
window.title("Typing Speed Tester")
window.config(padx=50, pady=50)
window.geometry("600x250")

sample_text = ["The quick brown fox jumps over the lazy dog",
               "Like air own sit wonder base ready he pattern over well farm stay hundred",
               "Pull spell speed quick these eye true remember down fast top your of south",
               "What a beautiful day it is on the beach, here in beautiful and sunny Hawaii",
               "The quick movement of the enemy would finally make a decisive stand",
               ]

random_text = random.choice(sample_text)

def start_timer(event):
    global start_time
    start_time = time.time()
    txt_input.unbind("<KeyPress>")

def end():
    end_time = time.time()
    words = random_text.split()
    num_words = len(words)
    type_time = end_time - start_time
    wpm = (num_words / type_time) * 60
    wpm_label.config(text=f"Your WPM is: {round(wpm, 2)}")

    correct_text = 0
    min_len = min(len(random_text), len(txt_input.get()))

    for i in range(min_len):
        if random_text[i] == txt_input.get()[i]:
            correct_text += 1

    if len(random_text) > 0:
        accuracy = (correct_text / len(random_text)) * 100
    else:
        accuracy = 0

    acc_label.config(text=f"Your accuracy is: {round(accuracy, 2)}")

def restart():
    global start_time, random_text
    start_time = time.time()
    random_text = random.choice(sample_text)
    txt.config(text=random_text)
    txt_input.delete(0, END)

txt = Label(text=random_text)
txt.pack()

txt_input = Entry()
txt_input.config(width=len(random_text))
txt_input.bind("<KeyPress>", start_timer)
txt_input.pack(pady=10)
txt_input.focus()

end_result = Button(text="End & Get Results", command = end)
end_result.pack()

wpm_label = Label(text="", fg = "green")
wpm_label.pack()

acc_label = Label(text="", fg = "red")
acc_label.pack()

restart_bttn = Button(text="Restart", command=restart)
restart_bttn.place(x=400, y=100)

window.mainloop()