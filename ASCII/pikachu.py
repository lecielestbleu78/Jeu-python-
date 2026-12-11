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


def obtenir_z(voxel: tuple[float, int, int, tuple[int, int, int]]) -> float:
    res: float = voxel[0]
    return res


def buf_to_lines(
    buf: list[list[tuple[int, int, int] | None]], width: int, height: int
) -> list[str]:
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


def add_vox(
    voxels: list[tuple[float, int, int, tuple[int, int, int]]],
    width: int,
    height: int,
    lx: float,
    ly: float,
    lz: float,
    ox: float,
    oy: float,
    x: float,
    y: float,
    z: float,
    nx: float,
    ny: float,
    nz: float,
    pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]],
    scale: float,
    spec: tuple[int, int, int] | None,
) -> None:
    ndotl: float = nx * lx + ny * ly + nz * lz
    ao_raw: float = (y + 12.0) / 28.0
    if ao_raw < 0.0:
        ao_raw = 0.0
    elif ao_raw > 1.0:
        ao_raw = 1.0
    ao: float = -0.14 * ao_raw
    col: tuple[int, int, int] = shade_rgb(pal[1], pal[2], pal[0], ndotl * 0.92 + ao)
    if spec is not None and ndotl > 0.82 and nz > 0.5:
        col = spec

    sx: int = int(round(ox + x * scale))
    sy: int = int(round(oy + y * scale))
    if 0 <= sx < width and 0 <= sy < height:
        voxels.append((z, sx, sy, col))


def add_box(
    voxels: list[tuple[float, int, int, tuple[int, int, int]]],
    width: int,
    height: int,
    lx: float,
    ly: float,
    lz: float,
    ox: float,
    oy: float,
    x0: float,
    y0: float,
    z0: float,
    w: float,
    h: float,
    d: float,
    pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]],
    scale: float,
    step: float,
    spec: tuple[int, int, int] | None,
) -> None:
    x1: float = x0 + w
    y1: float = y0 + h
    z1: float = z0 + d

    nx_s: int = int(round(w / step))
    if nx_s < 1:
        nx_s = 1
    ny_s: int = int(round(h / step))
    if ny_s < 1:
        ny_s = 1
    nz_s: int = int(round(d / step))
    if nz_s < 1:
        nz_s = 1

    xs: list[float] = []
    for i in range(nx_s + 1):
        xs.append(x0 + w * i / nx_s)

    ys: list[float] = []
    for j in range(ny_s + 1):
        ys.append(y0 + h * j / ny_s)

    zs: list[float] = []
    for k in range(nz_s + 1):
        zs.append(z0 + d * k / nz_s)

    for x in xs:
        for y in ys:
            add_vox(voxels, width, height, lx, ly, lz, ox, oy, x, y, z1, 0.0, 0.0, 1.0, pal, scale, spec)
            add_vox(voxels, width, height, lx, ly, lz, ox, oy, x, y, z0, 0.0, 0.0, -1.0, pal, scale, spec)
    for z in zs:
        for y in ys:
            add_vox(voxels, width, height, lx, ly, lz, ox, oy, x1, y, z, 1.0, 0.0, 0.0, pal, scale, spec)
            add_vox(voxels, width, height, lx, ly, lz, ox, oy, x0, y, z, -1.0, 0.0, 0.0, pal, scale, spec)
    for x in xs:
        for z in zs:
            add_vox(voxels, width, height, lx, ly, lz, ox, oy, x, y0, z, 0.0, -1.0, 0.0, pal, scale, spec)
            add_vox(voxels, width, height, lx, ly, lz, ox, oy, x, y1, z, 0.0, 1.0, 0.0, pal, scale, spec)


def add_rotated_human_box(
    voxels: list[tuple[float, int, int, tuple[int, int, int]]],
    width: int,
    height: int,
    lx: float,
    ly: float,
    lz: float,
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
    step: float,
    spec: tuple[int, int, int] | None,
) -> None:
    ca: float = math.cos(angle_rad)
    sa: float = math.sin(angle_rad)

    x1: float = lx0 + w
    y1: float = ly0 + h
    z1: float = lz0 + d

    nx_s: int = int(round(w / step))
    if nx_s < 1:
        nx_s = 1
    ny_s: int = int(round(h / step))
    if ny_s < 1:
        ny_s = 1
    nz_s: int = int(round(d / step))
    if nz_s < 1:
        nz_s = 1

    xs: list[float] = []
    for i in range(nx_s + 1):
        xs.append(lx0 + w * i / nx_s)

    ys: list[float] = []
    for j in range(ny_s + 1):
        ys.append(ly0 + h * j / ny_s)

    zs: list[float] = []
    for k in range(nz_s + 1):
        zs.append(lz0 + d * k / nz_s)

    for x in xs:
        for y in ys:
            rx_f: float = x * ca - y * sa
            ry_f: float = x * sa + y * ca
            add_vox(voxels, width, height, lx, ly, lz, ox, oy, rx_f, ry_f, z1, 0.0, 0.0, 1.0, pal, 1.0, spec)
            add_vox(voxels, width, height, lx, ly, lz, ox, oy, rx_f, ry_f, lz0, 0.0, 0.0, -1.0, pal, 1.0, spec)
    for z in zs:
        for y in ys:
            rx1: float = x1 * ca - y * sa
            ry1: float = x1 * sa + y * ca
            rx0: float = lx0 * ca - y * sa
            ry0: float = lx0 * sa + y * ca
            add_vox(voxels, width, height, lx, ly, lz, ox, oy, rx1, ry1, z, 1.0, 0.0, 0.0, pal, 1.0, spec)
            add_vox(voxels, width, height, lx, ly, lz, ox, oy, rx0, ry0, z, -1.0, 0.0, 0.0, pal, 1.0, spec)
    for x in xs:
        for z in zs:
            rx0_b: float = x * ca - ly0 * sa
            ry0_b: float = x * sa + ly0 * ca
            rx1_b: float = x * ca - y1 * sa
            ry1_b: float = x * sa + y1 * ca
            add_vox(voxels, width, height, lx, ly, lz, ox, oy, rx0_b, ry0_b, z, 0.0, -1.0, 0.0, pal, 1.0, spec)
            add_vox(voxels, width, height, lx, ly, lz, ox, oy, rx1_b, ry1_b, z, 0.0, 1.0, 0.0, pal, 1.0, spec)


def paint_bolt(
    buf: list[list[tuple[int, int, int] | None]],
    width: int,
    height: int,
    t: float,
    elec_core: tuple[int, int, int],
    elec_yellow: tuple[int, int, int],
    elec_gold: tuple[int, int, int],
    elec_cyan: tuple[int, int, int],
    x_a: float,
    y_a: float,
    x_b: float,
    y_b: float,
    segs: int,
    amp: float,
    freq: float,
    seed: float,
    thickness: int,
) -> None:
    px_prev: float = x_a
    py_prev: float = y_a
    for s in range(1, segs + 1):
        frac: float = s / segs
        bx: float = x_a + (x_b - x_a) * frac
        env: float = math.sin(frac * math.pi)
        jitter: float = math.sin(frac * freq + t * 44.0 + seed) * amp * env
        by: float = y_a + (y_b - y_a) * frac + jitter

        dist_seg: float = math.hypot(bx - px_prev, by - py_prev) * 2.2
        steps_line: int = int(dist_seg)
        if steps_line < 1:
            steps_line = 1

        for k in range(steps_line + 1):
            u_l: float = k / steps_line
            cx_p: int = int(round(px_prev + (bx - px_prev) * u_l))
            cy_p: int = int(round(py_prev + (by - py_prev) * u_l))
            for dy_o in range(-thickness, thickness + 1):
                for dx_o in range(-thickness, thickness + 1):
                    dist2: int = dx_o * dx_o + dy_o * dy_o
                    if dist2 <= thickness * thickness + 1:
                        xx: int = cx_p + dx_o
                        yy: int = cy_p + dy_o
                        if 0 <= xx < width and 0 <= yy < height:
                            if dist2 == 0:
                                buf[yy][xx] = elec_core
                            elif dist2 == 1:
                                if (s + k + xx) % 2 == 0:
                                    buf[yy][xx] = elec_yellow
                                else:
                                    buf[yy][xx] = elec_cyan
                            else:
                                if (xx + yy + s) % 3 != 0:
                                    buf[yy][xx] = elec_gold
                                else:
                                    buf[yy][xx] = elec_cyan
        px_prev = bx
        py_prev = by


def draw_scene(
    t: float,
    jump_t: float,
    arc_lift: float,
    fall_t: float,
    charge: float,
    bolt_reach: float,
) -> list[str]:
    width: int = 76
    height: int = 56

    fur_shadow: tuple[int, int, int] = (176, 128, 22)
    fur_base: tuple[int, int, int] = (246, 208, 44)
    fur_lit: tuple[int, int, int] = (255, 244, 125)
    fur_spec: tuple[int, int, int] = (255, 255, 215)

    tip_shadow: tuple[int, int, int] = (24, 24, 34)
    tip_base: tuple[int, int, int] = (46, 44, 58)
    tip_lit: tuple[int, int, int] = (78, 76, 98)

    cheek_shadow: tuple[int, int, int] = (165, 28, 28)
    cheek_base: tuple[int, int, int] = (242, 56, 48)
    cheek_lit: tuple[int, int, int] = (255, 135, 105)

    eye_dark: tuple[int, int, int] = (18, 18, 26)

    bolt_shadow: tuple[int, int, int] = (155, 112, 20)
    bolt_base: tuple[int, int, int] = (245, 198, 42)
    bolt_lit: tuple[int, int, int] = (255, 246, 140)

    elec_core: tuple[int, int, int] = (255, 255, 245)
    elec_yellow: tuple[int, int, int] = (255, 232, 65)
    elec_gold: tuple[int, int, int] = (255, 185, 35)
    elec_cyan: tuple[int, int, int] = (105, 225, 255)

    skin_shadow: tuple[int, int, int] = (168, 114, 86)
    skin_base: tuple[int, int, int] = (224, 166, 132)
    skin_lit: tuple[int, int, int] = (248, 202, 172)

    hair_shadow: tuple[int, int, int] = (34, 26, 24)
    hair_base: tuple[int, int, int] = (66, 50, 44)
    hair_lit: tuple[int, int, int] = (108, 84, 72)

    shirt_shadow: tuple[int, int, int] = (38, 66, 112)
    shirt_base: tuple[int, int, int] = (68, 114, 182)
    shirt_lit: tuple[int, int, int] = (118, 166, 232)

    pants_shadow: tuple[int, int, int] = (32, 38, 52)
    pants_base: tuple[int, int, int] = (54, 64, 86)
    pants_lit: tuple[int, int, int] = (86, 102, 132)

    ground_dark: tuple[int, int, int] = (34, 38, 48)
    ground_lit: tuple[int, int, int] = (56, 64, 82)

    buf: list[list[tuple[int, int, int] | None]] = []
    for _ in range(height):
        row_buf: list[tuple[int, int, int] | None] = []
        for _ in range(width):
            row_buf.append(None)
        buf.append(row_buf)

    lx: float = -0.58
    ly: float = -0.58
    lz: float = 0.57
    ln: float = math.sqrt(lx * lx + ly * ly + lz * lz)
    lx = lx / ln
    ly = ly / ln
    lz = lz / ln

    voxels: list[tuple[float, int, int, tuple[int, int, int]]] = []

    ground_y: int = 43
    for gx in range(8, width - 8):
        if gx % 4 == 0:
            buf[ground_y][gx] = ground_lit
        else:
            buf[ground_y][gx] = ground_dark

    hx: float = 24.0 - fall_t * 4.5
    hy: float = 24.0 + fall_t * 10.5
    fall_angle: float = fall_t * (math.pi * 0.45)

    skin_pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]] = (
        skin_shadow,
        skin_base,
        skin_lit,
    )
    hair_pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]] = (
        hair_shadow,
        hair_base,
        hair_lit,
    )
    shirt_pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]] = (
        shirt_shadow,
        shirt_base,
        shirt_lit,
    )
    pants_pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]] = (
        pants_shadow,
        pants_base,
        pants_lit,
    )

    add_rotated_human_box(voxels, width, height, lx, ly, lz, hx, hy, -3.5, -11.5, -3.5, 7.0, 7.5, 7.0, fall_angle, skin_pal, 0.72, skin_lit)
    add_rotated_human_box(voxels, width, height, lx, ly, lz, hx, hy, -3.8, -13.2, -3.8, 7.6, 2.8, 7.6, fall_angle, hair_pal, 0.72, hair_lit)
    add_rotated_human_box(voxels, width, height, lx, ly, lz, hx, hy, -3.8, -11.0, -3.8, 2.0, 6.5, 7.6, fall_angle, hair_pal, 0.72, None)
    add_rotated_human_box(voxels, width, height, lx, ly, lz, hx, hy, -4.2, -3.8, -4.2, 8.4, 11.5, 8.4, fall_angle, shirt_pal, 0.75, shirt_lit)

    arm_lift: float = -2.2 - fall_t * 2.4
    add_rotated_human_box(voxels, width, height, lx, ly, lz, hx, hy, -1.5, -6.5 + arm_lift, 3.2, 2.8, 6.5, 2.8, fall_angle, skin_pal, 0.7, None)
    add_rotated_human_box(voxels, width, height, lx, ly, lz, hx, hy, -1.5, -6.5 + arm_lift, -6.0, 2.8, 6.5, 2.8, fall_angle, skin_pal, 0.7, None)
    add_rotated_human_box(voxels, width, height, lx, ly, lz, hx, hy, -3.6, 7.3, -3.6, 3.4, 11.0, 7.2, fall_angle, pants_pal, 0.75, None)

    start_px: float = 55.0 + math.sin(t * 22.0) * (0.7 * (charge + bolt_reach))
    target_px: float = 34.0 - fall_t * 4.5
    px: float = start_px * (1.0 - jump_t) + target_px * jump_t
    py: float = 25.5
    if jump_t > 0.0:
        py = (18.0 * (1.0 - jump_t) + (16.5 + fall_t * 10.5) * jump_t) + arc_lift
    p_scale: float = 0.95
    if jump_t > 0.0:
        p_scale = 0.72 + jump_t * 0.24

    fur_pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]] = (
        fur_shadow,
        fur_base,
        fur_lit,
    )
    tip_pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]] = (
        tip_shadow,
        tip_base,
        tip_lit,
    )
    cheek_pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]] = (
        cheek_shadow,
        cheek_base,
        cheek_lit,
    )
    bolt_pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]] = (
        bolt_shadow,
        bolt_base,
        bolt_lit,
    )

    add_box(voxels, width, height, lx, ly, lz, px, py, -4.5, -8.5, -4.0, 9.0, 8.0, 8.0, fur_pal, p_scale, 0.7, fur_spec)
    cheek_active: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]] = cheek_pal
    if (charge + bolt_reach) > 0.4:
        cheek_active = (cheek_base, cheek_lit, elec_yellow)
    add_box(voxels, width, height, lx, ly, lz, px, py, -4.8, -4.5, 2.8, 1.8, 2.0, 2.0, cheek_active, p_scale, 0.65, elec_core)
    add_box(voxels, width, height, lx, ly, lz, px, py, -4.8, -4.5, -4.8, 1.8, 2.0, 2.0, cheek_active, p_scale, 0.65, elec_core)

    eyes_z: tuple[float, float] = (-1.8, 1.8)
    for ez in eyes_z:
        sx_e: int = int(round(px - 4.7 * p_scale))
        sy_e: int = int(round(py + (-5.2 + ez * 0.15) * p_scale))
        if 0 <= sx_e < width and 0 <= sy_e < height:
            voxels.append((6.0, sx_e, sy_e, eye_dark))

    ear_wave: float = math.sin(t * 12.0) * 0.85
    sides: tuple[tuple[float, float], tuple[float, float]] = ((-1.0, -2.2), (1.0, 2.2))
    for s_pair in sides:
        side: float = s_pair[0]
        z_off: float = s_pair[1]
        for seg in range(6):
            lx_e: float = 1.0 + seg * 0.55
            ly_e: float = -8.5 - seg * 1.15 + side * ear_wave * 0.25
            lz_e: float = z_off + side * seg * 0.35
            epal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]] = fur_pal
            if seg >= 4:
                epal = tip_pal
            add_box(voxels, width, height, lx, ly, lz, px, py, lx_e - 0.9, ly_e - 0.8, lz_e - 0.9, 1.8, 1.6, 1.8, epal, p_scale, 0.68, None)

    add_box(voxels, width, height, lx, ly, lz, px, py, -4.0, -0.8, -3.6, 8.0, 7.2, 7.2, fur_pal, p_scale, 0.72, fur_spec)
    add_box(voxels, width, height, lx, ly, lz, px, py, -8.0, 0.2, 2.4, 4.2, 2.0, 2.0, fur_pal, p_scale, 0.68, fur_spec)
    add_box(voxels, width, height, lx, ly, lz, px, py, -8.0, 0.2, -4.4, 4.2, 2.0, 2.0, fur_pal, p_scale, 0.68, fur_spec)
    add_box(voxels, width, height, lx, ly, lz, px, py, -4.2, 5.8, -3.2, 3.6, 2.2, 2.4, fur_pal, p_scale, 0.72, None)
    add_box(voxels, width, height, lx, ly, lz, px, py, -4.2, 5.8, 0.8, 3.6, 2.2, 2.4, fur_pal, p_scale, 0.72, None)

    tw: float = math.sin(t * 15.0) * 1.3
    tail_segs: tuple[
        tuple[float, float, float, float],
        tuple[float, float, float, float],
        tuple[float, float, float, float],
        tuple[float, float, float, float],
    ] = (
        (4.0, 2.5, 2.8, 1.8),
        (6.4, 0.4, 2.2, 2.8),
        (8.2, -1.4 + tw * 0.5, 3.2, 1.8),
        (10.6, -4.2 + tw, 2.8, 3.6),
    )
    for t_seg in tail_segs:
        bx_t: float = t_seg[0]
        by_t: float = t_seg[1]
        bw_t: float = t_seg[2]
        bh_t: float = t_seg[3]
        add_box(voxels, width, height, lx, ly, lz, px, py, bx_t, by_t, -1.0, bw_t, bh_t, 2.0, bolt_pal, p_scale, 0.68, fur_spec)

    voxels.sort(key=obtenir_z)
    for vox in voxels:
        sx_v: int = vox[1]
        sy_v: int = vox[2]
        col_v: tuple[int, int, int] = vox[3]
        buf[sy_v][sx_v] = col_v

    if bolt_reach > 0.0:
        ox_s: float = px - 8.5
        oy_s: float = py - 2.0
        tx_e: float = hx - 2.0
        ty_e: float = hy - 2.0

        cur_x: float = ox_s + (tx_e - ox_s) * bolt_reach
        cur_y: float = oy_s + (ty_e - oy_s) * bolt_reach

        paint_bolt(buf, width, height, t, elec_core, elec_yellow, elec_gold, elec_cyan, ox_s, oy_s, cur_x, cur_y, 16, 4.0, 20.0, 0.0, 1)
        paint_bolt(buf, width, height, t, elec_core, elec_yellow, elec_gold, elec_cyan, ox_s, oy_s - 2.5, cur_x, cur_y - 4.5, 14, 3.8, 23.0, 2.1, 1)
        paint_bolt(buf, width, height, t, elec_core, elec_yellow, elec_gold, elec_cyan, ox_s, oy_s + 2.5, cur_x, cur_y + 4.5, 14, 3.8, 21.0, 4.4, 1)

        for b_idx in range(4):
            b_frac: float = 0.25 + b_idx * 0.18
            if b_frac <= bolt_reach:
                bx_start: float = ox_s + (tx_e - ox_s) * b_frac
                by_start: float = oy_s + (ty_e - oy_s) * b_frac + math.sin(b_frac * 16.0 + t * 35.0) * 2.5
                dir_y: float = 1.0
                if b_idx % 2 == 0:
                    dir_y = -1.0
                paint_bolt(
                    buf,
                    width,
                    height,
                    t,
                    elec_core,
                    elec_yellow,
                    elec_gold,
                    elec_cyan,
                    bx_start,
                    by_start,
                    bx_start - 7.5,
                    by_start + dir_y * (6.5 + (b_idx % 2) * 3.0),
                    7,
                    2.2,
                    18.0,
                    b_idx * 1.9,
                    0,
                )

    spark_count: int = 14
    for i in range(spark_count):
        ang: float = t * 8.5 + i * (2.0 * math.pi / spark_count)
        rad: float = 7.5 + 2.5 * math.sin(t * 10.0 + i)
        sx_s: int = int(round(px + math.cos(ang) * rad))
        sy_s: int = int(round(py + math.sin(ang) * rad * 0.85))
        if 0 <= sx_s < width and 0 <= sy_s < height and buf[sy_s][sx_s] is None:
            if i % 3 == 0:
                buf[sy_s][sx_s] = elec_cyan
            else:
                buf[sy_s][sx_s] = elec_yellow

    res: list[str] = buf_to_lines(buf, width, height)
    return res


def play_animation(duration: float, fps: int, label: str, mode: str) -> None:
    width: int = 76
    frame_time: float = 1.0 / fps
    pad: str = "                    "

    print("\x1b[?25l\x1b[2J", end="", flush=True)
    t0: float = time.time()
    now: float = 0.0

    while now < duration:
        p: float = now / duration
        if p > 1.0:
            p = 1.0

        jump_t: float = 0.0
        arc_lift: float = 0.0
        fall_t: float = 0.0
        charge: float = 0.0
        bolt_reach: float = 0.0

        if mode == "pounce_fall":
            if p < 0.45:
                u: float = p / 0.45
                jump_t = u ** 1.35
                arc_lift = -9.5 * math.sin(u * math.pi)
                fall_t = 0.0
            elif p < 0.80:
                u2: float = (p - 0.45) / 0.35
                jump_t = 1.0
                arc_lift = -2.0 * math.sin(u2 * math.pi)
                fall_t = 1.0 - ((1.0 - u2) ** 2.0)
            else:
                jump_t = 1.0
                arc_lift = 0.0
                fall_t = 1.0
            charge = 0.2
            bolt_reach = 0.0
        else:
            jump_t = 0.0
            arc_lift = 0.0
            if p < 0.22:
                charge = p / 0.22
                bolt_reach = 0.0
                fall_t = 0.0
            elif p < 0.65:
                u3: float = (p - 0.22) / 0.43
                charge = 1.0
                bolt_reach = u3 * 2.4
                if bolt_reach > 1.0:
                    bolt_reach = 1.0
                fall_t = 1.0 - ((1.0 - u3) ** 2.0)
            else:
                u4: float = (p - 0.65) / 0.35
                charge = 1.0 - u4
                if charge < 0.0:
                    charge = 0.0
                bolt_reach = 1.0 - u4 * 1.5
                if bolt_reach < 0.0:
                    bolt_reach = 0.0
                fall_t = 1.0

        frame: list[str] = draw_scene(now, jump_t, arc_lift, fall_t, charge, bolt_reach)
        padded_lines: list[str] = []
        for row in frame:
            padded_lines.append(pad + row + "\x1b[K")

        out: str = "\x1b[H" + "\n".join(padded_lines)
        out = out + f"\n{pad}\x1b[38;2;255;226;95m{label}\x1b[0m\x1b[K"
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


def pika(duration: float = 2.8, fps: int = 24) -> None:
    play_animation(duration=duration, fps=fps, label="Pikachu bondit vers vous !", mode="pounce_fall")


def attaque_eclair(duration: float = 2.6, fps: int = 24) -> None:
    play_animation(duration=duration, fps=fps, label="Pikachu lance Attaque Éclair !", mode="thunderbolt")