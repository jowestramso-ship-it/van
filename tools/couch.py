import math
SC=8.0; X0=70; FLY=640
xx=lambda d:X0+SC*d; yy=lambda h:FLY-SC*h
W=xx(38)+40; H=FLY+50
o=[]; a=o.append
a(f'<svg viewBox="0 0 {W:.0f} {H}" role="img" style="max-width:820px"><title>Driver side bed and couch, side section</title>')
a('<defs><marker id="arc" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M2 1L8 5L2 9" fill="none" stroke="context-stroke" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></marker></defs>')
a(f'<text class="ts" x="40" y="21" style="font-size:13px">Looking from the rear</text>')
# grid
for h in range(0,77,10):
    a(f'<line x1="{xx(0)-6}" y1="{yy(h)}" x2="{xx(38)}" y2="{yy(h)}" stroke="#3F3E3A" stroke-opacity="0.25" stroke-dasharray="3 3"/><text x="{xx(0)-10}" y="{yy(h)+4}" text-anchor="end" style="font-size:10px;font-weight:700;fill:#8A4B0F">{h}↑</text>')
for d in range(0,39,5):
    a(f'<line x1="{xx(d)}" y1="{yy(0)}" x2="{xx(d)}" y2="{yy(76)}" stroke="#3F3E3A" stroke-opacity="0.25" stroke-dasharray="3 3"/><text x="{xx(d)}" y="{yy(0)+16}" text-anchor="middle" style="font-size:10px;font-weight:700;fill:#185FA5">{d}→</text>')
a(f'<text class="ts" x="{xx(19)}" y="{yy(0)+32}" text-anchor="middle" style="font-size:11px">inches into the van from the body</text>')
# outside
a(f'<rect x="{xx(-6)}" y="{yy(76)}" width="{SC*6}" height="{SC*76}" fill="#D3E4F2" fill-opacity="0.6"/><text class="ts" x="{xx(-3)}" y="{yy(35)}" text-anchor="middle" style="font-size:11px">outside</text>')
# floor, ceiling
a(f'<line x1="{xx(-6)}" y1="{yy(0)}" x2="{xx(38)}" y2="{yy(0)}" stroke="#5F5E5A" stroke-width="2"/>')
a(f'<line x1="{xx(0)}" y1="{yy(75.5)}" x2="{xx(38)}" y2="{yy(75.5)}" stroke="#5F5E5A" stroke-width="1.5" stroke-dasharray="6 3"/><text class="ts" x="{xx(38)}" y="{yy(75.5)-4}" text-anchor="end" style="font-size:10px">ceiling 75 1/2 (bare), 74 1/16 with the covering</text>')
a(f'<rect x="{xx(0):.1f}" y="{yy(76):.1f}" width="{SC*38:.1f}" height="{SC*0.1875:.1f}" fill="#D9C7A5" stroke="#8A6B4D" stroke-width="0.6"/><rect x="{xx(0):.1f}" y="{yy(75.8125):.1f}" width="{SC*38:.1f}" height="{SC*0.75:.1f}" fill="#9A6B3A" fill-opacity="0.85" stroke="#5A3A00" stroke-width="0.6"/>')
# body
a(f'<line x1="{xx(0)}" y1="{yy(0)}" x2="{xx(0)}" y2="{yy(76)}" stroke="#2C2C2A" stroke-width="3"/><text class="th" x="{xx(0)+3}" y="{yy(76)-8}" style="font-size:11px">body (0)</text>')
# steel profile
prof=[(3.75,0),(3.75,23.25),(1.5,23.25),(1.5,29.5),(0.125,29.5),(0.125,31),(0,31),(0,56.5),(0.125,56.5),(0.125,58),(3.4,58),(3.4,76)]
a('<polyline points="'+' '.join(f'{xx(d):.1f},{yy(h):.1f}' for d,h in prof)+'" fill="none" stroke="#B5502F" stroke-width="3" stroke-linejoin="round"/>')
# finished wall face
a(f'<line x1="{xx(CN_FACE)}" y1="{yy(0)}" x2="{xx(CN_FACE)}" y2="{yy(76)}" stroke="#7A4A1E" stroke-width="1.6" stroke-dasharray="6 3"/><text class="ts" x="{xx(CN_FACE)+3}" y="{yy(70)}" style="font-size:10px;fill:#7A4A1E">wall covering, 4 7/8 off the body</text>')
# the nook behind the couch: an opening in the covering from 29 5/8 (1/8 in over the lower band) to S6's bottom edge (55 1/2), over the pans (the steel profile is 0 to 1/8 in off the body from 31 to 56 1/2)
a(f'<rect x="{xx(0):.1f}" y="{yy(CN_OZ1):.1f}" width="{SC*CN_FACE:.1f}" height="{SC*(CN_OZ1-CN_OZ0):.1f}" fill="#F6EBD4" fill-opacity="0.95" stroke="#534AB7" stroke-width="1.6" stroke-dasharray="6 3"/>')
a(f'<text class="th" x="{xx(2.25):.1f}" y="{yy(CN_OZ1)+13:.1f}" text-anchor="middle" style="font-size:10px;fill:#3C3489;paint-order:stroke;stroke:#fff;stroke-width:3px">nook</text><text class="ts" x="{xx(2.25):.1f}" y="{yy(CN_OZ1)+25:.1f}" text-anchor="middle" style="font-size:9px;fill:#3C3489;paint-order:stroke;stroke:#fff;stroke-width:3px">{fr16(CN_OZ0)} to {fr16(CN_OZ1)} up</text>')
a(f'<rect x="{xx(CN_RIB):.1f}" y="{yy(CN_OZ1):.1f}" width="{SC*CN_LINE:.1f}" height="{SC*(CN_OZ1-CN_FLOOR):.1f}" fill="#E3C48A" stroke="#3E230B" stroke-width="0.8"/>')
# bed: couch by day (the hanging leaf, user 2026-11-29). Deck 19 3/4 to 20 1/2 on a base (as built, user, 2026-12-11), the 19 1/2 in leaf hanging from the underside of its front edge (stops 1/4 in off the floor), seat cushion on the deck 21 to 26
fx=CN_FACE; front=fx+26; ST=SEAT_T
a(f'<rect x="{xx(fx):.1f}" y="{yy(DECK_T):.1f}" width="{SC*26:.1f}" height="{SC*0.75:.1f}" fill="#8A6B4D" stroke="#3E230B"/>')
a(f'<rect x="{xx(front-0.75):.1f}" y="{yy(DECK_U):.1f}" width="{SC*0.75:.1f}" height="{SC*1.5:.1f}" fill="#8A6B4D" stroke="#3E230B"/>')
a(f'<rect x="{xx(front):.1f}" y="{yy(DECK_U):.1f}" width="{SC*0.75:.1f}" height="{SC*(DECK_U-.25):.1f}" fill="#B07A2A" fill-opacity="0.85" stroke="#5A3A00"/>')
a(f'<rect x="{xx(front+.19):.1f}" y="{yy(3.25+12.625):.1f}" width="{SC*0.375:.1f}" height="{SC*12.625:.1f}" fill="#2C2C2A" fill-opacity="0.8"/>')
a(f'<circle cx="{xx(front):.1f}" cy="{yy(DECK_U):.1f}" r="3.2" fill="#2C2C2A"/>')
a(f'<text class="ts" x="{xx(front)+10:.1f}" y="{yy(17):.1f}" style="font-size:10px;fill:#5A3A00">leaf, hanging</text><text class="ts" x="{xx(front)+10:.1f}" y="{yy(17)+12:.1f}" style="font-size:10px;fill:#5A3A00">(hinged under</text><text class="ts" x="{xx(front)+10:.1f}" y="{yy(17)+24:.1f}" style="font-size:10px;fill:#5A3A00">the deck edge)</text>')
a(f'<text class="ts" x="{xx(front)+8:.1f}" y="{yy(DECK_U+2.2)+3:.1f}" style="font-size:10px;fill:#444441">front rail, 1 1/2 in behind the front edge (west of the cabinet only)</text>')
a(f'<rect x="{xx(fx):.1f}" y="{yy(ST):.1f}" width="{SC*26:.1f}" height="{SC*CUSH:.1f}" fill="#534AB7" fill-opacity="0.18" stroke="#534AB7" stroke-width="1.6"/>')
a(f'<text class="th" x="{xx(fx+13):.1f}" y="{yy((PLAT+SEAT_T)/2)+4}" text-anchor="middle" style="font-size:11px;fill:#534AB7">Seat cushion {CUSH} in, top at {fr8(SEAT_T)}</text>')
a(f'<text class="ts" x="{xx(fx+13):.1f}" y="{yy(6)}" text-anchor="middle" style="font-size:10px">space under the deck,</text><text class="ts" x="{xx(fx+13):.1f}" y="{yy(6)+12}" text-anchor="middle" style="font-size:10px">behind the leaf, {fr8(DECK_U)} in tall</text>')
# back cushion, 12 degrees
th=math.radians(CN_TILT); t=CUSH/math.cos(th)
rb=(fx+CN_SETOUT,ST); fb=(rb[0]+t,ST)
top=ST+20
rt=(rb[0]-(top-ST)*math.tan(th),top); ft=(fb[0]-(top-ST)*math.tan(th),top)
a('<polygon points="'+' '.join(f'{xx(d):.1f},{yy(h):.1f}' for d,h in (rb,fb,ft,rt))+'" fill="#F2B84B" fill-opacity="0.65" stroke="#8A5A00" stroke-width="2"/>')
a(f'<text class="th" x="{xx(fb[0]+0.6):.1f}" y="{yy(ST+13)}" style="font-size:11px;fill:#5A3A00">Back cushion</text><text class="ts" x="{xx(fb[0]+0.6):.1f}" y="{yy(ST+13)+13}" style="font-size:10px;fill:#5A3A00">{CUSH} thick, {fr8(LEAF_D)} tall,</text><text class="ts" x="{xx(fb[0]+0.6):.1f}" y="{yy(ST+13)+25}" style="font-size:10px;fill:#5A3A00">leaning back 12 degrees</text>')
# seat depth dimension
a(f'<line x1="{xx(fb[0]):.1f}" y1="{yy(ST+2.3)}" x2="{xx(front):.1f}" y2="{yy(ST+2.3)}" stroke="#A32D2D" stroke-width="1.6" marker-start="url(#arc)" marker-end="url(#arc)"/><text class="th" x="{xx((fb[0]+front)/2):.1f}" y="{yy(ST+2.3)-5}" text-anchor="middle" style="font-size:11px;fill:#A32D2D">seat about {SEAT_DEPTH:.0f} in deep</text>')
# bed depth dimension
a(f'<line x1="{xx(fx):.1f}" y1="{yy(ST+5.2)}" x2="{xx(front):.1f}" y2="{yy(ST+5.2)}" stroke="#534AB7" stroke-width="1.4" marker-start="url(#arc)" marker-end="url(#arc)"/>')
a(f'<text class="ts" x="{xx(fx+12.5):.1f}" y="{yy(ST+5.2)-4}" text-anchor="middle" style="font-size:10px;fill:#534AB7">bed 26 deep from the planks</text>')
# wheel well + battery (if the 7 in is measured from the wall steel), dashed, at this section
a(f'<rect x="{xx(3.75):.1f}" y="{yy(7.5):.1f}" width="{SC*7:.1f}" height="{SC*7.5:.1f}" fill="#D8B79A" fill-opacity="0.8" stroke="#8A6B4D" stroke-dasharray="4 3"/>')
a(f'<rect x="{xx(10.75):.1f}" y="{yy(9.5):.1f}" width="{SC*10:.1f}" height="{SC*9.5:.1f}" fill="#F2B84B" fill-opacity="0.5" stroke="#8A5A00" stroke-dasharray="4 3"/>')
a(f'<text class="ts" x="{xx(10.75)+SC*5:.1f}" y="{yy(5.2)}" text-anchor="middle" style="font-size:9px;fill:#5A3A00">well + battery</text>')
# the gear box over the battery (dashed): its top plate 2 1/4 in over the battery top, the DC-DC charger (wall side, behind) and the shore charger (aisle side) on it; plan y out from the finished wall = x here minus 3.75
a(f'<rect x="{xx(CN_FACE+SH_Y0):.1f}" y="{yy(SH_Z1):.1f}" width="{SC*(SH_Y1-SH_Y0):.1f}" height="{SC*(SH_Z1-SH_Z0):.1f}" fill="#8A6B4D" fill-opacity="0.6" stroke="#5A3A00"/>')
for _u in (DC,CHG):
    a(f'<rect x="{xx(CN_FACE+_u["y0"]):.1f}" y="{yy(SH_Z1+_u["h"]):.1f}" width="{SC*(_u["y1"]-_u["y0"]):.1f}" height="{SC*_u["h"]:.1f}" fill="#B45309" fill-opacity="0.18" stroke="#B45309" stroke-width="1.4" stroke-dasharray="4 3"/>')
a(f'<text class="ts" x="{xx(CN_FACE+13):.1f}" y="{yy(SH_Z1+2.2):.1f}" text-anchor="middle" style="font-size:9px;fill:#7A3B07">DC-DC (behind)</text><text class="ts" x="{xx(CN_FACE+21.5):.1f}" y="{yy(SH_Z1+2.2):.1f}" text-anchor="middle" style="font-size:9px;fill:#7A3B07">charger</text><text class="ts" x="{xx(front)+8:.1f}" y="{yy(SH_Z0+.3)+3:.1f}" style="font-size:10px;fill:#5A3A00">gear box plate (C4)</text>')
# overhead cabinet
_cp=[(CN_FACE,CAB_BOT_C),(CN_FACE+14,CAB_BOT_C)]+[(CN_FACE+d,h) for d,h in reversed(CAB_TOP_PROFILE)]   # the top follows the plywood ceiling
a(f'<polygon points="{" ".join(f"{xx(x):.1f},{yy(h):.1f}" for x,h in _cp)}" fill="#534AB7" fill-opacity="0.06" stroke="#534AB7" stroke-dasharray="5 3"/><text class="ts" x="{xx(CN_FACE+7):.1f}" y="{yy((CAB_BOT_C+CAB_TOP_W)/2)}" text-anchor="middle" style="font-size:9px;fill:#534AB7">overhead cabinet, bottom {fr16(CAB_BOT_C)}, up to the ceiling</text>')
a('</svg>')
svg='\n'.join(o)
html=open((ROOT+'/sides.html')).read()
if '<h3>Driver side: bed and couch, side section</h3>' in html:
    i=html.index('<h3>Driver side: bed and couch, side section</h3>'); j=html.index('<h2>2. Passenger side</h2>')
    html=html[:i]+html[j:]
blk='''<h3>Driver side: bed and couch, side section</h3>
<div class="wide">'''+svg+'''</div>
<p>By day the seat is at 25 1/2 in: a 20 1/2 in deck (3/4 in plywood, its underside at 19 3/4 in; as built, user, 2026-12-11, it was planned at 21) with a 5 in seat cushion straight on it, and the 19 1/2 in leaf hanging from the underside of the deck's front edge over the front of the couch (user, 2026-11-29: the hanging leaf is the design). The couch is 2 3/4 in higher than the one with the leaf folded back on the deck (the seat was 23 1/2, 20 before that): a hanging leaf can only be as long as its hinge is high, so for a 19 1/2 in leaf the deck underside has to be 19 3/4 in up. The seated head of a 6 ft person is then at 62 1/2 in, 1 in INTO the wall cabinet over the couch (its bottom is at 61 1/2 in up since 2026-12-12, it was 60 13/16; the plan's check is red on purpose). At night the leaf swings up level with the deck, so the bed is at 25 1/2 in (diagram C2). The back cushion is 5 in thick, 19 1/2 in tall (to 45 in up), and leans back '''+str(CN_TILT)+''' degrees into the nook behind the couch (an opening in the wall from '''+fr16(CN_OZ0)+''' to '''+fr16(CN_OZ1)+''' in up in the wall covering, over the pans; the nook's floor is on the top edge of S4, 32 in up). Below the floor the wall is in the way, so the cushion's base stands '''+fr16(round(CN_SETOUT*16)/16)+''' in out from the wall face and its rear edge just reaches the face at the floor, then goes '''+fr16(round(CN_TOPIN*16)/16)+''' in into the nook at the top (45 in); the nook is '''+str(CN_D)+''' in deep, so it would take up to about '''+str(round(CN_MAXTILT))+''' degrees, but every degree costs seat depth. The seat in front of it is about '''+str(round(SEAT_DEPTH))+''' in deep (26 in couch minus the cushion's base and the '''+fr16(round(CN_SETOUT*16)/16)+''' in set-out; it was 21 before the nook). The couch is a removable frame with its deck on top (diagram C5): a ladder of 2x4 rails under the deck (a back rail on three back legs screwed to the wall, a front rail under the front edge of the deck on three posts, an end rail at each end and two cross rails, its east front post in a floor socket beside the closet); it does not rest on the gear box, which has only a top and two sides with the gear on top and the battery under it. The bed makes up with a hanging leaf: a 19 1/2 in leaf (3/4 in plywood, '''+str(COUCH_LEN)+''' in long, no rails) hangs from the underside of the deck's front edge (five loose-pin hinges, so it lifts off when the couch comes out) and closes the front of the couch by day; the dark strip in it is the vent grille, and the four legs lie flat on the back of the leaf where you cannot see them, so nothing sticks out. For the bed you take the back cushion off the wall, swing the leaf up on its hinge until it is level with the deck, lift the cord out of its cam cleat at the east end so the four pine legs (18 1/4 in below the pin plus a 1 in foot) drop to upright by themselves, and lay the back cushion, as one 19 1/2 in piece, on the leaf; the seat cushion stays on the deck: 26 + 19 1/2 = 45 1/2 in wide (diagram C2, with the build in C3). There are no rails or slides, so the space under the base stays free (19 3/4 in tall behind the leaf, with the gear box over the battery: a top plate on two sides, the gear on top, reached from above through a loose lid in the deck). The bed is drawn 26 in deep measured from the planks; the wheel well and battery are only under the part of the bed where the well is, and the well's 7 in is measured from the wall steel (confirmed), which is 3 3/4 in off the body, so it sticks out 10 3/4 in from the body.</p>
<table><tr><th>Height up</th><th>The wall there</th><th>The back's rear edge (in from the body)</th><th>Room left behind it</th></tr>
<tr><td>25 1/2 to 32 (the seat to the bottom of the opening, S4 and the covering)</td><td>the covering, 4 7/8 in off the body</td><td>'''+fr16(round((CN_FACE+CN_SETOUT)*16)/16)+''' at the seat to 4 7/8 at 32</td><td>none needed: the cushion stays in front of the wall, '''+fr16(round(CN_SETOUT*16)/16)+''' in out at the base and 0 at 32</td></tr>
<tr><td>32 to 45 (the opening, over the pans 31 to 56 1/2)</td><td>the nook: pans and ribs, 0 to 1/8 in off the body</td><td>4 7/8 at 32 to '''+fr16(round((CN_FACE-CN_TOPIN)*16)/16)+''' at 45</td><td>'''+fr16(round((CN_FACE-CN_TOPIN-CN_RIB-CN_LINE)*16)/16)+''' in at the top, between the cushion and the 1/4 in plywood lining (its face is 3/8 off the body)</td></tr>
<tr><td>45 to 55 1/2 (the opening above the cushion)</td><td>the nook</td><td>the cushion ends at 45</td><td>free: 10 1/2 in of open nook over it (the couch plate and the light switch moved up onto S6, 57 1/4 up)</td></tr></table>
'''
html=html.replace('<h2>2. Passenger side</h2>',blk+'<h2>2. Passenger side</h2>',1)
open((ROOT+'/sides.html'),'w').write(html)
