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


def draw_victory_letter(
    buf: list[list[tuple[int, int, int] | None]],
    width: int,
    height: int,
    ch: str,
    lx_box: float,
    top_y: float,
    box_w: float,
    box_h: float,
    thick: float,
    col_dark: tuple[int, int, int],
    col_lit: tuple[int, int, int],
) -> None:
    right_x: float = lx_box + box_w
    mid_x: float = lx_box + box_w * 0.5
    bot_y: float = top_y + box_h

    if ch == "V":
        fill_stroke(buf, width, height, lx_box, top_y, mid_x, bot_y, thick, col_dark, col_lit)
        fill_stroke(buf, width, height, right_x, top_y, mid_x, bot_y, thick, col_dark, col_lit)
    elif ch == "I":
        fill_stroke(buf, width, height, mid_x, top_y, mid_x, bot_y, thick, col_dark, col_lit)
        fill_stroke(buf, width, height, lx_box + 1.0, top_y, right_x - 1.0, top_y, thick * 0.85, col_dark, col_lit)
        fill_stroke(buf, width, height, lx_box + 1.0, bot_y, right_x - 1.0, bot_y, thick * 0.85, col_dark, col_lit)
    elif ch == "C":
        fill_stroke(buf, width, height, right_x, top_y, lx_box + 1.2, top_y, thick, col_dark, col_lit)
        fill_stroke(buf, width, height, lx_box + 1.2, top_y, lx_box, bot_y, thick, col_dark, col_lit)
        fill_stroke(buf, width, height, lx_box, bot_y, right_x, bot_y, thick, col_dark, col_lit)
    elif ch == "T":
        fill_stroke(buf, width, height, lx_box, top_y, right_x, top_y, thick, col_dark, col_lit)
        fill_stroke(buf, width, height, mid_x, top_y, mid_x, bot_y, thick, col_dark, col_lit)
    elif ch == "O":
        fill_stroke(buf, width, height, lx_box + 1.0, top_y, right_x - 1.0, top_y, thick, col_dark, col_lit)
        fill_stroke(buf, width, height, right_x - 1.0, top_y, right_x, bot_y, thick, col_dark, col_lit)
        fill_stroke(buf, width, height, right_x, bot_y, lx_box + 1.0, bot_y, thick, col_dark, col_lit)
        fill_stroke(buf, width, height, lx_box + 1.0, bot_y, lx_box, top_y, thick, col_dark, col_lit)
    elif ch == "R":
        fill_stroke(buf, width, height, lx_box, top_y, lx_box, bot_y, thick, col_dark, col_lit)
        fill_stroke(buf, width, height, lx_box, top_y, right_x - 1.0, top_y, thick, col_dark, col_lit)
        fill_stroke(buf, width, height, right_x - 1.0, top_y, right_x, top_y + box_h * 0.5, thick, col_dark, col_lit)
        fill_stroke(buf, width, height, right_x, top_y + box_h * 0.5, lx_box, top_y + box_h * 0.5, thick, col_dark, col_lit)
        fill_stroke(buf, width, height, mid_x, top_y + box_h * 0.5, right_x, bot_y, thick, col_dark, col_lit)
    elif ch == "Y":
        mid_y: float = top_y + box_h * 0.52
        fill_stroke(buf, width, height, lx_box, top_y, mid_x, mid_y, thick, col_dark, col_lit)
        fill_stroke(buf, width, height, right_x, top_y, mid_x, mid_y, thick, col_dark, col_lit)
        fill_stroke(buf, width, height, mid_x, mid_y, mid_x, bot_y, thick, col_dark, col_lit)


def draw_celebrating_hero(
    buf: list[list[tuple[int, int, int] | None]],
    width: int,
    height: int,
    hx: float,
    base_y: float,
    t: float,
    lx: float,
    ly: float,
) -> None:
    tunic_dark: tuple[int, int, int] = (16, 76, 118)
    tunic_base: tuple[int, int, int] = (26, 128, 184)
    tunic_lit: tuple[int, int, int] = (72, 178, 228)
    skin_col: tuple[int, int, int] = (224, 182, 142)
    hair_col: tuple[int, int, int] = (168, 126, 74)
    leather_dark: tuple[int, int, int] = (66, 44, 30)
    leather_mid: tuple[int, int, int] = (112, 76, 48)
    blade_col: tuple[int, int, int] = (218, 232, 246)
    gold_shine: tuple[int, int, int] = (255, 246, 190)

    jump_h: float = abs(math.sin(t * 4.5)) * 2.2
    hy: float = base_y - jump_h
    arm_wave: float = math.sin(t * 7.0) * 1.4

    # Jambes et bottes bondissantes
    fill_stroke(buf, width, height, hx - 2.0, hy - 5.2, hx - 2.8, hy - 0.4, 1.1, leather_dark, leather_mid)
    fill_stroke(buf, width, height, hx + 2.0, hy - 5.2, hx + 2.8, hy - 0.4, 1.1, leather_dark, leather_mid)

    # Tunique bleue
    fill_ellipse(buf, width, height, hx, hy - 8.2, 2.8, 3.3, (tunic_dark, tunic_base, tunic_lit), lx, ly)

    # Bras gauche levé en célébration
    fill_stroke(buf, width, height, hx - 2.4, hy - 9.8, hx - 5.2, hy - 13.8 + arm_wave, 0.9, tunic_base, tunic_lit)

    # Bras droit tenant l'épée levée vers le ciel
    hand_x: float = hx + 2.6
    hand_y: float = hy - 10.2 - abs(arm_wave) * 0.6
    tip_x: float = hx + 6.4 + arm_wave * 0.5
    tip_y: float = hy - 18.2
    fill_stroke(buf, width, height, hx + 2.2, hy - 9.6, hand_x, hand_y, 0.9, tunic_base, tunic_lit)
    fill_stroke(buf, width, height, hand_x - 1.4, hand_y - 0.6, hand_x + 1.4, hand_y + 0.6, 0.7, hair_col, gold_shine)
    fill_stroke(buf, width, height, hand_x, hand_y, tip_x, tip_y, 0.75, blade_col, gold_shine)

    # Tête et cheveux
    fill_ellipse(buf, width, height, hx, hy - 13.4, 2.1, 2.2, (hair_col, skin_col, gold_shine), lx, ly)
    fill_ellipse(buf, width, height, hx, hy - 14.3, 2.3, 1.5, (leather_dark, hair_col, gold_shine), lx, ly)


def render_victory_frame(t: float) -> list[str]:
    width: int = 128
    height: int = 56

    bg_top: tuple[int, int, int] = (14, 16, 34)
    bg_bot: tuple[int, int, int] = (34, 24, 54)

    gold_shadow: tuple[int, int, int] = (148, 86, 18)
    gold_base: tuple[int, int, int] = (238, 174, 48)
    gold_shine: tuple[int, int, int] = (255, 246, 190)

    laurel_dark: tuple[int, int, int] = (38, 118, 66)
    laurel_mid: tuple[int, int, int] = (86, 184, 96)
    laurel_lit: tuple[int, int, int] = (188, 238, 128)

    crimson_deep: tuple[int, int, int] = (118, 22, 48)
    crimson_mid: tuple[int, int, int] = (212, 54, 78)
    spark_col: tuple[int, int, int] = (255, 238, 156)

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
    cy: float = 31.0
    pulse: float = 0.5 + 0.5 * math.sin(t * 3.0)
    bob: float = math.sin(t * 2.2) * 0.9

    for y in range(height):
        vt: float = y / float(height)
        for x in range(width):
            base_c: tuple[int, int, int] = blend_rgb(bg_top, bg_bot, vt)
            dx: float = x - cx
            dy: float = (y - cy) * 1.35
            ang: float = math.atan2(dy, dx)
            ray_wave: float = 0.5 + 0.5 * math.cos(ang * 12.0 + t * 1.3)
            dist: float = math.sqrt(dx * dx + dy * dy) / 42.0
            halo: float = max(0.0, 1.0 - dist) ** 1.6 * (0.35 + 0.35 * ray_wave * pulse)
            col_px: tuple[int, int, int] = blend_rgb(base_c, gold_base, halo)
            if dist < 0.35:
                col_px = blend_rgb(col_px, crimson_deep, (0.35 - dist) * 0.45)
            buf[y][x] = col_px

    # Couronne de laurier autour de la bannière
    leaf_count: int = 11
    for i in range(leaf_count):
        frac: float = i / float(leaf_count - 1)
        angle_l: float = math.pi * (0.62 + frac * 0.76) + math.sin(t * 2.0 + i * 0.4) * 0.03
        rx_l: float = 45.0 + math.sin(frac * math.pi) * 3.5
        ry_l: float = 16.5 + math.sin(frac * math.pi) * 1.5
        lx_pos: float = cx + math.cos(angle_l) * rx_l
        ly_pos: float = cy + bob + math.sin(angle_l) * ry_l
        fill_ellipse(
            buf,
            width,
            height,
            lx_pos,
            ly_pos,
            3.6,
            1.7,
            (laurel_dark, laurel_mid, laurel_lit),
            lx,
            ly,
        )

        angle_r: float = math.pi * (0.38 - frac * 0.76) - math.sin(t * 2.0 + i * 0.4) * 0.03
        rx_pos: float = cx + math.cos(angle_r) * rx_l
        ry_pos: float = cy + bob + math.sin(angle_r) * ry_l
        fill_ellipse(
            buf,
            width,
            height,
            rx_pos,
            ry_pos,
            3.6,
            1.7,
            (laurel_dark, laurel_mid, laurel_lit),
            lx,
            ly,
        )

    # Ruban cramoisi en bas de la couronne
    fill_stroke(
        buf,
        width,
        height,
        cx - 12.0,
        cy + 16.0 + bob,
        cx + 12.0,
        cy + 16.0 + bob,
        1.3,
        crimson_deep,
        crimson_mid,
    )

    # Lettres VICTORY centrées avec balayage lumineux animé
    letters: str = "VICTORY"
    letter_w: float = 8.0
    gap_w: float = 2.7
    total_w: float = len(letters) * letter_w + (len(letters) - 1) * gap_w
    start_x: float = cx - total_w * 0.5
    top_y: float = cy - 6.0 + bob
    box_h: float = 12.5
    sweep_x: float = start_x + ((t * 42.0) % (total_w + 16.0)) - 8.0

    for idx_c in range(len(letters)):
        ch: str = letters[idx_c]
        lx_box: float = start_x + idx_c * (letter_w + gap_w)
        dist_shine: float = abs((lx_box + letter_w * 0.5) - sweep_x)
        shine_f: float = max(0.0, 1.0 - dist_shine / 12.0)
        lit_c: tuple[int, int, int] = blend_rgb(gold_base, gold_shine, min(1.0, shine_f + 0.35))
        draw_victory_letter(
            buf,
            width,
            height,
            ch,
            lx_box,
            top_y,
            letter_w,
            box_h,
            1.15,
            gold_shadow,
            lit_c,
        )

    # Aventurier qui célèbre au-dessus de VICTORY (épée levée et bond de joie)
    draw_celebrating_hero(buf, width, height, cx, 21.5, t, lx, ly)

    # Étincelles dorées ascendantes
    for idx_s in range(14):
        phase: float = (t * 0.55 + idx_s * 0.071) % 1.0
        sp_x: float = cx + math.sin(t * 2.1 + idx_s * 1.4) * (24.0 + idx_s * 1.9)
        sp_y: float = (height - 4.0) - phase * (height - 10.0)
        sp_r: float = max(0.5, (1.0 - phase) * 1.5)
        fill_ellipse(
            buf,
            width,
            height,
            sp_x,
            sp_y,
            sp_r,
            sp_r,
            (crimson_mid, gold_base, spark_col),
            lx,
            ly,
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


def victory_animee(duration: float = 5.0, fps: int = 24) -> None:
    width: int = 128
    term_cols: int = 148
    pad_len: int = (term_cols - width) // 2
    if pad_len < 0:
        pad_len = 0
    pad: str = " " * pad_len
    titre: str = "Le Livre dont vous êtes le heros"
    title_offset: int = (term_cols - len(titre)) // 2
    if title_offset < 0:
        title_offset = 0
    title_pad: str = " " * title_offset

    frame_time: float = 1.0 / fps
    print("\x1b[?25l\x1b[2J", end="", flush=True)
    t0: float = time.time()
    now: float = 0.0

    while now < duration:
        frame: list[str] = render_victory_frame(now)
        padded_lines: list[str] = []
        for row in frame:
            padded_lines.append(pad + row + "\x1b[K")

        out: str = "\x1b[H" + "\n".join(padded_lines)
        out = out + f"\n{title_pad}\x1b[38;2;255;238;156m{titre}\x1b[0m\x1b[K"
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
