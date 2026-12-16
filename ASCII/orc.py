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


def draw_orc(
    buf: list[list[tuple[int, int, int] | None]],
    width: int,
    height: int,
    cx: float,
    base_y: float,
    t: float,
    lx: float,
    ly: float,
) -> None:
    skin_dark: tuple[int, int, int] = (46, 68, 44)
    skin_mid: tuple[int, int, int] = (92, 128, 72)
    skin_lit: tuple[int, int, int] = (146, 178, 104)

    iron_dark: tuple[int, int, int] = (42, 46, 56)
    iron_mid: tuple[int, int, int] = (86, 92, 108)
    iron_lit: tuple[int, int, int] = (154, 164, 182)

    leather_dark: tuple[int, int, int] = (54, 30, 24)
    leather_mid: tuple[int, int, int] = (104, 54, 36)

    eye_glow: tuple[int, int, int] = (255, 112, 36)
    eye_core: tuple[int, int, int] = (255, 224, 128)
    tusk_dark: tuple[int, int, int] = (166, 152, 122)
    tusk_lit: tuple[int, int, int] = (244, 238, 218)
    mouth_dark: tuple[int, int, int] = (28, 12, 14)
    blade_lit: tuple[int, int, int] = (212, 222, 236)

    stomp: float = abs(math.sin(t * 2.4)) * 1.2
    hy: float = base_y - stomp
    axe_swing: float = math.sin(t * 2.4) * 1.4

    # Jambes massives et bottes ferrées
    fill_stroke(
        buf, width, height,
        cx - 6.5, hy - 13.0, cx - 8.5, hy - 1.5,
        3.2, leather_dark, leather_mid,
    )
    fill_stroke(
        buf, width, height,
        cx + 6.5, hy - 13.0, cx + 8.5, hy - 1.5,
        3.2, leather_dark, leather_mid,
    )
    fill_ellipse(
        buf, width, height,
        cx - 9.2, hy - 1.5, 4.2, 2.0,
        (iron_dark, iron_mid, iron_lit), lx, ly,
    )
    fill_ellipse(
        buf, width, height,
        cx + 9.2, hy - 1.5, 4.2, 2.0,
        (iron_dark, iron_mid, iron_lit), lx, ly,
    )

    # Torse imposant, ceinture et épaulières cloutées
    fill_stroke(
        buf, width, height,
        cx, hy - 27.0, cx, hy - 12.0,
        10.5, skin_dark, skin_mid,
    )
    fill_stroke(
        buf, width, height,
        cx - 10.5, hy - 13.5, cx + 10.5, hy - 13.5,
        1.8, leather_dark, iron_lit,
    )
    fill_ellipse(
        buf, width, height,
        cx - 12.5, hy - 25.0, 5.4, 4.2,
        (iron_dark, iron_mid, iron_lit), lx, ly,
    )
    fill_ellipse(
        buf, width, height,
        cx + 12.5, hy - 25.0, 5.4, 4.2,
        (iron_dark, iron_mid, iron_lit), lx, ly,
    )
    fill_stroke(
        buf, width, height,
        cx - 12.5, hy - 29.5, cx - 12.5, hy - 27.0,
        1.2, iron_mid, iron_lit,
    )
    fill_stroke(
        buf, width, height,
        cx + 12.5, hy - 29.5, cx + 12.5, hy - 27.0,
        1.2, iron_mid, iron_lit,
    )

    # Oreilles courtes et épaisses d'orc
    fill_stroke(
        buf, width, height,
        cx - 8.2, hy - 34.5, cx - 13.5, hy - 35.5,
        1.8, skin_dark, skin_lit,
    )
    fill_stroke(
        buf, width, height,
        cx + 8.2, hy - 34.5, cx + 13.5, hy - 35.5,
        1.8, skin_dark, skin_lit,
    )

    # Crâne et mâchoire large
    fill_ellipse(
        buf, width, height,
        cx, hy - 35.5, 8.2, 7.6,
        (skin_dark, skin_mid, skin_lit), lx, ly,
    )
    fill_ellipse(
        buf, width, height,
        cx, hy - 30.2, 7.2, 4.2,
        (skin_dark, skin_mid, skin_lit), lx, ly,
    )

    # Gros sourcils froncés et yeux rouge-orange menaçants
    fill_stroke(
        buf, width, height,
        cx - 6.2, hy - 37.2, cx - 1.2, hy - 35.2,
        1.5, skin_dark, skin_lit,
    )
    fill_stroke(
        buf, width, height,
        cx + 1.2, hy - 35.2, cx + 6.2, hy - 37.2,
        1.5, skin_dark, skin_lit,
    )
    fill_ellipse(
        buf, width, height,
        cx - 3.6, hy - 35.0, 1.8, 1.2,
        (eye_glow, eye_core, eye_core), lx, ly,
    )
    fill_ellipse(
        buf, width, height,
        cx + 3.6, hy - 35.0, 1.8, 1.2,
        (eye_glow, eye_core, eye_core), lx, ly,
    )

    # Nez large et écrasé
    fill_ellipse(
        buf, width, height,
        cx, hy - 32.8, 3.2, 2.2,
        (skin_dark, skin_mid, skin_lit), lx, ly,
    )

    # Bouche grognante et deux crocs ascendants
    fill_stroke(
        buf, width, height,
        cx - 4.5, hy - 29.2, cx + 4.5, hy - 29.2,
        1.5, mouth_dark, mouth_dark,
    )
    fill_stroke(
        buf, width, height,
        cx - 4.6, hy - 28.5, cx - 5.2, hy - 32.5,
        1.2, tusk_dark, tusk_lit,
    )
    fill_stroke(
        buf, width, height,
        cx + 4.6, hy - 28.5, cx + 5.2, hy - 32.5,
        1.2, tusk_dark, tusk_lit,
    )

    # Bras gauche musclé
    fill_stroke(
        buf, width, height,
        cx - 11.5, hy - 22.5, cx - 15.0, hy - 13.5,
        2.6, skin_dark, skin_lit,
    )

    # Bras droit et lourde hache de guerre
    hand_x: float = cx + 14.5
    hand_y: float = hy - 16.0 + axe_swing * 0.5
    top_axe_x: float = cx + 17.5 + axe_swing
    top_axe_y: float = hy - 36.0 + axe_swing * 0.4
    bot_axe_x: float = cx + 12.5
    bot_axe_y: float = hy - 4.0

    fill_stroke(
        buf, width, height,
        cx + 11.5, hy - 22.5, hand_x, hand_y,
        2.6, skin_dark, skin_lit,
    )
    fill_stroke(
        buf, width, height,
        bot_axe_x, bot_axe_y, top_axe_x, top_axe_y,
        1.4, leather_dark, leather_mid,
    )
    fill_ellipse(
        buf, width, height,
        top_axe_x + 3.2, top_axe_y + 1.5, 4.4, 5.6,
        (iron_dark, iron_mid, blade_lit), lx, ly,
    )


def render_orc_frame(t: float) -> list[str]:
    width: int = 128
    height: int = 56

    bg_top: tuple[int, int, int] = (14, 16, 22)
    bg_bot: tuple[int, int, int] = (32, 22, 24)
    hearth_glow: tuple[int, int, int] = (156, 68, 34)
    ember_dark: tuple[int, int, int] = (128, 36, 22)
    ember_mid: tuple[int, int, int] = (232, 104, 38)
    ember_lit: tuple[int, int, int] = (255, 214, 118)
    ground_dark: tuple[int, int, int] = (22, 20, 26)
    ground_lit: tuple[int, int, int] = (54, 48, 58)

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
    pulse: float = 0.5 + 0.5 * math.sin(t * 2.6)

    for y in range(height):
        vt: float = y / float(height)
        for x in range(width):
            base_c: tuple[int, int, int] = blend_rgb(bg_top, bg_bot, vt)
            dx: float = (x - cx) / 44.0
            dy: float = (y - 28.0) / 22.0
            dist: float = math.sqrt(dx * dx + dy * dy)
            glow: float = max(0.0, 1.0 - dist) ** 1.6 * (0.28 + 0.16 * pulse)
            buf[y][x] = blend_rgb(base_c, hearth_glow, glow)

    for y in range(47, height):
        gt: float = (y - 47.0) / float(height - 47)
        for x in range(width):
            floor_y: float = 48.0 + math.sin(x * 0.05) * 1.2
            if y >= floor_y:
                buf[y][x] = blend_rgb(ground_dark, ground_lit, gt)

    draw_orc(buf, width, height, cx, 48.5, t, lx, ly)

    for idx_e in range(12):
        phase: float = (t * 0.38 + idx_e * 0.083) % 1.0
        ex: float = cx + math.sin(t * 1.9 + idx_e * 1.5) * (20.0 + idx_e * 2.8)
        ey: float = 44.0 - phase * 36.0
        er: float = 0.6 + (1.0 - phase) * 0.9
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


def orc_anime(duration: float = 5.0, fps: int = 24) -> None:
    width: int = 128
    term_cols: int = 148
    pad_len: int = (term_cols - width) // 2
    if pad_len < 0:
        pad_len = 0
    pad: str = " " * pad_len

    titre: str = "Le livre dont vous etes le heros — L'Orc"
    title_offset: int = (term_cols - len(titre)) // 2
    if title_offset < 0:
        title_offset = 0
    title_pad: str = " " * title_offset

    frame_time: float = 1.0 / fps
    print("\x1b[?25l\x1b[2J", end="", flush=True)
    t0: float = time.time()
    now: float = 0.0

    while now < duration:
        frame: list[str] = render_orc_frame(now)
        padded_lines: list[str] = []
        for row in frame:
            padded_lines.append(pad + row + "\x1b[K")

        out: str = "\x1b[H" + "\n".join(padded_lines)
        out = out + f"\n{title_pad}\x1b[38;2;146;178;104m{titre}\x1b[0m\x1b[K"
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
