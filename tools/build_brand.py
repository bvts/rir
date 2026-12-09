"""Rebuild original RiR vector geometry; Python standard library only."""
from pathlib import Path
import math
import shutil

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'branding' / 'logo'
ASSETS = ROOT / 'docs' / 'assets'
INK, BLUE, PAPER = '#14233E', '#2464E8', '#F9FAFD'


def point(angle, radius):
    angle = math.radians(angle)
    return 128 + radius * math.cos(angle), 128 + radius * math.sin(angle)


def coords(p):
    return f'{p[0]:.3f},{p[1]:.3f}'


def gear_piece(start, end):
    # Six broad teeth; intentionally different from the official Rust silhouette.
    angles = [start, end]
    for center in range(-450, 751, 60):
        angles.extend(a for a in (center - 19, center - 11, center + 11, center + 19)
                      if start < a < end)
    angles = sorted(set(angles))
    def radius(a):
        distance = abs((a + 90 + 30) % 60 - 30)
        return 113 if distance <= 11.01 else 96
    outer = ' L '.join(coords(point(a, radius(a))) for a in angles)
    inner_end = coords(point(end, 76))
    inner_start = coords(point(start, 76))
    large = int(end - start > 180)
    return f'M {outer} L {inner_end} A 76 76 0 {large} 0 {inner_start} Z'


def symbol(main, accent):
    ring = f'<path d="{gear_piece(3, 297)}" fill="{main}"/>'
    segment = f'<path d="{gear_piece(303, 357)}" fill="{accent}" transform="translate(5 -6)"/>'
    # Open, angular R with an asymmetrical stem and independently drawn counter.
    r = ('M 91 91 H 143 L 165 111 V 131 L 145 148 L 169 177 H 141 '
         'L 117 148 H 111 L 106 177 H 82 L 94 111 H 111 L 108 131 H 136 '
         'L 143 125 V 116 L 136 111 H 109 Z')
    return ring + segment + f'<path d="{r}" fill="{main}"/>'


def letters(color):
    # Custom outline letters R i R. No installed font required to render the wordmark.
    r = ('M 0 0 H 35 C 54 0 65 10 65 27 C 65 40 58 48 47 51 '
         'L 70 80 H 47 L 27 54 H 19 V 80 H 0 Z '
         'M 19 17 V 37 H 34 C 42 37 46 34 46 27 C 46 20 42 17 34 17 Z')
    return (f'<g fill="{color}" fill-rule="evenodd"><path d="{r}"/>'
            '<path d="M 82 24 H 100 V 80 H 82 Z M 82 0 H 100 V 17 H 82 Z"/>'
            f'<path d="{r}" transform="translate(116 0)"/></g>')


def svg(viewbox, body, title, description='Original RiR Rewrite Gear identity.'):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}" role="img" '
            f'aria-labelledby="title desc"><title id="title">{title}</title>'
            f'<desc id="desc">{description}</desc>{body}</svg>\n')


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    ASSETS.mkdir(parents=True, exist_ok=True)
    variants = {'light': (INK, BLUE, PAPER), 'dark': (PAPER, '#6F9EFF', INK),
                'mono': (INK, INK, PAPER), 'mono-white': ('#FFFFFF', '#FFFFFF', INK)}
    for name, (main_color, accent, backdrop) in variants.items():
        mark = symbol(main_color, accent)
        (OUT / f'rir-symbol-{name}.svg').write_text(svg('0 0 256 256', mark, 'RiR symbol'), encoding='utf-8')
        wordmark = (f'<g transform="translate(2 2) scale(.46)">{mark}</g>'
                    f'<g transform="translate(137 22) scale(1.05)">{letters(main_color)}</g>')
        (OUT / f'rir-wordmark-{name}.svg').write_text(svg('0 0 350 124', wordmark, 'RiR', 'RiR wordmark. Spelled uppercase R, lowercase i, uppercase R.'), encoding='utf-8')
        icon = (f'<rect width="256" height="256" rx="48" fill="{backdrop}"/>'
                f'<g transform="translate(21 21) scale(.835)">{mark}</g>')
        (OUT / f'rir-app-icon-{name}.svg').write_text(svg('0 0 256 256', icon, 'RiR app icon'), encoding='utf-8')
    for name in ('rir-wordmark-light.svg', 'rir-symbol-light.svg', 'rir-app-icon-light.svg'):
        shutil.copyfile(OUT / name, ASSETS / name)
    social = (f'<rect width="1200" height="630" fill="{PAPER}"/>'
              f'<path d="M 80 520 H 1120" stroke="#DDE4F0"/>'
              f'<g transform="translate(74 55) scale(.4)">{symbol(INK, BLUE)}</g>'
              f'<g transform="translate(200 80) scale(.72)">{letters(INK)}</g>'
              f'<g font-family="Segoe UI,Arial,sans-serif" fill="{INK}">'
              '<text x="80" y="292" font-size="76" letter-spacing="-3">New foundations.</text>'
              '<text x="80" y="382" font-size="76" letter-spacing="-3" fill="#5E6C83">Same intent.</text>'
              '<text x="83" y="470" font-size="23" fill="#5E6C83">A developer skill for careful Rust rewrites.</text>'
              '<text x="83" y="565" font-size="18" fill="#2464E8">github.com/bvts/rir</text></g>')
    (ASSETS / 'social.svg').write_text(svg('0 0 1200 630', social, 'RiR — New foundations. Same intent.'), encoding='utf-8')
    # A vector proof sheet places the approved identity in each treatment and at small sizes.
    board = f'<rect width="1200" height="800" fill="{PAPER}"/>'
    board += '<g font-family="Segoe UI,Arial,sans-serif" fill="#14233E"><text x="60" y="70" font-size="28">RiR / Rewrite Gear</text><text x="60" y="105" font-size="15" fill="#5E6C83">Selected direction A · Original vector refinement</text></g>'
    for index, name in enumerate(('light', 'dark', 'mono')):
        color, accent, bg = variants[name]
        x = 60 + index * 380
        board += f'<rect x="{x}" y="155" width="320" height="430" rx="18" fill="{bg}" stroke="#DDE4F0"/>'
        board += f'<g transform="translate({x+32} 185)">{symbol(color, accent)}</g>'
        board += f'<g transform="translate({x+68} 469) scale(1)">{letters(color)}</g>'
        board += f'<text x="{x}" y="623" font-size="16" font-family="Segoe UI,Arial,sans-serif" fill="{INK}">{name.capitalize()}</text>'
    for index, size in enumerate((16, 24, 32, 48, 64)):
        x = 60 + index * 100
        board += f'<g transform="translate({x} 680) scale({size/256})">{symbol(INK, BLUE)}</g>'
        board += f'<text x="{x}" y="773" font-size="12" font-family="Segoe UI,Arial,sans-serif" fill="#5E6C83">{size}px</text>'
    (OUT / 'rir-identity-proof.svg').write_text(svg('0 0 1200 800', board, 'RiR identity proof'), encoding='utf-8')
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
