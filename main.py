import random
import tkinter as tk
from tkinter import ttk


# Фиксированная палитра из 64 цветов:
# 4 уровня для каждого из каналов красного, зелёного и синего.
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

        ttk.Label(controls, text="Размер поля:").grid(
            row=0, column=0, sticky="w"
        )

        self.size_var = tk.StringVar(value="50×50")
        size_menu = ttk.Combobox(
            controls,
            textvariable=self.size_var,
            values=tuple(f"{n}×{n}" for n in range(10, 101, 10)),
            state="readonly",
            width=9,
        )
        size_menu.grid(row=0, column=1, padx=(8, 14))
        size_menu.bind("<<ComboboxSelected>>", self.on_size_changed)

        ttk.Label(controls, text="Зерно:").grid(
            row=0, column=2, sticky="w"
        )

        self.seed_var = tk.StringVar()
        self.seed_entry = ttk.Entry(
            controls,
            textvariable=self.seed_var,
            width=16,
        )
        self.seed_entry.grid(row=0, column=3, padx=(8, 14))

        ttk.Button(
            controls,
            text="Сгенерировать",
            command=self.generate,
        ).grid(row=0, column=4)

        self.canvas = tk.Canvas(
            root,
            width=CANVAS_SIZE,
            height=CANVAS_SIZE,
            background="white",
            highlightthickness=0,
        )
        self.canvas.pack(padx=10, pady=(0, 10))

        self.generate()

    def on_size_changed(self, _event=None):
        self.generate()

    def generate(self):
        size = int(self.size_var.get().split("×")[0])
        seed_text = self.seed_var.get().strip()

        # Одинаковое введённое зерно и размер поля дают одинаковое поле.
        # Если поле зерна пустое, используется новый случайный источник.
        rng = random.Random(seed_text if seed_text else None)

        colors = [
            [rng.choice(PALETTE) for _ in range(size)]
            for _ in range(size)
        ]
        self.draw_grid(colors)

    def draw_grid(self, colors):
        self.canvas.delete("all")
        size = len(colors)
        cell_size = CANVAS_SIZE / size

        for row in range(size):
            for col in range(size):
                x1 = col * cell_size
                y1 = row * cell_size
                x2 = (col + 1) * cell_size
                y2 = (row + 1) * cell_size

                self.canvas.create_rectangle(
                    x1, y1, x2, y2,
                    fill=colors[row][col],
                    outline="#777777",
                    width=0.35,
                )


if __name__ == "__main__":
    window = tk.Tk()
    app = ColorGridApp(window)
    window.mainloop()
