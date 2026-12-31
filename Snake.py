import tkinter as tk
import random

def Snake():
    nueva = tk.Toplevel(ventana)
    nueva.title("Snake")
    nueva.geometry("400x400")
    nueva.resizable(False, False)
    nueva.focus_force()

    canvas = tk.Canvas(nueva, bg="black", width=400, height=400, highlightthickness=0)
    canvas.pack()

    tam = 20
    serpiente = [(100, 100), (80, 100), (60, 100)]
    direccion = "Right"
    comida = (random.randint(0, 19) * tam, random.randint(0, 19) * tam)

    def cambiar_dir(event):
        nonlocal direccion
        opuestas = {"Up": "Down", "Down": "Up", "Left": "Right", "Right": "Left"}
        if event.keysym in opuestas and event.keysym != opuestas[direccion]:
            direccion = event.keysym

    nueva.bind("<KeyPress>", cambiar_dir)

    def mover():
        nonlocal comida
        if not nueva.winfo_exists():
            return

        x, y = serpiente[0]
        if direccion == "Up": y -= tam
        elif direccion == "Down": y += tam
        elif direccion == "Left": x -= tam
        elif direccion == "Right": x += tam

        nueva_cabeza = (x, y)

        if x < 0 or x >= 400 or y < 0 or y >= 400 or nueva_cabeza in serpiente:
            canvas.create_text(200, 200, text="GAME OVER", fill="white", font=("Arial", 20, "bold"))
            return

        serpiente.insert(0, nueva_cabeza)

        if nueva_cabeza == comida:
            comida = (random.randint(0, 19) * tam, random.randint(0, 19) * tam)
        else:
            serpiente.pop()

        canvas.delete("all")
        canvas.create_oval(comida[0], comida[1], comida[0] + tam, comida[1] + tam, fill="red", outline="")
        for idx, (sx, sy) in enumerate(serpiente):
            color = "lime" if idx == 0 else "green"
            canvas.create_rectangle(sx, sy, sx + tam, sy + tam, fill=color, outline="black")

        nueva.after(120, mover)

    mover()

ventana = tk.Tk()
ventana.title("Snake Game")
ventana.geometry("320x180")

tk.Button(ventana, text="Abrir", command=Snake).pack(pady=50)

ventana.mainloop()
