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


def compute_progress(elapsed: float, duration: float) -> float:
    res: float = 0.0
    if elapsed <= 0.0:
        res = 0.0
    elif elapsed >= duration:
        res = 1.0
    else:
        u: float = elapsed / duration
        eased: float = 1.0 - ((1.0 - u) ** 1.35)
        if eased < 0.0:
            eased = 0.0
        elif eased > 1.0:
            eased = 1.0
        res = eased
    return res


def obtenir_z(voxel: tuple[float, int, int, tuple[int, int, int]]) -> float:
    res: float = voxel[0]
    return res


def choisir_armure() -> str:
    print("=== CHOIX DE L'ARMURE ===")
    print("1 - Armure d'Éclaireur (furtive, cuir & écharpe)")
    print("2 - Armure Lourde en Métal (plaques d'acier, or & cape)")

    choix: str = input("Entre 1 ou 2 : ").strip()
    while choix != "1" and choix != "2":
        print("Entrée invalide, tape 1 ou 2.")
        choix = input("Entre 1 ou 2 : ").strip()

    res: str = "heavy"
    if choix == "1":
        print("Armure sélectionnée : Armure d'Éclaireur")
        res = "scout"
    else:
        print("Armure sélectionnée : Armure Lourde en Métal")
        res = "heavy"
    return res


def add_surface_vox(
    voxels: list[tuple[float, int, int, tuple[int, int, int]]],
    width: int,
    height: int,
    cx: int,
    cy: int,
    cos_y: float,
    sin_y: float,
    lx_dir: float,
    ly_dir: float,
    lz_dir: float,
    x: float,
    y: float,
    z: float,
    nx: float,
    ny: float,
    nz: float,
    palette: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]],
    spec_color: tuple[int, int, int] | None,
) -> None:
    rx: float = x * cos_y + z * sin_y
    rz: float = -x * sin_y + z * cos_y
    rnx: float = nx * cos_y + nz * sin_y
    rnz: float = -nx * sin_y + nz * cos_y

    ndotl: float = rnx * lx_dir + ny * ly_dir + rnz * lz_dir
    ao_raw: float = (y - 6.0) / 24.0
    if ao_raw < 0.0:
        ao_raw = 0.0
    elif ao_raw > 1.0:
        ao_raw = 1.0
    ao: float = -0.18 * ao_raw
    shade_factor: float = ndotl * 0.95 + ao

    col: tuple[int, int, int] = shade_rgb(palette[1], palette[2], palette[0], shade_factor)
    if spec_color is not None and ndotl > 0.78 and rnz > 0.45:
        col = spec_color

    sx: int = int(round(cx + rx))
    sy: int = int(round(cy + y))
    if 0 <= sx < width and 0 <= sy < height:
        voxels.append((rz, sx, sy, col))


def add_box(
    voxels: list[tuple[float, int, int, tuple[int, int, int]]],
    width: int,
    height: int,
    cx: int,
    cy: int,
    cos_y: float,
    sin_y: float,
    lx_dir: float,
    ly_dir: float,
    lz_dir: float,
    x0: float,
    y0: float,
    z0: float,
    w: float,
    h: float,
    d: float,
    palette: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]],
    step: float,
    spec_color: tuple[int, int, int] | None,
) -> None:
    x1: float = x0 + w
    y1: float = y0 + h
    z1: float = z0 + d

    nx_steps: int = int(round(w / step))
    if nx_steps < 1:
        nx_steps = 1
    ny_steps: int = int(round(h / step))
    if ny_steps < 1:
        ny_steps = 1
    nz_steps: int = int(round(d / step))
    if nz_steps < 1:
        nz_steps = 1

    xs: list[float] = []
    for i in range(nx_steps + 1):
        xs.append(x0 + w * i / nx_steps)

    ys: list[float] = []
    for j in range(ny_steps + 1):
        ys.append(y0 + h * j / ny_steps)

    zs: list[float] = []
    for k in range(nz_steps + 1):
        zs.append(z0 + d * k / nz_steps)

    for x in xs:
        for y in ys:
            add_surface_vox(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, x, y, z1, 0.0, 0.0, 1.0, palette, spec_color)
            add_surface_vox(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, x, y, z0, 0.0, 0.0, -1.0, palette, spec_color)

    for z in zs:
        for y in ys:
            add_surface_vox(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, x1, y, z, 1.0, 0.0, 0.0, palette, spec_color)
            add_surface_vox(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, x0, y, z, -1.0, 0.0, 0.0, palette, spec_color)

    for x in xs:
        for z in zs:
            add_surface_vox(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, x, y0, z, 0.0, -1.0, 0.0, palette, spec_color)
            add_surface_vox(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, x, y1, z, 0.0, 1.0, 0.0, palette, spec_color)


def render_frame(t: float, armor: str, progress: float) -> list[str]:
    width: int = 64
    height: int = 56

    scout_hood_shadow: tuple[int, int, int] = (18, 22, 30)
    scout_hood_base: tuple[int, int, int] = (36, 44, 58)
    scout_hood_lit: tuple[int, int, int] = (74, 88, 114)
    scout_scarf_shadow: tuple[int, int, int] = (22, 54, 48)
    scout_scarf_base: tuple[int, int, int] = (42, 102, 88)
    scout_scarf_lit: tuple[int, int, int] = (82, 178, 152)
    scout_leather_shadow: tuple[int, int, int] = (24, 26, 32)
    scout_leather_base: tuple[int, int, int] = (48, 52, 64)
    scout_leather_lit: tuple[int, int, int] = (92, 100, 122)
    scout_accent: tuple[int, int, int] = (112, 242, 220)
    dagger_dark: tuple[int, int, int] = (108, 124, 148)
    dagger_lit: tuple[int, int, int] = (196, 214, 236)
    dagger_spec: tuple[int, int, int] = (245, 255, 255)

    heavy_steel_shadow: tuple[int, int, int] = (44, 52, 68)
    heavy_steel_base: tuple[int, int, int] = (96, 110, 132)
    heavy_steel_lit: tuple[int, int, int] = (168, 184, 206)
    heavy_steel_spec: tuple[int, int, int] = (238, 246, 255)
    heavy_gold_shadow: tuple[int, int, int] = (108, 68, 16)
    heavy_gold_base: tuple[int, int, int] = (194, 142, 38)
    heavy_gold_lit: tuple[int, int, int] = (248, 204, 84)
    heavy_visor_glow: tuple[int, int, int] = (255, 178, 72)
    heavy_cape_shadow: tuple[int, int, int] = (52, 18, 28)
    heavy_cape_base: tuple[int, int, int] = (98, 32, 48)
    heavy_cape_lit: tuple[int, int, int] = (152, 54, 74)
    sword_shadow: tuple[int, int, int] = (126, 144, 168)
    sword_lit: tuple[int, int, int] = (214, 230, 248)
    sword_spec: tuple[int, int, int] = (255, 255, 255)

    ring_dim: tuple[int, int, int] = (42, 50, 66)
    ring_active: tuple[int, int, int] = (92, 224, 245)
    ring_gold: tuple[int, int, int] = (245, 196, 72)
    ring_done: tuple[int, int, int] = (115, 245, 165)
    dust_warm: tuple[int, int, int] = (255, 155, 72)
    dust_cool: tuple[int, int, int] = (135, 195, 255)

    buf: list[list[tuple[int, int, int] | None]] = []
    for _ in range(height):
        row_buf: list[tuple[int, int, int] | None] = []
        for _ in range(width):
            row_buf.append(None)
        buf.append(row_buf)

    rot_speed: float = 0.75
    if progress < 1.0:
        rot_speed = 1.45
    yaw: float = t * rot_speed
    cos_y: float = math.cos(yaw)
    sin_y: float = math.sin(yaw)

    breath: float = math.sin(t * 2.1)
    bob: int = int(round(breath * 0.55))
    cx: int = width // 2
    cy: int = 9 + bob

    lx_dir: float = -0.58
    ly_dir: float = -0.58
    lz_dir: float = 0.57
    l_norm: float = math.sqrt(lx_dir * lx_dir + ly_dir * ly_dir + lz_dir * lz_dir)
    lx_dir = lx_dir / l_norm
    ly_dir = ly_dir / l_norm
    lz_dir = lz_dir / l_norm

    voxels: list[tuple[float, int, int, tuple[int, int, int]]] = []

    hood_pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]] = (
        scout_hood_shadow,
        scout_hood_base,
        scout_hood_lit,
    )
    leather_pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]] = (
        scout_leather_shadow,
        scout_leather_base,
        scout_leather_lit,
    )
    scarf_pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]] = (
        scout_scarf_shadow,
        scout_scarf_base,
        scout_scarf_lit,
    )
    dagger_pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]] = (
        dagger_dark,
        dagger_lit,
        dagger_spec,
    )

    steel_pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]] = (
        heavy_steel_shadow,
        heavy_steel_base,
        heavy_steel_lit,
    )
    gold_pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]] = (
        heavy_gold_shadow,
        heavy_gold_base,
        heavy_gold_lit,
    )
    heavy_cape_pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]] = (
        heavy_cape_shadow,
        heavy_cape_base,
        heavy_cape_lit,
    )
    sword_pal: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]] = (
        sword_shadow,
        sword_lit,
        sword_spec,
    )

    if armor == "scout":
        add_box(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, -3.6, 0.0, -3.8, 7.2, 7.2, 7.4, hood_pal, 0.6, None)
        add_box(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, -2.4, -2.2, -3.2, 4.8, 2.4, 5.2, hood_pal, 0.6, None)
        add_box(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, -2.6, 4.2, 2.8, 5.2, 3.0, 1.1, leather_pal, 0.6, None)

        eyes_x: tuple[float, float] = (-1.2, 1.2)
        for ex in eyes_x:
            rx: float = ex * cos_y + 4.0 * sin_y
            rz: float = -ex * sin_y + 4.0 * cos_y
            if rz > 0.5:
                sx: int = int(round(cx + rx))
                sy: int = int(round(cy + 3.3))
                if 0 <= sx < width and 0 <= sy < height:
                    voxels.append((rz, sx, sy, scout_accent))

        add_box(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, -3.6, 7.6, -2.4, 7.2, 8.8, 4.8, leather_pal, 0.65, None)
        add_box(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, -2.4, 8.2, 2.1, 1.0, 7.8, 0.5, hood_pal, 0.65, None)
        add_box(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, 1.4, 8.2, 2.1, 1.0, 7.8, 0.5, hood_pal, 0.65, None)
        add_box(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, -3.8, 15.4, -2.6, 7.6, 1.5, 5.2, hood_pal, 0.65, None)

        for seg in range(13):
            wave_x: float = math.sin(t * 3.4 - seg * 0.42) * (0.6 + seg * 0.14)
            wave_y: float = math.cos(t * 2.5 - seg * 0.35) * 0.35
            add_box(
                voxels,
                width,
                height,
                cx,
                cy,
                cos_y,
                sin_y,
                lx_dir,
                ly_dir,
                lz_dir,
                -2.6 + wave_x,
                8.2 + seg * 1.15 + wave_y,
                -3.0 - seg * 0.8,
                5.2,
                1.3,
                1.1,
                scarf_pal,
                0.7,
                None,
            )

        add_box(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, 3.8, 8.8 + breath * 0.35, -1.2, 2.4, 6.2, 2.4, leather_pal, 0.65, None)
        add_box(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, 3.5, 14.2 + breath * 0.35, -0.8, 3.2, 0.9, 1.6, hood_pal, 0.6, None)
        for b in range(1, 10):
            add_box(
                voxels,
                width,
                height,
                cx,
                cy,
                cos_y,
                sin_y,
                lx_dir,
                ly_dir,
                lz_dir,
                4.8,
                14.0 + breath * 0.35 - b * 0.85,
                b * 0.5,
                0.8,
                1.0,
                0.8,
                dagger_pal,
                0.55,
                dagger_spec,
            )

        add_box(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, -2.9, 16.9, -1.5, 2.5, 9.2, 3.0, leather_pal, 0.7, None)
        add_box(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, 0.4, 16.9, -1.5, 2.5, 9.2, 3.0, leather_pal, 0.7, None)
        add_box(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, -3.2, 24.5, -1.2, 3.0, 2.0, 4.2, hood_pal, 0.7, None)
        add_box(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, 0.2, 24.5, -1.2, 3.0, 2.0, 4.2, hood_pal, 0.7, None)

    else:
        add_box(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, -4.4, 0.0, -4.4, 8.8, 9.2, 8.8, steel_pal, 0.65, heavy_steel_spec)
        add_box(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, -3.4, -1.1, -3.4, 6.8, 1.3, 6.8, steel_pal, 0.65, heavy_steel_spec)
        add_box(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, -0.8, -2.2, -4.4, 1.6, 3.6, 8.8, gold_pal, 0.65, heavy_gold_lit)
        add_box(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, -4.6, 2.8, -4.6, 9.2, 1.1, 9.2, gold_pal, 0.65, None)
        add_box(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, -3.2, 4.3, 4.0, 6.4, 1.7, 0.8, steel_pal, 0.6, None)

        visor_x: tuple[float, float, float] = (-1.5, 0.0, 1.5)
        for vx in visor_x:
            rx_v: float = vx * cos_y + 4.8 * sin_y
            rz_v: float = -vx * sin_y + 4.8 * cos_y
            if rz_v > 0.5:
                sx_v: int = int(round(cx + rx_v))
                sy_v: int = int(round(cy + 4.8))
                if 0 <= sx_v < width and 0 <= sy_v < height:
                    voxels.append((rz_v, sx_v, sy_v, heavy_visor_glow))

        add_box(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, -4.6, 9.2, -3.4, 9.2, 9.8, 6.8, steel_pal, 0.65, heavy_steel_spec)
        add_box(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, -0.9, 10.6, 3.0, 1.8, 6.8, 0.7, gold_pal, 0.6, None)
        add_box(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, -4.8, 17.8, -3.6, 9.6, 1.5, 7.2, gold_pal, 0.65, None)

        shoulders: tuple[tuple[float, float], tuple[float, float]] = ((-7.8, -1.0), (4.0, 1.0))
        for sh in shoulders:
            side_x: float = sh[0]
            sign: float = sh[1]
            add_box(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, side_x, 8.8 + breath * 0.25, -3.2, 3.8, 3.2, 6.4, steel_pal, 0.65, heavy_steel_spec)
            shift_x: float = -0.3
            if sign > 0.0:
                shift_x = 0.3
            add_box(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, side_x + shift_x, 11.4 + breath * 0.25, -2.9, 3.5, 2.4, 5.8, steel_pal, 0.65, None)
            add_box(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, side_x - 0.1, 8.5 + breath * 0.25, -3.3, 4.0, 0.9, 6.6, gold_pal, 0.65, None)

        for seg in range(13):
            fold: float = math.sin(t * 2.2 - seg * 0.35) * (0.4 + seg * 0.06)
            add_box(
                voxels,
                width,
                height,
                cx,
                cy,
                cos_y,
                sin_y,
                lx_dir,
                ly_dir,
                lz_dir,
                -4.0 + fold * 0.3,
                9.8 + seg * 1.25,
                -3.9 - seg * 0.4,
                8.0,
                1.4,
                1.0,
                heavy_cape_pal,
                0.7,
                None,
            )

        sw_y: float = 14.5 + breath * 0.35
        add_box(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, 5.4, sw_y - 0.9, 0.2, 4.0, 1.1, 1.6, gold_pal, 0.6, None)
        add_box(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, 6.9, sw_y + 0.2, 0.5, 1.0, 2.6, 1.0, gold_pal, 0.6, None)
        for b in range(1, 14):
            add_box(
                voxels,
                width,
                height,
                cx,
                cy,
                cos_y,
                sin_y,
                lx_dir,
                ly_dir,
                lz_dir,
                7.1,
                sw_y - 0.9 - b * 0.9,
                0.8,
                1.2,
                1.0,
                0.8,
                sword_pal,
                0.55,
                sword_spec,
            )

        add_box(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, -3.8, 19.3, -2.2, 3.2, 9.2, 4.4, steel_pal, 0.7, heavy_steel_spec)
        add_box(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, 0.6, 19.3, -2.2, 3.2, 9.2, 4.4, steel_pal, 0.7, heavy_steel_spec)
        add_box(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, -4.1, 26.8, -1.8, 3.7, 2.2, 5.2, gold_pal, 0.7, None)
        add_box(voxels, width, height, cx, cy, cos_y, sin_y, lx_dir, ly_dir, lz_dir, 0.4, 26.8, -1.8, 3.7, 2.2, 5.2, gold_pal, 0.7, None)

    voxels.sort(key=obtenir_z)
    for vox in voxels:
        sx_out: int = vox[1]
        sy_out: int = vox[2]
        col_out: tuple[int, int, int] = vox[3]
        buf[sy_out][sx_out] = col_out

    ring_cy: float = 43.5
    rx_outer: float = 16.5
    ry_outer: float = 3.8
    rx_inner: float = 12.6
    ry_inner: float = 2.7

    active_color: tuple[int, int, int] = ring_active
    if progress >= 1.0:
        active_color = ring_done
    elif armor == "heavy":
        active_color = ring_gold

    for y in range(39, 49):
        for x in range(cx - 19, cx + 20):
            if 0 <= x < width and 0 <= y < height:
                d_out: float = ((x - cx) / rx_outer) ** 2 + ((y - ring_cy) / ry_outer) ** 2
                d_in: float = ((x - cx) / rx_inner) ** 2 + ((y - ring_cy) / ry_inner) ** 2
                if d_out <= 1.0 and d_in >= 1.0:
                    ang: float = (math.atan2(y - ring_cy, x - cx) + math.pi / 2.0) % (2.0 * math.pi)
                    frac: float = ang / (2.0 * math.pi)
                    if frac <= progress:
                        buf[y][x] = active_color
                    elif buf[y][x] is None:
                        buf[y][x] = ring_dim

    ambient_amp: float = 0.35
    if progress < 1.0:
        ambient_amp = 1.0

    for idx in range(9):
        phase: float = (t * 0.45 + idx * 0.33) % 1.0
        px_x: int = int(10 + ((idx * 11) % (width - 20)) + math.sin(t * 2.2 + idx * 1.4) * 2.0)
        px_y: int = int((height - 5) - phase * (height - 10))
        if (
            math.sin(phase * math.pi) > 0.45
            and 0 <= px_x < width
            and 0 <= px_y < height
            and buf[px_y][px_x] is None
        ):
            dcol: tuple[int, int, int] = dust_warm
            if armor == "scout":
                dcol = dust_cool
            buf[px_y][px_x] = shade_rgb(dcol, (255, 255, 255), (40, 45, 55), 0.3 * ambient_amp)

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


def run_loading(armor: str, duration: float = 5.0, fps: int = 24) -> None:
    frame_time: float = 1.0 / fps
    pad: str = "                          "

    label: str = "Armure Lourde en Métal"
    if armor == "scout":
        label = "Armure d'Éclaireur"

    print("\x1b[?25l\x1b[2J", end="", flush=True)
    t0: float = time.time()
    now: float = 0.0

    while now < duration:
        done: bool = now >= duration
        progress: float = 1.0
        if not done:
            progress = compute_progress(now, duration)
        pct: int = 100
        if not done:
            pct = int(progress * 100)
            if pct > 99:
                pct = 99

        frame: list[str] = render_frame(now, armor, progress)
        padded_lines: list[str] = []
        for row in frame:
            padded_lines.append(pad + row + "\x1b[K")

        status: str = f"Chargement en cours... {pct:02d}% — {label}"
        status_color: str = "170;184;205"
        if done:
            status = f"Chargement terminé (100%) — {label}"
            status_color = "115;245;165"

        out: str = "\x1b[H" + "\n".join(padded_lines)
        out = out + f"\n{pad}\x1b[38;2;{status_color}m{status}\x1b[0m\x1b[K"
        print(out, end="", flush=True)

        spent: float = (time.time() - t0) - now
        delay: float = frame_time - (spent % frame_time)
        remaining: float = duration - (time.time() - t0)
        if delay > remaining:
            delay = remaining
        if delay > 0.0:
            time.sleep(delay)

        now = time.time() - t0

    final_frame: list[str] = render_frame(duration, armor, 1.0)
    final_padded: list[str] = []
    for row in final_frame:
        final_padded.append(pad + row + "\x1b[K")
    final_out: str = "\x1b[H" + "\n".join(final_padded)
    final_out = final_out + f"\n{pad}\x1b[38;2;115;245;165mChargement terminé (100%) — {label}\x1b[0m\x1b[K"
    print(final_out, end="", flush=True)
    time.sleep(0.35)
    print("\x1b[?25h\x1b[0m")


if __name__ == "__main__":
    armure_choisie: str = choisir_armure()
    run_loading(armure_choisie, duration=5.0, fps=24)