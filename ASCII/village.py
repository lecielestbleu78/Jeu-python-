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


Pal = tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]]


def blend_px(
    buf: list[list[tuple[int, int, int] | None]],
    x: int,
    y: int,
    col: tuple[int, int, int],
    alpha: float,
) -> None:
    if 0 <= y < len(buf) and 0 <= x < len(buf[0]):
        cell: tuple[int, int, int] | None = buf[y][x]
        if cell is None:
            cell = (0, 0, 0)
        buf[y][x] = blend_rgb(cell, col, alpha)


def add_hut(
    voxels: list[tuple[float, int, int, tuple[int, int, int]]],
    width: int,
    height: int,
    fire_y: float,
    lx: float,
    ly: float,
    lz: float,
    t: float,
    x: float,
    base_y: float,
    z: float,
    w: float,
    h: float,
    d: float,
    roof_layers: int,
    lean: float,
    wall_pal: Pal,
    roof_pal: Pal,
    moss_pal: Pal,
    stone_pal: Pal,
    window_col: tuple[int, int, int],
    phase: float,
) -> tuple[float, float]:
    # Murs en planches
    add_box(voxels, width, height, fire_y, lx, ly, lz, 0.0, 0.0, x, base_y - h, z, w, h, d, wall_pal, 1.0, 0.85, None, 0.0)
    for px in range(int(x) + 2, int(x + w) - 1, 3):
        voxels.append((z + d + 0.05, px, int(base_y - h * 0.5), wall_pal[0]))
        voxels.append((z + d + 0.05, px, int(base_y - h * 0.5) + 1, wall_pal[0]))

    # Chaume penché, couche par couche, avec des rustines de mousse
    roof_top: float = base_y - h
    for k in range(roof_layers):
        frac: float = k / roof_layers
        rw: float = (w + 4.0) * (1.0 - frac * 0.85)
        rx: float = x - 2.0 + ((w + 4.0) - rw) * 0.5 + lean * k
        ry: float = base_y - h - (k + 1) * 1.0 + 0.4
        pal: Pal = roof_pal
        if (k * 7 + int(x)) % 5 == 0:
            pal = moss_pal
        add_box(voxels, width, height, fire_y, lx, ly, lz, 0.0, 0.0, rx, ry, z - 1.0, rw, 1.1, d + 2.0, pal, 1.0, 0.8, None, 0.0)
        roof_top = ry

    # Porte
    dx0: int = int(x + w * 0.22)
    for yy in range(int(base_y - 4), int(base_y)):
        for xx in range(dx0, dx0 + 3):
            voxels.append((z + d + 0.1, xx, yy, (22, 14, 10)))
    voxels.append((z + d + 0.15, dx0 + 2, int(base_y - 2), (170, 140, 60)))

    # Fenêtre qui vacille
    flick: float = 0.65 + 0.35 * math.sin(t * 7.0 + phase) * math.sin(t * 3.1 + phase * 2.0)
    wcol: tuple[int, int, int] = blend_rgb((60, 30, 10), window_col, flick)
    wx: int = int(x + w * 0.62)
    wy: int = int(base_y - h * 0.72)
    for yy in range(wy, wy + 2):
        for xx in range(wx, wx + 3):
            voxels.append((z + d + 0.1, xx, yy, wcol))
    voxels.append((z + d + 0.15, wx + 1, wy, wall_pal[0]))
    voxels.append((z + d + 0.15, wx + 1, wy + 1, wall_pal[0]))

    # Cheminée en pierres de travers
    cx: float = x + w * 0.68 + lean * roof_layers * 0.5
    c_top: float = roof_top - 3.0
    c_bot: float = base_y - h - roof_layers * 0.4
    add_box(voxels, width, height, fire_y, lx, ly, lz, 0.0, 0.0, cx, c_top, z + 1.0, 2.0, c_bot - c_top, 2.0, stone_pal, 1.0, 0.7, None, 0.0)
    add_box(voxels, width, height, fire_y, lx, ly, lz, 0.0, 0.0, cx - 0.5, c_top, z + 1.0, 3.0, 0.9, 2.6, stone_pal, 1.0, 0.7, None, 0.0)
    return (cx + 1.0, c_top - 1.0)


def draw_goblin(
    buf: list[list[tuple[int, int, int] | None]],
    x: int,
    y: int,
    frame: int,
    flip: bool,
    light: float,
) -> None:
    sprite: list[str] = [
        "E.H.E" if frame == 2 else "EHHHE",
        ".HYH.",
        ".BBB.",
        ".B.B." if frame % 2 == 0 else "..B..",
    ]
    if frame == 2:
        sprite[0] = "EHHHE"
        sprite[2] = "HBBBH"
    skin: tuple[int, int, int] = blend_rgb((70, 120, 40), (190, 170, 70), light)
    pal: dict[str, tuple[int, int, int]] = {
        "E": blend_rgb(skin, (40, 80, 25), 0.3),
        "H": skin,
        "Y": (255, 230, 60),
        "B": blend_rgb((70, 44, 26), (150, 90, 40), light),
    }
    for j in range(len(sprite)):
        row: str = sprite[j]
        for i in range(len(row)):
            ch: str = row[len(row) - 1 - i] if flip else row[i]
            if ch != ".":
                px: int = x + i - 2
                py: int = y + j - 4
                if 0 <= py < len(buf) and 0 <= px < len(buf[0]):
                    buf[py][px] = pal[ch]


def render_village_gobelin_frame(t: float) -> list[str]:
    width: int = 72
    height: int = 56

    sky_top: tuple[int, int, int] = (10, 12, 32)
    sky_low: tuple[int, int, int] = (70, 42, 72)
    moon_col: tuple[int, int, int] = (240, 234, 196)
    hill_col: tuple[int, int, int] = (28, 30, 48)
    pine_col: tuple[int, int, int] = (14, 22, 24)
    mud_near: tuple[int, int, int] = (58, 44, 30)
    mud_far: tuple[int, int, int] = (36, 32, 28)
    fire_glow: tuple[int, int, int] = (255, 140, 50)

    wood_pal: Pal = ((52, 32, 18), (92, 60, 34), (146, 102, 60))
    wood2_pal: Pal = ((44, 34, 22), (80, 66, 44), (128, 110, 76))
    thatch_pal: Pal = ((70, 54, 22), (122, 98, 44), (186, 156, 82))
    moss_pal: Pal = ((30, 52, 22), (56, 92, 36), (98, 140, 60))
    stone_pal: Pal = ((44, 42, 46), (84, 80, 84), (138, 132, 130))
    stake_pal: Pal = ((34, 24, 16), (62, 44, 28), (104, 76, 48))
    log_pal: Pal = ((30, 18, 10), (66, 40, 22), (120, 74, 40))

    window_warm: tuple[int, int, int] = (255, 186, 70)
    window_green: tuple[int, int, int] = (170, 255, 90)

    buf: list[list[tuple[int, int, int] | None]] = []
    for _ in range(height):
        row_buf: list[tuple[int, int, int] | None] = []
        for _ in range(width):
            row_buf.append(None)
        buf.append(row_buf)

    fire_x: float = 36.0
    fire_y: float = 45.0
    flicker: float = 0.5 + 0.3 * math.sin(t * 11.0) + 0.2 * math.sin(t * 17.3)

    lx: float = -0.3
    ly: float = -0.35
    lz: float = 0.88
    ln: float = math.sqrt(lx * lx + ly * ly + lz * lz)
    lx = lx / ln
    ly = ly / ln
    lz = lz / ln

    horizon: int = 36

    # Ciel, étoiles, lune
    for y in range(horizon):
        for x in range(width):
            buf[y][x] = blend_rgb(sky_top, sky_low, (y / horizon) ** 1.6)
    for i in range(34):
        sx: int = (i * 37 + 11) % width
        sy: int = (i * 13 + 3) % 24
        tw: float = 0.35 + 0.65 * (0.5 + 0.5 * math.sin(t * 3.0 + i * 1.9))
        blend_px(buf, sx, sy, (230, 230, 255), tw * (1.0 - sy / 30.0))
    moon_x: float = 58.0
    moon_y: float = 8.0
    for y in range(0, 20):
        for x in range(44, width):
            dm: float = math.sqrt((x - moon_x) ** 2 + ((y - moon_y) * 1.1) ** 2)
            if dm <= 3.6:
                crater: float = 0.12 if (x * 3 + y * 5) % 7 == 0 else 0.0
                blend_px(buf, x, y, blend_rgb(moon_col, (180, 176, 150), crater + dm / 12.0), 1.0)
            elif dm < 10.0:
                blend_px(buf, x, y, (150, 150, 190), (1.0 - dm / 10.0) * 0.35)

    # Collines lointaines puis forêt de sapins
    for x in range(width):
        hill_h: float = 25.0 + math.sin(x * 0.09 + 1.0) * 2.5 + math.sin(x * 0.23) * 1.2
        for y in range(int(hill_h), horizon):
            buf[y][x] = blend_rgb(hill_col, sky_low, 0.15)
        tree_base: float = 31.0 + math.sin(x * 0.17) * 1.5
        spike: float = 4.5 - abs((x % 5) - 2.0) * 1.8 + ((x * 7) % 3) * 0.6
        for y in range(int(tree_base - spike), horizon):
            if 0 <= y < height:
                buf[y][x] = pine_col

    # Sol boueux éclairé par le feu
    for y in range(horizon, height):
        depth: float = (y - horizon) / (height - horizon)
        for x in range(width):
            noise: float = math.sin(x * 1.7 + y * 2.3) * 0.5 + 0.5
            col: tuple[int, int, int] = blend_rgb(mud_far, mud_near, depth)
            col = shade_rgb(col, (90, 70, 46), (24, 20, 16), (noise - 0.5) * 0.35)
            path: float = abs(x - 36.0 - (y - 50) * 0.3)
            if path < 4.0:
                col = blend_rgb(col, (96, 78, 54), (1.0 - path / 4.0) * 0.4)
            dfx: float = (x - fire_x) / 20.0
            dfy: float = (y - (fire_y + 3.0)) / 9.0
            dfire: float = math.sqrt(dfx * dfx + dfy * dfy)
            if dfire < 1.0:
                col = blend_rgb(col, fire_glow, (1.0 - dfire) ** 1.5 * (0.35 + 0.2 * flicker))
            buf[y][x] = col

    voxels: list[tuple[float, int, int, tuple[int, int, int]]] = []

    # Palissade de pieux pointus
    for sx_p in range(0, width, 3):
        if 28 <= sx_p <= 43:
            continue
        stake_h: float = 6.0 + (sx_p * 5 % 3)
        top_p: float = 37.5 - stake_h
        add_box(voxels, width, height, fire_y, lx, ly, lz, 0.0, 0.0, float(sx_p), top_p, -6.0, 2.0, stake_h, 1.5, stake_pal, 1.0, 0.8, None, 0.0)
        voxels.append((-4.0, sx_p, int(top_p) - 1, stake_pal[1]))
    for gx in (27.0, 43.0):
        add_box(voxels, width, height, fire_y, lx, ly, lz, 0.0, 0.0, gx, 27.0, -5.0, 2.0, 10.5, 2.0, stake_pal, 1.0, 0.8, None, 0.0)
    add_box(voxels, width, height, fire_y, lx, ly, lz, 0.0, 0.0, 26.0, 27.0, -4.0, 20.0, 1.2, 1.5, stake_pal, 1.0, 0.8, None, 0.0)
    skull_x: int = 35
    for (ox_s, oy_s, c_s) in ((0, 0, (220, 214, 190)), (1, 0, (220, 214, 190)), (0, 1, (30, 20, 20)), (1, 1, (30, 20, 20))):
        voxels.append((-3.0, skull_x + ox_s, 28 + oy_s, c_s))

    # Huttes : deux au fond, deux devant
    chimneys: list[tuple[float, float]] = []
    chimneys.append(add_hut(voxels, width, height, fire_y, lx, ly, lz, t, 14.0, 39.5, 0.0, 9.0, 5.0, 4.0, 4, 0.4, wood2_pal, thatch_pal, moss_pal, stone_pal, window_green, 0.7))
    chimneys.append(add_hut(voxels, width, height, fire_y, lx, ly, lz, t, 48.0, 39.5, 0.0, 10.0, 5.5, 4.0, 4, -0.5, wood_pal, thatch_pal, moss_pal, stone_pal, window_warm, 2.1))
    chimneys.append(add_hut(voxels, width, height, fire_y, lx, ly, lz, t, 2.0, 48.0, 8.0, 15.0, 8.0, 6.0, 6, 0.6, wood_pal, thatch_pal, moss_pal, stone_pal, window_warm, 1.3))
    chimneys.append(add_hut(voxels, width, height, fire_y, lx, ly, lz, t, 54.0, 49.0, 8.0, 14.0, 7.5, 6.0, 6, -0.7, wood2_pal, thatch_pal, moss_pal, stone_pal, window_green, 3.4))

    # Torches
    for tx in (24.0, 47.0):
        add_box(voxels, width, height, fire_y, lx, ly, lz, 0.0, 0.0, tx, 40.0, 6.0, 1.0, 7.0, 1.0, log_pal, 1.0, 0.7, None, 0.0)

    # Bûches du feu de camp
    add_box(voxels, width, height, fire_y, lx, ly, lz, 0.0, 0.0, 31.0, 47.0, 14.0, 10.0, 1.6, 2.0, log_pal, 1.0, 0.6, None, 0.15)
    add_box(voxels, width, height, fire_y, lx, ly, lz, 0.0, 0.0, 33.0, 46.0, 15.0, 6.0, 1.4, 2.0, log_pal, 1.0, 0.6, None, 0.15)
    for i in range(7):
        a: float = i / 7.0 * math.pi
        voxels.append((13.0, int(round(36.0 + math.cos(a) * 6.0)), int(round(48.6 + math.sin(a) * 0.6)), stone_pal[1]))

    voxels.sort(key=obtenir_z)
    for vox in voxels:
        buf[vox[2]][vox[1]] = vox[3]

    # Fumée des cheminées, poussée par le vent
    for c_idx in range(len(chimneys)):
        cx_c: float = chimneys[c_idx][0]
        cy_c: float = chimneys[c_idx][1]
        puffs: int = 8
        for i in range(puffs):
            age: float = (t * 0.32 + i / puffs + c_idx * 0.13) % 1.0
            py: float = cy_c - age * 22.0
            px: float = cx_c + age * age * 10.0 + math.sin(t * 1.8 + i * 1.3 + c_idx) * age * 1.6
            rad: float = 0.7 + age * 2.8
            smoke: tuple[int, int, int] = blend_rgb((150, 146, 150), (70, 68, 84), age)
            fade: float = (1.0 - age) * 0.6
            if age < 0.08:
                fade = fade * age / 0.08
            r_i: int = int(rad) + 1
            for yy in range(int(py) - r_i, int(py) + r_i + 1):
                for xx in range(int(px) - r_i - 1, int(px) + r_i + 2):
                    dd: float = math.sqrt(((xx - px) * 0.8) ** 2 + (yy - py) ** 2)
                    if dd <= rad:
                        blend_px(buf, xx, yy, smoke, fade * (1.0 - dd / rad) ** 0.6)

    # Flammes du feu de camp
    for i in range(28):
        age_f: float = (t * 1.9 + i * 0.137) % 1.0
        spread: float = math.sin(i * 2.3) * 2.6 * (1.0 - age_f)
        fx: int = int(round(fire_x + spread + math.sin(t * 9.0 + i) * 0.6))
        fy: int = int(round(fire_y + 1.0 - age_f * 7.5))
        fcol: tuple[int, int, int] = (255, 250, 200)
        if age_f > 0.25:
            fcol = blend_rgb((255, 210, 80), (255, 110, 30), (age_f - 0.25) / 0.45)
        if age_f > 0.7:
            fcol = blend_rgb((255, 110, 30), (150, 30, 20), (age_f - 0.7) / 0.3)
        blend_px(buf, fx, fy, fcol, 1.0 - age_f * 0.5)
    for i in range(6):
        age_s: float = (t * 0.7 + i / 6.0) % 1.0
        sxp: int = int(round(fire_x + math.sin(i * 4.1 + t * 2.0) * 3.0 + age_s * 4.0))
        syp: int = int(round(fire_y - 4.0 - age_s * 18.0))
        blend_px(buf, sxp, syp, (255, 180, 60), (1.0 - age_s) * (0.5 + 0.5 * math.sin(t * 13.0 + i)))

    # Flammes des torches
    for tx_i in (24, 47):
        for k in range(3):
            fl: float = math.sin(t * 12.0 + tx_i + k * 2.0)
            blend_px(buf, tx_i + (1 if fl > 0.5 else 0) - (1 if fl < -0.5 else 0) * (k % 2), 39 - k, blend_rgb((255, 240, 160), (255, 100, 30), k / 2.0), 1.0 - k * 0.2)

    # Gobelins : deux qui tournent autour du feu, un qui danse
    for g in range(2):
        ang: float = t * (0.9 + g * 0.3) + g * math.pi
        gx: int = int(round(fire_x + math.cos(ang) * (11.0 + g * 3.0)))
        gy: int = int(round(52.0 + math.sin(ang) * 2.0))
        frame_g: int = int(t * 6.0 + g) % 2
        flip: bool = math.sin(ang) < 0.0
        light_g: float = 1.0 - abs(gx - fire_x) / 18.0
        draw_goblin(buf, gx, gy, frame_g, flip, max(0.0, light_g))
    hop: int = 1 if math.sin(t * 8.0) > 0.0 else 0
    dance_frame: int = 2 if math.sin(t * 4.0) > 0.0 else 0
    draw_goblin(buf, 43, 48 - hop, dance_frame, False, 0.8)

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


def ascii_village_gobelin() -> None:
    fps: int = 24
    duration: float = 4.0
    frame_time: float = 1.0 / fps
    pad: str = "    "

    print("\x1b[?25l\x1b[2J", end="", flush=True)
    t0: float = time.time()
    now: float = 0.0

    while now < duration:
        frame: list[str] = render_village_gobelin_frame(now)
        padded_lines: list[str] = []
        for row in frame:
            padded_lines.append(pad + row)

        out: str = "\x1b[H" + "\n".join(padded_lines)
        out = out + f"\n{pad}\x1b[38;2;150;220;90mVillage Gobelin au Crépuscule\x1b[0m"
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
