# C2: the bed with the hanging leaf, seen from the aisle (looking at the driver side wall), day and night
# C3: build detail of the leaf, the hinge and a leg in its slot (section from the rear)
# couch 26 deep on a base, leaf 20 deep (3/4 plywood, no rails) hanging from a hinge under the front edge of the deck (user, 2026-11-29: the hanging leaf is the design), deck top 21, underside 20 1/4, legs 12 5/8 in of bar plus a 7 3/4 in screw-out foot.
S=5; W=1050; FLY=420
DECK=DECK_T; DU=DECK_U
def _panel(ox, night):
    X=lambda x: ox+S*x
    Y=lambda z: FLY-S*z
    r=lambda x0,x1,z0,z1: f'x="{X(x0):g}" y="{Y(z1):g}" width="{S*(x1-x0):g}" height="{S*(z1-z0):g}"'
    o=[]
    o.append(f'<rect class="box" {r(0,92,0,76)} stroke-width="0.5"/>')
    o.append(f'<g class="c-amber"><rect {r(0,92,75.0,75.5)} stroke-width="0.5"/><rect {r(0,92,74.8125,75.0)} stroke-width="0.5"/><rect {r(0,92,74.0625,74.8125)} stroke-width="0.5"/></g>')
    o.append(f'<g class="c-purple"><rect {r(0,74,CAB_BOT_C,CAB_TOP_F)} stroke-width="0.5" stroke-dasharray="5 3"/><text class="ts" x="{X(37):g}" y="{Y((CAB_BOT_C+CAB_TOP_F)/2):g}" text-anchor="middle" dominant-baseline="central">Wall cabinets</text></g>')
    o.append(f'<g class="c-gray"><rect {r(74,89,0,CLO_TOP_F)} stroke-width="0.5"/><text class="ts" x="{X(81.5):g}" y="{Y(40):g}" text-anchor="middle" dominant-baseline="central">Closet</text></g>')
    o.append(f'<g class="c-gray"><rect {r(COUCH_X0,74,0,DU)} stroke-width="0.5" stroke-dasharray="5 3"/><rect {r(COUCH_X0,74,DU,DECK)} stroke-width="0.5"/></g>')
    if not night:
        # the leaf hangs from the underside of the deck's front edge, down over the front of the couch (it stops 1/4 in off the floor)
        o.append(f'<g class="c-amber"><rect {r(COUCH_X0,74,0.25,DU)} stroke-width="0.5"/><text class="ts" x="{X((COUCH_X0+74)/2):g}" y="{Y(DU/2):g}" text-anchor="middle" dominant-baseline="central">Leaf, hanging (20 in, hinged under the deck edge)</text></g>')
        o.append(f'<rect {r(VENT_X0,VENT_X1,VENT_Z0,VENT_Z1)} fill="#2B2D31" fill-opacity="0.75" stroke="#2B2D31" stroke-width="1"/>' + ''.join(f'<line x1="{X(VENT_X0+.3):g}" y1="{Y(VENT_Z1-(k+.5)*VENT_H/5):g}" x2="{X(VENT_X1-.3):g}" y2="{Y(VENT_Z1-(k+.5)*VENT_H/5):g}" stroke="#9AA1A8" stroke-width="1.2"/>' for k in range(5)) + f'<text class="ts" x="{X((VENT_X0+VENT_X1)/2):g}" y="{Y(VENT_Z0)+13:g}" text-anchor="middle" style="font-size:9.5px;font-weight:700">vent grille 4 x 14</text>')
        o.append(f'<g class="c-purple"><rect {r(COUCH_X0,74,DECK,SEAT_T)} stroke-width="0.5"/><text class="th" x="{X((COUCH_X0+74)/2):g}" y="{Y((DECK+SEAT_T)/2):g}" text-anchor="middle" dominant-baseline="central">Seat cushion on the deck, top at {fr8(SEAT_T)}</text></g>')
        o.append(f'<g class="c-purple"><rect {r(COUCH_X0,74,SEAT_T,BACK_T)} stroke-width="0.5"/><text class="th" x="{X((COUCH_X0+74)/2):g}" y="{Y((SEAT_T+BACK_T)/2):g}" text-anchor="middle" dominant-baseline="central">Back cushion, upright (20 tall)</text></g>')
    else:
        o.append('<g class="c-gray">' + ''.join(f'<rect {r(lx,lx+1.25,0.25,DU)} stroke-width="0.5"/>' for lx in (COUCH_X0+1,COUCH_X0+1+(COUCH_LEN-3.25)/3,COUCH_X0+1+2*(COUCH_LEN-3.25)/3,COUCH_X0+COUCH_LEN-2.25)) + '</g>')
        o.append(f'<text class="ts" x="{X(COUCH_X0+1+(COUCH_LEN-3.25)/6):g}" y="{Y(6):g}" text-anchor="middle" dominant-baseline="central">4 fold-down legs</text>')
        o.append(f'<g class="c-purple"><rect {r(COUCH_X0,74,DECK,DECK+CUSH)} stroke-width="1"/><text class="th" x="{X((COUCH_X0+74)/2):g}" y="{Y(DECK+CUSH/2):g}" text-anchor="middle" dominant-baseline="central">Cushions, top at {fr8(DECK+CUSH)}</text></g>')
    return '\n'.join(o)
_svg=f'<svg viewBox="0 0 {W} 480" role="img"><title>The bed with the hanging leaf, seen from the aisle, day and night</title>\n'
_svg+=f'<text class="th" x="50" y="24" style="font-size:14px">Day: couch</text>\n'+_panel(50,False)+'\n'
_svg+=f'<text class="ts" x="50" y="{FLY+22}" style="font-size:12px">Leaf hanging down over the front of the couch, legs in their slots,</text><text class="ts" x="50" y="{FLY+37}" style="font-size:12px">back cushion against the wall, seat top at {fr8(SEAT_T)} in</text>\n'
_svg+=f'<text class="th" x="540" y="24" style="font-size:14px">Night: bed</text>\n'+_panel(540,True)+'\n'
_svg+=f'<text class="ts" x="540" y="{FLY+22}" style="font-size:12px">Leaf swung up level with the deck on four legs, back cushion on it,</text><text class="ts" x="540" y="{FLY+37}" style="font-size:12px">seat cushion stays on the deck: bed {COUCH_LEN} x 46, top at {fr8(DECK+CUSH)} in</text>\n</svg>'

# ---- C3 build detail (scale 10 px per inch, section from the rear, wall on the left; y = inches out from the planks)
def _detail(FL, night):
    S=10; OX=60
    X=lambda y: OX+S*y
    Z=lambda z: FL-S*z
    r=lambda y0,y1,z0,z1: f'x="{X(y0):g}" y="{Z(z1):g}" width="{S*(y1-y0):g}" height="{S*(z1-z0):g}"'
    ink='#2C2C2A'
    ld=lambda x1,y1,x2,y2: f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="#888780" stroke-width="0.6" stroke-dasharray="3 3"/>'
    o=[]
    o.append(f'<line x1="{X(0):g}" y1="{Z(25):g}" x2="{X(0):g}" y2="{FL:g}" stroke="{ink}" stroke-width="2"/>')
    o.append(f'<line x1="{X(0):g}" y1="{FL:g}" x2="{X(56):g}" y2="{FL:g}" stroke="{ink}" stroke-width="1"/>')
    # wheel well and battery (dashed: only at 42 to 76 and 52 to 73 in from the back)
    o.append(f'<rect {r(0,6.25,0,7.5)} fill="#E24B4A" fill-opacity="0.15" stroke="#A32D2D" stroke-width="1" stroke-dasharray="5 3"/>')
    o.append(f'<rect {r(6.25,16.25,0,9.5)} fill="#F2B84B" fill-opacity="0.3" stroke="#8A5A00" stroke-width="1" stroke-dasharray="5 3"/>')
    o.append(f'<text class="ts" x="{X(3.1):g}" y="{Z(3.2):g}" text-anchor="middle" style="font-size:9px">well</text><text class="ts" x="{X(11.25):g}" y="{Z(4.5):g}" text-anchor="middle" style="font-size:9px">battery</text>')
    # the frame: the deck on the front rail (the whole length, 1 1/2 in behind the hinge strip)
    o.append(f'<g class="c-gray"><rect {r(0,HS_Y0,DU,DECK)} stroke-width="0.5"/><rect {r(FR_Y-.75,FR_Y,DU-1.5,DU)} stroke-width="0.5"/></g>')
    o.append(f'<rect {r(HS_Y0,CB_Y1,DU,DECK)} fill="#C9A263" stroke="#5A3A00" stroke-width="0.9"/><rect {r(HS_Y0,CB_Y1,DU-.12,DU)} fill="#55595F" stroke="#222" stroke-width="0.5"/>')    # the hinge strip, the deck's front 1 1/2 in, and the hinge half under it
    if not night:
        # the leaf hangs from the hinge under the deck's front edge (26, DU): its face is out toward the aisle; the leg lies in its slot (pin 3 in from the free edge, the bar toward the hinge)
        o.append(f'<g class="c-amber"><rect {r(26,26.75,0.25,VENT_Z0)} stroke-width="0.5"/><rect {r(26,26.75,VENT_Z1,DU)} stroke-width="0.5"/></g>')
        o.append(f'<rect {r(25.6,26,VENT_Z0,VENT_Z1)} fill="#2B2D31" stroke="#2B2D31" stroke-width="0.8"/>' + ''.join(f'<line x1="{X(25.6):g}" y1="{Z(VENT_Z1-(k+.5)*VENT_H/5):g}" x2="{X(26.4):g}" y2="{Z(VENT_Z1-(k+.5)*VENT_H/5)+2:g}" stroke="#9AA1A8" stroke-width="1.4"/>' for k in range(5)))
        o.append(f'<text class="ts" x="{X(2):g}" y="{Z(13.4):g}" style="font-size:9.5px">Vent: a 4 x 14 in grille fitted from the inside</text><text class="ts" x="{X(2):g}" y="{Z(13.4)+12:g}" style="font-size:9.5px">face, {fr8(VENT_DROP)} in under the hinge line: hot air goes</text><text class="ts" x="{X(2):g}" y="{Z(13.4)+24:g}" style="font-size:9.5px">out high, the 1/4 in gap under the leaf is the intake</text>')
        o.append(ld(X(18),Z(13.4)-4,X(25.6),Z((VENT_Z0+VENT_Z1)/2)+1))
        o.append(f'<rect {r(26.03,26.72,3.25,3.25+15.375)} fill="#D6B56F" stroke="{ink}" stroke-width="0.6" opacity="0.95"/>')
        o.append(f'<circle cx="{X(26):g}" cy="{Z(DU):g}" r="3.5" fill="{ink}"/>')
        o.append(f'<g class="c-purple"><rect {r(0,26,DECK,SEAT_T)} stroke-width="0.5"/><text class="th" x="{X(13):g}" y="{Z((DECK+SEAT_T)/2):g}" text-anchor="middle" dominant-baseline="central">Seat cushion</text></g>')
        o.append(f'<text class="ts" x="{X(28.5):g}" y="{Z(DU+2.2):g}">Lift-off hinges, screwed up into the</text><text class="ts" x="{X(28.5):g}" y="{Z(DU+2.2)+15:g}">hinge strip (five 3 1/2 in loose-pin butts)</text>')
        o.append(ld(X(28.4),Z(DU+2.2)+19,X(26.3),Z(DU-.1)))
        o.append(f'<text class="ts" x="{X(28.5):g}" y="{Z(DU-3.6):g}">Leaf, hanging: its face is the front</text><text class="ts" x="{X(28.5):g}" y="{Z(DU-3.6)+15:g}">of the couch; stops 1/4 in off the floor</text>')
        o.append(ld(X(28.4),Z(DU-3.6)+19,X(26.8),Z(DU-6.5)))
        o.append(f'<text class="ts" x="{X(28.5):g}" y="{Z(6.2):g}">Leg lies in its slot in the leaf: pin 3 in</text><text class="ts" x="{X(28.5):g}" y="{Z(6.2)+15:g}">from the free (lower) edge, bar points up</text>')
        o.append(ld(X(28.4),Z(6.2)-4,X(26.7),Z(4)))
        o.append(f'<text class="ts" x="{X(1.5):g}" y="{Z(DU-3.2):g}">Front rail, 1 1/2 in behind the front edge</text><text class="ts" x="{X(1.5):g}" y="{Z(DU-3.2)+15:g}">(the deck&#8217;s front rim is the hinge strip)</text>')
    else:
        # the leaf swung up level with the deck (its hinge at the underside of the front edge); the slot (dashed) and the leg standing 3 in from the free edge (43 in out)
        o.append(f'<g class="c-amber"><rect {r(26,46,DU,DECK)} stroke-width="0.5"/></g>')
        o.append(f'<rect {r(27.375,43.75,DU+0.1,DECK-0.1)} fill="none" stroke="#5A3A00" stroke-width="0.8" stroke-dasharray="3 2"/>')
        o.append(f'<rect {r(42.66,43.34,DECK-0.375-15.375,DECK-0.375)} fill="#D6B56F" stroke="{ink}" stroke-width="0.6" opacity="0.95"/><rect {r(42.9,43.1,0.4,DECK-0.375-15.375)} fill="{ink}" opacity="0.8"/><rect {r(42.3,43.7,0,0.4)} fill="{ink}"/>')
        o.append(f'<circle cx="{X(43):g}" cy="{Z(DECK-0.375):g}" r="3" fill="{ink}"/>')
        o.append(f'<circle cx="{X(26):g}" cy="{Z(DU):g}" r="3.5" fill="{ink}"/>')
        o.append(f'<g class="c-purple"><rect {r(0,26,DECK,DECK+CUSH)} stroke-width="0.5"/><text class="th" x="{X(13):g}" y="{Z(DECK+CUSH/2):g}" text-anchor="middle" dominant-baseline="central">Seat cushion</text><rect {r(26,46,DECK,DECK+CUSH)} stroke-width="0.5"/><text class="th" x="{X(36):g}" y="{Z(DECK+CUSH/2):g}" text-anchor="middle" dominant-baseline="central">Back cushion, {CUSH} thick</text></g>')
        # shower pan (down): front edge at 44, 1 in from the leg
        o.append(f'<rect {r(44,52,0,3)} fill="#185FA5" fill-opacity="0.15" stroke="#185FA5" stroke-width="1" stroke-dasharray="4 3"/><text class="ts" x="{X(48):g}" y="{Z(1.3):g}" text-anchor="middle" style="font-size:9px;fill:#185FA5">shower pan, down</text>')
        o.append(f'<line x1="{X(43.19):g}" y1="{Z(4.6):g}" x2="{X(44):g}" y2="{Z(4.6):g}" stroke="#A32D2D" stroke-width="1.6"/><text class="ts" x="{X(46.5):g}" y="{Z(5.6):g}" text-anchor="middle" style="font-size:9px;fill:#A32D2D">1 in to the pan</text>')
        o.append(f'<text class="ts" x="{X(2):g}" y="{Z(13.6):g}">Leg: pine 11/16 x 1 1/4, 15 3/8 long +</text><text class="ts" x="{X(2):g}" y="{Z(13.6)+15:g}">a 5 in screw-out foot, on a pin through</text><text class="ts" x="{X(2):g}" y="{Z(13.6)+30:g}">the leaf; it lands 43 in out (3 in in)</text>')
        o.append(ld(X(30),Z(13.6)+10,X(42.7),Z(13.8)))
        o.append(f'<text class="ts" x="{X(17):g}" y="{Z(3.2):g}">Slot (dashed): the leg lies in it when folded</text>')
        o.append(ld(X(31),Z(3.2)-4,X(33),Z(DU+.3)))
    return '\n'.join(o)
_det=f'''<svg viewBox="0 0 680 640" role="img"><title>Leaf, hinge and leg detail</title>
<text class="th" x="60" y="26" style="font-size:14px">Day: leaf hanging</text>
{_detail(290,False)}
<text class="th" x="60" y="334" style="font-size:14px">Night: leaf swung up</text>
{_detail(600,True)}
</svg>'''

_h=open((ROOT+'/sides.html')).read()
_blk='''<h3>Driver side: the bed with a hinged leaf, day and night</h3>
<div class="wide">'''+_svg+'''</div>
<p>Seen from the aisle, looking at the driver side wall. <b>Day (left):</b> the 20 in leaf hangs down over the front of the couch and the gear box from a hinge under the front edge of the deck (user, 2026-11-29: the hanging leaf is the design). The deck top is 21 in up and its underside 20 1/4 in, and the hanging leaf can only be as long as its hinge is high, so it stops 1/4 in off the floor. The seat cushion (5 in) sits straight on the deck, its top at 26 in, and the back cushion (5 in thick, 20 in tall) stands against the wall (26 to 46 in up). The couch is 3 1/4 in higher than the one with the leaf folded back on the deck (18 1/2 in seat base before); the seat is 26 in high and 21 in deep (the 26 in couch minus the 5 in cushion). <b>Night (right):</b> the back cushion comes off, the leaf swings up on its hinge until it is level with the deck, four legs (15 3/8 in of pine plus a 5 in screw-out foot) fold down out of slots in the leaf (one near each end and two between them, about 22 in apart, because the leaf is '''+str(COUCH_LEN)+''' in long), and the back cushion lies on the leaf as one 20 in piece; the seat cushion stays on the deck. The bed is '''+str(COUCH_LEN)+''' x 46 in (26 + 20) with its top at 26 in; from the aisle only the low strip shows. There are no rails and no slides: under the deck there is 20 1/4 in behind the leaf (the battery and wheel well stay where they are, with the gear box over the battery: a top plate on two sides, the gear on top, reached from above through a loose lid in the deck, diagram C4). The legs, the hinge and the slots are on C3, and the swing is animated on the interactive page (click the couch, or open the Bed, from the end view).</p>
<h3>Driver side: building the leaf, slots and legs</h3>
<div class="wide">'''+_det+'''</div>
<p>Section from the rear (wall on the left, 0 is the finished wall face). <b>Frame:</b> the deck is part of a removable frame (diagram C5): a ladder of 3/4 x 3 1/2 in rails (a back rail on three back legs screwed to the wall, a front rail the whole length under the deck, 1 1/2 in back from its front edge, on three posts, an end rail at each end and two cross rails), its east end on a cleat on the closet's side panel; it does not rest on the gear box. The front 1 1/2 in of the deck is a <b>hinge strip</b> (user, 2026-11-30: a blocking strip for the hinges), a 3/4 x 1 1/2 in hardwood board glued edge to edge to the plywood and flush with it top and bottom, so the hinge line stays at the deck's underside and the leaf stays 20 in; the rails stand behind it so the hinge halves lie on bare strip, and the front rail runs the whole length right behind it, so the strip has no unsupported span (diagram C5). <b>Leaf:</b> 3/4 in birch plywood, 20 x 68 3/4 in, edges banded, about 24 lb, a plain flat slab with no rails. <b>Hinge (the leaf lifts off):</b> five 3 1/2 in loose-pin (removable-pin) butt hinges, stainless, one leaf of each screwed up into the underside of the hinge strip (#8 x 5/8 in, into solid hardwood) and the other to the inner face of the leaf, so they open from 90 degrees (the leaf hanging) to 180 (the leaf level, its hinge at the underside of the deck edge); 14 3/4 in apart (centers 5, 19 3/4, 34 1/2, 49 1/4 and 63 3/4 in from the rear end of the leaf), #8 x 5/8 in screws in every hole (four a leaf); each pin has a hairpin clip or a set screw so it cannot walk out while driving. To take the leaf off, pull the five pins with pliers and lift it away (about 33 lb with its four legs); it hangs, so nothing needs folding first. One long '''+str(COUCH_LEN)+''' in piano hinge would have a '''+str(COUCH_LEN)+''' in pin to pull out through the rear doors, which is why it is five short ones. <b>Legs:</b> four pine legs, 11/16 x 1 1/4 in (user, 2026-12-01: wood legs, pine), 15 3/8 in below the pin, each with a threaded foot that screws out about 5 in (the leg is 20 3/8 in from pin to floor with the leaf level); folded, only the wood lies in the slot, each lying in a through-slot (1 1/2 x 16 3/8 in) cut in the leaf, on a 1/4 in stainless pin through the plywood either side of the slot, 3 in from the free edge; folded, the leg is inside the plywood, so the leaf is flat on both faces. The pin is 3 in in from the free edge, so the leg lands 43 in out from the wall (the bed is 46) and the front 3 in of the leaf overhangs it. The two end slots are 1 in in from the ends of the leaf (the sides) and the other two are evenly between them (the four are about 22 in apart, so the free edge never spans more than that); each slot ends about 1 1/4 in from the hinge edge (the hinge halves are between the slots). A stop (the end of the slot) keeps the leg from passing vertical and a ball catch or magnet holds it up. <b>Latches:</b> the leaf hangs by its own weight; two turn buttons or magnetic catches on two of the front posts hold its lower edge against the front of the couch while driving, so it cannot swing. <b>Air (user, 2026-11-30: 'The vent in the leaf'):</b> the leaf closes the front of the gear box, so it has a vent: one 4 x 14 in louvered grille (a standard 4 x 14 in register, opening 4 x 14, part RB18) in front of the inverter, the DC-DC charger and the shore charger, '''+fr16(VENT_X0)+''' to '''+fr16(VENT_X1)+''' in along the wall (between the third and fourth leg slots, '''+fr16(VENT_X0-(LEAF_X0+45.25+.75))+''' in from the third and '''+fr16((LEAF_X0+67-.75)-VENT_X1)+''' in from the fourth) and '''+fr16(VENT_Z0)+''' to '''+fr16(VENT_Z1)+''' in up while the leaf hangs, its top '''+fr8(VENT_DROP)+''' in under the hinge line so 3 in of solid plywood is left at the hinges (and above the tallest unit, 17 in up, as the exhaust: the hot air collects under the deck over the gear). The 1/4 in gap under the leaf along its whole length is the intake. Cut the 4 x 14 in opening with rounded corners (drill the corners, then a jigsaw), band its edges, and fit the grille from the inside face of the leaf, the face toward the gear: from the aisle you see the louvers set back in a clean opening, and the face that becomes the sleeping surface stays smooth (with the bed made up the opening is under the back cushion). About 34 sq in is open (60 percent of the grille, my estimate); one grille is enough (user, 2026-11-30: 'yes'); the manuals give each unit's clearance (not checked against them), so if the inverter still runs hot a second grille low in the leaf, under this one, is the fallback. <b>Shower:</b> the leg at the rear end of the leaf lands 43 in out, 1 in short of the front edge of the shower pan (44 in) with the pan down, and the leaf edge hangs 2 in over the pan; the pan is tipped up anyway when the bed is made up. <b>Loads (rough):</b> two adults (350 lb) put about 150 lb on the 20 in leaf; with the legs down about 75 lb of that goes through the hinges (about 4 lb a screw over the 20 screws of a side) and the legs take about 19 lb each. A 200 lb person sitting on the free edge between two legs puts about 100 lb on each nearest leg. With the legs up the same person is a lever of about 4,000 in-lb on the hinge, which is several hundred pounds a screw and more than a #8 screw holds in plywood, so the legs go down before anyone sits on the free edge. A pine leg 11/16 x 1 1/4 in and 20 3/8 in from pin to floor buckles at roughly 800 to 1,000 lb (a rough hand figure, about five times the load on one leg), so the wood is not the weak point; the pin, the slot walls and the hinge screws are. Choose straight, knot-free pine and keep knots away from the pin hole.</p>
'''
assert '<h2>2. Passenger side</h2>' in _h
_h=_h.replace('<h2>2. Passenger side</h2>',_blk+'<h2>2. Passenger side</h2>',1)
open((ROOT+'/sides.html'),'w').write(_h)
