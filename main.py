import random
import tkinter as tk
from tkinter import ttk


# Фиксированная палитра из 64 цветов: 4 уровня для каждого канала RGB.
LEVELS = (0, 85, 170, 255)
PALETTE = [
    f"#{r:02x}{g:02x}{b:02x}"
    for r in LEVELS
    for g in LEVELS
    for b in LEVELS
]

CANVAS_SIZE = 620


class ColorGridApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Случайная цветная сетка")
        self.root.resizable(False, False)

        controls = ttk.Frame(root, padding=10)
        controls.pack(fill="x")

        ttk.Label(controls, text="Размер поля:").pack(side="left")

        self.size_var = tk.StringVar(value="50×50")
        size_menu = ttk.Combobox(
            controls,
            textvariable=self.size_var,
            values=("10x10", "50×50", "100×100"),
            state="readonly",
            width=10,
        )
        size_menu.pack(side="left", padx=(8, 14))
        size_menu.bind("<<ComboboxSelected>>", self.on_size_changed)

        ttk.Button(
            controls,
            text="Сгенерировать",
            command=self.generate,
        ).pack(side="left")

        self.canvas = tk.Canvas(
            root,
            width=CANVAS_SIZE,
            height=CANVAS_SIZE,
            background="white",
            highlightthickness=0,
        )
        self.canvas.pack(padx=10, pady=(0, 10))

        self.colors = []
        self.generate()

    def on_size_changed(self, _event=None):
        self.generate()

    def generate(self):
        size = 50 if self.size_var.get() == "50×50" else 100
        self.colors = [
            [random.choice(PALETTE) for _ in range(size)]
            for _ in range(size)
        ]
        self.draw_grid()

    def draw_grid(self):
        self.canvas.delete("all")
        size = len(self.colors)
        cell_size = CANVAS_SIZE / size

        for row in range(size):
            for col in range(size):
                x1 = col * cell_size
                y1 = row * cell_size
                x2 = (col + 1) * cell_size
                y2 = (row + 1) * cell_size

                self.canvas.create_rectangle(
                    x1, y1, x2, y2,
                    fill=self.colors[row][col],
                    outline="#777777",
                    width=0.35,
                )


if __name__ == "__main__":
    window = tk.Tk()
    app = ColorGridApp(window)
    window.mainloop()
