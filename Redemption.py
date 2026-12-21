
import tkinter as tk
import random

# ----------------------------------
# WINDOW SETUP
# ----------------------------------

root = tk.Tk()
root.title("A Little Apology for Gracie ❤️")
root.geometry("650x620")
root.resizable(False, False)
root.config(bg="misty rose")

BG = "misty rose"

message_label = tk.Label(
    root,
    text="",
    font=("Georgia", 16),
    bg=BG,
    fg="dark red",
    justify="center",
    wraplength=570
)
message_label.pack(pady=(35, 15))

poem_label = tk.Label(
    root,
    text="",
    font=("Times New Roman", 15, "italic"),
    bg=BG,
    fg="purple",
    justify="center"
)
poem_label.pack(pady=15)

canvas = tk.Canvas(
    root,
    width=620,
    height=220,
    bg=BG,
    highlightthickness=0
)
canvas.pack(pady=5)

# ----------------------------------
# TYPEWRITER EFFECT
# ----------------------------------

def type_message(label, message, callback=None, delay=45):
    label.config(text="")

    def show_character(index):
        if index <= len(message):
            label.config(text=message[:index])
            root.after(delay, show_character, index + 1)
        elif callback:
            callback()

    show_character(0)


# ----------------------------------
# FLOATING HEARTS ANIMATION
# ----------------------------------

def floating_hearts():
    colors = ["red", "deep pink", "hot pink", "purple", "magenta"]

    hearts = []

    for _ in range(25):
        x = random.randint(30, 590)
        y = random.randint(100, 220)

        heart = canvas.create_text(
            x, y,
            text=random.choice(["❤️", "💕", "💗", "💖"]),
            font=("Arial", random.randint(14, 25)),
            fill=random.choice(colors)
        )

        hearts.append(heart)

    def animate(step=0):
        if step < 60:
            for heart in hearts:
                canvas.move(heart, 0, -2)

                coords = canvas.coords(heart)
                if coords and coords[1] < 0:
                    canvas.coords(
                        heart,
                        random.randint(30, 590),
                        220
                    )

            root.after(60, animate, step + 1)

    animate()


# ----------------------------------
# BUTTON RESPONSES
# ----------------------------------

def say_forgiven():
    btn_yes.place_forget()
    btn_time.place_forget()

    poem_label.config(text="")
    message_label.config(fg="green")

    type_message(
        message_label,
        "Thank you, Gracie. ❤️🥹\n\n"
        "You have no idea how much this means to me.\n"
        "I promise to learn from this and do better.\n\n"
        "Here's to a fresh start and a beautiful new year. ❤️",
        callback=floating_hearts
    )


def need_time():
    btn_yes.place_forget()
    btn_time.place_forget()

    poem_label.config(text="")
    message_label.config(fg="dark slate gray")

    type_message(
        message_label,
        "I understand, Gracie. ❤️\n\n"
        "I know forgiveness cannot be rushed or demanded.\n"
        "Take all the time you need.\n\n"
        "I genuinely wish you nothing but happiness, "
        "and I hope someday we can make things right."
    )


# ----------------------------------
# BUTTONS
# ----------------------------------

btn_yes = tk.Button(
    root,
    text="I forgive you ❤️",
    font=("Helvetica", 13, "bold"),
    bg="lightgreen",
    fg="dark green",
    activebackground="pale green",
    command=say_forgiven,
    padx=15,
    pady=8,
    relief="flat",
    cursor="hand2"
)

btn_time = tk.Button(
    root,
    text="I need more time 💗",
    font=("Helvetica", 13, "bold"),
    bg="lightcoral",
    fg="white",
    activebackground="salmon",
    command=need_time,
    padx=15,
    pady=8,
    relief="flat",
    cursor="hand2"
)


# ----------------------------------
# THE APOLOGY STORY
# ----------------------------------

def apology_story():

    messages = [
        ("Hey Gracie... 🌸\n\nThere's something I've been wanting to tell you.",
         message_label, 4500),

        ("I know things haven't been the same since that time you needed my help...",
         message_label, 4500),

        ("And I know I disappointed you when you were counting on me. 💔",
         message_label, 4500),

        ("I've thought about it countless times, and honestly, "
         "I wish I had handled things differently.",
         message_label, 5000),

        ("I am not here to make excuses or pretend that nothing happened. "
         "I simply want you to know that I am genuinely sorry.",
         message_label, 6000),

        ("I've been trying to reach out because having things "
         "left this way between us doesn't sit right with me.",
         message_label, 5500),

        ("\nIf I could turn back the clock, I would show up differently "
         "when you needed me. Unfortunately, I can't change what happened, "
         "but I can sincerely apologise for it.",
         message_label, 6500),

        ("\nSome things are worth apologising for, "
         "even when finding the right words isn't easy.",
         poem_label, 5500),

        ("\nA mistake was made,\nA moment went wrong,\n"
         "But a genuine apology\nCan still be strong.\n\n"
         "I cannot undo yesterday,\nOr change what came to be,\n"
         "But I hope there's room for forgiveness,\nAnd a fresh start for you and me. ❤️",
         poem_label, 7500),

        ("Gracie, this is honestly my last attempt to reach out "
         "and make things right before the year ends.",
         message_label, 6000),

        ("I don't expect you to forget what happened overnight, "
         "and I don't want you to feel obligated to forgive me.",
         message_label, 5500),

        ("I just hope we don't carry this disappointment "
         "and misunderstanding into another year.",
         message_label, 5000),

        ("So, Gracie... 🥺❤️",
         message_label, 3500),

        ("Can we end this year on a clean slate? ❤️",
         message_label, 3000)
    ]

    def play_message(index=0):

        if index < len(messages):
            message, label, pause = messages[index]

            type_message(
                label,
                message,
                callback=lambda: root.after(
                    pause,
                    lambda: play_message(index + 1)
                )
            )

        else:
            btn_yes.place(x=145, y=560)
            btn_time.place(x=345, y=560)

    play_message()


# ----------------------------------
# START THE EXPERIENCE
# ----------------------------------

root.after(1000, apology_story)

root.mainloop()