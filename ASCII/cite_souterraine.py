"""ÉtherNia : la dernière cité des hommes, nichée sous la montagne.

Tout le pixel art tient dans UNE fonction : cite_souterraine().
Imports autorisés : time, random, sys, os.

Exemples :
    from cite_souterraine import cite_souterraine

    cite_souterraine()                      # image fixe, graine 7
    cite_souterraine(graine=42)             # une autre cité
    cite_souterraine(images=60)             # animation (torches qui vacillent)
    texte = cite_souterraine(afficher=False)  # récupère l'image ANSI sans l'afficher
"""
import os
import random
import sys
import time


def cite_souterraine(
    graine: int = 7,
    images: int = 1,
    pause: float = 0.12,
    afficher: bool = True,
) -> str:
    """Dessine la cité dans le terminal et renvoie la dernière image (texte ANSI)."""
    RGB = tuple[int, int, int]
    Grid = list[list[int]]
    Light = tuple[int, int, int, float]  # x, y, rayon, intensité

    WIDTH: int = 72
    HEIGHT: int = 44
    GROUND_Y: int = 33
    CX: int = WIDTH // 2
    AMBIENT: float = 0.45
    CAPTION: str = "  ☾  ÉTHERNIA, la dernière cité des hommes, sous la montagne  ☾"

    PALETTE: list[RGB] = [
        (8, 8, 20),       # 0  vide de la caverne
        (30, 26, 38),     # 1  roche sombre
        (48, 42, 58),     # 2  roche
        (70, 62, 80),     # 3  roche claire
        (88, 78, 70),     # 4  pavés
        (110, 104, 118),  # 5  mur de pierre
        (140, 132, 148),  # 6  pierre claire
        (150, 40, 40),    # 7  toit rouge
        (100, 28, 36),    # 8  toit sombre
        (255, 214, 110),  # 9  fenêtre allumée
        (110, 70, 40),    # 10 bois
        (20, 50, 110),    # 11 eau
        (60, 110, 190),   # 12 eau claire
        (90, 220, 255),   # 13 cristal bleu
        (200, 110, 255),  # 14 cristal violet
        (255, 130, 30),   # 15 flamme
        (255, 230, 120),  # 16 flamme claire
        (80, 255, 170),   # 17 champignon luminescent
        (240, 200, 60),   # 18 or
        (190, 30, 60),    # 19 bannière
        (22, 20, 40),     # 20 silhouette lointaine
        (60, 40, 28),     # 21 porte
        (170, 130, 60),   # 22 fenêtre lointaine
        (235, 250, 255),  # 23 cœur de cristal
    ]
    EMISSIVE: set[int] = {9, 13, 14, 15, 16, 17, 18, 22, 23}
    TORCH_XS: list[int] = [11, 24, 32, 40, 45, 57]
    HOUSES: list[tuple[int, int, int]] = [(3, 7, 8), (13, 9, 11), (47, 8, 9), (60, 9, 8)]

    def new_grid(w: int, h: int, color: int) -> Grid:
        res: Grid = [[color for _ in range(w)] for _ in range(h)]
        return res

    def set_px(grid: Grid, x: int, y: int, color: int) -> Grid:
        res: Grid = grid
        if 0 <= x < WIDTH and 0 <= y < HEIGHT:
            grid[y][x] = color
        return res

    def fill_rect(grid: Grid, x: int, y: int, w: int, h: int, color: int) -> Grid:
        res: Grid = grid
        yy: int
        xx: int
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                set_px(grid, xx, yy, color)
        return res

    def draw_cavern(grid: Grid) -> Grid:
        """Voûte rocheuse irrégulière, plus haute au centre."""
        res: Grid = grid
        x: int
        y: int
        color: int = 0
        for x in range(WIDTH):
            ceil_y: int = 3 + (abs(x - CX) ** 2) // 150 + random.randint(-1, 1)
            wall: int = 2 + random.randint(0, 1)
            for y in range(HEIGHT):
                inside: bool = ceil_y <= y and wall <= x < WIDTH - wall
                color = 0 if inside else random.choice([1, 1, 2])
                if y == ceil_y - 1 and not inside:
                    color = 3
                grid[y][x] = color
        return res

    def draw_far_city(grid: Grid) -> Grid:
        """Silhouettes des quartiers lointains, quelques fenêtres allumées."""
        res: Grid = grid
        x: int = 3
        while x < WIDTH - 8:
            w: int = random.randint(3, 6)
            h: int = random.randint(5, 13)
            fill_rect(grid, x, GROUND_Y - h + 1, w, h, 20)
            set_px(grid, x + w // 2, GROUND_Y - h, 20)
            set_px(grid, x + w // 2, GROUND_Y - h - 1, 20)
            if random.random() < 0.6:
                set_px(grid, x + random.randint(1, w - 2), GROUND_Y - random.randint(1, h - 2), 22)
            x += w + random.randint(0, 1)
        return res

    def draw_stalactites(grid: Grid) -> Grid:
        res: Grid = grid
        i: int
        k: int
        for i in range(22):
            x: int = random.randint(4, WIDTH - 5)
            y: int = 0
            while y < HEIGHT - 1 and grid[y][x] != 0:
                y += 1
            length: int = random.randint(2, 6)
            for k in range(length):
                half: int = 1 if k < length // 2 else 0
                fill_rect(grid, x - half, y + k, 2 * half + 1, 1, random.choice([2, 3]))
        return res

    def draw_sun(grid: Grid, cx: int, cy: int) -> Grid:
        """Le grand cristal-soleil qui éclaire la cité."""
        res: Grid = grid
        dy: int
        dx: int
        fill_rect(grid, cx, 3, 1, cy - 6, 6)
        for dy in range(-3, 4):
            half: int = 3 - abs(dy)
            for dx in range(-half, half + 1):
                set_px(grid, cx + dx, cy + dy, 23 if abs(dx) + abs(dy) <= 1 else 13)
        return res

    def draw_house(grid: Grid, x: int, w: int, h: int) -> Grid:
        res: Grid = grid
        top: int = GROUND_Y - h + 1
        roof_h: int = w // 2 + 1
        i: int
        r: int
        fill_rect(grid, x, top, w, h, 5)
        for i in range(w * h // 5):
            set_px(grid, x + random.randint(0, w - 1), top + random.randint(0, h - 1), 6)
        fill_rect(grid, x, top, 1, h, 10)
        fill_rect(grid, x + w - 1, top, 1, h, 10)
        for r in range(roof_h):
            fill_rect(grid, x - 1 + r, top - 1 - r, w + 2 - 2 * r, 1, 7 if r % 2 == 0 else 8)
        fill_rect(grid, x + 2, top + 2, 2, 2, 9)
        if w >= 8:
            fill_rect(grid, x + w - 4, top + 2, 2, 2, 9)
        fill_rect(grid, x + w // 2 - 1, GROUND_Y - 2, 2, 3, 21)
        return res

    def draw_keep(grid: Grid, cx: int) -> Grid:
        """Le donjon central : corps, tour, créneaux, bannières, herse."""
        res: Grid = grid
        x0: int = cx - 7
        i: int
        fill_rect(grid, x0, 22, 14, 12, 5)
        for i in range(30):
            set_px(grid, x0 + random.randint(0, 13), 22 + random.randint(0, 11), 6)
        for i in range(0, 14, 3):
            fill_rect(grid, x0 + i, 20, 2, 2, 6)
        fill_rect(grid, cx - 3, 15, 6, 7, 6)
        for i in range(0, 6, 3):
            fill_rect(grid, cx - 3 + i, 13, 2, 2, 6)
        fill_rect(grid, cx - 2, 17, 1, 3, 9)
        fill_rect(grid, cx + 1, 17, 1, 3, 9)
        fill_rect(grid, x0 + 1, 23, 2, 5, 19)
        fill_rect(grid, x0 + 1, 28, 2, 1, 18)
        fill_rect(grid, x0 + 11, 23, 2, 5, 19)
        fill_rect(grid, x0 + 11, 28, 2, 1, 18)
        fill_rect(grid, cx - 4, 25, 2, 3, 9)
        fill_rect(grid, cx + 2, 25, 2, 3, 9)
        fill_rect(grid, cx - 1, 29, 2, 1, 21)
        fill_rect(grid, cx - 2, 30, 4, 4, 21)
        return res

    def draw_street(grid: Grid) -> Grid:
        res: Grid = grid
        x: int
        y: int
        for y in range(GROUND_Y + 1, 37):
            for x in range(3, WIDTH - 3):
                grid[y][x] = 3 if (x + 2 * y) % 5 == 0 else 4
        return res

    def draw_river(grid: Grid) -> Grid:
        """Rivière souterraine, berge rocheuse et pont de bois."""
        res: Grid = grid
        x: int
        y: int
        for y in range(37, 41):
            for x in range(3, WIDTH - 3):
                grid[y][x] = 12 if random.random() < 0.12 else 11
        for y in range(41, HEIGHT):
            for x in range(WIDTH):
                grid[y][x] = random.choice([1, 2, 2, 3])
        fill_rect(grid, 29, 37, 15, 2, 10)
        fill_rect(grid, 30, 39, 2, 2, 5)
        fill_rect(grid, 41, 39, 2, 2, 5)
        return res

    def draw_torches(grid: Grid) -> Grid:
        res: Grid = grid
        x: int
        for x in TORCH_XS:
            fill_rect(grid, x, GROUND_Y - 3, 1, 4, 10)
            set_px(grid, x, GROUND_Y - 4, 15)
            set_px(grid, x, GROUND_Y - 5, 16)
        return res

    def draw_crystals(grid: Grid) -> Grid:
        """Deux amas de cristaux au premier plan."""
        res: Grid = grid
        start: int
        x: int
        k: int
        for start in [3, 62]:
            color: int = 13 if start < CX else 14
            for x in range(start, start + 7):
                h: int = 9 - abs(x - start - 3) * 2 + random.randint(-1, 1)
                for k in range(h):
                    set_px(grid, x, 43 - k, color)
                set_px(grid, x, 44 - h, 23)
        return res

    def draw_mushrooms(grid: Grid) -> Grid:
        res: Grid = grid
        i: int
        for i in range(8):
            x: int = random.randint(11, 60)
            fill_rect(grid, x - 1, 41, 3, 1, 17)
            fill_rect(grid, x, 42, 1, 2, 6)
        return res

    def build_scene() -> Grid:
        res: Grid = new_grid(WIDTH, HEIGHT, 0)
        house: tuple[int, int, int]
        draw_cavern(res)
        draw_far_city(res)
        draw_stalactites(res)
        draw_sun(res, CX, 8)
        draw_keep(res, CX)
        for house in HOUSES:
            draw_house(res, house[0], house[1], house[2])
        draw_street(res)
        draw_river(res)
        draw_torches(res)
        draw_crystals(res)
        draw_mushrooms(res)
        return res

    def make_lights(flicker: bool) -> list[Light]:
        res: list[Light] = [(CX, 8, 36, 0.75), (6, 40, 12, 0.5), (65, 40, 12, 0.5)]
        x: int
        for x in TORCH_XS:
            boost: float = random.random() * 0.4 if flicker else 0.2
            res.append((x, GROUND_Y - 4, 10, 0.7 + boost))
        return res

    def light_level(x: int, y: int, lights: list[Light]) -> float:
        res: float = 0.0
        light: Light
        for light in lights:
            d2: int = (x - light[0]) ** 2 + (y - light[1]) ** 2
            r2: int = light[2] * light[2]
            if d2 < r2:
                res += light[3] * (1.0 - d2 / r2)
        return res

    def color_at(grid: Grid, x: int, y: int, lights: list[Light]) -> RGB:
        base: RGB = PALETTE[grid[y][x]]
        glow: float = light_level(x, y, lights)
        r: float = base[0] * (AMBIENT + glow)
        g: float = base[1] * (AMBIENT + glow * 0.85)
        b: float = base[2] * (AMBIENT + glow * 0.6)
        if grid[y][x] in EMISSIVE:
            r, g, b = float(base[0]), float(base[1]), float(base[2])
        res: RGB = (min(255, int(r)), min(255, int(g)), min(255, int(b)))
        return res

    def render(grid: Grid, lights: list[Light]) -> str:
        """Deux pixels par caractère : "▀" (avant-plan = haut, fond = bas)."""
        lines: list[str] = []
        y: int
        x: int
        for y in range(0, HEIGHT, 2):
            parts: list[str] = []
            for x in range(WIDTH):
                t: RGB = color_at(grid, x, y, lights)
                u: RGB = color_at(grid, x, y + 1, lights)
                parts.append(
                    f"\x1b[38;2;{t[0]};{t[1]};{t[2]}m\x1b[48;2;{u[0]};{u[1]};{u[2]}m▀"
                )
            parts.append("\x1b[0m")
            lines.append("".join(parts))
        res: str = "\n".join(lines)
        return res

    # --- corps de la fonction -------------------------------------------------
    res: str = ""
    frame: int = 0
    random.seed(graine)
    grid: Grid = build_scene()
    if afficher:
        os.system("")  # active les séquences ANSI sous Windows
        sys.stdout.write("\x1b[?25l\x1b[2J")
    try:
        while frame < images:
            res = render(grid, make_lights(images > 1)) + "\n" + CAPTION + "\n"
            if afficher:
                sys.stdout.write("\x1b[H" + res)
                sys.stdout.flush()
                time.sleep(pause if images > 1 else 0.0)
            frame += 1
    finally:
        if afficher:
            sys.stdout.write("\x1b[?25h")
    return res


if __name__ == "__main__":
    cite_souterraine(images=1 if "--still" in sys.argv else 60)
