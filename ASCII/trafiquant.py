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


def draw_portrait_face(
    buf: list[list[tuple[int, int, int] | None]],
    width: int,
    height: int,
    cx: float,
    t: float,
    lx: float,
    ly: float,
) -> None:
    hat_dark: tuple[int, int, int] = (24, 18, 16)
    hat_mid: tuple[int, int, int] = (56, 40, 32)
    hat_lit: tuple[int, int, int] = (118, 86, 64)

    skin_dark: tuple[int, int, int] = (112, 68, 42)
    skin_mid: tuple[int, int, int] = (176, 114, 72)
    skin_lit: tuple[int, int, int] = (224, 162, 112)

    beard_dark: tuple[int, int, int] = (22, 16, 14)
    beard_mid: tuple[int, int, int] = (46, 32, 26)

    lens_dark: tuple[int, int, int] = (10, 12, 16)
    frame_gold: tuple[int, int, int] = (212, 178, 112)
    lens_glint: tuple[int, int, int] = (226, 238, 248)

    shirt_white: tuple[int, int, int] = (232, 224, 214)
    tie_crimson: tuple[int, int, int] = (146, 22, 34)
    coat_burgundy: tuple[int, int, int] = (86, 22, 30)
    coat_lit: tuple[int, int, int] = (128, 38, 46)
    coat_dark: tuple[int, int, int] = (24, 16, 22)
    vest_dark: tuple[int, int, int] = (38, 24, 28)
    vest_accent: tuple[int, int, int] = (168, 116, 54)
    cig_paper: tuple[int, int, int] = (242, 234, 214)
    cig_tip: tuple[int, int, int] = (176, 112, 54)
    ember_col: tuple[int, int, int] = (255, 118, 42)
    smoke_col: tuple[int, int, int] = (210, 224, 238)

    breath: float = math.sin(t * 2.0) * 0.35
    fy: float = 25.0 + breath

    # Corps prolongé jusqu'en bas de la fenêtre avec épaules, gilet et revers bordeaux
    top_body_y: float = 34.5 + breath * 0.4
    bot_body_y: float = float(height - 1)
    span_body: float = max(1.0, bot_body_y - top_body_y)
    steps_body: int = int(math.ceil(span_body * 2.0))

    for i_b in range(steps_body + 1):
        v_b: float = i_b / float(steps_body)
        py_b: int = int(round(top_body_y + v_b * span_body))
        if 0 <= py_b < height:
            shoulder_curve: float = math.sin(min(1.0, v_b * 1.45) * math.pi * 0.5)
            half_w_b: float = 8.0 + shoulder_curve * 22.0 + v_b * 3.0
            lapel_w: float = 5.5 + v_b * 3.5
            x_start: int = int(round(cx - half_w_b))
            x_end: int = int(round(cx + half_w_b))
            for px_b in range(x_start, x_end + 1):
                if 0 <= px_b < width:
                    dx_b: float = px_b - cx
                    abs_dx: float = abs(dx_b)
                    if abs_dx <= lapel_w:
                        pat: float = math.sin(px_b * 1.7 + py_b * 1.9)
                        if pat > 0.55:
                            buf[py_b][px_b] = vest_accent
                        else:
                            buf[py_b][px_b] = vest_dark
                    elif abs_dx >= half_w_b - 4.0 and v_b > 0.25:
                        buf[py_b][px_b] = coat_dark
                    else:
                        if dx_b < 0.0:
                            buf[py_b][px_b] = coat_lit
                        else:
                            buf[py_b][px_b] = coat_burgundy

    # Revers de veste inclinés, col de chemise blanc et nœud/cravate rouge
    fill_stroke(
        buf, width, height,
        cx - 6.0, 35.5 + breath * 0.4, cx - 10.5, float(height - 1),
        1.4, coat_burgundy, coat_lit,
    )
    fill_stroke(
        buf, width, height,
        cx + 6.0, 35.5 + breath * 0.4, cx + 10.5, float(height - 1),
        1.4, coat_dark, coat_burgundy,
    )
    fill_stroke(
        buf, width, height,
        cx - 5.2, 32.2 + breath * 0.4, cx - 1.8, 36.6 + breath * 0.4,
        1.5, shirt_white, shirt_white,
    )
    fill_stroke(
        buf, width, height,
        cx + 5.2, 32.2 + breath * 0.4, cx + 1.8, 36.6 + breath * 0.4,
        1.5, shirt_white, shirt_white,
    )
    fill_ellipse(
        buf, width, height,
        cx, 35.6 + breath * 0.4, 3.0, 2.2,
        (coat_burgundy, tie_crimson, ember_col), lx, ly,
    )
    fill_stroke(
        buf, width, height,
        cx, 36.5 + breath * 0.4, cx - 0.6, float(height - 1),
        1.2, coat_burgundy, tie_crimson,
    )

    # Tête et mâchoire
    fill_ellipse(
        buf, width, height,
        cx, fy, 9.2, 10.4,
        (skin_dark, skin_mid, skin_lit), lx, ly,
    )

    # Barbe et moustache sombres
    fill_ellipse(
        buf, width, height,
        cx, fy + 5.6, 7.6, 5.0,
        (beard_dark, beard_mid, skin_dark), lx, ly,
    )
    fill_stroke(
        buf, width, height,
        cx - 4.2, fy + 2.1, cx, fy + 1.4,
        1.2, beard_dark, beard_mid,
    )
    fill_stroke(
        buf, width, height,
        cx, fy + 1.4, cx + 4.2, fy + 2.1,
        1.2, beard_dark, beard_mid,
    )

    # Nez
    fill_stroke(
        buf, width, height,
        cx, fy - 1.5, cx + 0.6, fy + 1.1,
        1.3, skin_dark, skin_lit,
    )

    # Lunettes rondes sombres + monture + reflet
    fill_ellipse(
        buf, width, height,
        cx - 4.3, fy - 2.2, 3.5, 3.2,
        (lens_dark, lens_dark, frame_gold), lx, ly,
    )
    fill_ellipse(
        buf, width, height,
        cx + 4.3, fy - 2.2, 3.5, 3.2,
        (lens_dark, lens_dark, frame_gold), lx, ly,
    )
    fill_stroke(
        buf, width, height,
        cx - 0.8, fy - 2.4, cx + 0.8, fy - 2.4,
        0.55, frame_gold, lens_glint,
    )
    glint_x: float = math.sin(t * 1.6) * 1.2
    fill_ellipse(
        buf, width, height,
        cx - 5.4 + glint_x, fy - 3.1, 0.9, 0.7,
        (frame_gold, lens_glint, cig_paper), lx, ly,
    )
    fill_ellipse(
        buf, width, height,
        cx + 3.2 + glint_x, fy - 3.1, 0.9, 0.7,
        (frame_gold, lens_glint, cig_paper), lx, ly,
    )

    # Cigarette tenue à la bouche vers la droite
    cig_start_x: float = cx + 1.6
    cig_start_y: float = fy + 3.1
    cig_end_x: float = cx + 14.5
    cig_end_y: float = fy + 0.3
    fill_stroke(
        buf, width, height,
        cig_start_x, cig_start_y, cig_end_x, cig_end_y,
        0.75, cig_paper, cig_tip,
    )
    ember_pulse: float = 0.6 + 0.4 * math.sin(t * 6.0)
    fill_ellipse(
        buf, width, height,
        cig_end_x, cig_end_y, 1.1 * ember_pulse, 1.1 * ember_pulse,
        (coat_burgundy, ember_col, cig_paper), lx, ly,
    )

    # Volutes de fumée qui s'élèvent depuis le bout de la cigarette
    for s_idx in range(8):
        phase: float = (t * 0.42 + s_idx * 0.125) % 1.0
        sm_x: float = (
            cig_end_x
            + phase * 14.0
            + math.sin(t * 2.5 + s_idx * 1.1) * (1.5 + phase * 3.0)
        )
        sm_y: float = cig_end_y - phase * 15.0
        sm_r: float = 0.9 + phase * 2.6
        fill_ellipse(
            buf, width, height,
            sm_x, sm_y, sm_r, sm_r * 0.75,
            (hat_mid, smoke_col, cig_paper), lx, ly,
        )

    # Chapeau de cow-boy à bord relevé et bande cloutée
    fill_stroke(
        buf, width, height,
        cx - 19.5, fy - 6.6, cx + 19.5, fy - 6.6,
        1.5, hat_dark, hat_lit,
    )
    fill_stroke(
        buf, width, height,
        cx - 22.0, fy - 9.0, cx - 18.8, fy - 6.4,
        1.3, hat_dark, hat_lit,
    )
    fill_stroke(
        buf, width, height,
        cx + 18.8, fy - 6.4, cx + 22.0, fy - 9.0,
        1.3, hat_dark, hat_lit,
    )
    fill_ellipse(
        buf, width, height,
        cx, fy - 11.8, 9.8, 5.2,
        (hat_dark, hat_mid, hat_lit), lx, ly,
    )
    fill_stroke(
        buf, width, height,
        cx - 9.4, fy - 7.6, cx + 9.4, fy - 7.6,
        0.7, hat_dark, frame_gold,
    )
    for st_idx in range(-3, 4):
        fill_ellipse(
            buf, width, height,
            cx + st_idx * 2.4, fy - 7.6, 0.55, 0.55,
            (frame_gold, cig_paper, cig_paper), lx, ly,
        )


def render_portrait_frame(t: float) -> list[str]:
    width: int = 128
    height: int = 56

    bg_top: tuple[int, int, int] = (12, 18, 28)
    bg_bot: tuple[int, int, int] = (24, 34, 46)
    bokeh_col: tuple[int, int, int] = (46, 68, 78)
    warm_rim: tuple[int, int, int] = (188, 128, 68)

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
    pulse: float = 0.5 + 0.5 * math.sin(t * 2.2)

    for y in range(height):
        vt: float = y / float(height)
        for x in range(width):
            base_c: tuple[int, int, int] = blend_rgb(bg_top, bg_bot, vt)
            dx: float = (x - cx) / 48.0
            dy: float = (y - 26.0) / 24.0
            dist: float = math.sqrt(dx * dx + dy * dy)
            glow: float = max(0.0, 1.0 - dist) ** 1.7 * (0.28 + 0.14 * pulse)
            buf[y][x] = blend_rgb(base_c, warm_rim, glow)

    for b_idx in range(7):
        bx: float = 18.0 + b_idx * 15.5 + math.sin(t * 0.9 + b_idx) * 2.0
        by: float = 12.0 + (b_idx % 3) * 10.0
        fill_ellipse(
            buf, width, height,
            bx, by, 5.5, 4.0,
            (bg_top, bokeh_col, warm_rim), lx, ly,
        )

    draw_portrait_face(buf, width, height, cx, t, lx, ly)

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


def portrait_trafiquant_anime(duration: float = 5.0, fps: int = 24) -> None:
    width: int = 128
    term_cols: int = 148
    pad_len: int = (term_cols - width) // 2
    if pad_len < 0:
        pad_len = 0
    pad: str = " " * pad_len

    titre: str = "Le Trafiquant"
    title_offset: int = (term_cols - len(titre)) // 2
    if title_offset < 0:
        title_offset = 0
    title_pad: str = " " * title_offset

    frame_time: float = 1.0 / fps
    print("\x1b[?25l\x1b[2J", end="", flush=True)
    t0: float = time.time()
    now: float = 0.0

    while now < duration:
        frame: list[str] = render_portrait_frame(now)
        padded_lines: list[str] = []
        for row in frame:
            padded_lines.append(pad + row + "\x1b[K")

        out: str = "\x1b[H" + "\n".join(padded_lines)
        out = out + f"\n{title_pad}\x1b[38;2;224;162;112m{titre}\x1b[0m\x1b[K"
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

