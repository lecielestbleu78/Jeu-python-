import math


def shade_blood(
    base: tuple[int, int, int],
    lit: tuple[int, int, int],
    shadow: tuple[int, int, int],
    factor: float,
) -> tuple[int, int, int]:
    if factor < -1.0:
        factor = -1.0
    elif factor > 1.0:
        factor = 1.0

    src: tuple[int, int, int] = shadow
    dst: tuple[int, int, int] = base
    t: float = 1.0 + factor
    if factor >= 0.0:
        src = base
        dst = lit
        t = factor

    r: int = int(src[0] + (dst[0] - src[0]) * t)
    g: int = int(src[1] + (dst[1] - src[1]) * t)
    b: int = int(src[2] + (dst[2] - src[2]) * t)
    res: tuple[int, int, int] = (r, g, b)
    return res


def paint_stroke(
    buf: list[list[tuple[int, int, int] | None]],
    width: int,
    height: int,
    x0: float,
    y0: float,
    x1: float,
    y1: float,
    half_w: float,
    pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]],
    lx: float,
    ly: float,
) -> None:
    dist: float = math.hypot(x1 - x0, y1 - y0)
    steps: int = int(math.ceil(dist * 3.0))
    if steps < 1:
        steps = 1
    r_int: int = int(math.ceil(half_w))

    for s in range(steps + 1):
        u: float = s / float(steps)
        px: float = x0 + (x1 - x0) * u
        py: float = y0 + (y1 - y0) * u
        for dy in range(-r_int, r_int + 1):
            for dx in range(-r_int, r_int + 1):
                if dx * dx + dy * dy <= half_w * half_w + 0.25:
                    ix: int = int(round(px + dx))
                    iy: int = int(round(py + dy))
                    if 0 <= ix < width and 0 <= iy < height:
                        nz: float = math.sqrt(max(0.0, 1.0 - (dx * dx + dy * dy) / max(0.25, (half_w + 0.5) ** 2)))
                        ndotl: float = (dx / max(0.5, half_w)) * lx + (dy / max(0.5, half_w)) * ly + nz * 0.65
                        buf[iy][ix] = shade_blood(pal[1], pal[2], pal[0], ndotl * 0.85)


def smile() -> None:
    width: int = 80
    height: int = 44

    bg_col: tuple[int, int, int] = (4, 4, 6)
    blood_dark: tuple[int, int, int] = (92, 8, 12)
    blood_mid: tuple[int, int, int] = (178, 18, 22)
    blood_lit: tuple[int, int, int] = (232, 46, 48)
    blood_pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]] = (
        blood_dark,
        blood_mid,
        blood_lit,
    )

    lx: float = -0.45
    ly: float = -0.65
    lz: float = 0.61
    ln: float = math.sqrt(lx * lx + ly * ly + lz * lz)
    lx = lx / ln
    ly = ly / ln
    lz = lz / ln

    buf: list[list[tuple[int, int, int] | None]] = []
    for _ in range(height):
        row: list[tuple[int, int, int] | None] = []
        for _ in range(width):
            row.append(bg_col)
        buf.append(row)

    cx: float = width / 2.0
    cy: float = 21.0
    rad: float = 15.0

    # Cercle ouvert en haut à gauche, peint en arc épais
    arc_steps: int = 96
    start_ang: float = -2.25
    end_ang: float = 3.55
    prev_x: float = cx + math.cos(start_ang) * rad
    prev_y: float = cy + math.sin(start_ang) * rad

    for idx_a in range(1, arc_steps + 1):
        ang: float = start_ang + (end_ang - start_ang) * (idx_a / float(arc_steps))
        cur_x: float = cx + math.cos(ang) * rad
        cur_y: float = cy + math.sin(ang) * rad
        brush_w: float = 1.75 + 0.35 * math.sin(ang * 2.0)
        paint_stroke(
            buf, width, height,
            prev_x, prev_y, cur_x, cur_y,
            brush_w, blood_pal, lx, ly,
        )
        prev_x = cur_x
        prev_y = cur_y

    # Œil gauche (petit trait incliné) + coulure vers le bas
    paint_stroke(
        buf, width, height,
        cx - 7.8, cy - 1.2, cx - 3.2, cy - 2.6,
        1.45, blood_pal, lx, ly,
    )
    paint_stroke(
        buf, width, height,
        cx - 7.2, cy - 0.8, cx - 7.4, cy + 12.2,
        0.55, blood_pal, lx, ly,
    )

    # Œil droit (trait incliné plus haut) + coulure vers le bas
    paint_stroke(
        buf, width, height,
        cx + 3.2, cy - 3.8, cx + 8.4, cy - 1.6,
        1.65, blood_pal, lx, ly,
    )
    paint_stroke(
        buf, width, height,
        cx + 7.4, cy - 1.8, cx + 7.5, cy + 10.5,
        0.60, blood_pal, lx, ly,
    )

    # Sourire incurvé vers le haut + coulures sous la bouche et sous le cercle
    smile_steps: int = 36
    s_prev_x: float = cx - 7.6
    s_prev_y: float = cy + 6.8
    for idx_s in range(1, smile_steps + 1):
        u_s: float = idx_s / float(smile_steps)
        s_x: float = cx - 7.6 + u_s * 15.2
        arch: float = math.sin(u_s * math.pi)
        s_y: float = cy + 6.8 + 3.4 * arch - 0.6 * u_s
        paint_stroke(
            buf, width, height,
            s_prev_x, s_prev_y, s_x, s_y,
            1.35, blood_pal, lx, ly,
        )
        s_prev_x = s_x
        s_prev_y = s_y

    # Coulures de sang sous le sourire et sous le cercle inférieur
    paint_stroke(
        buf, width, height,
        cx - 4.5, cy + 9.2, cx - 4.7, cy + 18.8,
        0.55, blood_pal, lx, ly,
    )
    paint_stroke(
        buf, width, height,
        cx - 1.8, cy + 10.1, cx - 1.9, cy + 16.5,
        0.50, blood_pal, lx, ly,
    )
    paint_stroke(
        buf, width, height,
        cx + 6.2, cy + 14.8, cx + 6.3, cy + 20.5,
        0.55, blood_pal, lx, ly,
    )

    lines: list[str] = []
    for y in range(0, height, 2):
        parts: list[str] = []
        cur_fg: tuple[int, int, int] | None = None
        cur_bg: tuple[int, int, int] | None = None
        for x in range(width):
            top: tuple[int, int, int] | None = buf[y][x]
            bot: tuple[int, int, int] | None = None
            if y + 1 < height:
                bot = buf[y + 1][x]

            t_col: tuple[int, int, int] = bg_col
            b_col: tuple[int, int, int] = bg_col
            if top is not None:
                t_col = top
            if bot is not None:
                b_col = bot

            if t_col == b_col:
                if t_col != cur_fg or cur_bg is not None:
                    parts.append(f"\x1b[0m\x1b[38;2;{t_col[0]};{t_col[1]};{t_col[2]}m")
                    cur_fg = t_col
                    cur_bg = None
                parts.append("█")
            else:
                if t_col != cur_fg or b_col != cur_bg:
                    parts.append(
                        f"\x1b[0m\x1b[38;2;{t_col[0]};{t_col[1]};{t_col[2]}m"
                        f"\x1b[48;2;{b_col[0]};{b_col[1]};{b_col[2]}m"
                    )
                    cur_fg = t_col
                    cur_bg = b_col
                parts.append("▀")

        if cur_fg is not None or cur_bg is not None:
            parts.append("\x1b[0m")
        lines.append("".join(parts))

    out: str = "\n".join(lines)
    print(out)

