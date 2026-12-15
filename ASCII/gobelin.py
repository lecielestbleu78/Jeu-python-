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


def draw_village_house(
    buf: list[list[tuple[int, int, int] | None]],
    width: int,
    height: int,
    hx: float,
    base_y: float,
    hw: float,
    hh: float,
    t: float,
    has_win: bool,
) -> None:
    wall_lit: tuple[int, int, int] = (188, 168, 138)
    wall_dark: tuple[int, int, int] = (126, 108, 88)
    roof_lit: tuple[int, int, int] = (158, 64, 46)
    roof_dark: tuple[int, int, int] = (96, 38, 30)
    win_off: tuple[int, int, int] = (34, 38, 52)
    win_on: tuple[int, int, int] = (255, 198, 76)

    wall_top: int = int(round(base_y - hh))
    wall_bot: int = int(round(base_y))
    x_left: int = int(round(hx - hw * 0.5))
    x_right: int = int(round(hx + hw * 0.5))

    # Murs de la maison
    for py in range(wall_top, wall_bot + 1):
        if 0 <= py < height:
            for px in range(x_left, x_right + 1):
                if 0 <= px < width:
                    if px < int(round(hx)):
                        buf[py][px] = wall_lit
                    else:
                        buf[py][px] = wall_dark

    # Toit en pente / pignon
    roof_h: float = hh * 0.65
    steps_r: int = int(math.ceil(roof_h * 2.0))
    if steps_r < 1:
        steps_r = 1
    for s in range(steps_r + 1):
        u: float = s / float(steps_r)
        ry: int = int(round(wall_top - roof_h * (1.0 - u)))
        span: float = (hw * 0.5 + 1.8) * (0.15 + 0.85 * u)
        rx0: int = int(round(hx - span))
        rx1: int = int(round(hx + span))
        if 0 <= ry < height:
            for px in range(rx0, rx1 + 1):
                if 0 <= px < width:
                    if px < int(round(hx)):
                        buf[ry][px] = roof_lit
                    else:
                        buf[ry][px] = roof_dark

    # Petite fenêtre scintillante
    if has_win:
        flicker: float = 0.5 + 0.5 * math.sin(t * 3.4 + hx * 0.3)
        w_col: tuple[int, int, int] = blend_rgb(win_off, win_on, 0.35 + 0.65 * flicker)
        wy0: int = int(round(base_y - hh * 0.58))
        wy1: int = wy0 + 1
        wx0: int = int(round(hx - 1.2))
        wx1: int = wx0 + 2
        for py in range(wy0, wy1 + 1):
            if 0 <= py < height:
                for px in range(wx0, wx1 + 1):
                    if 0 <= px < width:
                        buf[py][px] = w_col


def draw_village_background(
    buf: list[list[tuple[int, int, int] | None]],
    width: int,
    height: int,
    t: float,
    lx: float,
    ly: float,
) -> None:
    sky_top: tuple[int, int, int] = (22, 32, 58)
    sky_mid: tuple[int, int, int] = (64, 74, 108)
    horizon_warm: tuple[int, int, int] = (176, 128, 92)
    hill_far: tuple[int, int, int] = (46, 74, 68)
    hill_near: tuple[int, int, int] = (34, 62, 48)
    path_dark: tuple[int, int, int] = (92, 68, 48)
    path_lit: tuple[int, int, int] = (156, 118, 78)
    tree_dark: tuple[int, int, int] = (24, 52, 36)
    tree_lit: tuple[int, int, int] = (58, 108, 62)

    # Ciel crépusculaire avec lueur douce à l'horizon
    for y in range(34):
        vt: float = y / 34.0
        for x in range(width):
            c_sky: tuple[int, int, int] = blend_rgb(sky_top, sky_mid, min(1.0, vt * 1.1))
            if vt > 0.6:
                c_sky = blend_rgb(c_sky, horizon_warm, (vt - 0.6) / 0.4 * 0.65)
            buf[y][x] = c_sky

    # Collines lointaines
    for x in range(width):
        h_far: float = 24.0 + math.sin(x * 0.045 + 0.8) * 3.5 + math.cos(x * 0.11) * 1.4
        for y in range(int(h_far), 34):
            if 0 <= y < height:
                buf[y][x] = hill_far

    # Maisons du village disposées sur les côtés et en retrait
    draw_village_house(buf, width, height, 14.0, 33.5, 11.0, 6.5, t, True)
    draw_village_house(buf, width, height, 28.0, 32.0, 8.5, 5.0, t, False)
    draw_village_house(buf, width, height, 98.0, 32.0, 9.0, 5.2, t, True)
    draw_village_house(buf, width, height, 113.0, 34.0, 12.0, 7.0, t, True)

    # Petits arbres du village
    fill_ellipse(
        buf, width, height, 41.0, 31.5, 4.2, 3.2,
        (tree_dark, tree_lit, hill_near), lx, ly,
    )
    fill_ellipse(
        buf, width, height, 85.0, 31.5, 4.5, 3.4,
        (tree_dark, tree_lit, hill_near), lx, ly,
    )

    # Prairies et chemin de terre menant vers le centre
    for y in range(32, height):
        gt: float = (y - 32.0) / float(height - 32)
        for x in range(width):
            ground_y: float = 33.0 + math.sin(x * 0.04) * 1.2
            if y >= ground_y:
                g_col: tuple[int, int, int] = blend_rgb(hill_far, hill_near, min(1.0, gt * 1.2))
                path_center: float = 64.0 + math.sin(y * 0.14) * 7.0
                path_half: float = 4.0 + gt * 14.0
                if abs(x - path_center) <= path_half:
                    p_blend: float = 1.0 - abs(x - path_center) / max(0.1, path_half)
                    g_col = blend_rgb(g_col, blend_rgb(path_dark, path_lit, gt), p_blend * 0.85)
                buf[y][x] = g_col


def draw_clash_goblin(
    buf: list[list[tuple[int, int, int] | None]],
    width: int,
    height: int,
    cx: float,
    base_y: float,
    t: float,
    lx: float,
    ly: float,
) -> None:
    skin_dark: tuple[int, int, int] = (54, 112, 34)
    skin_mid: tuple[int, int, int] = (118, 186, 54)
    skin_lit: tuple[int, int, int] = (176, 232, 92)
    nose_lit: tuple[int, int, int] = (218, 174, 128)
    brow_dark: tuple[int, int, int] = (46, 98, 28)

    eye_white: tuple[int, int, int] = (238, 242, 214)
    eye_iris: tuple[int, int, int] = (72, 134, 62)
    mouth_dark: tuple[int, int, int] = (34, 16, 18)
    teeth_col: tuple[int, int, int] = (242, 238, 224)

    strap_dark: tuple[int, int, int] = (128, 28, 24)
    strap_lit: tuple[int, int, int] = (214, 54, 46)
    shorts_dark: tuple[int, int, int] = (44, 38, 36)
    shorts_mid: tuple[int, int, int] = (78, 66, 58)
    shoe_dark: tuple[int, int, int] = (48, 44, 46)
    shoe_brown: tuple[int, int, int] = (122, 86, 56)

    gold_dark: tuple[int, int, int] = (124, 86, 24)
    gold_lit: tuple[int, int, int] = (218, 174, 68)
    blade_dark: tuple[int, int, int] = (128, 140, 154)
    blade_lit: tuple[int, int, int] = (228, 236, 244)

    bounce: float = abs(math.sin(t * 3.0)) * 1.1
    hy: float = base_y - bounce
    ear_wobble: float = math.sin(t * 4.5) * 1.2
    dagger_lift: float = math.sin(t * 4.5) * 1.3

    # Chaussures pointues
    fill_stroke(
        buf, width, height,
        cx - 6.5, hy - 3.5, cx - 12.5, hy - 1.2,
        1.8, shoe_dark, shoe_dark,
    )
    fill_stroke(
        buf, width, height,
        cx - 12.5, hy - 1.2, cx - 15.5, hy - 3.8,
        1.2, shoe_dark, shoe_dark,
    )
    fill_stroke(
        buf, width, height,
        cx + 4.5, hy - 2.2, cx + 10.5, hy - 0.8,
        1.8, shoe_brown, shoe_brown,
    )
    fill_stroke(
        buf, width, height,
        cx + 10.5, hy - 0.8, cx + 13.0, hy - 2.4,
        1.1, shoe_brown, shoe_brown,
    )

    # Jambes vertes et short
    fill_stroke(
        buf, width, height,
        cx - 4.8, hy - 10.5, cx - 6.5, hy - 3.5,
        2.0, skin_dark, skin_mid,
    )
    fill_stroke(
        buf, width, height,
        cx + 4.2, hy - 10.5, cx + 5.2, hy - 2.2,
        2.0, skin_dark, skin_mid,
    )
    fill_ellipse(
        buf, width, height,
        cx, hy - 11.2, 7.6, 4.4,
        (shorts_dark, shorts_mid, shorts_mid), lx, ly,
    )

    # Torse vert et bretelles rouges croisées
    fill_ellipse(
        buf, width, height,
        cx, hy - 17.5, 7.2, 6.8,
        (skin_dark, skin_mid, skin_lit), lx, ly,
    )
    fill_stroke(
        buf, width, height,
        cx - 3.6, hy - 22.5, cx + 3.2, hy - 10.5,
        1.3, strap_dark, strap_lit,
    )
    fill_stroke(
        buf, width, height,
        cx + 3.4, hy - 22.5, cx - 3.0, hy - 10.5,
        1.3, strap_dark, strap_lit,
    )

    # Bras droit levé et main fermée
    fill_stroke(
        buf, width, height,
        cx - 6.8, hy - 19.5, cx - 10.5, hy - 21.5,
        2.0, skin_dark, skin_lit,
    )
    fill_stroke(
        buf, width, height,
        cx - 10.5, hy - 21.5, cx - 8.5, hy - 25.2,
        1.9, skin_dark, skin_lit,
    )
    fill_ellipse(
        buf, width, height,
        cx - 8.2, hy - 25.8, 2.5, 2.2,
        (skin_dark, skin_mid, skin_lit), lx, ly,
    )

    # Grandes oreilles pointues écartées
    fill_stroke(
        buf, width, height,
        cx - 6.8, hy - 31.0, cx - 18.5, hy - 33.8 + ear_wobble,
        2.4, skin_dark, skin_lit,
    )
    fill_stroke(
        buf, width, height,
        cx + 6.8, hy - 31.0, cx + 18.5, hy - 35.8 - ear_wobble,
        2.5, skin_dark, skin_lit,
    )

    # Tête haute, sourcils, yeux, gros nez et sourire
    fill_ellipse(
        buf, width, height,
        cx, hy - 33.5, 7.4, 8.6,
        (skin_dark, skin_mid, skin_lit), lx, ly,
    )
    fill_ellipse(
        buf, width, height,
        cx, hy - 27.5, 5.4, 3.8,
        (skin_dark, skin_mid, skin_lit), lx, ly,
    )
    fill_stroke(
        buf, width, height,
        cx - 5.2, hy - 33.2, cx - 1.2, hy - 32.5,
        1.3, brow_dark, skin_lit,
    )
    fill_stroke(
        buf, width, height,
        cx + 1.2, hy - 32.5, cx + 5.6, hy - 33.6,
        1.4, brow_dark, skin_lit,
    )
    fill_ellipse(
        buf, width, height,
        cx - 3.2, hy - 31.2, 1.8, 1.4,
        (eye_iris, eye_white, eye_white), lx, ly,
    )
    fill_ellipse(
        buf, width, height,
        cx + 3.2, hy - 31.2, 1.8, 1.4,
        (eye_iris, eye_white, eye_white), lx, ly,
    )
    fill_ellipse(
        buf, width, height,
        cx - 3.0, hy - 31.2, 0.75, 0.9,
        (mouth_dark, eye_iris, eye_iris), lx, ly,
    )
    fill_ellipse(
        buf, width, height,
        cx + 3.0, hy - 31.2, 0.75, 0.9,
        (mouth_dark, eye_iris, eye_iris), lx, ly,
    )
    fill_ellipse(
        buf, width, height,
        cx - 0.4, hy - 29.5, 2.7, 2.3,
        (skin_mid, nose_lit, nose_lit), lx, ly,
    )
    fill_stroke(
        buf, width, height,
        cx - 3.6, hy - 26.5, cx + 3.8, hy - 27.2,
        1.1, mouth_dark, mouth_dark,
    )
    fill_stroke(
        buf, width, height,
        cx - 1.8, hy - 27.2, cx - 1.5, hy - 26.2,
        0.55, teeth_col, teeth_col,
    )
    fill_stroke(
        buf, width, height,
        cx + 1.2, hy - 27.5, cx + 1.5, hy - 26.5,
        0.55, teeth_col, teeth_col,
    )

    # Bras gauche et grande dague tenue en travers
    hand_x: float = cx + 10.5
    hand_y: float = hy - 14.5 + dagger_lift * 0.5
    fill_stroke(
        buf, width, height,
        cx + 6.8, hy - 19.5, cx + 11.2, hy - 17.5,
        2.0, skin_dark, skin_lit,
    )
    fill_stroke(
        buf, width, height,
        cx + 11.2, hy - 17.5, hand_x, hand_y,
        1.9, skin_dark, skin_lit,
    )

    guard_x: float = cx + 6.2
    guard_y: float = hy - 15.2 + dagger_lift * 0.5
    tip_x: float = cx - 4.8
    tip_y: float = hy - 21.8 + dagger_lift * 0.5
    pommel_x: float = cx + 13.5
    pommel_y: float = hy - 12.6 + dagger_lift * 0.5

    fill_stroke(
        buf, width, height,
        hand_x, hand_y, pommel_x, pommel_y,
        1.3, gold_dark, gold_lit,
    )
    fill_stroke(
        buf, width, height,
        guard_x - 1.8, guard_y - 2.2, guard_x + 1.8, guard_y + 2.2,
        1.3, gold_dark, gold_lit,
    )
    fill_stroke(
        buf, width, height,
        guard_x, guard_y, tip_x, tip_y,
        2.3, blade_dark, blade_lit,
    )
    fill_ellipse(
        buf, width, height,
        hand_x, hand_y, 2.3, 2.1,
        (skin_dark, skin_mid, skin_lit), lx, ly,
    )


def render_clash_goblin_frame(t: float) -> list[str]:
    width: int = 128
    height: int = 56

    spark_dark: tuple[int, int, int] = (148, 92, 24)
    spark_mid: tuple[int, int, int] = (248, 198, 68)
    spark_lit: tuple[int, int, int] = (255, 248, 196)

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

    # Arrière-plan village
    draw_village_background(buf, width, height, t, lx, ly)

    # Gobelin au premier plan
    draw_clash_goblin(buf, width, height, cx, 50.0, t, lx, ly)

    # Petites lucioles / étincelles dorées dans le village
    for idx_s in range(10):
        phase: float = (t * 0.4 + idx_s * 0.1) % 1.0
        sx: float = 12.0 + ((idx_s * 17.0 + t * 8.0) % float(width - 24))
        sy: float = 29.0 - phase * 18.0 + math.sin(t * 2.5 + idx_s) * 1.5
        sr: float = 0.55 + (1.0 - phase) * 0.75
        fill_ellipse(
            buf, width, height,
            sx, sy, sr, sr,
            (spark_dark, spark_mid, spark_lit), lx, ly,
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


def ascii_gobelin(duration: float = 5.0, fps: int = 24) -> None:
    width: int = 128
    term_cols: int = 148
    pad_len: int = (term_cols - width) // 2
    if pad_len < 0:
        pad_len = 0
    pad: str = " " * pad_len

    titre: str = "Le Gobelin du Village"
    title_offset: int = (term_cols - len(titre)) // 2
    if title_offset < 0:
        title_offset = 0
    title_pad: str = " " * title_offset

    frame_time: float = 1.0 / fps
    print("\x1b[?25l\x1b[2J", end="", flush=True)
    t0: float = time.time()
    now: float = 0.0

    while now < duration:
        frame: list[str] = render_clash_goblin_frame(now)
        padded_lines: list[str] = []
        for row in frame:
            padded_lines.append(pad + row + "\x1b[K")

        out: str = "\x1b[H" + "\n".join(padded_lines)
        out = out + f"\n{title_pad}\x1b[38;2;176;232;92m{titre}\x1b[0m\x1b[K"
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


