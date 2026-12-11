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


def obtenir_z(voxel: tuple[float, int, int, tuple[int, int, int]]) -> float:
    res: float = voxel[0]
    return res


def add_vox(
    voxels: list[tuple[float, int, int, tuple[int, int, int]]],
    width: int,
    height: int,
    orb_y: float,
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
    emissive: float,
) -> None:
    sx: int = int(round(ox + x * scale))
    sy: int = int(round(oy + y * scale))
    if 0 <= sx < width and 0 <= sy < height:
        dx_orb: float = (36.0 - sx) / 28.0
        dy_orb: float = (orb_y - sy) / 24.0
        d_orb: float = math.sqrt(dx_orb * dx_orb + dy_orb * dy_orb) + 0.001
        atten: float = 1.0 - d_orb * 0.65
        if atten < 0.0:
            atten = 0.0
        ndotl_orb: float = (
            nx * (dx_orb / d_orb) + ny * (dy_orb / d_orb) + nz * 0.45
        ) * atten
        ndotl: float = (nx * lx + ny * ly + nz * lz) * 0.45 + ndotl_orb * 0.85 + emissive

        col: tuple[int, int, int] = shade_rgb(pal[1], pal[2], pal[0], ndotl)
        if spec is not None and ndotl > 0.78:
            spec_alpha: float = (ndotl - 0.78) * 3.2
            if spec_alpha > 1.0:
                spec_alpha = 1.0
            col = blend_rgb(col, spec, spec_alpha)

        voxels.append((z, sx, sy, col))


def add_box(
    voxels: list[tuple[float, int, int, tuple[int, int, int]]],
    width: int,
    height: int,
    orb_y: float,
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
    emissive: float,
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
            add_vox(voxels, width, height, orb_y, lx, ly, lz, ox, oy, x, y, z1, 0.0, 0.0, 1.0, pal, scale, spec, emissive)
            add_vox(voxels, width, height, orb_y, lx, ly, lz, ox, oy, x, y, z0, 0.0, 0.0, -1.0, pal, scale, spec, emissive)

    for z in zs:
        for y in ys:
            add_vox(voxels, width, height, orb_y, lx, ly, lz, ox, oy, x1, y, z, 1.0, 0.0, 0.0, pal, scale, spec, emissive)
            add_vox(voxels, width, height, orb_y, lx, ly, lz, ox, oy, x0, y, z, -1.0, 0.0, 0.0, pal, scale, spec, emissive)

    for x in xs:
        for z in zs:
            add_vox(voxels, width, height, orb_y, lx, ly, lz, ox, oy, x, y0, z, 0.0, -1.0, 0.0, pal, scale, spec, emissive)
            add_vox(voxels, width, height, orb_y, lx, ly, lz, ox, oy, x, y1, z, 0.0, 1.0, 0.0, pal, scale, spec, emissive)


def add_crystal(
    voxels: list[tuple[float, int, int, tuple[int, int, int]]],
    width: int,
    height: int,
    orb_y: float,
    lx: float,
    ly: float,
    lz: float,
    t: float,
    bx: float,
    by: float,
    bz: float,
    c_height: float,
    radius: float,
    tilt_x: float,
    pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]],
    spec: tuple[int, int, int],
    glow_phase: float,
    grow_up: bool,
) -> None:
    em: float = 0.25 + 0.35 * (0.5 + 0.5 * math.sin(t * 3.0 + glow_phase))
    dir_y: float = -1.0 if grow_up else 1.0
    steps: int = int(round(c_height / 0.7))
    if steps < 4:
        steps = 4

    for i in range(steps + 1):
        frac: float = i / steps
        r_cur: float = radius
        if frac >= 0.65:
            taper: float = (1.0 - frac) / 0.35
            if taper < 0.15:
                taper = 0.15
            r_cur = radius * taper

        cy: float = by + dir_y * frac * c_height
        cx: float = bx + tilt_x * frac * c_height
        w_box: float = r_cur * 2.0
        add_box(
            voxels,
            width,
            height,
            orb_y,
            lx,
            ly,
            lz,
            cx,
            cy,
            -r_cur,
            -0.4,
            bz - r_cur,
            w_box,
            0.8,
            w_box,
            pal,
            1.0,
            0.68,
            spec,
            em,
        )


def render_mystic_cave_frame(t: float) -> list[str]:
    width: int = 72
    height: int = 56

    rock_deep: tuple[int, int, int] = (14, 16, 26)
    rock_shadow: tuple[int, int, int] = (26, 30, 46)
    rock_base: tuple[int, int, int] = (44, 50, 72)
    rock_lit: tuple[int, int, int] = (72, 82, 112)
    rock_rim: tuple[int, int, int] = (104, 122, 162)

    crys_cyan_shadow: tuple[int, int, int] = (14, 78, 112)
    crys_cyan_base: tuple[int, int, int] = (36, 178, 224)
    crys_cyan_lit: tuple[int, int, int] = (130, 242, 255)
    crys_cyan_spec: tuple[int, int, int] = (230, 255, 255)

    crys_mag_shadow: tuple[int, int, int] = (86, 24, 102)
    crys_mag_base: tuple[int, int, int] = (176, 58, 206)
    crys_mag_lit: tuple[int, int, int] = (242, 136, 255)
    crys_mag_spec: tuple[int, int, int] = (255, 225, 255)

    altar_shadow: tuple[int, int, int] = (38, 42, 54)
    altar_base: tuple[int, int, int] = (68, 74, 92)
    altar_lit: tuple[int, int, int] = (108, 118, 144)

    rune_glow: tuple[int, int, int] = (95, 245, 220)
    orb_core: tuple[int, int, int] = (255, 250, 210)
    orb_aura: tuple[int, int, int] = (120, 235, 255)

    water_deep: tuple[int, int, int] = (12, 24, 44)
    water_base: tuple[int, int, int] = (20, 46, 78)
    water_shimmer: tuple[int, int, int] = (76, 168, 218)

    moss_dark: tuple[int, int, int] = (18, 52, 46)
    moss_lit: tuple[int, int, int] = (42, 116, 96)

    spore_cyan: tuple[int, int, int] = (140, 250, 255)
    spore_gold: tuple[int, int, int] = (255, 226, 130)
    spore_violet: tuple[int, int, int] = (220, 150, 255)

    buf: list[list[tuple[int, int, int] | None]] = []
    for _ in range(height):
        row_buf: list[tuple[int, int, int] | None] = []
        for _ in range(width):
            row_buf.append(None)
        buf.append(row_buf)

    pulse: float = 0.5 + 0.5 * math.sin(t * 2.4)
    orb_y: float = 26.5 + math.sin(t * 2.1) * 1.6

    lx: float = 0.0
    ly: float = -0.35
    lz: float = 0.93
    ln: float = math.sqrt(lx * lx + ly * ly + lz * lz)
    lx = lx / ln
    ly = ly / ln
    lz = lz / ln

    cx_bg: float = width * 0.5
    cy_bg: float = 26.0
    for y in range(height):
        for x in range(width):
            dx: float = (x - cx_bg) / (width * 0.52)
            dy: float = (y - cy_bg) / (height * 0.52)
            dist: float = math.sqrt(dx * dx + dy * dy)
            strata: float = math.sin(y * 0.38 + math.sin(x * 0.14) * 1.8) * 0.12
            glow_base: float = 1.0 - dist * 1.15
            if glow_base < 0.0:
                glow_base = 0.0
            glow: float = glow_base ** 1.8
            col: tuple[int, int, int] = shade_rgb(
                rock_shadow, rock_lit, rock_deep, glow * 0.85 - dist * 0.55 + strata
            )
            if glow > 0.15:
                col = blend_rgb(col, (34, 96, 138), glow * (0.28 + 0.14 * pulse))
            buf[y][x] = col

    voxels: list[tuple[float, int, int, tuple[int, int, int]]] = []

    rock_pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]] = (
        rock_shadow,
        rock_base,
        rock_lit,
    )
    moss_pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]] = (
        moss_dark,
        moss_dark,
        moss_lit,
    )
    altar_pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]] = (
        altar_shadow,
        altar_base,
        altar_lit,
    )
    cyan_pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]] = (
        crys_cyan_shadow,
        crys_cyan_base,
        crys_cyan_lit,
    )
    mag_pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]] = (
        crys_mag_shadow,
        crys_mag_base,
        crys_mag_lit,
    )

    for col_idx in range(0, width, 2):
        edge_factor: float = abs((col_idx - width * 0.5) / (width * 0.5))
        roof_h: float = 5.0 + (edge_factor ** 1.7) * 16.0 + math.sin(col_idx * 0.33) * 2.2
        add_box(voxels, width, height, orb_y, lx, ly, lz, float(col_idx), 0.0, -1.0, 0.0, 2.0, 2.2, roof_h, 4.0, rock_pal, 1.0, 0.85, rock_rim, 0.0)

        if col_idx % 6 == 2 and 10 <= col_idx <= width - 10:
            stal_len: float = 4.5 + ((col_idx * 7) % 5) * 1.1
            for s in range(int(stal_len)):
                w_s: float = 2.4 * (1.0 - s / stal_len)
                if w_s < 0.8:
                    w_s = 0.8
                add_box(
                    voxels,
                    width,
                    height,
                    orb_y,
                    lx,
                    ly,
                    lz,
                    float(col_idx),
                    roof_h + s,
                    -w_s * 0.5,
                    0.0,
                    3.0,
                    w_s,
                    1.1,
                    w_s,
                    rock_pal,
                    1.0,
                    0.75,
                    rock_rim,
                    0.0,
                )

    for row_idx in range(6, 48, 3):
        arch: float = math.sin((row_idx - 6) / 42.0 * math.pi)
        left_w: float = 11.0 - arch * 5.5 + math.cos(row_idx * 0.4) * 1.4
        right_w: float = 11.0 - arch * 5.5 + math.sin(row_idx * 0.35) * 1.4
        add_box(voxels, width, height, orb_y, lx, ly, lz, 0.0, float(row_idx), 0.0, -1.5, 4.0, left_w, 3.2, 5.0, rock_pal, 1.0, 0.85, rock_rim, 0.0)
        add_box(
            voxels,
            width,
            height,
            orb_y,
            lx,
            ly,
            lz,
            width - right_w,
            float(row_idx),
            0.0,
            -1.5,
            4.0,
            right_w,
            3.2,
            5.0,
            rock_pal,
            1.0,
            0.85,
            rock_rim,
            0.0,
        )

    water_top: int = 45
    for y in range(water_top, height):
        depth: float = (y - water_top) / (height - water_top)
        for x in range(width):
            wave: float = math.sin(x * 0.28 + t * 2.6 + y * 0.5) * 0.5 + 0.5
            dist_center: float = abs(x - 36.0) / 22.0
            center_vis: float = 1.0 - dist_center
            if center_vis < 0.0:
                center_vis = 0.0
            refl: float = center_vis * (0.45 + 0.35 * pulse) * wave
            base_w: tuple[int, int, int] = blend_rgb(water_base, water_deep, depth * 0.8)
            col_w: tuple[int, int, int] = blend_rgb(base_w, water_shimmer, refl)
            if wave > 0.86 and dist_center < 0.75:
                col_w = blend_rgb(col_w, crys_cyan_lit, 0.55)
            buf[y][x] = col_w

    add_box(voxels, width, height, orb_y, lx, ly, lz, 16.0, 41.0, 0.0, 0.0, 1.0, 40.0, 4.5, 8.0, rock_pal, 1.0, 0.85, rock_rim, 0.0)
    add_box(voxels, width, height, orb_y, lx, ly, lz, 21.0, 39.5, 0.0, 0.0, 2.0, 30.0, 2.0, 7.0, rock_pal, 1.0, 0.8, None, 0.0)
    add_box(voxels, width, height, orb_y, lx, ly, lz, 17.0, 40.5, 0.0, 0.0, 6.5, 7.0, 1.2, 2.0, moss_pal, 1.0, 0.75, None, 0.15)
    add_box(voxels, width, height, orb_y, lx, ly, lz, 47.0, 40.5, 0.0, 0.0, 6.5, 7.5, 1.2, 2.0, moss_pal, 1.0, 0.75, None, 0.15)

    add_box(voxels, width, height, orb_y, lx, ly, lz, 29.0, 37.5, 0.0, 0.0, 3.0, 14.0, 2.2, 6.0, altar_pal, 1.0, 0.72, rock_rim, 0.0)
    add_box(voxels, width, height, orb_y, lx, ly, lz, 31.5, 34.5, 0.0, 0.0, 3.5, 9.0, 3.2, 5.0, altar_pal, 1.0, 0.72, rock_rim, 0.0)

    rune_alpha: float = 0.55 + 0.45 * math.sin(t * 3.4)
    rune_col: tuple[int, int, int] = blend_rgb(altar_base, rune_glow, rune_alpha)
    runes_x: tuple[int, int, int, int] = (33, 35, 36, 38)
    for rx in runes_x:
        voxels.append((9.2, rx, 36, rune_col))
        if rx == 35 or rx == 36:
            voxels.append((9.2, rx, 35, rune_col))

    orb_r: float = 2.6 + 0.25 * pulse
    for oy_off in range(-4, 5):
        for ox_off in range(-4, 5):
            d: float = math.sqrt(ox_off * ox_off + oy_off * oy_off)
            if d <= orb_r:
                sx_orb: int = int(round(36.0 + ox_off))
                sy_orb: int = int(round(orb_y + oy_off))
                if 0 <= sx_orb < width and 0 <= sy_orb < height:
                    core_t: float = 1.0 - d / orb_r
                    if core_t < 0.0:
                        core_t = 0.0
                    ocol: tuple[int, int, int] = blend_rgb(orb_aura, orb_core, core_t ** 1.3)
                    voxels.append((10.0, sx_orb, sy_orb, ocol))

    for i in range(10):
        ang: float = t * 2.2 + i * (2.0 * math.pi / 10.0)
        rx_ring: int = int(round(36.0 + math.cos(ang) * 5.2))
        ry_ring: int = int(round(orb_y + math.sin(ang) * 1.6))
        z_ring: float = 10.0 + math.sin(ang) * 2.5
        if 0 <= rx_ring < width and 0 <= ry_ring < height:
            voxels.append((z_ring, rx_ring, ry_ring, rune_glow))

    add_crystal(voxels, width, height, orb_y, lx, ly, lz, t, 13.0, 41.0, 5.5, 11.5, 1.7, -0.22, cyan_pal, crys_cyan_spec, 0.0, True)
    add_crystal(voxels, width, height, orb_y, lx, ly, lz, t, 16.5, 41.0, 6.5, 8.5, 1.3, 0.14, cyan_pal, crys_cyan_spec, 1.1, True)
    add_crystal(voxels, width, height, orb_y, lx, ly, lz, t, 10.5, 41.5, 4.5, 7.0, 1.2, -0.35, mag_pal, crys_mag_spec, 2.2, True)

    add_crystal(voxels, width, height, orb_y, lx, ly, lz, t, 58.0, 41.0, 5.5, 12.0, 1.8, 0.20, mag_pal, crys_mag_spec, 0.7, True)
    add_crystal(voxels, width, height, orb_y, lx, ly, lz, t, 54.5, 41.0, 6.5, 8.0, 1.3, -0.15, cyan_pal, crys_cyan_spec, 1.9, True)
    add_crystal(voxels, width, height, orb_y, lx, ly, lz, t, 61.0, 41.5, 4.5, 7.5, 1.2, 0.34, mag_pal, crys_mag_spec, 3.1, True)

    add_crystal(voxels, width, height, orb_y, lx, ly, lz, t, 23.0, 10.5, 4.5, 6.5, 1.0, 0.08, cyan_pal, crys_cyan_spec, 1.5, False)
    add_crystal(voxels, width, height, orb_y, lx, ly, lz, t, 49.0, 10.5, 4.5, 6.5, 1.0, -0.08, mag_pal, crys_mag_spec, 2.6, False)

    voxels.sort(key=obtenir_z)
    for vox in voxels:
        sx_v: int = vox[1]
        sy_v: int = vox[2]
        col_v: tuple[int, int, int] = vox[3]
        buf[sy_v][sx_v] = col_v

    spore_count: int = 18
    for i in range(spore_count):
        seed: float = i * 1.73
        sx_sp: int = int(round(12.0 + ((i * 19 + t * (2.2 + (i % 3) * 0.7)) % (width - 24))))
        sy_sp: int = int(
            round(
                14.0
                + ((i * 11 - t * (1.8 + (i % 2) * 0.6)) % 29.0)
                + math.sin(t * 2.5 + seed) * 1.5
            )
        )
        if 0 <= sx_sp < width and 0 <= sy_sp < water_top:
            bg_cell: tuple[int, int, int] | None = buf[sy_sp][sx_sp]
            if bg_cell is not None:
                twinkle: float = 0.4 + 0.6 * (0.5 + 0.5 * math.sin(t * 4.5 + seed * 2.0))
                scol: tuple[int, int, int] = spore_gold
                if i % 3 == 0:
                    scol = spore_cyan
                elif i % 3 == 1:
                    scol = spore_violet
                buf[sy_sp][sx_sp] = blend_rgb(bg_cell, scol, twinkle)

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


def ascii_grotte() -> None:
    fps: int = 24
    duration: float = 4.0
    frame_time: float = 1.0 / fps
    pad: str = "    "

    print("\x1b[?25l\x1b[2J", end="", flush=True)
    t0: float = time.time()
    now: float = 0.0

    while now < duration:
        frame: list[str] = render_mystic_cave_frame(now)
        padded_lines: list[str] = []
        for row in frame:
            padded_lines.append(pad + row)

        out: str = "\x1b[H" + "\n".join(padded_lines)
        out = out + f"\n{pad}\x1b[38;2;130;242;255mGrotte Mystique aux Cristaux\x1b[0m"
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

