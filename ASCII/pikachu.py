import math
import os
import shutil
import sys
import time

TRANSPARENT = None

# --- Palette Pikachu ---
FUR_SHADOW = (176, 128, 22)
FUR_BASE = (246, 208, 44)
FUR_LIT = (255, 244, 125)
FUR_SPEC = (255, 255, 215)

TIP_SHADOW = (24, 24, 34)
TIP_BASE = (46, 44, 58)
TIP_LIT = (78, 76, 98)

CHEEK_SHADOW = (165, 28, 28)
CHEEK_BASE = (242, 56, 48)
CHEEK_LIT = (255, 135, 105)

EYE_DARK = (18, 18, 26)

BOLT_SHADOW = (155, 112, 20)
BOLT_BASE = (245, 198, 42)
BOLT_LIT = (255, 246, 140)

# --- Palette Attaque Éclair ---
ELEC_CORE = (255, 255, 245)
ELEC_YELLOW = (255, 232, 65)
ELEC_GOLD = (255, 185, 35)
ELEC_CYAN = (105, 225, 255)

# --- Palette Humain ---
SKIN_SHADOW = (168, 114, 86)
SKIN_BASE = (224, 166, 132)
SKIN_LIT = (248, 202, 172)

HAIR_SHADOW = (34, 26, 24)
HAIR_BASE = (66, 50, 44)
HAIR_LIT = (108, 84, 72)

SHIRT_SHADOW = (38, 66, 112)
SHIRT_BASE = (68, 114, 182)
SHIRT_LIT = (118, 166, 232)

PANTS_SHADOW = (32, 38, 52)
PANTS_BASE = (54, 64, 86)
PANTS_LIT = (86, 102, 132)

GROUND_DARK = (34, 38, 48)
GROUND_LIT = (56, 64, 82)

# Canvas logique : 76 x 56 pixels -> 76 colonnes x 28 lignes dans le terminal
W, H = 76, 56


def _shade_rgb(
    base: tuple[int, int, int],
    lit: tuple[int, int, int],
    shadow: tuple[int, int, int],
    factor: float,
) -> tuple[int, int, int]:
    factor = max(-1.0, min(1.0, factor))
    if factor >= 0.0:
        src, dst, t = base, lit, factor
    else:
        src, dst, t = shadow, base, 1.0 + factor
    return (
        int(src[0] + (dst[0] - src[0]) * t),
        int(src[1] + (dst[1] - src[1]) * t),
        int(src[2] + (dst[2] - src[2]) * t),
    )


def _buf_to_lines(buf: list[list[tuple[int, int, int] | None]]) -> list[str]:
    lines: list[str] = []
    for y in range(0, H, 2):
        parts: list[str] = []
        cur_fg = None
        cur_bg = None
        for x in range(W):
            top = buf[y][x]
            bot = buf[y + 1][x] if y + 1 < H else TRANSPARENT

            if top is None and bot is None:
                if cur_fg is not None or cur_bg is not None:
                    parts.append("\x1b[0m")
                    cur_fg = None
                    cur_bg = None
                parts.append(" ")
            elif top is not None and bot is None:
                fg, bg = top, None
                if fg != cur_fg or bg != cur_bg:
                    parts.append(f"\x1b[0m\x1b[38;2;{fg[0]};{fg[1]};{fg[2]}m")
                    cur_fg, cur_bg = fg, None
                parts.append("▀")
            elif top is None and bot is not None:
                fg, bg = bot, None
                if fg != cur_fg or bg != cur_bg:
                    parts.append(f"\x1b[0m\x1b[38;2;{fg[0]};{fg[1]};{fg[2]}m")
                    cur_fg, cur_bg = fg, None
                parts.append("▄")
            else:
                if top == bot:
                    fg, bg = top, None
                    if fg != cur_fg or bg != cur_bg:
                        parts.append(f"\x1b[0m\x1b[38;2;{fg[0]};{fg[1]};{fg[2]}m")
                        cur_fg, cur_bg = fg, None
                    parts.append("█")
                else:
                    fg, bg = top, bot
                    if fg != cur_fg or bg != cur_bg:
                        parts.append(
                            f"\x1b[0m\x1b[38;2;{fg[0]};{fg[1]};{fg[2]}m"
                            f"\x1b[48;2;{bg[0]};{bg[1]};{bg[2]}m"
                        )
                        cur_fg, cur_bg = fg, bg
                    parts.append("▀")

        if cur_fg is not None or cur_bg is not None:
            parts.append("\x1b[0m")
        lines.append("".join(parts))
    return lines


def _draw_scene(
    t: float,
    jump_t: float,
    arc_lift: float,
    fall_t: float,
    charge: float,
    bolt_reach: float,
) -> list[str]:
    buf = [[TRANSPARENT for _ in range(W)] for _ in range(H)]

    lx, ly, lz = -0.58, -0.58, 0.57
    ln = math.sqrt(lx * lx + ly * ly + lz * lz)
    lx, ly, lz = lx / ln, ly / ln, lz / ln

    voxels: list[tuple[float, int, int, tuple[int, int, int]]] = []

    def add_vox(
        ox: float,
        oy: float,
        x: float,
        y: float,
        z: float,
        nx: float,
        ny: float,
        nz: float,
        pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]],
        scale: float = 1.0,
        spec: tuple[int, int, int] | None = None,
    ):
        ndotl = nx * lx + ny * ly + nz * lz
        ao = -0.14 * max(0.0, min(1.0, (y + 12.0) / 28.0))
        col = _shade_rgb(pal[1], pal[2], pal[0], ndotl * 0.92 + ao)
        if spec is not None and ndotl > 0.82 and nz > 0.5:
            col = spec

        sx = int(round(ox + x * scale))
        sy = int(round(oy + y * scale))
        if 0 <= sx < W and 0 <= sy < H:
            voxels.append((z, sx, sy, col))

    def add_box(
        ox: float,
        oy: float,
        x0: float,
        y0: float,
        z0: float,
        w: float,
        h: float,
        d: float,
        pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]],
        scale: float = 1.0,
        step: float = 0.72,
        spec: tuple[int, int, int] | None = None,
    ):
        x1, y1, z1 = x0 + w, y0 + h, z0 + d
        nx_s = max(1, int(round(w / step)))
        ny_s = max(1, int(round(h / step)))
        nz_s = max(1, int(round(d / step)))

        xs = [x0 + w * i / nx_s for i in range(nx_s + 1)]
        ys = [y0 + h * j / ny_s for j in range(ny_s + 1)]
        zs = [z0 + d * k / nz_s for k in range(nz_s + 1)]

        for x in xs:
            for y in ys:
                add_vox(ox, oy, x, y, z1, 0.0, 0.0, 1.0, pal, scale, spec)
                add_vox(ox, oy, x, y, z0, 0.0, 0.0, -1.0, pal, scale, spec)
        for z in zs:
            for y in ys:
                add_vox(ox, oy, x1, y, z, 1.0, 0.0, 0.0, pal, scale, spec)
                add_vox(ox, oy, x0, y, z, -1.0, 0.0, 0.0, pal, scale, spec)
        for x in xs:
            for z in zs:
                add_vox(ox, oy, x, y0, z, 0.0, -1.0, 0.0, pal, scale, spec)
                add_vox(ox, oy, x, y1, z, 0.0, 1.0, 0.0, pal, scale, spec)

    def add_rotated_human_box(
        ox: float,
        oy: float,
        lx0: float,
        ly0: float,
        lz0: float,
        w: float,
        h: float,
        d: float,
        angle_rad: float,
        pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]],
        step: float = 0.72,
        spec: tuple[int, int, int] | None = None,
    ):
        ca = math.cos(angle_rad)
        sa = math.sin(angle_rad)

        def rot_pt(px_l: float, py_l: float) -> tuple[float, float]:
            return px_l * ca - py_l * sa, px_l * sa + py_l * ca

        x1, y1, z1 = lx0 + w, ly0 + h, lz0 + d
        nx_s = max(1, int(round(w / step)))
        ny_s = max(1, int(round(h / step)))
        nz_s = max(1, int(round(d / step)))

        xs = [lx0 + w * i / nx_s for i in range(nx_s + 1)]
        ys = [ly0 + h * j / ny_s for j in range(ny_s + 1)]
        zs = [lz0 + d * k / nz_s for k in range(nz_s + 1)]

        for x in xs:
            for y in ys:
                rx, ry = rot_pt(x, y)
                add_vox(ox, oy, rx, ry, z1, 0.0, 0.0, 1.0, pal, 1.0, spec)
                add_vox(ox, oy, rx, ry, lz0, 0.0, 0.0, -1.0, pal, 1.0, spec)
        for z in zs:
            for y in ys:
                rx1, ry1 = rot_pt(x1, y)
                rx0, ry0 = rot_pt(lx0, y)
                add_vox(ox, oy, rx1, ry1, z, 1.0, 0.0, 0.0, pal, 1.0, spec)
                add_vox(ox, oy, rx0, ry0, z, -1.0, 0.0, 0.0, pal, 1.0, spec)
        for x in xs:
            for z in zs:
                rx0, ry0 = rot_pt(x, ly0)
                rx1, ry1 = rot_pt(x, y1)
                add_vox(ox, oy, rx0, ry0, z, 0.0, -1.0, 0.0, pal, 1.0, spec)
                add_vox(ox, oy, rx1, ry1, z, 0.0, 1.0, 0.0, pal, 1.0, spec)

    def paint_bolt(
        x_a: float,
        y_a: float,
        x_b: float,
        y_b: float,
        segs: int,
        amp: float,
        freq: float,
        seed: float,
        thickness: int,
    ):
        px_prev, py_prev = x_a, y_a
        for s in range(1, segs + 1):
            frac = s / segs
            bx = x_a + (x_b - x_a) * frac
            env = math.sin(frac * math.pi)
            jitter = math.sin(frac * freq + t * 44.0 + seed) * amp * env
            by = y_a + (y_b - y_a) * frac + jitter

            steps_line = max(1, int(math.hypot(bx - px_prev, by - py_prev) * 2.2))
            for k in range(steps_line + 1):
                u_l = k / steps_line
                cx_p = int(round(px_prev + (bx - px_prev) * u_l))
                cy_p = int(round(py_prev + (by - py_prev) * u_l))
                for dy_o in range(-thickness, thickness + 1):
                    for dx_o in range(-thickness, thickness + 1):
                        dist2 = dx_o * dx_o + dy_o * dy_o
                        if dist2 > thickness * thickness + 1:
                            continue
                        xx = cx_p + dx_o
                        yy = cy_p + dy_o
                        if 0 <= xx < W and 0 <= yy < H:
                            if dist2 == 0:
                                buf[yy][xx] = ELEC_CORE
                            elif dist2 == 1:
                                buf[yy][xx] = ELEC_YELLOW if (s + k + xx) % 2 == 0 else ELEC_CYAN
                            else:
                                buf[yy][xx] = ELEC_GOLD if (xx + yy + s) % 3 != 0 else ELEC_CYAN
            px_prev, py_prev = bx, by

    ground_y = 43
    for gx in range(8, W - 8):
        buf[ground_y][gx] = GROUND_LIT if gx % 4 == 0 else GROUND_DARK

    # 1. HUMAIN
    hx = 24.0 - fall_t * 4.5
    hy = 24.0 + fall_t * 10.5
    fall_angle = fall_t * (math.pi * 0.45)

    skin_pal = (SKIN_SHADOW, SKIN_BASE, SKIN_LIT)
    hair_pal = (HAIR_SHADOW, HAIR_BASE, HAIR_LIT)
    shirt_pal = (SHIRT_SHADOW, SHIRT_BASE, SHIRT_LIT)
    pants_pal = (PANTS_SHADOW, PANTS_BASE, PANTS_LIT)

    add_rotated_human_box(hx, hy, -3.5, -11.5, -3.5, 7.0, 7.5, 7.0, fall_angle, skin_pal, step=0.72, spec=SKIN_LIT)
    add_rotated_human_box(hx, hy, -3.8, -13.2, -3.8, 7.6, 2.8, 7.6, fall_angle, hair_pal, step=0.72, spec=HAIR_LIT)
    add_rotated_human_box(hx, hy, -3.8, -11.0, -3.8, 2.0, 6.5, 7.6, fall_angle, hair_pal, step=0.72)
    add_rotated_human_box(hx, hy, -4.2, -3.8, -4.2, 8.4, 11.5, 8.4, fall_angle, shirt_pal, step=0.75, spec=SHIRT_LIT)

    arm_lift = -2.2 - fall_t * 2.4
    add_rotated_human_box(hx, hy, -1.5, -6.5 + arm_lift, 3.2, 2.8, 6.5, 2.8, fall_angle, skin_pal, step=0.7)
    add_rotated_human_box(hx, hy, -1.5, -6.5 + arm_lift, -6.0, 2.8, 6.5, 2.8, fall_angle, skin_pal, step=0.7)
    add_rotated_human_box(hx, hy, -3.6, 7.3, -3.6, 3.4, 11.0, 7.2, fall_angle, pants_pal, step=0.75)

    # 2. PIKACHU
    start_px = 55.0 + math.sin(t * 22.0) * (0.7 * (charge + bolt_reach))
    target_px = 34.0 - fall_t * 4.5
    px = start_px * (1.0 - jump_t) + target_px * jump_t
    py = (18.0 * (1.0 - jump_t) + (16.5 + fall_t * 10.5) * jump_t) + arc_lift if jump_t > 0.0 else 25.5
    p_scale = 0.72 + jump_t * 0.24 if jump_t > 0.0 else 0.95

    fur_pal = (FUR_SHADOW, FUR_BASE, FUR_LIT)
    tip_pal = (TIP_SHADOW, TIP_BASE, TIP_LIT)
    cheek_pal = (CHEEK_SHADOW, CHEEK_BASE, CHEEK_LIT)
    bolt_pal = (BOLT_SHADOW, BOLT_BASE, BOLT_LIT)

    add_box(px, py, -4.5, -8.5, -4.0, 9.0, 8.0, 8.0, fur_pal, scale=p_scale, step=0.7, spec=FUR_SPEC)
    cheek_active = (CHEEK_BASE, CHEEK_LIT, ELEC_YELLOW) if (charge + bolt_reach) > 0.4 else cheek_pal
    add_box(px, py, -4.8, -4.5, 2.8, 1.8, 2.0, 2.0, cheek_active, scale=p_scale, step=0.65, spec=ELEC_CORE)
    add_box(px, py, -4.8, -4.5, -4.8, 1.8, 2.0, 2.0, cheek_active, scale=p_scale, step=0.65, spec=ELEC_CORE)

    for ez in (-1.8, 1.8):
        sx = int(round(px - 4.7 * p_scale))
        sy = int(round(py + (-5.2 + ez * 0.15) * p_scale))
        if 0 <= sx < W and 0 <= sy < H:
            voxels.append((6.0, sx, sy, EYE_DARK))

    ear_wave = math.sin(t * 12.0) * 0.85
    for side, z_off in ((-1.0, -2.2), (1.0, 2.2)):
        for seg in range(6):
            lx_e = 1.0 + seg * 0.55
            ly_e = -8.5 - seg * 1.15 + side * ear_wave * 0.25
            lz_e = z_off + side * seg * 0.35
            pal = tip_pal if seg >= 4 else fur_pal
            add_box(px, py, lx_e - 0.9, ly_e - 0.8, lz_e - 0.9, 1.8, 1.6, 1.8, pal, scale=p_scale, step=0.68)

    add_box(px, py, -4.0, -0.8, -3.6, 8.0, 7.2, 7.2, fur_pal, scale=p_scale, step=0.72, spec=FUR_SPEC)
    add_box(px, py, -8.0, 0.2, 2.4, 4.2, 2.0, 2.0, fur_pal, scale=p_scale, step=0.68, spec=FUR_SPEC)
    add_box(px, py, -8.0, 0.2, -4.4, 4.2, 2.0, 2.0, fur_pal, scale=p_scale, step=0.68, spec=FUR_SPEC)
    add_box(px, py, -4.2, 5.8, -3.2, 3.6, 2.2, 2.4, fur_pal, scale=p_scale, step=0.72)
    add_box(px, py, -4.2, 5.8, 0.8, 3.6, 2.2, 2.4, fur_pal, scale=p_scale, step=0.72)

    tw = math.sin(t * 15.0) * 1.3
    for bx, by, bw, bh in (
        (4.0, 2.5, 2.8, 1.8),
        (6.4, 0.4, 2.2, 2.8),
        (8.2, -1.4 + tw * 0.5, 3.2, 1.8),
        (10.6, -4.2 + tw, 2.8, 3.6),
    ):
        add_box(px, py, bx, by, -1.0, bw, bh, 2.0, bolt_pal, scale=p_scale, step=0.68, spec=FUR_SPEC)

    voxels.sort(key=lambda item: item[0])
    for _, sx, sy, col in voxels:
        buf[sy][sx] = col

    # 3. ÉCLAIRS & ÉTINCELLES
    if bolt_reach > 0.0:
        ox_s = px - 8.5
        oy_s = py - 2.0
        tx_e = hx - 2.0
        ty_e = hy - 2.0

        cur_x = ox_s + (tx_e - ox_s) * bolt_reach
        cur_y = oy_s + (ty_e - oy_s) * bolt_reach

        paint_bolt(ox_s, oy_s, cur_x, cur_y, segs=16, amp=4.0, freq=20.0, seed=0.0, thickness=1)
        paint_bolt(ox_s, oy_s - 2.5, cur_x, cur_y - 4.5, segs=14, amp=3.8, freq=23.0, seed=2.1, thickness=1)
        paint_bolt(ox_s, oy_s + 2.5, cur_x, cur_y + 4.5, segs=14, amp=3.8, freq=21.0, seed=4.4, thickness=1)

        for b_idx in range(4):
            b_frac = 0.25 + b_idx * 0.18
            if b_frac <= bolt_reach:
                bx_start = ox_s + (tx_e - ox_s) * b_frac
                by_start = oy_s + (ty_e - oy_s) * b_frac + math.sin(b_frac * 16.0 + t * 35.0) * 2.5
                dir_y = -1.0 if b_idx % 2 == 0 else 1.0
                paint_bolt(
                    bx_start,
                    by_start,
                    bx_start - 7.5,
                    by_start + dir_y * (6.5 + (b_idx % 2) * 3.0),
                    segs=7,
                    amp=2.2,
                    freq=18.0,
                    seed=b_idx * 1.9,
                    thickness=0,
                )

    spark_count = 14
    for i in range(spark_count):
        ang = t * 8.5 + i * (2.0 * math.pi / spark_count)
        rad = 7.5 + 2.5 * math.sin(t * 10.0 + i)
        sx = int(round(px + math.cos(ang) * rad))
        sy = int(round(py + math.sin(ang) * rad * 0.85))
        if 0 <= sx < W and 0 <= sy < H and buf[sy][sx] is None:
            buf[sy][sx] = ELEC_CYAN if i % 3 == 0 else ELEC_YELLOW

    return _buf_to_lines(buf)


def _play_animation(duration: float, fps: int, label: str, mode: str) -> None:
    if os.name == "nt":
        os.system("")

    sys.stdout.write("\x1b[?25l\x1b[2J")
    sys.stdout.flush()

    frame_time = 1.0 / fps
    t0 = time.perf_counter()

    try:
        while True:
            now = time.perf_counter() - t0
            if now >= duration:
                break

            p = min(1.0, now / duration)

            if mode == "pounce_fall":
                if p < 0.45:
                    u = p / 0.45
                    jump_t = u ** 1.35
                    arc_lift = -9.5 * math.sin(u * math.pi)
                    fall_t = 0.0
                elif p < 0.80:
                    u = (p - 0.45) / 0.35
                    jump_t = 1.0
                    arc_lift = -2.0 * math.sin(u * math.pi)
                    fall_t = 1.0 - ((1.0 - u) ** 2.0)
                else:
                    jump_t = 1.0
                    arc_lift = 0.0
                    fall_t = 1.0
                charge = 0.2
                bolt_reach = 0.0
            else:  # "thunderbolt"
                jump_t = 0.0
                arc_lift = 0.0
                if p < 0.22:
                    charge = p / 0.22
                    bolt_reach = 0.0
                    fall_t = 0.0
                elif p < 0.65:
                    u = (p - 0.22) / 0.43
                    charge = 1.0
                    bolt_reach = min(1.0, u * 2.4)
                    fall_t = 1.0 - ((1.0 - u) ** 2.0)
                else:
                    u = (p - 0.65) / 0.35
                    charge = max(0.0, 1.0 - u)
                    bolt_reach = max(0.0, 1.0 - u * 1.5)
                    fall_t = 1.0

            frame = _draw_scene(now, jump_t, arc_lift, fall_t, charge, bolt_reach)
            cols = shutil.get_terminal_size((80, 32)).columns
            pad = " " * max(0, (cols - W) // 2)

            out = "\x1b[H" + "\n".join(pad + row for row in frame)
            out += f"\n{pad}\x1b[38;2;255;226;95m{label}\x1b[0m"
            sys.stdout.write(out)
            sys.stdout.flush()

            spent = time.perf_counter() - t0 - now
            delay = frame_time - (spent % frame_time)
            if delay > 0:
                time.sleep(delay)
    finally:
        sys.stdout.write("\x1b[?25h\x1b[0m\n")
        sys.stdout.flush()


def pika(duration: float = 2.8, fps: int = 24) -> None:
    """Joue l'animation de Pikachu qui bondit et fait tomber l'humain, puis rend la main."""
    _play_animation(duration=duration, fps=fps, label="Pikachu bondit vers vous !", mode="pounce_fall")


def attaque_eclair(duration: float = 2.6, fps: int = 24) -> None:
    """Joue l'animation d'attaque Éclair avec chute de l'humain, puis rend la main."""
    _play_animation(duration=duration, fps=fps, label="Pikachu lance Attaque Éclair !", mode="thunderbolt")