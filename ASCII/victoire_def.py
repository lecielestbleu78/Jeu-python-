import math
import time


def shade_rgb(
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


def blend_rgb(
    c1: tuple[int, int, int], c2: tuple[int, int, int], alpha: float
) -> tuple[int, int, int]:
    if alpha < 0.0:
        alpha = 0.0
    elif alpha > 1.0:
        alpha = 1.0

    r: int = int(c1[0] + (c2[0] - c1[0]) * alpha)
    g: int = int(c1[1] + (c2[1] - c1[1]) * alpha)
    b: int = int(c1[2] + (c2[2] - c1[2]) * alpha)
    res: tuple[int, int, int] = (r, g, b)
    return res


def fill_ellipse(
    buf: list[list[tuple[int, int, int] | None]],
    width: int,
    height: int,
    cx: float,
    cy: float,
    rx: float,
    ry: float,
    pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]],
    lx: float,
    ly: float,
) -> None:
    if rx <= 0.15 or ry <= 0.15:
        return
    x_min: int = int(math.floor(cx - rx))
    x_max: int = int(math.ceil(cx + rx))
    y_min: int = int(math.floor(cy - ry))
    y_max: int = int(math.ceil(cy + ry))

    for py in range(y_min, y_max + 1):
        for px in range(x_min, x_max + 1):
            nx: float = (px - cx) / rx
            ny: float = (py - cy) / ry
            d2: float = nx * nx + ny * ny
            if d2 <= 1.0:
                nz: float = math.sqrt(max(0.0, 1.0 - d2))
                ndotl: float = nx * lx + ny * ly + nz * 0.65
                col: tuple[int, int, int] = shade_rgb(pal[1], pal[2], pal[0], ndotl * 0.85)
                if 0 <= px < width and 0 <= py < height:
                    buf[py][px] = col


def fill_stroke(
    buf: list[list[tuple[int, int, int] | None]],
    width: int,
    height: int,
    x0: float,
    y0: float,
    x1: float,
    y1: float,
    half_w: float,
    col_a: tuple[int, int, int],
    col_b: tuple[int, int, int],
) -> None:
    dist: float = math.hypot(x1 - x0, y1 - y0)
    steps: int = int(math.ceil(dist * 3.0))
    if steps < 1:
        steps = 1
    r_int: int = int(math.ceil(half_w))

    for s in range(steps + 1):
        u: float = s / steps
        px: float = x0 + (x1 - x0) * u
        py: float = y0 + (y1 - y0) * u
        for dy in range(-r_int, r_int + 1):
            for dx in range(-r_int, r_int + 1):
                if dx * dx + dy * dy <= half_w * half_w + 0.25:
                    ix: int = int(round(px + dx))
                    iy: int = int(round(py + dy))
                    if 0 <= ix < width and 0 <= iy < height:
                        if dy < 0:
                            buf[iy][ix] = col_b
                        else:
                            buf[iy][ix] = col_a


def draw_bitter_battlefield(
    buf: list[list[tuple[int, int, int] | None]],
    width: int,
    height: int,
    t: float,
    lx: float,
    ly: float,
) -> None:
    sky_top: tuple[int, int, int] = (18, 16, 24)
    sky_mid: tuple[int, int, int] = (54, 34, 42)
    horizon_ash: tuple[int, int, int] = (128, 62, 46)
    ruin_dark: tuple[int, int, int] = (28, 26, 34)
    ruin_lit: tuple[int, int, int] = (58, 52, 64)
    ground_dark: tuple[int, int, int] = (22, 20, 26)
    ground_ash: tuple[int, int, int] = (64, 58, 66)

    # Ciel de cendres et braises
    for y in range(38):
        vt: float = y / 38.0
        for x in range(width):
            c_sky: tuple[int, int, int] = blend_rgb(sky_top, sky_mid, min(1.0, vt * 1.15))
            if vt > 0.55:
                c_sky = blend_rgb(c_sky, horizon_ash, (vt - 0.55) / 0.45 * 0.65)
            buf[y][x] = c_sky

    # Ruines brisées et bannières déchirées à l'arrière-plan
    fill_stroke(buf, width, height, 16.0, 38.0, 16.0, 23.0, 2.2, ruin_dark, ruin_lit)
    fill_stroke(buf, width, height, 14.0, 23.0, 19.0, 25.0, 1.5, ruin_dark, ruin_lit)
    fill_stroke(buf, width, height, 108.0, 38.0, 108.0, 21.0, 2.4, ruin_dark, ruin_lit)
    fill_stroke(buf, width, height, 105.0, 21.0, 112.0, 22.5, 1.4, ruin_dark, ruin_lit)

    # Sol cendreux et cratères
    for y in range(37, height):
        gt: float = (y - 37.0) / float(height - 37)
        for x in range(width):
            wave: float = math.sin(x * 0.05) * 1.1 + math.cos(x * 0.13) * 0.5
            if y >= 38.0 + wave:
                g_col: tuple[int, int, int] = blend_rgb(ground_dark, ground_ash, gt * 0.7)
                buf[y][x] = g_col

    fill_ellipse(
        buf, width, height, 34.0, 44.0, 12.0, 2.4,
        (ground_dark, ground_ash, ruin_lit), lx, ly,
    )
    fill_ellipse(
        buf, width, height, 94.0, 45.0, 14.0, 2.6,
        (ground_dark, ground_ash, ruin_lit), lx, ly,
    )

    # Bouclier fissuré et couronne/laurier terni posés au sol
    shield_dark: tuple[int, int, int] = (52, 46, 56)
    shield_lit: tuple[int, int, int] = (104, 96, 112)
    laurel_dark: tuple[int, int, int] = (92, 74, 28)
    laurel_dim: tuple[int, int, int] = (156, 128, 52)
    crack_col: tuple[int, int, int] = (186, 64, 42)

    fill_ellipse(
        buf, width, height, 42.0, 46.5, 5.2, 2.2,
        (shield_dark, shield_lit, ruin_lit), lx, ly,
    )
    fill_stroke(buf, width, height, 40.0, 45.2, 43.8, 47.8, 0.5, crack_col, crack_col)

    # Couronne/laurier posé à droite (victoire amère)
    wobble_crown: float = math.sin(t * 2.0) * 0.25
    fill_stroke(
        buf, width, height, 81.0, 46.5 + wobble_crown, 88.0, 46.5 + wobble_crown,
        1.1, laurel_dark, laurel_dim,
    )
    fill_stroke(
        buf, width, height, 81.5, 45.2 + wobble_crown, 83.0, 46.5 + wobble_crown,
        0.7, laurel_dark, laurel_dim,
    )
    fill_stroke(
        buf, width, height, 84.5, 44.8 + wobble_crown, 84.5, 46.5 + wobble_crown,
        0.7, laurel_dark, laurel_dim,
    )
    fill_stroke(
        buf, width, height, 87.5, 45.2 + wobble_crown, 86.0, 46.5 + wobble_crown,
        0.7, laurel_dark, laurel_dim,
    )


def draw_weary_victor(
    buf: list[list[tuple[int, int, int] | None]],
    width: int,
    height: int,
    cx: float,
    base_y: float,
    t: float,
    lx: float,
    ly: float,
) -> None:
    cape_dark: tuple[int, int, int] = (54, 22, 32)
    cape_mid: tuple[int, int, int] = (98, 34, 46)
    cape_lit: tuple[int, int, int] = (142, 54, 62)

    armor_dark: tuple[int, int, int] = (58, 64, 76)
    armor_mid: tuple[int, int, int] = (108, 118, 134)
    armor_lit: tuple[int, int, int] = (168, 180, 196)

    skin_dark: tuple[int, int, int] = (118, 82, 62)
    skin_mid: tuple[int, int, int] = (176, 128, 96)
    skin_lit: tuple[int, int, int] = (214, 166, 132)

    gold_dark: tuple[int, int, int] = (132, 96, 34)
    gold_lit: tuple[int, int, int] = (212, 168, 74)
    blade_dark: tuple[int, int, int] = (128, 138, 152)
    blade_lit: tuple[int, int, int] = (218, 228, 238)

    # Respiration lourde et tête légèrement baissée
    heavy_breath: float = math.sin(t * 1.8) * 0.75
    head_tilt_y: float = 1.6 + math.sin(t * 1.8) * 0.45
    hy: float = base_y + heavy_breath * 0.35

    # Cape déchirée qui traîne légèrement
    fill_stroke(
        buf, width, height,
        cx - 2.0, hy - 22.0, cx - 12.5, hy - 2.5,
        3.4, cape_dark, cape_mid,
    )
    fill_stroke(
        buf, width, height,
        cx + 1.5, hy - 22.0, cx + 10.5, hy - 5.5,
        2.5, cape_dark, cape_lit,
    )

    # Jambes fatiguées
    fill_stroke(
        buf, width, height,
        cx - 3.6, hy - 12.0, cx - 5.2, hy - 0.8,
        2.1, armor_dark, armor_mid,
    )
    fill_stroke(
        buf, width, height,
        cx + 3.6, hy - 12.0, cx + 4.8, hy - 0.8,
        2.1, armor_dark, armor_lit,
    )

    # Torse et épaulières
    fill_stroke(
        buf, width, height,
        cx, hy - 22.5, cx, hy - 11.5,
        5.4, armor_dark, armor_mid,
    )
    fill_ellipse(
        buf, width, height,
        cx - 6.2, hy - 21.0, 2.8, 2.3,
        (armor_dark, armor_mid, armor_lit), lx, ly,
    )
    fill_ellipse(
        buf, width, height,
        cx + 6.2, hy - 21.0, 2.8, 2.3,
        (armor_dark, armor_mid, armor_lit), lx, ly,
    )

    # Tête penchée vers l'avant (poids de la victoire)
    head_y: float = hy - 28.5 + head_tilt_y
    fill_ellipse(
        buf, width, height,
        cx, head_y, 5.2, 5.8,
        (skin_dark, skin_mid, skin_lit), lx, ly,
    )
    fill_stroke(
        buf, width, height,
        cx - 4.8, head_y - 2.2, cx + 4.8, head_y - 2.8,
        2.2, armor_dark, armor_mid,
    )

    # Épée longue plantée dans le sol à droite, main posée sur le pommeau
    sword_x: float = cx + 10.5
    fill_stroke(
        buf, width, height,
        sword_x, hy - 19.0, sword_x, hy - 1.5,
        1.1, blade_dark, blade_lit,
    )
    fill_stroke(
        buf, width, height,
        sword_x - 3.2, hy - 18.8, sword_x + 3.2, hy - 18.8,
        1.0, gold_dark, gold_lit,
    )
    fill_stroke(
        buf, width, height,
        sword_x, hy - 22.5, sword_x, hy - 18.8,
        1.0, gold_dark, gold_lit,
    )
    fill_stroke(
        buf, width, height,
        cx + 6.5, hy - 19.5, sword_x, hy - 21.2 + heavy_breath * 0.4,
        1.7, skin_dark, skin_lit,
    )
    fill_stroke(
        buf, width, height,
        cx - 6.5, hy - 19.5, cx - 8.5, hy - 11.5,
        1.7, skin_dark, skin_mid,
    )


def render_bitter_victory_frame(t: float) -> list[str]:
    width: int = 128
    height: int = 56

    ember_dark: tuple[int, int, int] = (112, 34, 24)
    ember_mid: tuple[int, int, int] = (218, 92, 42)
    ember_lit: tuple[int, int, int] = (255, 198, 112)

    buf: list[list[tuple[int, int, int] | None]] = []
    for _ in range(height):
        row_buf: list[tuple[int, int, int] | None] = []
        for _ in range(width):
            row_buf.append(None)
        buf.append(row_buf)

    lx: float = -0.45
    ly: float = -0.65
    lz: float = 0.61
    ln: float = math.sqrt(lx * lx + ly * ly + lz * lz)
    lx = lx / ln
    ly = ly / ln
    lz = lz / ln

    cx: float = width / 2.0

    draw_bitter_battlefield(buf, width, height, t, lx, ly)
    draw_weary_victor(buf, width, height, cx, 47.5, t, lx, ly)

    # Cendres et braises qui montent doucement
    for idx_e in range(14):
        phase: float = (t * 0.28 + idx_e * 0.071) % 1.0
        ex: float = cx + math.sin(t * 1.4 + idx_e * 1.7) * (18.0 + idx_e * 3.2)
        ey: float = 42.0 - phase * 34.0
        er: float = 0.55 + (1.0 - phase) * 0.85
        fill_ellipse(
            buf, width, height,
            ex, ey, er, er,
            (ember_dark, ember_mid, ember_lit), lx, ly,
        )

    res: list[str] = []
    for y in range(0, height, 2):
        parts: list[str] = []
        cur_fg: tuple[int, int, int] | None = None
        cur_bg: tuple[int, int, int] | None = None
        for x in range(width):
            top: tuple[int, int, int] | None = buf[y][x]
            bot: tuple[int, int, int] | None = None
            if y + 1 < height:
                bot = buf[y + 1][x]

            if top is None and bot is None:
                if cur_fg is not None or cur_bg is not None:
                    parts.append("\x1b[0m")
                    cur_fg = None
                    cur_bg = None
                parts.append(" ")
            elif top is not None and bot is None:
                if top != cur_fg or cur_bg is not None:
                    parts.append(f"\x1b[0m\x1b[38;2;{top[0]};{top[1]};{top[2]}m")
                    cur_fg = top
                    cur_bg = None
                parts.append("▀")
            elif top is None and bot is not None:
                if bot != cur_fg or cur_bg is not None:
                    parts.append(f"\x1b[0m\x1b[38;2;{bot[0]};{bot[1]};{bot[2]}m")
                    cur_fg = bot
                    cur_bg = None
                parts.append("▄")
            elif top is not None and bot is not None:
                if top == bot:
                    if top != cur_fg or cur_bg is not None:
                        parts.append(f"\x1b[0m\x1b[38;2;{top[0]};{top[1]};{top[2]}m")
                        cur_fg = top
                        cur_bg = None
                    parts.append("█")
                else:
                    if top != cur_fg or bot != cur_bg:
                        parts.append(
                            f"\x1b[0m\x1b[38;2;{top[0]};{top[1]};{top[2]}m"
                            f"\x1b[48;2;{bot[0]};{bot[1]};{bot[2]}m"
                        )
                        cur_fg = top
                        cur_bg = bot
                    parts.append("▀")

        if cur_fg is not None or cur_bg is not None:
            parts.append("\x1b[0m")
        res.append("".join(parts))

    return res


def victoire_amere_anime(duration: float = 5.0, fps: int = 24) -> None:
    width: int = 128
    term_cols: int = 148
    pad_len: int = (term_cols - width) // 2
    if pad_len < 0:
        pad_len = 0
    pad: str = " " * pad_len

    titre: str = "Une Victoire au gout de défaite"
    title_offset: int = (term_cols - len(titre)) // 2
    if title_offset < 0:
        title_offset = 0
    title_pad: str = " " * title_offset

    frame_time: float = 1.0 / fps
    print("\x1b[?25l\x1b[2J", end="", flush=True)
    t0: float = time.time()
    now: float = 0.0

    while now < duration:
        frame: list[str] = render_bitter_victory_frame(now)
        padded_lines: list[str] = []
        for row in frame:
            padded_lines.append(pad + row + "\x1b[K")

        out: str = "\x1b[H" + "\n".join(padded_lines)
        out = out + f"\n{title_pad}\x1b[38;2;212;168;74m{titre}\x1b[0m\x1b[K"
        print(out, end="", flush=True)

        spent: float = (time.time() - t0) - now
        delay: float = frame_time - (spent % frame_time)
        remaining: float = duration - (time.time() - t0)
        if delay > remaining:
            delay = remaining
        if delay > 0.0:
            time.sleep(delay)

        now = time.time() - t0

    print("\x1b[?25h\x1b[0m")

