import argparse
import math
import os
import shutil
import sys
import time

TRANSPARENT = None

# --- Palette Armure d'Éclaireur (ombrage directionnel + reflets) ---
SCOUT_HOOD_SHADOW = (18, 22, 30)
SCOUT_HOOD_BASE = (36, 44, 58)
SCOUT_HOOD_LIT = (74, 88, 114)
SCOUT_SCARF_SHADOW = (22, 54, 48)
SCOUT_SCARF_BASE = (42, 102, 88)
SCOUT_SCARF_LIT = (82, 178, 152)
SCOUT_LEATHER_SHADOW = (24, 26, 32)
SCOUT_LEATHER_BASE = (48, 52, 64)
SCOUT_LEATHER_LIT = (92, 100, 122)
SCOUT_ACCENT = (112, 242, 220)
DAGGER_DARK = (108, 124, 148)
DAGGER_LIT = (196, 214, 236)
DAGGER_SPEC = (245, 255, 255)

# --- Palette Armure Lourde en Métal (ombrage directionnel + reflets) ---
HEAVY_STEEL_SHADOW = (44, 52, 68)
HEAVY_STEEL_BASE = (96, 110, 132)
HEAVY_STEEL_LIT = (168, 184, 206)
HEAVY_STEEL_SPEC = (238, 246, 255)
HEAVY_GOLD_SHADOW = (108, 68, 16)
HEAVY_GOLD_BASE = (194, 142, 38)
HEAVY_GOLD_LIT = (248, 204, 84)
HEAVY_VISOR_DARK = (12, 14, 20)
HEAVY_VISOR_GLOW = (255, 178, 72)
HEAVY_CAPE_SHADOW = (52, 18, 28)
HEAVY_CAPE_BASE = (98, 32, 48)
HEAVY_CAPE_LIT = (152, 54, 74)
SWORD_SHADOW = (126, 144, 168)
SWORD_LIT = (214, 230, 248)
SWORD_SPEC = (255, 255, 255)

RING_DIM = (42, 50, 66)
RING_ACTIVE = (92, 224, 245)
RING_GOLD = (245, 196, 72)
RING_DONE = (115, 245, 165)
DUST_WARM = (255, 155, 72)
DUST_COOL = (135, 195, 255)

LOAD_DURATION = 5.0
W, H = 64, 56


def shade_rgb(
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


def compute_progress(elapsed: float, duration: float) -> float:
    if elapsed <= 0.0:
        return 0.0
    if elapsed >= duration:
        return 1.0
    u = elapsed / duration
    eased = 1.0 - ((1.0 - u) ** 1.35)
    return max(0.0, min(1.0, eased))


def choisir_armure() -> str:
    """Fonction 1 : demande au joueur de choisir son armure avant le chargement."""
    if os.name == "nt":
        os.system("")

    print("=== CHOIX DE L'ARMURE ===")
    print("1 - Armure d'Éclaireur (furtive, cuir & écharpe)")
    print("2 - Armure Lourde en Métal (plaques d'acier, or & cape)")

    while True:
        choix = input("Entre 1 ou 2 : ").strip()
        if choix == "1":
            print("Armure sélectionnée : Armure d'Éclaireur")
            return "scout"
        if choix == "2":
            print("Armure sélectionnée : Armure Lourde en Métal")
            return "heavy"
        print("Entrée invalide, tape 1 ou 2.")


def render_frame(t: float, armor: str, progress: float) -> list[str]:
    buf = [[TRANSPARENT for _ in range(W)] for _ in range(H)]

    rot_speed = 1.45 if progress < 1.0 else 0.75
    yaw = t * rot_speed
    cos_y = math.cos(yaw)
    sin_y = math.sin(yaw)

    breath = math.sin(t * 2.1)
    bob = int(round(breath * 0.55))
    cx = W // 2
    cy = 9 + bob

    lx_dir, ly_dir, lz_dir = -0.58, -0.58, 0.57
    l_norm = math.sqrt(lx_dir * lx_dir + ly_dir * ly_dir + lz_dir * lz_dir)
    lx_dir, ly_dir, lz_dir = lx_dir / l_norm, ly_dir / l_norm, lz_dir / l_norm

    voxels: list[tuple[float, int, int, tuple[int, int, int]]] = []

    def add_surface_vox(
        x: float,
        y: float,
        z: float,
        nx: float,
        ny: float,
        nz: float,
        palette: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]],
        spec_color: tuple[int, int, int] | None = None,
    ):
        rx = x * cos_y + z * sin_y
        rz = -x * sin_y + z * cos_y
        rnx = nx * cos_y + nz * sin_y
        rnz = -nx * sin_y + nz * cos_y

        ndotl = rnx * lx_dir + ny * ly_dir + rnz * lz_dir
        ao = -0.18 * max(0.0, min(1.0, (y - 6.0) / 24.0))
        shade_factor = ndotl * 0.95 + ao

        col = shade_rgb(palette[1], palette[2], palette[0], shade_factor)
        if spec_color is not None and ndotl > 0.78 and rnz > 0.45:
            col = spec_color

        sx = int(round(cx + rx))
        sy = int(round(cy + y))
        if 0 <= sx < W and 0 <= sy < H:
            voxels.append((rz, sx, sy, col))

    def add_box(
        x0: float,
        y0: float,
        z0: float,
        w: float,
        h: float,
        d: float,
        palette: tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]],
        step: float = 0.65,
        spec_color: tuple[int, int, int] | None = None,
    ):
        x1, y1, z1 = x0 + w, y0 + h, z0 + d
        nx_steps = max(1, int(round(w / step)))
        ny_steps = max(1, int(round(h / step)))
        nz_steps = max(1, int(round(d / step)))

        xs = [x0 + w * i / nx_steps for i in range(nx_steps + 1)]
        ys = [y0 + h * j / ny_steps for j in range(ny_steps + 1)]
        zs = [z0 + d * k / nz_steps for k in range(nz_steps + 1)]

        for x in xs:
            for y in ys:
                add_surface_vox(x, y, z1, 0.0, 0.0, 1.0, palette, spec_color)
                add_surface_vox(x, y, z0, 0.0, 0.0, -1.0, palette, spec_color)

        for z in zs:
            for y in ys:
                add_surface_vox(x1, y, z, 1.0, 0.0, 0.0, palette, spec_color)
                add_surface_vox(x0, y, z, -1.0, 0.0, 0.0, palette, spec_color)

        for x in xs:
            for z in zs:
                add_surface_vox(x, y0, z, 0.0, -1.0, 0.0, palette, spec_color)
                add_surface_vox(x, y1, z, 0.0, 1.0, 0.0, palette, spec_color)

    hood_pal = (SCOUT_HOOD_SHADOW, SCOUT_HOOD_BASE, SCOUT_HOOD_LIT)
    leather_pal = (SCOUT_LEATHER_SHADOW, SCOUT_LEATHER_BASE, SCOUT_LEATHER_LIT)
    scarf_pal = (SCOUT_SCARF_SHADOW, SCOUT_SCARF_BASE, SCOUT_SCARF_LIT)
    dagger_pal = (DAGGER_DARK, DAGGER_LIT, DAGGER_SPEC)

    steel_pal = (HEAVY_STEEL_SHADOW, HEAVY_STEEL_BASE, HEAVY_STEEL_LIT)
    gold_pal = (HEAVY_GOLD_SHADOW, HEAVY_GOLD_BASE, HEAVY_GOLD_LIT)
    heavy_cape_pal = (HEAVY_CAPE_SHADOW, HEAVY_CAPE_BASE, HEAVY_CAPE_LIT)
    sword_pal = (SWORD_SHADOW, SWORD_LIT, SWORD_SPEC)

    if armor == "scout":
        add_box(-3.6, 0.0, -3.8, 7.2, 7.2, 7.4, hood_pal, step=0.6)
        add_box(-2.4, -2.2, -3.2, 4.8, 2.4, 5.2, hood_pal, step=0.6)
        add_box(-2.6, 4.2, 2.8, 5.2, 3.0, 1.1, leather_pal, step=0.6)
        for ex in (-1.2, 1.2):
            rx = ex * cos_y + 4.0 * sin_y
            rz = -ex * sin_y + 4.0 * cos_y
            if rz > 0.5:
                sx = int(round(cx + rx))
                sy = int(round(cy + 3.3))
                if 0 <= sx < W and 0 <= sy < H:
                    voxels.append((rz, sx, sy, SCOUT_ACCENT))

        add_box(-3.6, 7.6, -2.4, 7.2, 8.8, 4.8, leather_pal, step=0.65)
        add_box(-2.4, 8.2, 2.1, 1.0, 7.8, 0.5, hood_pal, step=0.65)
        add_box(1.4, 8.2, 2.1, 1.0, 7.8, 0.5, hood_pal, step=0.65)
        add_box(-3.8, 15.4, -2.6, 7.6, 1.5, 5.2, hood_pal, step=0.65)

        for seg in range(13):
            wave_x = math.sin(t * 3.4 - seg * 0.42) * (0.6 + seg * 0.14)
            wave_y = math.cos(t * 2.5 - seg * 0.35) * 0.35
            add_box(
                -2.6 + wave_x,
                8.2 + seg * 1.15 + wave_y,
                -3.0 - seg * 0.8,
                5.2,
                1.3,
                1.1,
                scarf_pal,
                step=0.7,
            )

        add_box(3.8, 8.8 + breath * 0.35, -1.2, 2.4, 6.2, 2.4, leather_pal, step=0.65)
        add_box(3.5, 14.2 + breath * 0.35, -0.8, 3.2, 0.9, 1.6, hood_pal, step=0.6)
        for b in range(1, 10):
            add_box(
                4.8,
                14.0 + breath * 0.35 - b * 0.85,
                b * 0.5,
                0.8,
                1.0,
                0.8,
                dagger_pal,
                step=0.55,
                spec_color=DAGGER_SPEC,
            )

        add_box(-2.9, 16.9, -1.5, 2.5, 9.2, 3.0, leather_pal, step=0.7)
        add_box(0.4, 16.9, -1.5, 2.5, 9.2, 3.0, leather_pal, step=0.7)
        add_box(-3.2, 24.5, -1.2, 3.0, 2.0, 4.2, hood_pal, step=0.7)
        add_box(0.2, 24.5, -1.2, 3.0, 2.0, 4.2, hood_pal, step=0.7)

    else:
        add_box(-4.4, 0.0, -4.4, 8.8, 9.2, 8.8, steel_pal, step=0.65, spec_color=HEAVY_STEEL_SPEC)
        add_box(-3.4, -1.1, -3.4, 6.8, 1.3, 6.8, steel_pal, step=0.65, spec_color=HEAVY_STEEL_SPEC)
        add_box(-0.8, -2.2, -4.4, 1.6, 3.6, 8.8, gold_pal, step=0.65, spec_color=HEAVY_GOLD_LIT)
        add_box(-4.6, 2.8, -4.6, 9.2, 1.1, 9.2, gold_pal, step=0.65)
        add_box(-3.2, 4.3, 4.0, 6.4, 1.7, 0.8, steel_pal, step=0.6)
        for vx in (-1.5, 0.0, 1.5):
            rx = vx * cos_y + 4.8 * sin_y
            rz = -vx * sin_y + 4.8 * cos_y
            if rz > 0.5:
                sx = int(round(cx + rx))
                sy = int(round(cy + 4.8))
                if 0 <= sx < W and 0 <= sy < H:
                    voxels.append((rz, sx, sy, HEAVY_VISOR_GLOW))

        add_box(-4.6, 9.2, -3.4, 9.2, 9.8, 6.8, steel_pal, step=0.65, spec_color=HEAVY_STEEL_SPEC)
        add_box(-0.9, 10.6, 3.0, 1.8, 6.8, 0.7, gold_pal, step=0.6)
        add_box(-4.8, 17.8, -3.6, 9.6, 1.5, 7.2, gold_pal, step=0.65)

        for side_x, sign in ((-7.8, -1.0), (4.0, 1.0)):
            add_box(
                side_x,
                8.8 + breath * 0.25,
                -3.2,
                3.8,
                3.2,
                6.4,
                steel_pal,
                step=0.65,
                spec_color=HEAVY_STEEL_SPEC,
            )
            add_box(
                side_x + (0.3 if sign > 0 else -0.3),
                11.4 + breath * 0.25,
                -2.9,
                3.5,
                2.4,
                5.8,
                steel_pal,
                step=0.65,
            )
            add_box(
                side_x - 0.1,
                8.5 + breath * 0.25,
                -3.3,
                4.0,
                0.9,
                6.6,
                gold_pal,
                step=0.65,
            )

        for seg in range(13):
            fold = math.sin(t * 2.2 - seg * 0.35) * (0.4 + seg * 0.06)
            add_box(
                -4.0 + fold * 0.3,
                9.8 + seg * 1.25,
                -3.9 - seg * 0.4,
                8.0,
                1.4,
                1.0,
                heavy_cape_pal,
                step=0.7,
            )

        sw_y = 14.5 + breath * 0.35
        add_box(5.4, sw_y - 0.9, 0.2, 4.0, 1.1, 1.6, gold_pal, step=0.6)
        add_box(6.9, sw_y + 0.2, 0.5, 1.0, 2.6, 1.0, gold_pal, step=0.6)
        for b in range(1, 14):
            add_box(
                7.1,
                sw_y - 0.9 - b * 0.9,
                0.8,
                1.2,
                1.0,
                0.8,
                sword_pal,
                step=0.55,
                spec_color=SWORD_SPEC,
            )

        add_box(-3.8, 19.3, -2.2, 3.2, 9.2, 4.4, steel_pal, step=0.7, spec_color=HEAVY_STEEL_SPEC)
        add_box(0.6, 19.3, -2.2, 3.2, 9.2, 4.4, steel_pal, step=0.7, spec_color=HEAVY_STEEL_SPEC)
        add_box(-4.1, 26.8, -1.8, 3.7, 2.2, 5.2, gold_pal, step=0.7)
        add_box(0.4, 26.8, -1.8, 3.7, 2.2, 5.2, gold_pal, step=0.7)

    voxels.sort(key=lambda item: item[0])
    for _, sx, sy, col in voxels:
        buf[sy][sx] = col

    ring_cy = 43.5
    rx_outer = 16.5
    ry_outer = 3.8
    rx_inner = 12.6
    ry_inner = 2.7

    active_color = RING_DONE if progress >= 1.0 else (RING_GOLD if armor == "heavy" else RING_ACTIVE)

    for y in range(39, 49):
        for x in range(cx - 19, cx + 20):
            if not (0 <= x < W and 0 <= y < H):
                continue
            d_out = ((x - cx) / rx_outer) ** 2 + ((y - ring_cy) / ry_outer) ** 2
            d_in = ((x - cx) / rx_inner) ** 2 + ((y - ring_cy) / ry_inner) ** 2

            if d_out <= 1.0 and d_in >= 1.0:
                ang = (math.atan2(y - ring_cy, x - cx) + math.pi / 2.0) % (2.0 * math.pi)
                frac = ang / (2.0 * math.pi)
                if frac <= progress:
                    buf[y][x] = active_color
                elif buf[y][x] is None:
                    buf[y][x] = RING_DIM

    ambient_amp = 1.0 if progress < 1.0 else 0.35
    for idx in range(9):
        phase = (t * 0.45 + idx * 0.33) % 1.0
        px_x = int(10 + ((idx * 11) % (W - 20)) + math.sin(t * 2.2 + idx * 1.4) * 2.0)
        px_y = int((H - 5) - phase * (H - 10))
        if (
            math.sin(phase * math.pi) > 0.45
            and 0 <= px_x < W
            and 0 <= px_y < H
            and buf[px_y][px_x] is None
        ):
            col = DUST_COOL if armor == "scout" else DUST_WARM
            buf[px_y][px_x] = shade_rgb(col, (255, 255, 255), (40, 45, 55), 0.3 * ambient_amp)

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


def run_loading(armor: str, duration: float = LOAD_DURATION, fps: int = 24) -> None:
    """Fonction 2 : lance l'écran de chargement pendant `duration` secondes et s'arrête à 100 %."""
    if os.name == "nt":
        os.system("")

    sys.stdout.write("\x1b[?25l\x1b[2J")
    sys.stdout.flush()

    label = "Armure d'Éclaireur" if armor == "scout" else "Armure Lourde en Métal"
    frame_time = 1.0 / fps
    t0 = time.perf_counter()

    while True:
        now = time.perf_counter() - t0
        done = now >= duration
        progress = 1.0 if done else compute_progress(now, duration)
        pct = 100 if done else min(99, int(progress * 100))

        frame = render_frame(now, armor, progress)
        cols = shutil.get_terminal_size((80, 32)).columns
        pad = " " * max(0, (cols - W) // 2)

        if done:
            status = f"Chargement terminé (100%) — {label}"
            status_color = "115;245;165"
        else:
            status = f"Chargement en cours... {pct:02d}% — {label}"
            status_color = "170;184;205"

        out = "\x1b[H" + "\n".join(pad + row for row in frame)
        out += f"\n{pad}\x1b[38;2;{status_color}m{status}\x1b[0m"
        sys.stdout.write(out)
        sys.stdout.flush()

        if done:
            time.sleep(0.35)
            break

        spent = time.perf_counter() - t0 - now
        delay = frame_time - (spent % frame_time)
        if delay > 0:
            time.sleep(delay)

    sys.stdout.write("\x1b[?25h\x1b[0m\n")
    sys.stdout.flush()


def main():
    parser = argparse.ArgumentParser(
        description="Écran de chargement pixel art avec choix d'armure."
    )
    parser.add_argument(
        "--armor",
        choices=["scout", "heavy"],
        help="Choisir l'armure : 'scout' ou 'heavy'",
    )
    parser.add_argument(
        "--duration",
        type=float,
        default=LOAD_DURATION,
        help="Durée du chargement en secondes (défaut : 5.0)",
    )
    args = parser.parse_args()

    selected = args.armor if args.armor else choisir_armure()
    run_loading(selected, duration=max(0.5, args.duration), fps=24)


if __name__ == "__main__":
    main()