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

        self.current_seed = None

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
        ttk.Entry(
            controls,
            textvariable=self.seed_var,
            width=16,
        ).grid(row=0, column=3, padx=(8, 8))

        ttk.Button(
            controls,
            text="Скопировать зерно",
            command=self.copy_seed,
        ).grid(row=0, column=4, padx=(0, 8))

        ttk.Button(
            controls,
            text="По зерну",
            command=self.generate_from_entry,
        ).grid(row=0, column=5, padx=(0, 8))

        ttk.Button(
            controls,
            text="Сгенерировать",
            command=self.generate_random,
        ).grid(row=0, column=6)

        self.status_var = tk.StringVar(value="")
        ttk.Label(root, textvariable=self.status_var).pack()

        self.canvas = tk.Canvas(
            root,
            width=CANVAS_SIZE,
            height=CANVAS_SIZE,
            background="white",
            highlightthickness=0,
        )
        self.canvas.pack(padx=10, pady=(0, 10))

        self.generate_random()

    def on_size_changed(self, _event=None):
        # Сохраняем текущее зерно при смене размера.
        if self.current_seed is not None:
            self.generate(self.current_seed)

    def generate_random(self):
        # Новое случайное зерно при каждом нажатии.
        seed = str(random.SystemRandom().getrandbits(64))
        self.seed_var.set(seed)
        self.generate(seed)

    def generate_from_entry(self):
        seed = self.seed_var.get().strip()
        if not seed:
            self.status_var.set("Введите зерно или нажмите «Сгенерировать».")
            return

        self.generate(seed)

    def generate(self, seed):
        self.current_seed = seed
        size = int(self.size_var.get().split("×")[0])
        rng = random.Random(seed)

        colors = [
            [rng.choice(PALETTE) for _ in range(size)]
            for _ in range(size)
        ]
        self.draw_grid(colors)
        self.status_var.set("")

    def copy_seed(self):
        if self.current_seed is None:
            return

        self.root.clipboard_clear()
        self.root.clipboard_append(self.current_seed)
        self.status_var.set("Зерно текущего поля скопировано.")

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
