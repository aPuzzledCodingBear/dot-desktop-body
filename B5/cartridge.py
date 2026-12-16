"""CAD section of optional cartridge, referenced to the base axis and bottom face."""
from model import *
# check insert in the actual surrounding assembly
from itertools import combinations
static=[objects[n] for n in ('Y_plinth','Y_turntable','Y_annulus','Y_6816')]
insert=cq.importers.importStep('Cartridge.step').solids().vals()
for a,b in combinations(insert+static,2):
    assert a.intersect(b).Volume()<.01
# Check straight withdrawal with moving side unplugged. Ring pocket opens downwards.
for k in range(0,101,2):
    for a in insert:
        for b in static:
            assert a.translate((0,0,-k)).intersect(b).Volume()<.01
# Trace actual sections by intersecting each solid with the XZ plane.
def section(s,color):
    sec=cq.Workplane('XZ').newObject([s]).section()
    result=''
    for w in sec.wires().vals():
        p=w.sample(.025)[0]
        points=' '.join(f'{v.x:.4f},{-v.z:.4f}' for v in p)
        result+=f'<polygon points="{points}" fill="{color}" stroke="#252b36" stroke-width=".2"/>'
    return result
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1440" height="1030" viewBox="0 0 1440 1030"><rect width="1440" height="1030" fill="#faf6ee"/><g font-family="Arial,sans-serif" fill="#23252a"><text x="44" y="65" font-size="38">B5   /   Optional axial cartridge</text><text x="45" y="107" font-size="22">Nominal section through drive tab and key   •   mm   •   Replace the plain guide before installation</text>']
svg+=['<defs><clipPath id="detail"><rect x="35" y="145" width="780" height="755"/></clipPath></defs><g clip-path="url(#detail)"><g transform="translate(428 862) scale(6)">']
for s in static:svg.append(section(s,'#d6d0c6'))
for s,c in zip(insert,['#58a9a0','#31686f','#ed773b','#e5b663','#ae6c48']):svg.append(section(s,c))
svg+=['<path d="M 0 -122 V 10" stroke="#675945" stroke-dasharray="2,1" stroke-width=".25"/></g></g>']
for i,(label,detail) in enumerate([
('01   Hollow gear   /   ID 44','Drive pocket opens toward bottom'),
('02   Rotor dog   /   4 wide','Compliant coupling still to be sized'),
('03   Capsule   /   Ø16 × 37','Solid proxy. No assumed through bore'),
('04   Fixed lower clamp','Independent of the bearing load'),
('05   Anti-rotation key','Pull after disconnecting both ends'),
('06   Service flange   /   Ø80','Ø60 floor port. Withdraw downwards')]):
    svg.append(f'<text x="850" y="{190+120*i}" font-size="26">{label}</text><text x="850" y="{230+120*i}" font-size="20" fill="#59636a">{detail}</text>')
svg+=['<text x="42" y="976" font-size="23" fill="#ae4423">ALTERNATIVE ONLY    /    Leads, axial retention and electrical compatibility are unverified.</text></g></svg>']
Path('images/cartridge.svg').write_text(chr(10).join(svg))
print('5 cartridge parts checked against each other and four support solids. 51 withdrawal positions passed.')

