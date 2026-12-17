"""Original background art for the template, generated procedurally (no external images)."""
import math, random
import cairocffi as cairo

W, H = 2400, 1350

def surface():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); return s, c

def ridge(c, base, amp, seed, color, alpha):
    rnd = random.Random(seed)
    ph = [rnd.random() * 6.28 for _ in range(4)]
    fr = [0.0016, 0.0041, 0.0093, 0.021]
    am = [1.0, 0.45, 0.18, 0.06]
    c.move_to(0, H)
    for x in range(0, W + 8, 8):
        y = base - amp * sum(a * (0.5 + 0.5 * math.sin(x * f + p)) for a, f, p in zip(am, fr, ph))
        c.line_to(x, y)
    c.line_to(W, H); c.close_path()
    c.set_source_rgba(*color, alpha); c.fill()

def cover(path):
    s, c = surface()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.965, 0.968, 0.975); g.add_color_stop_rgb(0.62, 1, 1, 1); g.add_color_stop_rgb(1, 0.97, 0.97, 0.97)
    c.set_source(g); c.paint()
    # distant layered ridges, light to darker gray (original procedural landscape)
    for i, (base, amp, col, a) in enumerate([(940, 210, (0.86, 0.87, 0.89), 0.75), (1010, 170, (0.80, 0.81, 0.83), 0.7),
                                             (1090, 150, (0.72, 0.73, 0.75), 0.55), (1175, 120, (0.64, 0.65, 0.67), 0.45)]):
        ridge(c, base, amp, 11 + i * 7, col, a)
    # mist band
    m = cairo.LinearGradient(0, 1040, 0, H)
    m.add_color_stop_rgba(0, 1, 1, 1, 0); m.add_color_stop_rgba(0.5, 1, 1, 1, 0.85); m.add_color_stop_rgba(1, 1, 1, 1, 1)
    c.set_source(m); c.rectangle(0, 1040, W, H - 1040); c.fill()
    # a single small red sun mark: the one accent
    c.set_source_rgb(0.78, 0.0, 0.043); c.arc(W * 0.5, 830, 16, 0, 2 * math.pi); c.fill()
    s.write_to_png(path)

def divider(path):
    s, c = surface()
    g = cairo.RadialGradient(W * 0.78, H * 0.45, 50, W * 0.78, H * 0.45, W * 0.75)
    g.add_color_stop_rgb(0, 0.95, 0.95, 0.96); g.add_color_stop_rgb(1, 1, 1, 1)
    c.set_source(g); c.paint()
    cx, cy = W * 0.80, H * 0.50
    for i in range(14):  # concentric soft rings on the right
        r = 120 + i * 62
        c.set_source_rgba(0.55, 0.56, 0.58, 0.16 - i * 0.008); c.set_line_width(2.2)
        c.arc(cx, cy, r, 0, 2 * math.pi); c.stroke()
    c.set_source_rgb(0.78, 0.0, 0.043); c.arc(cx + 120 * math.cos(-0.6), cy + 120 * math.sin(-0.6), 9, 0, 2 * math.pi); c.fill()
    s.write_to_png(path)

def divider_tech(path):
    s, c = surface()
    c.set_source_rgb(1, 1, 1); c.paint()
    g = cairo.RadialGradient(W * 0.74, H * 0.5, 40, W * 0.74, H * 0.5, 900)
    g.add_color_stop_rgba(0, 0.93, 0.93, 0.95, 1); g.add_color_stop_rgba(1, 1, 1, 1, 1)
    c.set_source(g); c.paint()
    cx, cy, R = W * 0.74, H * 0.5, 470
    rnd = random.Random(5)
    pts = []
    n = 900  # dotted sphere (Fibonacci lattice)
    for k in range(n):
        y = 1 - 2 * (k + 0.5) / n; r = math.sqrt(1 - y * y); th = k * math.pi * (3 - math.sqrt(5))
        x, z = r * math.cos(th), r * math.sin(th)
        if z < -0.15:
            continue
        px, py = cx + R * x, cy + R * y
        shade = 0.45 + 0.4 * (1 - z)
        c.set_source_rgba(shade * 0.75, shade * 0.76, shade * 0.79, 0.35 + 0.45 * z)
        c.arc(px, py, 2.2 + 2.2 * z, 0, 2 * math.pi); c.fill()
        pts.append((px, py, z))
    front = [p for p in pts if p[2] > 0.6]
    sel = rnd.sample(front, 7)
    c.set_line_width(1.6); c.set_source_rgba(0.78, 0.0, 0.043, 0.45)
    for a, b in zip(sel, sel[1:]):
        c.move_to(a[0], a[1]); c.line_to(b[0], b[1]); c.stroke()
    for p in sel:
        c.set_source_rgb(0.78, 0.0, 0.043); c.arc(p[0], p[1], 7, 0, 2 * math.pi); c.fill()
    s.write_to_png(path)

if __name__ == "__main__":
    cover("cover.png"); divider("divider.png"); divider_tech("divider_tech.png")
