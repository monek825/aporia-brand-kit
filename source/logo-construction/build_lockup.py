# Outlined lockup: mark + "aporia project" in Plus Jakarta Sans 600, tracking -0.04em, gap 1.5 stems (0.17em).
import sys, re, io
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import uharfbuzz as hb
font_path, mark_svg, out = sys.argv[1:4]
f = TTFont(font_path); inst = instantiateVariableFont(f, {"wght": 600})
buf = io.BytesIO(); inst.save(buf); data = buf.getvalue()
upm = inst["head"].unitsPerEm; gs = inst.getGlyphSet()
hbf = hb.Font(hb.Face(data)); b = hb.Buffer(); b.add_str("aporia project"); b.guess_segment_properties(); hb.shape(hbf, b)
EM = 100.0; s = EM / upm; track = -0.04 * EM
GAP = 0.17 * EM; MH = 0.8 * EM
ps = re.findall(r'd="([^"]+)"', open(mark_svg).read())
mw = MH * 320 / 240
x = mw + GAP; d = []
for info, pos in zip(b.glyph_infos, b.glyph_positions):
    name = inst.getGlyphOrder()[info.codepoint]
    pen = SVGPathPen(gs)
    gs[name].draw(TransformPen(pen, (s, 0, 0, -s, x + pos.x_offset * s, 0)))
    d.append(pen.getCommands())
    x += pos.x_advance * s + track
x -= track
asc = inst["OS/2"].sTypoAscender * s; desc = -inst["OS/2"].sTypoDescender * s
top = -max(MH, inst["OS/2"].sCapHeight * s if hasattr(inst["OS/2"], "sCapHeight") else MH) - 2
bot = desc
H = bot - top
mk = MH / 240
svg = lambda fill: (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {top:.2f} {x:.2f} {H:.2f}" fill="{fill}">'
  f'<g transform="translate(0 {-MH:.2f}) scale({mk:.5f})"><path d="{ps[0]}"/><path d="{ps[1]}"/></g>'
  f'<path d="{" ".join(d)}"/></svg>\n')
open(out + '-graphite.svg', 'w').write(svg('#1F1E1C')); open(out + '-paper.svg', 'w').write(svg('#F7F7F4'))
print("width", round(x, 2), "height", round(H, 2), "upm", upm)
