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
    Light = tuple[int, int, int, float]

    width: int = 72
    height: int = 44
    ground_y: int = 33
    cx: int = width // 2
    ambient: float = 0.45
    caption: str = "  ☾  ÉTHERNIA, la dernière cité des hommes, sous la montagne  ☾"

    palette: list[RGB] = [
        (8, 8, 20),
        (30, 26, 38),
        (48, 42, 58),
        (70, 62, 80),
        (88, 78, 70),
        (110, 104, 118),
        (140, 132, 148),
        (150, 40, 40),
        (100, 28, 36),
        (255, 214, 110),
        (110, 70, 40),
        (20, 50, 110),
        (60, 110, 190),
        (90, 220, 255),
        (200, 110, 255),
        (255, 130, 30),
        (255, 230, 120),
        (80, 255, 170),
        (240, 200, 60),
        (190, 30, 60),
        (22, 20, 40),
        (60, 40, 28),
        (170, 130, 60),
        (235, 250, 255),
    ]
    emissive: set[int] = {9, 13, 14, 15, 16, 17, 18, 22, 23}
    torch_xs: list[int] = [11, 24, 32, 40, 45, 57]
    houses: list[tuple[int, int, int]] = [(3, 7, 8), (13, 9, 11), (47, 8, 9), (60, 9, 8)]

    def new_grid(w: int, h: int, color: int) -> Grid:
        res: Grid = []
        y: int
        for y in range(h):
            row: list[int] = []
            x: int
            for x in range(w):
                row.append(color)
            res.append(row)
        return res

    def set_px(grid: Grid, x: int, y: int, color: int) -> None:
        if 0 <= x < width and 0 <= y < height:
            grid[y][x] = color

    def fill_rect(grid: Grid, x: int, y: int, w: int, h: int, color: int) -> None:
        yy: int
        xx: int
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                set_px(grid, xx, yy, color)

    def draw_cavern(grid: Grid) -> None:
        x: int
        y: int
        for x in range(width):
            ceil_y: int = 3 + (abs(x - cx) ** 2) // 150 + random.randint(-1, 1)
            wall: int = 2 + random.randint(0, 1)
            for y in range(height):
                inside: bool = ceil_y <= y and wall <= x < width - wall
                color: int = 0
                if not inside:
                    color = random.choice([1, 1, 2])
                    if y == ceil_y - 1:
                        color = 3
                grid[y][x] = color

    def draw_far_city(grid: Grid) -> None:
        x: int = 3
        while x < width - 8:
            w: int = random.randint(3, 6)
            h: int = random.randint(5, 13)
            fill_rect(grid, x, ground_y - h + 1, w, h, 20)
            set_px(grid, x + w // 2, ground_y - h, 20)
            set_px(grid, x + w // 2, ground_y - h - 1, 20)
            if random.random() < 0.6:
                set_px(
                    grid,
                    x + random.randint(1, w - 2),
                    ground_y - random.randint(1, h - 2),
                    22,
                )
            x += w + random.randint(0, 1)

    def draw_stalactites(grid: Grid) -> None:
        i: int
        for i in range(22):
            x: int = random.randint(4, width - 5)
            y: int = 0
            while y < height - 1 and grid[y][x] != 0:
                y += 1
            length: int = random.randint(2, 6)
            k: int
            for k in range(length):
                half: int = 0
                if k < length // 2:
                    half = 1
                fill_rect(grid, x - half, y + k, 2 * half + 1, 1, random.choice([2, 3]))

    def draw_sun(grid: Grid, sun_cx: int, sun_cy: int) -> None:
        dy: int
        dx: int
        fill_rect(grid, sun_cx, 3, 1, sun_cy - 6, 6)
        for dy in range(-3, 4):
            half: int = 3 - abs(dy)
            for dx in range(-half, half + 1):
                col: int = 13
                if abs(dx) + abs(dy) <= 1:
                    col = 23
                set_px(grid, sun_cx + dx, sun_cy + dy, col)

    def draw_house(grid: Grid, x: int, w: int, h: int) -> None:
        top: int = ground_y - h + 1
        roof_h: int = w // 2 + 1
        fill_rect(grid, x, top, w, h, 5)
        i: int
        for i in range(w * h // 5):
            set_px(grid, x + random.randint(0, w - 1), top + random.randint(0, h - 1), 6)
        fill_rect(grid, x, top, 1, h, 10)
        fill_rect(grid, x + w - 1, top, 1, h, 10)
        r: int
        for r in range(roof_h):
            r_col: int = 8
            if r % 2 == 0:
                r_col = 7
            fill_rect(grid, x - 1 + r, top - 1 - r, w + 2 - 2 * r, 1, r_col)
        fill_rect(grid, x + 2, top + 2, 2, 2, 9)
        if w >= 8:
            fill_rect(grid, x + w - 4, top + 2, 2, 2, 9)
        fill_rect(grid, x + w // 2 - 1, ground_y - 2, 2, 3, 21)

    def draw_keep(grid: Grid, keep_cx: int) -> None:
        x0: int = keep_cx - 7
        fill_rect(grid, x0, 22, 14, 12, 5)
        i: int
        for i in range(30):
            set_px(grid, x0 + random.randint(0, 13), 22 + random.randint(0, 11), 6)
        for i in range(0, 14, 3):
            fill_rect(grid, x0 + i, 20, 2, 2, 6)
        fill_rect(grid, keep_cx - 3, 15, 6, 7, 6)
        for i in range(0, 6, 3):
            fill_rect(grid, keep_cx - 3 + i, 13, 2, 2, 6)
        fill_rect(grid, keep_cx - 2, 17, 1, 3, 9)
        fill_rect(grid, keep_cx + 1, 17, 1, 3, 9)
        fill_rect(grid, x0 + 1, 23, 2, 5, 19)
        fill_rect(grid, x0 + 1, 28, 2, 1, 18)
        fill_rect(grid, x0 + 11, 23, 2, 5, 19)
        fill_rect(grid, x0 + 11, 28, 2, 1, 18)
        fill_rect(grid, keep_cx - 4, 25, 2, 3, 9)
        fill_rect(grid, keep_cx + 2, 25, 2, 3, 9)
        fill_rect(grid, keep_cx - 1, 29, 2, 1, 21)
        fill_rect(grid, keep_cx - 2, 30, 4, 4, 21)

    def draw_street(grid: Grid) -> None:
        x: int
        y: int
        for y in range(ground_y + 1, 37):
            for x in range(3, width - 3):
                if (x + 2 * y) % 5 == 0:
                    grid[y][x] = 3
                else:
                    grid[y][x] = 4

    def draw_river(grid: Grid) -> None:
        x: int
        y: int
        for y in range(37, 41):
            for x in range(3, width - 3):
                if random.random() < 0.12:
                    grid[y][x] = 12
                else:
                    grid[y][x] = 11
        for y in range(41, height):
            for x in range(width):
                grid[y][x] = random.choice([1, 2, 2, 3])
        fill_rect(grid, 29, 37, 15, 2, 10)
        fill_rect(grid, 30, 39, 2, 2, 5)
        fill_rect(grid, 41, 39, 2, 2, 5)

    def draw_torches(grid: Grid) -> None:
        x: int
        for x in torch_xs:
            fill_rect(grid, x, ground_y - 3, 1, 4, 10)
            set_px(grid, x, ground_y - 4, 15)
            set_px(grid, x, ground_y - 5, 16)

    def draw_crystals(grid: Grid) -> None:
        start: int
        for start in [3, 62]:
            color: int = 14
            if start < cx:
                color = 13
            x: int
            for x in range(start, start + 7):
                h: int = 9 - abs(x - start - 3) * 2 + random.randint(-1, 1)
                k: int
                for k in range(h):
                    set_px(grid, x, 43 - k, color)
                set_px(grid, x, 44 - h, 23)

    def draw_mushrooms(grid: Grid) -> None:
        i: int
        for i in range(8):
            x: int = random.randint(11, 60)
            fill_rect(grid, x - 1, 41, 3, 1, 17)
            fill_rect(grid, x, 42, 1, 2, 6)

    def build_scene() -> Grid:
        res: Grid = new_grid(width, height, 0)
        draw_cavern(res)
        draw_far_city(res)
        draw_stalactites(res)
        draw_sun(res, cx, 8)
        draw_keep(res, cx)
        house: tuple[int, int, int]
        for house in houses:
            draw_house(res, house[0], house[1], house[2])
        draw_street(res)
        draw_river(res)
        draw_torches(res)
        draw_crystals(res)
        draw_mushrooms(res)
        return res

    def make_lights(flicker: bool) -> list[Light]:
        res: list[Light] = [(cx, 8, 36, 0.75), (6, 40, 12, 0.5), (65, 40, 12, 0.5)]
        x: int
        for x in torch_xs:
            boost: float = 0.2
            if flicker:
                boost = random.random() * 0.4
            res.append((x, ground_y - 4, 10, 0.7 + boost))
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
        idx: int = grid[y][x]
        base: RGB = palette[idx]
        r: float = float(base[0])
        g: float = float(base[1])
        b: float = float(base[2])
        if idx not in emissive:
            glow: float = light_level(x, y, lights)
            r = base[0] * (ambient + glow)
            g = base[1] * (ambient + glow * 0.85)
            b = base[2] * (ambient + glow * 0.6)
        res: RGB = (min(255, int(r)), min(255, int(g)), min(255, int(b)))
        return res

    def render(grid: Grid, lights: list[Light]) -> str:
        lines: list[str] = []
        y: int
        x: int
        for y in range(0, height, 2):
            parts: list[str] = []
            for x in range(width):
                top: RGB = color_at(grid, x, y, lights)
                bot: RGB = color_at(grid, x, y + 1, lights)
                parts.append(
                    f"\x1b[38;2;{top[0]};{top[1]};{top[2]}m"
                    f"\x1b[48;2;{bot[0]};{bot[1]};{bot[2]}m▀"
                )
            parts.append("\x1b[0m")
            lines.append("".join(parts))
        res: str = "\n".join(lines)
        return res

    res: str = ""
    random.seed(graine)
    scene_grid: Grid = build_scene()
    if afficher:
        os.system("")
        sys.stdout.write("\x1b[?25l\x1b[2J")

    frame: int
    for frame in range(images):
        res = render(scene_grid, make_lights(images > 1)) + "\n" + caption + "\n"
        if afficher:
            sys.stdout.write("\x1b[H" + res)
            sys.stdout.flush()
            if images > 1 and frame + 1 < images:
                time.sleep(pause)

    if afficher:
        sys.stdout.write("\x1b[?25h")
        sys.stdout.flush()

    return res


if __name__ == "__main__":
    still_mode: bool = "--still" in sys.argv
    frame_count: int = 60
    if still_mode:
        frame_count = 1
    cite_souterraine(images=frame_count)