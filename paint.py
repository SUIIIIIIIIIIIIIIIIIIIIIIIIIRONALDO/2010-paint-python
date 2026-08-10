import tkinter as tk
from tkinter import messagebox, filedialog
import webbrowser
import urllib.parse
import secrets

# -------------------------
# My Paint
# -------------------------

window = tk.Tk()
window.title("My Paint")
window.geometry("1000x700")

OWNER_EMAIL = "alexmsteigerwalt@outlook.com"

color = "black"
premium = False


# -------------------------
# Drawing
# -------------------------

def choose_color(new_color):
    global color
    color = new_color


def eraser():
    global color
    color = "white"


def draw(event):
    size = brush_size.get()

    canvas.create_oval(
        event.x - size,
        event.y - size,
        event.x + size,
        event.y + size,
        fill=color,
        outline=color
    )


# -------------------------
# Save
# -------------------------

def save_picture():
    if not premium:
        messagebox.showinfo(
            "Premium Feature",
            "Saving pictures is a Premium feature."
        )
        return

    filename = filedialog.asksaveasfilename(
        title="Save your picture",
        defaultextension=".ps",
        filetypes=[
            ("Paint file", "*.ps"),
            ("All files", "*.*")
        ]
    )

    if filename:
        canvas.postscript(file=filename)

        messagebox.showinfo(
            "Saved!",
            "Your picture was saved!"
        )


# -------------------------
# Premium Request
# -------------------------

def premium_request():

    box = tk.Toplevel(window)
    box.title("My Paint Premium")
    box.geometry("450x350")
    box.resizable(False, False)

    tk.Label(
        box,
        text="⭐ My Paint Premium",
        font=("Arial", 22, "bold")
    ).pack(pady=20)

    tk.Label(
        box,
        text="$2/month",
        font=("Arial", 14)
    ).pack()

    tk.Label(
        box,
        text="Enter your email address:"
    ).pack(pady=(20, 5))

    email_box = tk.Entry(box, width=40)
    email_box.pack()

    def send_request():

        user_email = email_box.get().strip()

        if "@" not in user_email:
            messagebox.showerror(
                "Invalid Email",
                "Please enter a valid email address."
            )
            return

        subject = "My Paint Premium Request"

        body = f"""Hello,

Someone requested My Paint Premium.

Requester email:
{user_email}

Please review this request.

If you approve this request, create an approval code in the Owner Panel.

My Paint
"""

        outlook_url = (
            "mailto:"
            + urllib.parse.quote(OWNER_EMAIL)
            + "?subject="
            + urllib.parse.quote(subject)
            + "&body="
            + urllib.parse.quote(body)
        )

        webbrowser.open(outlook_url)

        messagebox.showinfo(
            "Request Created",
            "The request was opened in Outlook."
        )

        box.destroy()

    tk.Button(
        box,
        text="📧 Request Premium",
        command=send_request,
        width=25,
        height=2
    ).pack(pady=20)


# -------------------------
# Owner Panel
# -------------------------

def owner_panel():

    box = tk.Toplevel(window)
    box.title("Owner Panel")
    box.geometry("450x400")
    box.resizable(False, False)

    tk.Label(
        box,
        text="🔐 Owner Panel",
        font=("Arial", 22, "bold")
    ).pack(pady=20)

    tk.Label(
        box,
        text="Generate a Premium approval code"
    ).pack(pady=10)

    code_label = tk.Label(
        box,
        text="No code generated",
        font=("Courier", 16, "bold")
    )

    code_label.pack(pady=20)

    def generate_code():

        code = (
            "PAINT-"
            + secrets.token_hex(4).upper()
        )

        code_label.config(text=code)

    tk.Button(
        box,
        text="🔑 Generate Code",
        command=generate_code,
        width=25,
        height=2
    ).pack(pady=10)

    tk.Label(
        box,
        text="Give this code only to the person you approved.",
        wraplength=350
    ).pack(pady=15)


# -------------------------
# Activate Premium
# -------------------------

def activate_premium():

    box = tk.Toplevel(window)
    box.title("Activate Premium")
    box.geometry("400x250")

    tk.Label(
        box,
        text="⭐ Activate Premium",
        font=("Arial", 20, "bold")
    ).pack(pady=20)

    tk.Label(
        box,
        text="Enter your approval code:"
    ).pack()

    code_box = tk.Entry(box, width=30)
    code_box.pack(pady=10)

    tk.Label(
        box,
        text="Ask the owner for your approved code."
    ).pack()

    def check_code():

        # Demo activation.
        # The owner supplies the code manually.
        code = code_box.get().strip()

        if code.startswith("PAINT-") and len(code) == 13:

            global premium
            premium = True

            messagebox.showinfo(
                "Premium Activated!",
                "⭐ Premium has been unlocked!"
            )

            box.destroy()

        else:

            messagebox.showerror(
                "Invalid Code",
                "That approval code is not valid."
            )

    tk.Button(
        box,
        text="⭐ Activate",
        command=check_code,
        width=20,
        height=2
    ).pack(pady=15)


# -------------------------
# Toolbar
# -------------------------

toolbar = tk.Frame(window)
toolbar.pack(fill="x", pady=5)

colors = [
    "black",
    "red",
    "blue",
    "green",
    "yellow",
    "purple",
    "orange",
    "pink"
]

for c in colors:

    tk.Button(
        toolbar,
        bg=c,
        width=5,
        height=2,
        command=lambda selected=c: choose_color(selected)
    ).pack(side="left", padx=2)


tk.Button(
    toolbar,
    text="🧽 Eraser",
    command=eraser
).pack(side="left", padx=5)

tk.Button(
    toolbar,
    text="⭐ Premium",
    command=premium_request
).pack(side="left", padx=5)

tk.Button(
    toolbar,
    text="🔑 Activate",
    command=activate_premium
).pack(side="left", padx=5)

tk.Button(
    toolbar,
    text="💾 Save",
    command=save_picture
).pack(side="left", padx=5)

tk.Button(
    toolbar,
    text="🔐 Owner",
    command=owner_panel
).pack(side="left", padx=5)


# -------------------------
# Brush
# -------------------------

tk.Label(
    toolbar,
    text=" Brush:"
).pack(side="left", padx=(15, 2))

brush_size = tk.IntVar(value=10)

tk.Scale(
    toolbar,
    from_=1,
    to=50,
    orient="horizontal",
    variable=brush_size
).pack(side="left")


# -------------------------
# Canvas
# -------------------------

canvas = tk.Canvas(
    window,
    bg="white"
)

canvas.pack(
    fill="both",
    expand=True
)

canvas.bind(
    "<B1-Motion>",
    draw
)


window.mainloop()
