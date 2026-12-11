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


def add_mushroom(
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
    stem_h: float,
    cap_r: float,
    curve: float,
    stem_pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]],
    cap_pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]],
    spec: tuple[int, int, int],
    glow_phase: float,
) -> None:
    em: float = 0.25 + 0.4 * (0.5 + 0.5 * math.sin(t * 2.6 + glow_phase))
    steps: int = int(round(stem_h / 0.7))
    if steps < 3:
        steps = 3

    stem_r: float = cap_r * 0.32
    if stem_r < 0.5:
        stem_r = 0.5
    top_x: float = bx
    for i in range(steps + 1):
        frac: float = i / steps
        cy: float = by - frac * stem_h
        cx: float = bx + curve * frac * frac * stem_h
        top_x = cx
        add_box(voxels, width, height, orb_y, lx, ly, lz, cx, cy, -stem_r, -0.4, bz - stem_r, stem_r * 2.0, 0.8, stem_r * 2.0, stem_pal, 1.0, 0.6, None, 0.1)

    top_y: float = by - stem_h
    layers: int = 3
    for k in range(layers):
        r_cap: float = cap_r * (1.0 - k * 0.3)
        cy_cap: float = top_y - k * 0.8
        em_cap: float = em
        if k == 0:
            em_cap = em * 0.6
        add_box(voxels, width, height, orb_y, lx, ly, lz, top_x, cy_cap, -r_cap, -0.4, bz - r_cap * 0.8 + 0.5, r_cap * 2.0, 0.8, r_cap * 1.6, cap_pal, 1.0, 0.62, spec, em_cap)

    spot_x: tuple[float, float] = (-cap_r * 0.45, cap_r * 0.35)
    for sx_off in spot_x:
        sx: int = int(round(top_x + sx_off))
        sy: int = int(round(top_y - 1.0))
        if 0 <= sx < width and 0 <= sy < height:
            voxels.append((bz + cap_r + 1.5, sx, sy, blend_rgb(cap_pal[2], spec, 0.5 + 0.5 * em)))


def render_foret_cave_frame(t: float) -> list[str]:
    width: int = 72
    height: int = 56

    rock_deep: tuple[int, int, int] = (12, 18, 12)
    rock_shadow: tuple[int, int, int] = (26, 34, 22)
    rock_base: tuple[int, int, int] = (50, 58, 38)
    rock_lit: tuple[int, int, int] = (84, 94, 60)
    rock_rim: tuple[int, int, int] = (122, 136, 84)

    bark_shadow: tuple[int, int, int] = (38, 24, 14)
    bark_base: tuple[int, int, int] = (78, 52, 30)
    bark_lit: tuple[int, int, int] = (124, 88, 52)
    bark_rim: tuple[int, int, int] = (168, 126, 78)

    root_shadow: tuple[int, int, int] = (32, 20, 12)
    root_base: tuple[int, int, int] = (66, 44, 26)
    root_lit: tuple[int, int, int] = (108, 76, 44)

    leaf_shadow: tuple[int, int, int] = (18, 56, 22)
    leaf_base: tuple[int, int, int] = (42, 118, 38)
    leaf_lit: tuple[int, int, int] = (112, 192, 70)
    leaf_spec: tuple[int, int, int] = (196, 244, 140)

    moss_dark: tuple[int, int, int] = (24, 62, 28)
    moss_lit: tuple[int, int, int] = (70, 146, 58)

    shroom_teal_shadow: tuple[int, int, int] = (14, 78, 60)
    shroom_teal_base: tuple[int, int, int] = (38, 190, 140)
    shroom_teal_lit: tuple[int, int, int] = (140, 255, 204)
    shroom_teal_spec: tuple[int, int, int] = (228, 255, 240)

    shroom_amber_shadow: tuple[int, int, int] = (108, 46, 12)
    shroom_amber_base: tuple[int, int, int] = (222, 118, 38)
    shroom_amber_lit: tuple[int, int, int] = (255, 196, 108)
    shroom_amber_spec: tuple[int, int, int] = (255, 240, 200)

    stem_shadow: tuple[int, int, int] = (110, 102, 82)
    stem_base: tuple[int, int, int] = (184, 174, 144)
    stem_lit: tuple[int, int, int] = (234, 226, 198)

    vein_glow: tuple[int, int, int] = (150, 255, 120)
    seed_core: tuple[int, int, int] = (255, 252, 200)
    seed_aura: tuple[int, int, int] = (160, 255, 130)

    water_deep: tuple[int, int, int] = (8, 26, 18)
    water_base: tuple[int, int, int] = (16, 52, 36)
    water_shimmer: tuple[int, int, int] = (90, 190, 128)
    lily_dark: tuple[int, int, int] = (30, 90, 34)
    lily_lit: tuple[int, int, int] = (76, 160, 60)
    lily_flower: tuple[int, int, int] = (255, 200, 230)

    firefly_green: tuple[int, int, int] = (214, 255, 110)
    firefly_gold: tuple[int, int, int] = (255, 222, 100)
    falling_leaf_a: tuple[int, int, int] = (214, 140, 50)
    falling_leaf_b: tuple[int, int, int] = (150, 200, 70)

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
                col = blend_rgb(col, (64, 128, 52), glow * (0.28 + 0.14 * pulse))
            buf[y][x] = col

    voxels: list[tuple[float, int, int, tuple[int, int, int]]] = []

    rock_pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]] = (rock_shadow, rock_base, rock_lit)
    bark_pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]] = (bark_shadow, bark_base, bark_lit)
    root_pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]] = (root_shadow, root_base, root_lit)
    leaf_pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]] = (leaf_shadow, leaf_base, leaf_lit)
    moss_pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]] = (moss_dark, moss_dark, moss_lit)
    stem_pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]] = (stem_shadow, stem_base, stem_lit)
    teal_pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]] = (shroom_teal_shadow, shroom_teal_base, shroom_teal_lit)
    amber_pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]] = (shroom_amber_shadow, shroom_amber_base, shroom_amber_lit)

    # Plafond rocheux, frange de feuillage et racines pendantes qui ondulent
    for col_idx in range(0, width, 2):
        edge_factor: float = abs((col_idx - width * 0.5) / (width * 0.5))
        roof_h: float = 5.0 + (edge_factor ** 1.7) * 16.0 + math.sin(col_idx * 0.33) * 2.2
        add_box(voxels, width, height, orb_y, lx, ly, lz, float(col_idx), 0.0, -1.0, 0.0, 2.0, 2.2, roof_h, 4.0, rock_pal, 1.0, 0.85, rock_rim, 0.0)

        fringe_h: float = 1.6 + 1.2 * (0.5 + 0.5 * math.sin(col_idx * 0.9 + t * 1.3))
        add_box(voxels, width, height, orb_y, lx, ly, lz, float(col_idx), roof_h - 0.6, -1.0, 0.0, 2.2, 2.2, fringe_h, 1.5, leaf_pal, 1.0, 0.8, leaf_spec, 0.05)

        if col_idx % 6 == 2 and 8 <= col_idx <= width - 8:
            root_len: float = 6.0 + ((col_idx * 7) % 5) * 1.6
            phase: float = col_idx * 0.7
            for s in range(int(root_len)):
                frac_r: float = s / root_len
                sway: float = math.sin(t * 1.6 + phase + s * 0.35) * frac_r * 1.8
                w_r: float = 1.4 * (1.0 - frac_r * 0.6)
                add_box(voxels, width, height, orb_y, lx, ly, lz, float(col_idx) + sway, roof_h + s, -w_r * 0.5, 0.0, 3.0, w_r, 1.1, w_r, root_pal, 1.0, 0.7, None, 0.0)
                if s % 3 == 2:
                    leaf_side: float = 1.0 if (s // 3) % 2 == 0 else -1.6
                    add_box(voxels, width, height, orb_y, lx, ly, lz, float(col_idx) + sway + leaf_side, roof_h + s, 0.0, 0.0, 3.6, 1.2, 0.8, 1.0, leaf_pal, 1.0, 0.6, leaf_spec, 0.1)

    # Parois couvertes de mousse
    for row_idx in range(6, 48, 3):
        arch: float = math.sin((row_idx - 6) / 42.0 * math.pi)
        left_w: float = 11.0 - arch * 5.5 + math.cos(row_idx * 0.4) * 1.4
        right_w: float = 11.0 - arch * 5.5 + math.sin(row_idx * 0.35) * 1.4
        add_box(voxels, width, height, orb_y, lx, ly, lz, 0.0, float(row_idx), 0.0, -1.5, 4.0, left_w, 3.2, 5.0, rock_pal, 1.0, 0.85, rock_rim, 0.0)
        add_box(voxels, width, height, orb_y, lx, ly, lz, width - right_w, float(row_idx), 0.0, -1.5, 4.0, right_w, 3.2, 5.0, rock_pal, 1.0, 0.85, rock_rim, 0.0)
        if row_idx % 6 == 0:
            add_box(voxels, width, height, orb_y, lx, ly, lz, left_w - 2.2, float(row_idx), 0.0, -1.5, 8.6, 2.6, 1.4, 1.2, moss_pal, 1.0, 0.7, None, 0.12)
            add_box(voxels, width, height, orb_y, lx, ly, lz, width - right_w - 0.4, float(row_idx) + 1.0, 0.0, -1.5, 8.6, 2.6, 1.4, 1.2, moss_pal, 1.0, 0.7, None, 0.12)

    # Étang forestier avec nénuphars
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
                col_w = blend_rgb(col_w, shroom_teal_lit, 0.45)
            buf[y][x] = col_w

    lilies: tuple[tuple[float, float, float], ...] = ((14.0, 49.0, 0.0), (55.0, 51.0, 1.7), (25.0, 53.5, 3.1), (46.0, 54.0, 4.4))
    for lily in lilies:
        lcx: float = lily[0] + math.sin(t * 0.9 + lily[2]) * 0.6
        lcy: float = lily[1] + math.sin(t * 1.4 + lily[2]) * 0.3
        for ly_off in range(-2, 3):
            for lx_off in range(-4, 5):
                e: float = (lx_off / 3.6) ** 2 + (ly_off / 1.6) ** 2
                if e <= 1.0 and not (lx_off > 0 and ly_off == 0):
                    px: int = int(round(lcx + lx_off))
                    py: int = int(round(lcy + ly_off))
                    if 0 <= px < width and water_top <= py < height:
                        buf[py][px] = blend_rgb(lily_lit, lily_dark, e)
        if lily[2] > 3.0:
            fx: int = int(round(lcx - 1.0))
            fy: int = int(round(lcy - 1.0))
            if 0 <= fx < width and water_top <= fy < height:
                buf[fy][fx] = lily_flower

    # Berge moussue
    add_box(voxels, width, height, orb_y, lx, ly, lz, 16.0, 41.0, 0.0, 0.0, 1.0, 40.0, 4.5, 8.0, rock_pal, 1.0, 0.85, rock_rim, 0.0)
    add_box(voxels, width, height, orb_y, lx, ly, lz, 21.0, 39.5, 0.0, 0.0, 2.0, 30.0, 2.0, 7.0, moss_pal, 1.0, 0.8, None, 0.1)
    add_box(voxels, width, height, orb_y, lx, ly, lz, 17.0, 40.5, 0.0, 0.0, 6.5, 7.0, 1.2, 2.0, moss_pal, 1.0, 0.75, None, 0.15)
    add_box(voxels, width, height, orb_y, lx, ly, lz, 47.0, 40.5, 0.0, 0.0, 6.5, 7.5, 1.2, 2.0, moss_pal, 1.0, 0.75, None, 0.15)

    # Souche ancienne avec ses racines
    add_box(voxels, width, height, orb_y, lx, ly, lz, 29.0, 37.5, 0.0, 0.0, 3.0, 14.0, 2.2, 6.0, root_pal, 1.0, 0.72, bark_rim, 0.0)
    add_box(voxels, width, height, orb_y, lx, ly, lz, 31.5, 33.0, 0.0, 0.0, 3.5, 9.0, 4.7, 5.0, bark_pal, 1.0, 0.72, bark_rim, 0.0)
    add_box(voxels, width, height, orb_y, lx, ly, lz, 31.0, 32.6, 0.0, 0.0, 3.0, 10.0, 0.8, 5.8, moss_pal, 1.0, 0.7, None, 0.15)

    vein_alpha: float = 0.55 + 0.45 * math.sin(t * 3.4)
    vein_col: tuple[int, int, int] = blend_rgb(bark_base, vein_glow, vein_alpha)
    veins: tuple[tuple[int, int], ...] = ((33, 36), (34, 35), (36, 34), (36, 36), (38, 35), (39, 36), (35, 37), (37, 37))
    for v in veins:
        voxels.append((9.2, v[0], v[1], vein_col))

    # Graine lumineuse, cœur de la forêt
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
                    ocol: tuple[int, int, int] = blend_rgb(seed_aura, seed_core, core_t ** 1.3)
                    voxels.append((10.0, sx_orb, sy_orb, ocol))

    # Pousse qui sort de la graine
    sprout_y: int = int(round(orb_y - orb_r - 1.0))
    for k in range(3):
        if 0 <= sprout_y - k < height:
            voxels.append((10.5, 36, sprout_y - k, leaf_lit))
    if 0 <= sprout_y - 2 < height:
        voxels.append((10.5, 35, sprout_y - 2, leaf_spec))
        voxels.append((10.5, 37, sprout_y - 3, leaf_spec))

    # Feuilles en orbite
    for i in range(10):
        ang: float = t * 2.2 + i * (2.0 * math.pi / 10.0)
        rx_ring: int = int(round(36.0 + math.cos(ang) * 5.2))
        ry_ring: int = int(round(orb_y + math.sin(ang) * 1.6))
        z_ring: float = 10.0 + math.sin(ang) * 2.5
        if 0 <= rx_ring < width and 0 <= ry_ring < height:
            ring_col: tuple[int, int, int] = leaf_lit if i % 2 == 0 else vein_glow
            voxels.append((z_ring, rx_ring, ry_ring, ring_col))

    # Champignons bioluminescents
    add_mushroom(voxels, width, height, orb_y, lx, ly, lz, t, 13.0, 41.0, 5.5, 8.0, 3.2, -0.15, stem_pal, teal_pal, shroom_teal_spec, 0.0)
    add_mushroom(voxels, width, height, orb_y, lx, ly, lz, t, 18.0, 41.0, 6.5, 4.5, 2.0, 0.2, stem_pal, amber_pal, shroom_amber_spec, 1.1)
    add_mushroom(voxels, width, height, orb_y, lx, ly, lz, t, 9.5, 41.5, 4.5, 3.5, 1.6, -0.3, stem_pal, teal_pal, shroom_teal_spec, 2.2)

    add_mushroom(voxels, width, height, orb_y, lx, ly, lz, t, 58.0, 41.0, 5.5, 9.0, 3.4, 0.15, stem_pal, amber_pal, shroom_amber_spec, 0.7)
    add_mushroom(voxels, width, height, orb_y, lx, ly, lz, t, 53.5, 41.0, 6.5, 5.0, 2.0, -0.2, stem_pal, teal_pal, shroom_teal_spec, 1.9)
    add_mushroom(voxels, width, height, orb_y, lx, ly, lz, t, 62.0, 41.5, 4.5, 3.5, 1.6, 0.3, stem_pal, amber_pal, shroom_amber_spec, 3.1)

    # Polypores accrochés aux parois
    shelf_em: float = 0.2 + 0.3 * pulse
    add_box(voxels, width, height, orb_y, lx, ly, lz, 6.5, 22.0, 0.0, 0.0, 6.0, 3.0, 0.9, 2.0, teal_pal, 1.0, 0.6, shroom_teal_spec, shelf_em)
    add_box(voxels, width, height, orb_y, lx, ly, lz, 7.0, 24.0, 0.0, 0.0, 6.0, 2.2, 0.9, 1.6, teal_pal, 1.0, 0.6, shroom_teal_spec, shelf_em)
    add_box(voxels, width, height, orb_y, lx, ly, lz, 62.5, 27.0, 0.0, 0.0, 6.0, 3.0, 0.9, 2.0, amber_pal, 1.0, 0.6, shroom_amber_spec, shelf_em)
    add_box(voxels, width, height, orb_y, lx, ly, lz, 63.0, 29.0, 0.0, 0.0, 6.0, 2.2, 0.9, 1.6, amber_pal, 1.0, 0.6, shroom_amber_spec, shelf_em)

    voxels.sort(key=obtenir_z)
    for vox in voxels:
        sx_v: int = vox[1]
        sy_v: int = vox[2]
        col_v: tuple[int, int, int] = vox[3]
        buf[sy_v][sx_v] = col_v

    # Feuilles qui tombent en tourbillonnant
    for i in range(7):
        seed_l: float = i * 2.31
        fall: float = (t * (3.0 + (i % 3) * 0.8) + i * 6.3) % 34.0
        lx_f: int = int(round(14.0 + (i * 23) % (width - 28) + math.sin(t * 2.0 + seed_l) * 2.5))
        ly_f: int = int(round(8.0 + fall))
        if 0 <= lx_f < width - 1 and 0 <= ly_f < water_top:
            lcol: tuple[int, int, int] = falling_leaf_a if i % 2 == 0 else falling_leaf_b
            buf[ly_f][lx_f] = lcol
            if math.sin(t * 5.0 + seed_l) > 0.0:
                cell: tuple[int, int, int] | None = buf[ly_f][lx_f + 1]
                if cell is not None:
                    buf[ly_f][lx_f + 1] = blend_rgb(cell, lcol, 0.6)

    # Lucioles
    firefly_count: int = 18
    for i in range(firefly_count):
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
                blink: float = math.sin(t * 4.5 + seed * 2.0)
                twinkle: float = 0.0
                if blink > -0.2:
                    twinkle = 0.3 + 0.7 * ((blink + 0.2) / 1.2)
                scol: tuple[int, int, int] = firefly_gold if i % 2 == 0 else firefly_green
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


def ascii_grotte_foret() -> None:
    fps: int = 24
    duration: float = 4.0
    frame_time: float = 1.0 / fps
    pad: str = "    "

    print("\x1b[?25l\x1b[2J", end="", flush=True)
    t0: float = time.time()
    now: float = 0.0

    while now < duration:
        frame: list[str] = render_foret_cave_frame(now)
        padded_lines: list[str] = []
        for row in frame:
            padded_lines.append(pad + row)

        out: str = "\x1b[H" + "\n".join(padded_lines)
        out = out + f"\n{pad}\x1b[38;2;150;255;120mGrotte Sylvestre aux Champignons Lumineux\x1b[0m"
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
