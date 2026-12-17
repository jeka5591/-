import random
import tkinter as tk

WIDTH, HEIGHT = 720, 405

class Game:
    def __init__(self, root):
        self.root = root
        self.root.title("Не поймай красный блок")
        self.root.resizable(False, False)
        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="#18234b", highlightthickness=0)
        self.canvas.pack()
        self.info = tk.Label(root, text="Счёт: 0   |   Управление: ← → или A/D   |   Enter — заново",
                             font=("Segoe UI", 11), pady=6)
        self.info.pack()
        self.root.bind("<KeyPress>", self.key_down)
        self.root.bind("<KeyRelease>", self.key_up)
        self.keys = set()
        self.reset()
        self.tick()

    def reset(self):
        self.player_x = WIDTH // 2 - 20
        self.player_y = HEIGHT - 42
        self.blocks = []
        self.score = 0
        self.running = True
        self.spawn_timer = 0
        self.info.config(text="Счёт: 0   |   Управление: ← → или A/D   |   Enter — заново")

    def key_down(self, event):
        key = event.keysym.lower()
        self.keys.add(key)
        if key == "return" and not self.running:
            self.reset()

    def key_up(self, event):
        self.keys.discard(event.keysym.lower())

    def tick(self):
        if self.running:
            if "left" in self.keys or "a" in self.keys:
                self.player_x -= 7
            if "right" in self.keys or "d" in self.keys:
                self.player_x += 7
            self.player_x = max(0, min(WIDTH - 40, self.player_x))
            self.spawn_timer += 1
            if self.spawn_timer >= max(14, 42 - self.score // 5):
                self.spawn_timer = 0
                size = random.randint(18, 38)
                self.blocks.append([random.randint(0, WIDTH - size), -size, size,
                                    random.uniform(3.0, 5.2) + self.score / 120])
            for block in self.blocks:
                block[1] += block[3]
            player = (self.player_x, self.player_y, 40, 18)
            for block in self.blocks:
                if self.collides(player, block):
                    self.running = False
                    self.info.config(text=f"Игра окончена! Счёт: {self.score}   |   Enter — заново")
                    break
            kept = []
            for block in self.blocks:
                if block[1] > HEIGHT:
                    self.score += 1
                else:
                    kept.append(block)
            self.blocks = kept
            self.info.config(text=f"Счёт: {self.score}   |   Управление: ← → или A/D   |   Enter — заново")
        self.draw()
        self.root.after(16, self.tick)

    @staticmethod
    def collides(a, b):
        ax, ay, aw, ah = a
        bx, by, bw, bh = b
        return ax < bx + bw and ax + aw > bx and ay < by + bh and ay + ah > by

    def draw(self):
        self.canvas.delete("all")
        for x in range(0, WIDTH, 40):
            self.canvas.create_line(x, 0, x, HEIGHT, fill="#ffffff12")
        for y in range(0, HEIGHT, 40):
            self.canvas.create_line(0, y, WIDTH, y, fill="#ffffff12")
        self.canvas.create_rectangle(self.player_x, self.player_y, self.player_x + 40,
                                     self.player_y + 18, fill="#57e6ff", outline="")
        for x, y, size, _ in self.blocks:
            self.canvas.create_rectangle(x, y, x + size, y + size,
                                         fill="#ff3b4e", outline="")

if __name__ == "__main__":
    root = tk.Tk()
    Game(root)
    root.mainloop()
