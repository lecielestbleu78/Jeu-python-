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


def fill_bar(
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
                        if dx < 0:
                            buf[iy][ix] = col_a
                        else:
                            buf[iy][ix] = col_b


def draw_cliff_rock(
    buf: list[list[tuple[int, int, int] | None]],
    width: int,
    height: int,
    cx: float,
    top_y: float,
    bot_y: float,
    half_top: float,
    half_bot: float,
    rock_dark: tuple[int, int, int],
    rock_mid: tuple[int, int, int],
    rock_lit: tuple[int, int, int],
    rim_col: tuple[int, int, int],
) -> None:
    h_span: float = max(1.0, bot_y - top_y)
    steps: int = int(math.ceil(h_span * 2.0))
    for i in range(steps + 1):
        v: float = i / float(steps)
        py: int = int(round(top_y + v * h_span))
        if 0 <= py < height:
            half_w: float = half_top + (half_bot - half_top) * (v ** 0.78)
            x_left: int = int(round(cx - half_w))
            x_right: int = int(round(cx + half_w))
            for px in range(x_left, x_right + 1):
                if 0 <= px < width:
                    u: float = (px - cx) / max(1.0, half_w)
                    facet: float = math.sin(u * 4.5 + v * 6.0)
                    if u < -0.68 and v < 0.75:
                        buf[py][px] = rim_col
                    elif u < 0.05:
                        if facet > 0.25:
                            buf[py][px] = rock_lit
                        else:
                            buf[py][px] = rock_mid
                    else:
                        if facet > 0.35:
                            buf[py][px] = rock_mid
                        else:
                            buf[py][px] = rock_dark


def render_hero_cliff_frame(t: float) -> list[str]:
    width: int = 140
    height: int = 68

    sky_blue: tuple[int, int, int] = (96, 152, 206)
    sky_mist: tuple[int, int, int] = (182, 214, 236)
    sun_gold: tuple[int, int, int] = (255, 224, 152)
    sun_core: tuple[int, int, int] = (255, 248, 224)
    cloud_amber: tuple[int, int, int] = (238, 168, 108)

    mtn_far: tuple[int, int, int] = (94, 134, 168)
    mtn_mid: tuple[int, int, int] = (64, 106, 138)
    volcano_lit: tuple[int, int, int] = (146, 156, 174)
    smoke_col: tuple[int, int, int] = (242, 214, 182)

    valley_dark: tuple[int, int, int] = (34, 78, 56)
    valley_mid: tuple[int, int, int] = (68, 128, 62)
    grass_lit: tuple[int, int, int] = (166, 202, 64)
    flower_warm: tuple[int, int, int] = (236, 132, 66)

    rock_dark: tuple[int, int, int] = (46, 50, 58)
    rock_mid: tuple[int, int, int] = (78, 84, 94)
    rock_lit: tuple[int, int, int] = (122, 130, 142)
    rim_col: tuple[int, int, int] = (232, 212, 176)

    tunic_base: tuple[int, int, int] = (26, 128, 184)
    tunic_lit: tuple[int, int, int] = (72, 178, 228)
    tunic_dark: tuple[int, int, int] = (16, 76, 118)
    skin_col: tuple[int, int, int] = (218, 176, 138)
    hair_col: tuple[int, int, int] = (156, 118, 72)
    leather_dark: tuple[int, int, int] = (66, 44, 30)
    leather_mid: tuple[int, int, int] = (108, 72, 46)
    blade_col: tuple[int, int, int] = (216, 228, 240)

    buf: list[list[tuple[int, int, int] | None]] = []
    for _ in range(height):
        row_buf: list[tuple[int, int, int] | None] = []
        for _ in range(width):
            row_buf.append(None)
        buf.append(row_buf)

    lx: float = -0.35
    ly: float = -0.68
    lz: float = 0.64
    ln: float = math.sqrt(lx * lx + ly * ly + lz * lz)
    lx = lx / ln
    ly = ly / ln
    lz = lz / ln

    sun_x: float = 76.0 + math.sin(t * 0.5) * 2.0
    sun_y: float = 11.0
    pulse: float = 0.5 + 0.5 * math.sin(t * 2.2)

    # Ciel lumineux et doré au-dessus de l'horizon
    for y in range(44):
        vt: float = y / 44.0
        for x in range(width):
            base_sky: tuple[int, int, int] = blend_rgb(
                sky_blue, sky_mist, min(1.0, vt * 1.15)
            )
            dx_s: float = (x - sun_x) / 36.0
            dy_s: float = (y - sun_y) / 18.0
            d_sun: float = math.sqrt(dx_s * dx_s + dy_s * dy_s)
            ray_mod: float = 0.5 + 0.5 * math.cos(x * 0.12 - y * 0.16 + t * 1.2)
            warm_f: float = max(0.0, 1.0 - d_sun) ** 1.4 * (0.55 + 0.2 * pulse + 0.15 * ray_mod)
            col_s: tuple[int, int, int] = blend_rgb(base_sky, sun_gold, warm_f)
            if d_sun < 0.22:
                col_s = blend_rgb(col_s, sun_core, (0.22 - d_sun) / 0.22)
            buf[y][x] = col_s

    # Nuages dorés et ambrés qui dérivent lentement
    drift: float = math.sin(t * 0.6) * 2.5
    fill_ellipse(
        buf,
        width,
        height,
        24.0 + drift,
        13.0,
        15.0,
        5.5,
        (sky_mist, sun_gold, sun_core),
        lx,
        ly,
    )
    fill_ellipse(
        buf,
        width,
        height,
        42.0 + drift * 0.8,
        16.0,
        11.0,
        4.2,
        (cloud_amber, sun_gold, sun_core),
        lx,
        ly,
    )
    fill_ellipse(
        buf,
        width,
        height,
        106.0 - drift * 0.7,
        12.0,
        18.0,
        6.0,
        (cloud_amber, sun_gold, sun_core),
        lx,
        ly,
    )
    fill_ellipse(
        buf,
        width,
        height,
        124.0 - drift * 0.5,
        15.0,
        13.0,
        4.8,
        (sky_mist, sun_gold, sun_core),
        lx,
        ly,
    )

    # Chaîne de montagnes et volcan à l'arrière-plan
    for x in range(width):
        peak_h: float = (
            26.0
            - abs(math.sin(x * 0.045 + 0.3)) * 6.5
            - abs(math.cos(x * 0.095 - 0.5)) * 3.5
        )
        for y in range(int(peak_h), 45):
            if 0 <= y < height:
                mist_f: float = max(0.0, 1.0 - (y - peak_h) / 14.0) * 0.45
                m_col: tuple[int, int, int] = blend_rgb(mtn_far, mtn_mid, (y - peak_h) / 18.0)
                buf[y][x] = blend_rgb(m_col, sun_gold, mist_f)

    volc_x: float = 79.0
    volc_top_y: float = 21.0
    volc_bot_y: float = 34.0
    for py in range(int(volc_top_y), int(volc_bot_y) + 1):
        u_v: float = (py - volc_top_y) / (volc_bot_y - volc_top_y)
        half_v: float = 2.2 + u_v * 10.5
        if 0 <= py < height:
            for dx in range(-int(half_v), int(half_v) + 1):
                px: int = int(round(volc_x + dx))
                if 0 <= px < width:
                    if dx < 0:
                        buf[py][px] = volcano_lit
                    else:
                        buf[py][px] = mtn_mid

    # Panache de fumée au sommet du volcan
    for p in range(6):
        sm_x: float = volc_x + p * 1.4 + math.sin(t * 1.5 + p * 0.9) * 1.2
        sm_y: float = volc_top_y - 1.5 - p * 2.2
        fill_ellipse(
            buf,
            width,
            height,
            sm_x,
            sm_y,
            2.2 + p * 0.7,
            1.4 + p * 0.45,
            (sun_gold, smoke_col, sun_core),
            lx,
            ly,
        )

    # Vallée et prairies verdoyantes
    for y in range(34, height):
        gt: float = (y - 34.0) / float(height - 34)
        for x in range(width):
            slope_y: float = 36.0 + math.sin(x * 0.035) * 2.2 + max(0.0, (x - 65.0) * 0.08)
            if y >= slope_y:
                wave: float = 0.5 + 0.5 * math.sin(x * 0.11 + y * 0.25 + t * 1.8)
                v_col: tuple[int, int, int] = blend_rgb(valley_dark, valley_mid, gt * 0.85)
                v_col = blend_rgb(v_col, grass_lit, max(0.0, gt - 0.35) * wave * 0.9)
                buf[y][x] = v_col

    # Grand rocher central sur lequel se tient l'aventurier
    cx: float = 52.0
    draw_cliff_rock(
        buf,
        width,
        height,
        cx,
        36.0,
        63.0,
        11.0,
        24.5,
        rock_dark,
        rock_mid,
        rock_lit,
        rim_col,
    )

    # Aventurier de dos tenant son épée sur la droite
    hx: float = cx + 1.5
    hy: float = 36.0 + math.sin(t * 2.0) * 0.35

    # Jambes et bottes
    fill_bar(buf, width, height, hx - 2.6, hy - 7.5, hx - 3.2, hy - 0.5, 1.5, leather_dark, leather_mid)
    fill_bar(buf, width, height, hx + 2.6, hy - 7.5, hx + 3.2, hy - 0.5, 1.5, leather_dark, leather_mid)

    # Tunique bleue et carquois/bouclier dans le dos
    fill_bar(buf, width, height, hx, hy - 15.5, hx, hy - 7.0, 3.6, tunic_dark, tunic_base)
    fill_ellipse(buf, width, height, hx, hy - 11.5, 3.8, 4.4, (tunic_dark, tunic_base, tunic_lit), lx, ly)
    fill_ellipse(buf, width, height, hx - 3.4, hy - 11.5, 2.2, 3.6, (leather_dark, leather_mid, rock_lit), lx, ly)
    fill_bar(buf, width, height, hx + 1.6, hy - 18.0, hx + 4.4, hy - 9.0, 1.1, leather_dark, leather_mid)

    # Tête et cheveux
    fill_ellipse(buf, width, height, hx, hy - 20.5, 2.8, 3.0, (hair_col, skin_col, sun_gold), lx, ly)
    fill_ellipse(buf, width, height, hx, hy - 21.5, 3.0, 2.1, (leather_dark, hair_col, sun_gold), lx, ly)

    # Bras droit et épée tenue vers le bas
    fill_bar(buf, width, height, hx + 3.4, hy - 13.5, hx + 6.5, hy - 8.5, 1.2, tunic_base, tunic_lit)
    fill_bar(buf, width, height, hx + 6.5, hy - 8.5, hx + 15.5, hy - 2.0, 0.9, blade_col, sun_core)

    # Touffes d'herbe et fleurs animées au premier plan
    for idx_g in range(0, width, 3):
        gx: float = float(idx_g)
        gy_base: float = float(height - 1)
        h_blade: float = 4.5 + (idx_g % 4) * 1.8
        sway: float = math.sin(t * 2.8 + idx_g * 0.42) * 2.4
        fill_bar(
            buf,
            width,
            height,
            gx,
            gy_base,
            gx + sway,
            gy_base - h_blade,
            1.0,
            valley_mid,
            grass_lit,
        )
        if idx_g % 15 == 6:
            fill_ellipse(
                buf,
                width,
                height,
                gx + sway * 0.6,
                gy_base - h_blade,
                1.2,
                1.2,
                (flower_warm, sun_gold, sun_core),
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


def livre_dont_vous_etes_le_heros(duration: float = 5.0, fps: int = 24) -> None:
    width: int = 140
    pad_len: int = 0
    pad: str = ""

    titre: str = "Le Livre dont vous êtes le heros"
    title_offset: int = (width - len(titre)) // 2
    if title_offset < 0:
        title_offset = 0
    title_pad: str = " " * (pad_len + title_offset)

    frame_time: float = 1.0 / fps
    print("\x1b[?25l\x1b[2J", end="", flush=True)
    t0: float = time.time()
    now: float = 0.0

    while now < duration:
        frame: list[str] = render_hero_cliff_frame(now)
        padded_lines: list[str] = []
        for row in frame:
            padded_lines.append(pad + row + "\x1b[K")

        out: str = "\x1b[H" + "\n".join(padded_lines)
        out = out + f"\n{title_pad}\x1b[38;2;255;224;152m{titre}\x1b[0m\x1b[K"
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

