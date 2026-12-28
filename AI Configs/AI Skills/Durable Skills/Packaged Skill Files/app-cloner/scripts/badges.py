"""Generate a standalone external clone badge SVG from a trusted PNG; no OS changes."""
import argparse
import base64
from pathlib import Path
import struct

PALETTE = ('#2563EB', '#059669', '#7C3AED', '#D97706',
           '#E11D48', '#0891B2', '#C026D3', '#4F46E5')
MAX_PNG_BYTES = 16 * 1024 * 1024


def badge_spec(number, size):
    if type(number) is not int or not 2 <= number <= 999:
        raise ValueError('clone number must be an integer from 2 to 999')
    if type(size) is not int or not 16 <= size <= 1024:
        raise ValueError('size must be an integer from 16 to 1024')
    diameter = size * (0.64 if size <= 32 else 0.52)
    ring = max(0.7, size * 0.025)
    center = size - diameter / 2 - ring
    label = str(number)
    font_size = diameter * (0.65 if len(label) == 1 else 0.52 if len(label) == 2 else 0.38)
    return dict(color=PALETTE[(number - 2) % len(PALETTE)], label=label,
                diameter=diameter, center=center, ring=ring, font_size=font_size)


def render_svg(png, number, size):
    g = badge_spec(number, size)
    # Accept only bounded trusted PNG input; do not parse arbitrary markup/URLs.
    if (not isinstance(png, bytes) or not 33 <= len(png) <= MAX_PNG_BYTES
            or png[:16] != b'\x89PNG\r\n\x1a\n\x00\x00\x00\x0dIHDR'):
        raise ValueError('expected a trusted bounded PNG')
    w, h = struct.unpack('>II', png[16:24])
    if not 1 <= w <= 4096 or not 1 <= h <= 4096:
        raise ValueError('PNG dimensions out of range')
    encoded = base64.b64encode(png).decode('ascii')
    c, d, ring, font = (g[k] for k in ('center', 'diameter', 'ring', 'font_size'))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{size}" height="{size}" viewBox="0 0 {size} {size}" role="img" '
            f'aria-label="Clone {number}">\n'
            f'<image width="{size}" height="{size}" preserveAspectRatio="xMidYMid meet" '
            f'xlink:href="data:image/png;base64,{encoded}"/>\n'
            f'<circle cx="{c:.3f}" cy="{c:.3f}" r="{d/2:.3f}" fill="{g["color"]}" '
            f'stroke="#FFFFFF" stroke-width="{ring:.3f}"/>\n'
            f'<text x="{c:.3f}" y="{c+font*.34:.3f}" text-anchor="middle" font-family="sans-serif" '
            f'font-size="{font:.3f}" font-weight="bold" fill="#FFFFFF" stroke="#202020" '
            f'stroke-width="{max(.35,font*.065):.3f}" stroke-linejoin="round" '
            f'paint-order="stroke fill">{g["label"]}</text>\n</svg>\n')


def write_svg(source, output, number, size):
    source, output = Path(source), Path(output)
    if output.suffix.lower() != '.svg' or source.resolve() == output.resolve():
        raise ValueError('choose a distinct fresh .svg destination')
    if source.stat().st_size > MAX_PNG_BYTES:
        raise ValueError('PNG too large')
    with source.open('rb') as inp:
        svg = render_svg(inp.read(MAX_PNG_BYTES + 1), number, size)
    with output.open('x', encoding='utf-8', newline='\n') as out:
        out.write(svg)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('number', type=int)
    parser.add_argument('size', type=int)
    args = parser.parse_args()
    write_svg(args.source, args.output, args.number, args.size)
