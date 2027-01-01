"""The build guide: one page per part of the build, in the order to do them, from the first thing to the last.
Called by make-site.py. Reads the finished pages (sides.html, electric.html), the plan table (tools/plan_rows.json, written by plan.py),
tools/build_steps.json (the Build order card with the plan's own numbers, written by tools/buildsteps.js) and furring-cut-list.md.
pages(root) returns (GUIDE, PAGES): GUIDE is the ordered list of parts, PAGES maps a file name in site/build/ to its HTML (without the navigation bars, which make-site.py adds).
The steps on a page are a suggested order made from the plan's own sizes; where the plan has no drawn instructions yet, the page says so."""
import html as H, json, os, re


def _read(p):
    return open(p, encoding='utf-8').read()


def _md(text):
    """the tiny markdown of furring-cut-list.md: headings, bullets, tables, bold"""
    out, tab, ul = [], [], False
    inl = lambda s: re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', H.escape(s, quote=False))
    def flush_tab():
        nonlocal tab
        if tab:
            rows = [[c.strip() for c in r.strip().strip('|').split('|')] for r in tab if not re.match(r'^\|[-| ]+\|$', r.strip())]
            out.append('<div class="wide"><table><tr>' + ''.join(f'<th>{inl(c)}</th>' for c in rows[0]) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{inl(c)}</td>' for c in r) + '</tr>' for r in rows[1:]) + '</table></div>')
            tab = []
    for ln in text.split('\n'):
        if ln.startswith('|'):
            tab.append(ln); continue
        flush_tab()
        if ln.startswith('- '):
            if not ul: out.append('<ul>'); ul = True
            out.append(f'<li>{inl(ln[2:])}</li>'); continue
        if ul: out.append('</ul>'); ul = False
        if ln.startswith('### '): out.append(f'<h4>{inl(ln[4:])}</h4>')
        elif ln.startswith('## '): out.append(f'<h3>{inl(ln[3:])}</h3>')
        elif ln.startswith('# '): continue
        elif ln.strip(): out.append(f'<p>{inl(ln)}</p>')
    flush_tab()
    if ul: out.append('</ul>')
    return '\n'.join(out)


WALL_TRIM = '''<h3>Covering the corners and the edges of 3/8 in plywood</h3>
<p>The 3/8 in plywood shows its layers on every cut edge, and the van flexes and the wood moves with the weather, so the rule is: <b>hide the edges behind wood trim or banding, leave a 1/16 to 1/8 in gap that the trim covers, and never fill a corner with hard filler or tight caulk that will crack.</b> Fix the trim with wood glue and 1 in (18 gauge) brads or #6 x 1 in finish-washer screws; the 3/8 in sheet itself is glued to every furring rail and screwed (#6 x 1 in) with a finish washer about every 8 in. Finish every trim piece on all faces before it goes on (the same clear water-based finish or hardwax oil as the sheets).</p>
<div class="wide"><table class="rt"><tr><th>Where it is in this van</th><th>What to use</th><th>How</th></tr>
<tr><td><b>Sheet joints</b> (driver side at 42, 88 and 136 in from the back; passenger side at 48, 96 and 144)</td><td>Nothing, or a 1/4 x 1 1/2 in batten</td><td>Leave the 1/16 in gap and ease both edges with a 1/16 in chamfer (a block plane or a chamfer bit), so each joint reads as a clean V line like a plank wall; to hide the joints instead, glue a 1/4 x 1 1/2 in hardwood batten over each, centered on the gap.</td></tr>
<tr><td><b>Inside corners</b>, where a sheet meets a floor-to-ceiling wall (W1 to W5), the rear door frame and the cab end</td><td>A 3/4 x 3/4 in hardwood corner strip (or a 1/2 in cove), or a color-matched flexible sealant line</td><td>Stop the sheet 1/16 in short of the corner and glue the strip into the corner, pinned to the wall it butts; the van flexes, so use flexible sealant (polyurethane or MS polymer), not hard filler, if you would rather have no strip.</td></tr>
<tr><td><b>Outside corners</b>: the wheel well box, the ends of the closet, shower and counter walls, the nook edges</td><td>A solid hardwood corner: a 3/4 x 3/4 in L, or a 1 1/2 x 1 1/2 in square post, with the exposed edges rounded 1/8 in</td><td>Let one sheet run past, cover its end edge with the corner piece, glue and pin it; rounding the edges stops the finish chipping and the corner catching clothes.</td></tr>
<tr><td><b>Plywood edges that stay in view</b> (the sliding door opening, shelf and nook edges, the top of the half walls)</td><td>1/2 in iron-on birch veneer tape for 3/8 in plywood, or a 1/4 x 1/2 in solid strip</td><td>Iron on the tape (a household iron on cotton, firm pressure), trim it flush with an edge trimmer or a sharp chisel, sand with 220 grit and finish. A solid strip is glued and clamped; it is stronger where a hand rubs.</td></tr>
<tr><td><b>The side window</b> (driver side, the cutout is framed with J1 to J4 behind the sheet)</td><td>1/4 in plywood or hardwood strips for the reveal, and a 3/4 x 1 1/2 in picture-frame trim around it</td><td>Line the four faces of the reveal (the inside of the J frame, about 3 5/8 in deep), then mitre the trim in a picture frame over the sheet's cut edge; leave a 1/8 in gap to the window frame and seal it with sealant that is paintable or color matched.</td></tr>
<tr><td><b>The top edge at the ceiling</b> (both walls; the ceiling slats stop 1 1/2 in from the walls)</td><td>A 3/4 x 1 1/2 in hardwood trim strip, with the soft LED strip in a small aluminum channel behind its lower edge</td><td>The walls lean in about 5 degrees above 41 5/16 in, so rip the trim's back edge to that angle (or use a flexible 3/4 in cove); fix it with screws up through the plywood into the ceiling furring strip (CB1 or CB2), not to the plywood alone, and let it cover the sheet's top edge and the gap.</td></tr>
<tr><td><b>The bottom edge at the floor</b></td><td>A 3/4 in quarter round or a 1/2 x 2 in baseboard</td><td>Keep the sheet 1/4 in off the floor so it never wicks water, and fix the trim to the wall, not the floor, so the floor can move under it.</td></tr>
<tr><td><b>Cabinet backs</b> (the wall cabinets, the couch, the dinette)</td><td>A scribed back or a 1/4 round</td><td>The sheet is vertical but the wall leans above 41 5/16 in, so scribe the cabinet back to the wall or fill the wedge with a strip, as the Wall cabinets page says.</td></tr>
</table></div>
<p>The wall sheet is now 3/8 in thick (it was 1/8), so each sheet weighs about three times as much (about 180 lb for both walls instead of about 60) and the finished wall stands 1/4 in further into the van, so the width between the finished walls is 1/2 in less unless the furring rail line is pulled back 1/4 in. Check the length of every screw: #6 x 1 in goes through the 3/8 in sheet and 5/8 in into the 3/4 in furring rail.</p>'''


def pages(root):
    TR = {}; exec(_read(os.path.join(root, 'tools', 'trim.py')), TR)   # the eight drawings of the trim details
    PN = {}; exec(_read(os.path.join(root, 'tools', 'shelfdata.py')), PN); exec(_read(os.path.join(root, 'tools', 'panpage.py')), PN)
    CSN = {}; exec(_read(os.path.join(root, 'tools', 'shelfdata.py')), CSN); exec(_read(os.path.join(root, 'tools', 'couchsteps.py')), CSN)   # the Couch base steps page: sixteen drawings and the steps
    WP = {'__file__': os.path.join(root, 'tools', 'wallply.py')}; exec(_read(os.path.join(root, 'tools', 'wallply.py')), WP)   # the layout of the wall plywood on both sides (WS1 to WS9)
    BM = {}; exec(_read(os.path.join(root, 'tools', 'blockmap.py')), BM)   # the chart of where every spacer block goes   # the Shower pan page: six drawings, the parts and the steps
    FD = {}
    exec(_read(os.path.join(root, 'tools', 'shelfdata.py')), FD); exec(_read(os.path.join(root, 'tools', 'furring.py')), FD)   # the window's place and the furring counts
    fr16, fr8 = FD['fr16'], FD['fr8']
    sides = _read(os.path.join(root, 'sides.html'))
    rows = json.load(open(os.path.join(root, 'tools', 'plan_rows.json'), encoding='utf-8'))
    try:
        bs = {s['id']: s for s in json.load(open(os.path.join(root, 'tools', 'build_steps.json'), encoding='utf-8'))}
    except Exception:
        bs = {}
    cut = _read(os.path.join(root, 'furring-cut-list.md')) if os.path.exists(os.path.join(root, 'furring-cut-list.md')) else ''

    def body(k):
        return bs[k]['body'] if k in bs else ''

    def sec(start, *ends):
        i = sides.index(start)
        js = [sides.index(e, i + len(start)) for e in ends if e in sides[i + len(start):]]
        return sides[i:min(js)] if js else sides[i:]

    def table(pats):
        sel = [r for r in rows if any(re.search(p, r[1], re.I) for p in pats)]
        if not sel: return ''
        return ('<div class="wide"><table class="rt"><tr><th>Item</th><th>In from the back</th><th>Size</th><th>Up from the floor</th><th>Notes</th></tr>' +
                ''.join(f'<tr><td><b>{H.escape(r[1])}</b></td><td>{H.escape(r[2])}</td><td>{H.escape(r[3])}</td><td>{H.escape(r[4])}</td><td>{H.escape(r[5])}</td></tr>' for r in sel) + '</table></div>')

    ol = lambda steps: '<ol class="steps">' + ''.join(f'<li>{s}</li>' for s in steps) + '</ol>'
    fp = '<p class="sug">The steps below are a suggested order made from the plan\'s own sizes. The plan has no drawn, step-by-step instructions for this part yet, so check each one against the real parts before you cut.</p>'

    A = sec('<h3>A. Driver side wall: depth color map and furring layout</h3>', '<h3>Reading the wall</h3>')
    D = sec('<h3>D. Passenger side wall: depth color map', '<h3>Passenger side adjustments</h3>')
    Bd = sec('<h3>B. Driver side: built items</h3>', '<h3>C. Driver side: bed and couch')
    C = sec('<h3>C. Driver side: bed and couch, side section</h3>', '<h3>C4. Driver side')
    C4 = sec('<h3>C4. Driver side', '<h3>C5. Driver side')
    C5 = sec('<h3>C5. Driver side', '<h3>C6. Driver side')
    C6 = sec('<h3>C6. Driver side', '<h2>2. Passenger side</h2>')
    E = sec('<h3>E. Passenger side: built items</h3>', '<h3>E3. ')
    E3 = sec('<h3>E3. ', '<h2>3. Looking down')
    G = sec('<h2>4. The ceiling covering, seen from above (diagram G)</h2>', '<h2>Driver side photos</h2>')

    P = []   # (slug, nav, title, kicker, intro, steps, blocks)  or ext pages
    P.append(dict(slug='before', nav='Before you cut', title='Before you cut: manuals, measurements and decisions',
        kick='Do this first. Nothing here needs a tool, but every later step depends on it.',
        intro=f'<p>{H.escape(body("manuals"))}</p>',
        steps=['<b>Get the two manuals</b> (the roof fan, a 2012 F36AR with a 356 mm opening, and the OutEquip air conditioner) and read the opening size and the roof thickness each kit clamps across, before anything is cut.',
               '<b>Re-measure what the plan still marks as an estimate:</b> the cab-end numbers (the wheel well\'s front, the end of pan P11 and the cab wall itself can each be 2 to 4 in off), the depth of the driver wall at 41 to 56 in up (not measured), the width of the flat part of the roof (assumed 68 in), and the real sizes of the units you own: the battery, the LiTime and VEVOR chargers, the BELTTT inverter and its lugs, and the slides you buy.',
               '<b>Settle the electrics the other steps depend on:</b> the battery (280 Ah lithium is assumed), the inverter and its transfer switch (the BELTTT has none, so a 30 A transfer switch is needed: you have a TS-30), where the starter-battery cable leaves the cab, and where the grey water tank goes (not set yet).',
               '<b>Open the interactive plan and read "Does it fit?".</b> Anything red or amber is a decision to make before building; for example, seated headroom under the wall cabinets is 1 1/2 in with the 5 in cushions.',
               '<b>Buy the long-lead parts first:</b> the fan and the air conditioner, the side window, the 18 in full-extension slides (75 lb or more), the 3/4 plywood and hardwood for the cabinet and the couch frame, and the 2/0 and 2 AWG cable (the electrical page lists how much).'],
        blocks=[]))
    P.append(dict(slug='fan-ac', nav='Fan and A/C', title='Roof fan and air conditioner', ext='install.html',
        kick='Cut the roof first: it is dirty, and everything under it is still open.', desc='Step by step with drawings: cutting, framing and mounting the roof fan and the air conditioner.', intro='', steps=[], blocks=[]))
    P.append(dict(slug='window', nav='Side window', title='Side window', ext='window.html', also=('window-template.html', 'the window template'),
        kick='Another steel cut, so it also comes before the insulation and the wiring.', desc=f"Step by step with drawings: installing the side window over the dinette (cutout {fr16(FD['WIN_CW'])} x {fr16(FD['WIN_CH'])} in, sill {fr8(FD['WIN_CZ0'])} in up), with a cardboard template.",
        intro=(f"<p>{H.escape(body('window'))}</p>" if body('window') else '') + f"<p>Inside, the window cutout is boxed with a four-piece frame of the furring rail (J1 to J4, on the furring page): furring rails S5 and S6 stop at it, and the dinette outlet moves down to {fr8(FD['WIN_CZ0'] - 5)} in up. The cutout is {fr16(FD['WIN_CW'])} x {fr16(FD['WIN_CH'])} in, {fr16(FD['WIN_CX0'])} to {fr16(FD['WIN_CX1'])} in from the back mark and {fr16(FD['WIN_CZ0'])} to {fr16(FD['WIN_CZ1'])} in up: {fr8(FD['WIN_CZ0'] - 29)} in over the table, {fr16(FD['CAB_BOT'] - FD['WIN_CZ1'])} in under the wall cabinet. <b>This place is an assumption: the opening is already cut, so measure where it really is and put the numbers in the plan.</b></p>", steps=[], blocks=[]))
    P.append(dict(slug='wiring', nav='Wiring rough-in', title='Wiring rough-in',
        kick='Everything that will be hidden gets wired before it is covered.',
        intro=f'<p>{H.escape(body("wiring"))}</p><p>The drawings, the wire sizes and the cable table are on the <a href="../electric.html">electrical layout page</a>, and every wire has its own diagram, from the power to its end, on the <a href="../wires.html">wire by wire page</a>.</p>',
        steps=['<b>Before the walls and ceiling are covered:</b> run the cables up both walls, across the ceiling and every branch, with grommets in all steel and the 12 V and 120 V in separate looms (at least 2 in apart, crossing at right angles).',
               '<b>Ceiling first (it is hidden first):</b> the four ceiling lights (14 AWG, each row on one slat; their two switches on the passenger wall are fed by WR35, a 14 AWG pair from the lights junction box JB in the couch cabinet, up through the cabinet top, across the ceiling and down the passenger wall run), the soft LED strip (14 AWG, its own 10 A circuit), the roof fan (14 AWG, 5 A) and the A/C feed (a 6 AWG pair, a 100 A fuse at the battery, about 12 ft). At the rear doors plate BX1 (two switches) the + of WR21 goes into a 3 port lever connector with two short jumpers, one to each switch, and the minus wires of WR21, WR22 and WR23 join in a second 3 port connector (drawing EF14 on the electrical layout page); buy two 3 port lever connectors rated 20 A or more and cut two red 14 AWG jumpers about 6 in long with spade terminals. The passenger switch plate BX9 (EP11 and EP14, under the TV next to the sliding door opening) is wired the same way: the + of WR35 into a 3 port lever connector with a jumper to each switch, and the minus wires of WR35, WR33 and WR34 in a second 3 port connector (drawing EF19), so buy two more 3 port connectors and cut two more jumpers.',
               '<b>The 12 V fuse block feed</b> (10 AWG, a 30 A fuse at the bus, about 3 ft) into your 10-way blade fuse block (five ways used: lights 5 A, LED strip 10 A, fan 5 A, pump 10 A, control panel 3 A), then the water pump circuit (14 AWG, 10 A, under the sink) and the control panel circuit (18 AWG, 3 A): each is its own wire from the fuse block, up the driver wall run, across the ceiling and down the passenger wall run to the passenger wall (there is no shared 12 V trunk). The lights feed (WR16, 14 AWG, 5 A) goes up the driver wall run and stops at the lights junction box JB, inside the top of the wall cabinet over the couch at its cab end (on the cabinet side panel, not against the roof steel); the cabinet lights, the rear doors plate, the dinette switch and WR35 all start there.',
               '<b>The 120 V circuits</b> in flexible conduit (14 AWG, every breaker 15 A): the outlets (A: one cable from the AC panel to the couch outlet, and from its box one cable on to the dinette outlet and one down the wall to the TV outlet in box BX8 (74 5/8 to 78 1/2 in along and 56 1/4 to 58 1/2 up, on S6 over the rear end of the kitchen nook, behind the rear of the TV), which feeds the fridge outlet in box BX5 and the counter outlet next to the selector (box BX6), each with its own cable; the couch box BX2 has three cables, so it is the outlet gang of a deep two gang box on S6, with a divider between the outlet and the 12 V switch ED19 beside it for the right couch light (drawing EF21); the three cables are joined to the outlet with lever-connector pigtails), the microwave and the water heater through the selector, your 30 A SPDT center-off rocker, on one shared 15 A GFCI breaker (B/D). One shore inlet (30 A) in the cover plate CP (9 in from the back and 15 3/4 in up, 2 in above the middle of the plate so it clears S2; the plate is cut for it); its 10 AWG cable runs inside the wall above S2 to the hub board at the closet.',
               '<b>With the furring rails:</b> fix the electrical boxes to blocking between the furring rails, and add blocking behind the switch plates and the outlets before the planks go on (the TS-30, the AC panel and the fuse block are on the west face of the gear box). The dinette outlet goes at 34 in up, under the side window frame (not 36).',
               '<b>Last, after the covering is up:</b> the Class T fuse and the shunt (on the closet\'s end panel at 74 in), the bus bars, the inverter and the two chargers on the gear box\'s top plate, the TS-30 transfer switch, the AC panel and the 12 V fuse block (on the box\'s west face, at 49 in), the inverter\'s remote (its 23 ft cable runs from the box up the driver wall run to the couch wall, by the couch outlet), the lights and the plates. The box does not move, so the cables to it are fixed runs with a 6 in loop at each unit.',
               '<b>Test</b> every circuit with a meter before you connect the battery, test the GFCI outlets with their button, and have the 120 V side inspected before you use it.'],
        blocks=[]))
    P.append(dict(slug='insulate', nav='Insulation and floor', title='Insulation and subfloor',
        kick='After the roof and the window are cut and the wiring is in, before anything covers the walls.',
        intro=f'<p>{H.escape(body("insulate"))}</p><p>{H.escape(body("floor"))}</p><p class="sug"><b>Insulation (user, 2026-11-08): Havelock sheep wool for the walls and the ceiling.</b> By the figure Havelock gives it is about R-3.6 per inch, so the ceiling, at most 2 in thick between the ribs, comes to about R-7. None of the wool goes in the nooks (not enough depth). <b>The nooks (user, 2026-11-09): Siless Liner,</b> 157 mil (4 mm) closed cell foam with an aluminum foil face, 36 sq ft, self-adhesive (peel and stick), stuck to the steel behind each nook lining. Keep the wool clear of the opening frames and of the two wall runs, the cable channels at 73 and 76 1/2 in on the walls. <b>Floor (user, 2026-11-08): no new subfloor.</b> The floor already laid down in the van stays, with vinyl sheeting on top. Vinyl sheet is thin, about 1/16 to 1/8 in, so the heights measured up from the floor do not change; tell me the thickness of yours if you want the exact number in the plan.</p>',
        steps=['<b>Insulate between the ribs and in the walls with the Havelock wool,</b> keeping the insulation clear of the opening frames and the wiring, and not past the ceiling plane.',
               '<b>Line the nooks with the Siless Liner</b> (before the nook linings and boxes go in, step 6): wipe the steel clean with alcohol or acetone, cut each piece from a cardboard template first (it grabs on contact and tears if you pull it off to reposition), peel the backing back a little at a time and press from the middle out, then roll it firmly. The roll is 15.74 in wide, so the couch nook\'s back (23 1/2 in tall) takes two strips with the seam taped with aluminum foil tape. It is about 0.157 in thick against the 1/8 in ribs, so the plywood lining squeezes it a hair: no depth is lost. The roll (36 sq ft) is more than the nook backs need, about 15 sq ft.',
               '<b>Prepare the floor, then lay the vinyl sheeting.</b> The floor already laid down in the van stays as the subfloor: clean it, check it is flat and fix any soft or loose spot before the heavy things go on, then lay the vinyl sheeting. Everything else stands on it: the gear box, the couch frame, the counter, the tanks and the battery.'],
        blocks=[]))
    P.append(dict(slug='furring', nav='Furring rails', title='Furring rails, spacer blocks and shims',
        kick='Eight furring rails on each wall, so every plank is held at least every 14 in.',
        intro=f'<p>{H.escape(body("furring"))}</p>',
        steps=[f"<b>Cut the furring rails</b> to the cut list below: the eight main furring rails S1 to S8 are <b>1x4 boards laid flat (3/4 x 3 1/2 in)</b>, {FD['N_PIECES4']} pieces from about {FD['N_STICKS4']} eight-foot sticks; the window frame, the nook frames and cross pieces and the two short jambs VD1 and VD2 behind the shower valve door (they go in with the furring, before the plywood: the Shower pan page) are <b>1x2 (3/4 x 1 1/2 in)</b>, {FD['N_PIECES2']} pieces from about {FD['N_STICKS2']} sticks. Any furring rail over 8 ft is two pieces butted at an attachment dot.",
               f"<b>Cut the spacer blocks and shims:</b> {FD['TOT_BLOCKS']} blocks (3 1/2 in cuts off a 2x4, each 1 1/2 x 3 1/2 on the steel and 3 1/2 out (3 5/8 with the glue): lying on its side on S4 and S6, standing up on S5 and the frames; about {FD['N_2X4']} sticks of 2x4) and {FD['TOT_SHIMS']} thin plywood shims (1/4 in for S7, 5/8 in for S8).",
               '<b>Mark the dots on the steel</b> from the maps below (white dots; dark rectangles are blocks, light dashed squares are shims). Keep every dot on solid steel, clear of the holes.',
               '<b>Glue the blocks to the steel</b> (adhesive, never screws into the van\'s body) at the dots of S4, S5 and S6, the side window frame J1 to J4, the nook frames V1, V2 and V4 and the couch nook frames V5 and V6, with adhesive pads for S1, S2 and S3 (and for V3, which stands straight on the rib), and hold them until cured.',
               '<b>Fix the furring rails to the blocks:</b> glue and a #8 x 1 1/2 in screw through the furring rail into each block (the 3 1/2 in furring rail lies on the block\'s full height). S7 and S8 sit on their shims.',
               f"<b>Around the side window (driver side):</b> once you have measured the real hole (it is already cut), fit the four frame pieces (the two jambs {fr16(FD['FR_Z1'] - FD['FR_Z0'])} in long, the sill and the head {fr16(FD['WIN_CW'])} in), each on three blocks. S5 and S6 stop at the jambs: each has a piece that ends at {fr16(FD['WL'])} in and a short piece of {fr16(154 - FD['WR'])} in past the window (S6's long piece starts at the back; S5's starts at the couch nook, next step).",
               f"<b>Behind the couch (driver side):</b> the couch is {FD['COUCH_LEN']} in long, {FD['COUCH_X0']} to 74 in, and the wall behind it has a nook {FD['CN_X0']} to {FD['CN_X1']} in along and {fr16(FD['CN_OZ0'])} to {fr16(FD['CN_OZ1'])} in up in the wall covering (the lower band ends at 29 1/2 and the sheets above it start 1/8 in higher), over the pans of the steel, for the back cushion to tilt into. S6 is its top edge and S4 its floor (S4's top edge, {fr16(FD['CN_FLOOR'])} up; its face shows below it), so both stay as they are. <b>Leave S5 out</b> from the back to {fr16(FD['CN_X1'] + FD['FRAME_W'])} in, and put in two 1x2 frames, V5 ({fr16(FD['CN_X0'] - FD['FRAME_W'])} to {fr16(FD['CN_X0'])} in along) and V6 ({fr16(FD['CN_X1'])} to {fr16(FD['CN_X1'] + FD['FRAME_W'])} in), each {fr16(FD['CN_OZ1'] - FD['CN_FLOOR'])} in long between S4 and S6 and on three blocks. Then line the nook with 1/4 in plywood: a back glued to the ribs, a floor on S4, a ceiling under S6 and a side at each end (the drawings and steps are below the block chart). The opening is cut in the plywood walls later.",
               '<b>Check the line:</b> every furring rail\'s back should sit on one line, 3 3/4 in off the body, so the planks lie flat 4 1/2 in off it.',
               '<b>Passenger side:</b> the furring rails stop at the sliding door opening (104 in) except S8; S5 is cut away at the two nooks; then add the nook frames V1 to V4 and the two floor cross pieces (X1 under the shower nook and X4 under the counter nook, top edge at 40; both nooks have S6 for their ceiling: the shower nook is 41 to 55 1/4 in up and the counter nook 40 to 55). No window on this side. <b>Then build the two nooks\' plywood backs and sides</b> (NL1 to NL6, the drawing and steps are below the couch nook\'s), before the plywood walls go on: a 1/4 in back glued to two 1/4 in sides, the sides glued and nailed to the frames.',
               '<b>The ceiling furring strips</b> (CB1 to CB6: six strips, 1/2 in thick, running the whole length of the ceiling under the steel ribs, drawn and listed on the Ceiling page, the next one) go in before the walls are covered, and before the ceiling plywood. They lower the finished ceiling by 1/2 in.'],
        blocks=[BM['flat_html'](FD), BM['block_html'](FD), BM['attach_html'](FD), BM['nook_html'](FD), BM['pnook_html'](FD), _md(cut), A, D]))
    P.append(dict(slug='ceiling', nav='Ceiling', title='Ceiling covering',
        kick='Ceiling before walls, so the wall sheets finish against it.',
        intro=f'<p>{H.escape(body("cover").split("Walls:")[0].strip())}</p>' + table(['^Covering$', 'Ceiling furring strips', 'Round lights', 'Roof fan cutout', 'Air conditioning cutout']),
        steps=['<b>Furring strips first (CB1 to CB6):</b> six strips, 1/2 in thick and 2 1/2 in wide, running the whole 160 in of the ceiling lengthwise, screwed to the bottoms of the steel ribs; listed under the drawing. Each strip is three pieces, 23 1/8, 75 5/8 and 61 1/4 in long, joined on the middle of rib 1 and rib 4 (never at the plywood seams, which are on rib 3 and rib 5), so twelve 8 ft sticks in all (one 4 x 8 ft sheet of 1/2 in plywood ripped to 2 1/2 in gives 19). They run across the van, centered, at 4 1/4, 14, 24 1/4, 43 5/8, 51 and 63 3/4 in from the driver wall: CB1 and CB2 under the wall-top trim, their outer edges on the plywood edge, CB3 under the long plywood seam, CB5 and CB6 on each side of the fan and A/C openings, CB4 between CB1 and CB5. Lay each strip flat against the rib bottoms (it tilts with the roof near the walls), pull it straight with a string line, and screw it to every rib it crosses with two self-drilling screws about 1 in apart; at a joint each piece takes its own half of the rib, its screws 3/4 in from the rib\'s middle. The strips lower the finished ceiling by 1/2 in: the cables run in the 2 in bays above them, so nothing needs a gap, and the wool goes in after the strips and before the plywood.',
               '<b>Plywood next:</b> 3 sheets of 3/16 in plywood on the strips, cut around the fan and the A/C openings (their frames are already in from the roof step). Cut six pieces: 59 3/4, 68 and 32 1/4 long, each 48 wide, and the same three 14 wide, with the seams across the van at 59 3/4 and 127 3/4 in from the rear doors and the long seam (51 in across) over CB3; no seam crosses a light hole or an opening. Screw the plywood into the strips about every 8 in with 5/8 in screws with washers (they go through the 3/16 in plywood and 7/16 in into the strip), and leave a 1/16 in gap at each seam. Diagram H shows the six pieces and the order they go up.',
               '<b>Lights:</b> the four round lights are Acegoo 12 V slim pucks (2 3/4 in across, 1/2 in thick, held by two spring clips). Each goes in a 2 1/4 in hole through the plywood, centered on a 3 in slat and 2 in clear of the ribs: the shower light and the countertop and sink light on the slat at 58 in across, and two in the center row on the slat at 34 in across (35 7/8 and 102 1/8 from the rear doors). The clips only reach behind thin plywood, not the slat and plywood together (15/16 in), so the slat is cut away 3 in at each light and the puck clips into the plywood alone; its face then sits about 5/8 in behind the slat faces. Cut the hole, pull the wire through it, then clip the puck in. The shower light is wet rated; all four are on plain on/off switches, not dimmers: the shower light on the rear doors plate, the countertop and sink light and the two center-row lights (which share one rocker) on the plate under the TV.',
               '<b>Hang the driver side wall cabinets and the closet before the slats</b> (the Wall cabinets page and the Closet and dinette page): they reach the plywood, so the slats stop at their fronts and none are glued under them.',
               '<b>Slats:</b> 15 rows of cedar slats, 3 x 3/4 in with 1 in gaps (1 1/2 in at each side), glued to the plywood, each full one from 14 ft stock, or shorter slats in the plan\'s "for now" option. The two slats with lights (at 58 and 34 in across) each have 3 in gaps cut at the lights. The driver side cabinets (0 to 74 and 89 to 154 in along, 14 in deep) and the closet (25 deep) reach the plywood, so the slats stop at their fronts and the list is cut down: of the 15, nine run the full 160 in, three (at 16 1/2, 20 1/2 and 24 1/2 in across) stop at the closet and are two pieces each, 80 and 65 in long, and the three nearest the driver wall (4 1/2, 8 1/2 and 12 1/2 in across) are only 6 in stubs at the rear doors. That is 12 sticks of 14 ft, not 15 (the Slats row under the drawing).',
               '<b>Cut the slats at the fan and A/C openings;</b> each ends at a framed curb. The strips add 1/2 in under the ribs, so the finished ceiling is now 1/2 in lower than the curbs were built for: the fan curb (2 15/16 tall) stops 1/2 in short of the slat faces, so glue a ring of the same 1/2 in material, 3/4 in wide, under each curb; check the A/C curb against the new finished plane (1 7/16 below the rib bottoms) before it is mounted. Cut the 3 in gaps at the four lights too, centered on the light holes.',
               '<b>The soft LED strip</b> has three runs on its own circuit: the passenger side and the back run along the ceiling edge, and the driver side run on the top front edge of the driver side wall cabinets (user, 2026-11-28), behind a 1 in lip, aimed up at the ceiling; over the closet (74 to 89 in) there is no cabinet to mount it on, so it is fixed to the plywood there.'],
        blocks=[G]))
    P.append(dict(slug='walls', nav='Walls', title='Wall planks and floor-to-ceiling walls',
        kick='After the ceiling, so the sheets finish against it.',
        intro=f'<p>{H.escape("Walls: " + body("cover").split("Walls:")[1].strip()) if "Walls:" in body("cover") else ""}</p>' + table(['Floor-to-ceiling wall']),
        steps=['<b>Seal and finish both faces of every sheet first</b> (a clear water-based finish or hardwax oil), before you hang it.',
               f"<b>Cut the pieces to the layout below</b> (WS1 to WS9; the figure shows both walls with the furniture in light outlines): on the driver side the first course behind the couch is the <b>lower band WS1</b>, {fr16(FD['BAND_X1'] - FD['BAND_X0'])} x {fr16(FD['BAND_H'])} in, from the rear-door edge to mark {fr16(FD['BAND_X1'])} (1 in inside the closet's east face), with the wheel well cut out of its bottom edge (42 to 76: the base and the 7 1/2 in height are measured, the slope is my guess, so scribe the real edge); the sheets above it, WS2 and WS3, start 1/8 in higher at {fr16(FD['CN_OZ0'])} and have the nook notched out of their bottom edges. Hang the band first, then the sheets above.",
               '<b>Hang the sheets floor to ceiling,</b> glued to every furring rail, with a screw and a finish washer about every 8 in and 1/16 in between sheets; the passenger side starts at the 0 mark (a wall stands at the back of the van): its joints fall at 48, 96 and 144 in and WS6 has a 6 1/2 x 7 in notch in its bottom corner for the wheel well; the driver side starts at the rear-door edge and its joints fall at 42, 88 and 136 in (the lower band WS1 ends at 88, behind the closet, and the sheets next to it meet it there).',
               '<b>Stand the four 3/4 in floor-to-ceiling walls</b> (W1 closet end, W2 behind the driver seat, W4 counter side of the fridge, W5 between the shower and the fridge, 36 to 36 3/4 in and 24 in out) on the finished floor and fix them to the framing; the dinette backs lean on W1 and W2. W5 is the cab end of the shower stall (it replaced the cab-end curtain on 2026-11-14): the stall\'s other two open sides, the rear end and the front, are curtains (the Wet bath page).',
               '<b>Then cover the corners and edges</b> (the table below): after the sheets are up and before the cabinets, so the cabinets and the trim meet cleanly.'],
        blocks=['<h3>The layout of the wall plywood, both sides</h3>' + WP['wallply_svg'](FD), '<h3>The eight finishes, drawn to scale</h3>' + TR['trim_html'](), WALL_TRIM]))
    P.append(dict(slug='heavy', nav='Battery and tanks', title='The heavy low things: battery and tanks',
        kick='Heavy things go in before the cabinets that would block the way.',
        intro=f'<p>{H.escape(body("heavy"))}</p>' + table(['^Battery$', 'Wheel well', 'Fresh water tank', 'Hot water tank', 'Grey water tank']),
        steps=['<b>Battery</b> on the floor next to the driver-side wheel well, on its aisle side, 1 in from the closet (52 to 73 in from the back), with the gear box\'s top plate 2 1/4 in over it (the battery top at 9 1/2 in, the plate at 11 3/4): the gear box goes over it afterwards.',
               '<b>The fresh water tank</b> on the floor at its place on the passenger side (see the table), then the hot water tank sitting on top of it (on a 3/4 in board that spreads its weight: it is very light empty), before the counter and the sink cabinet go up.',
               '<b>Then the gear box</b> (next page), then the couch frame that stands beside and over it, then the couch bed and cushions, then the counter and the drawers.'],
        blocks=[]))
    P.append(dict(slug='gear-box', nav='Gear box', title='The two parts: the gear base (stays) and the couch base (lifts out); the gear box',
        kick='After the battery is in; the couch frame is built afterwards and does not rest on it.',
        intro='<p>The gear sits on a plywood box with the battery under it (user, 2026-11-30: "The box with the gear has a top and two sides only that go under the top. Then the parts are on top and on the left side of it with the battery under. The dimensions are 25 wide x 20 deep x 17 high", the height including the gear; it replaced the two-panel cabinet with a tray). It is a top plate on two sides, with no back and no front, its east side against the closet\'s outside wall, the wheel well under its back and the TS-30, the AC panel and the fuse block on its west face. A loose lid in the deck is over it and the hanging leaf of the couch over its front. The couch base does not rest on it.</p>', steps=[], blocks=[C6, C4]))
    P.append(dict(slug='couch-frame', nav='Couch frame', title='The removable couch: frame, back legs and deck',
        kick='After the gear box: the frame stands on its own and the deck is over the box.',
        intro='<p>The couch is a separate piece, built apart from the gear box: a ladder of 2x4 rails with its deck on top that stands on three back legs (8, 20 if needed, and 41 in from the back; the couch starts at 5 in; user, 2026-12-01: legs that you screw into the furring rails on the wall and unscrew to take the couch out), three front posts (the east one in a floor socket screwed to the floor beside the closet), so, once the legs\' wall screws are out and its leaf and the gear lid are off, it lifts up and out of the van in one piece (about 45 lb: two people, one with a hand in the handhold under the half-moon backboard at the rear-door end (drawn; the handholds under it are not) and one in the lid\'s opening) and goes back the same way (the legs screwed to the wall again). The next page has the leaf, legs and cushions that go on the deck.</p>', steps=[], blocks=[C5]))
    P.append(dict(slug='couch', nav='Couch bed', title='The couch bed: leaf, legs and cushions',
        kick='Last of the couch: it goes on the deck of the frame.',
        intro='<p>The couch is 69 x 26 in (5 to 74 in from the back mark: it lost 5 in at the rear end for the nook behind it), with the deck 19 3/4 to 20 1/2 in up (as built, user, 2026-12-11; 2 3/4 in higher than the plan before 2026-11-29, so that the 19 1/2 in leaf can hang from the underside of its front edge, as long as its hinge is high) and the seat cushion straight on it (seat top 25 1/2 in). It sits on the removable frame of the last page, over the gear box (it does not touch it). The bed makes up with a hanging leaf (five loose-pin hinges, so it lifts off) that swings up level with the deck, and four pine legs that lie flat on its back drop to upright by themselves (they are folded again with one cord from the east end; user, 2026-12-01).</p>' + table(['Bed / couch', 'Wheel well']),
        steps=['<b>Deck:</b> 3/4 in plywood, 69 x 24 1/2 in in four pieces around the opening for the gear lid (diagram C4), with the 3/4 x 1 1/2 in hardwood hinge strip glued edge to edge along its front (69 x 26 in all, diagram C5), on the frame (the last page), 19 3/4 to 20 1/2 in up; check its front edge carries a person before the cushions go on (the front rail runs the whole length right behind the strip).',
               '<b>Leaf:</b> 3/4 in birch plywood, 19 1/2 x 68 3/4 in, a plain slab; hinge it to the underside of the hinge strip (the deck\'s 3/4 x 1 1/2 in hardwood front rim, which the rails stand 1 1/2 in behind, so the hinge halves lie on bare strip) with five 3 1/2 in loose-pin butt hinges, one half screwed up into the strip and the other on the inner face of the leaf, 14 3/4 in apart (centers 5, 19 3/4, 34 1/2, 49 1/4 and 63 3/4 in from the rear end), #8 x 5/8 in screws in every hole, and two stainless rods through the hinges\' knuckles instead of their own pins (the long one through hinges 1 to 3 pulls out toward the rear doors, the short one through hinges 4 and 5 pulls out toward the closet; a shaft collar on each rod\'s inner end keeps it from walking out while driving). It hangs down over the front of the couch and stops 1/4 in off the floor; two turn buttons or magnetic catches on two of the front posts (the west one and the east one; my suggestion) hold its lower edge while driving. To take the leaf off, loosen the two collars, pull the two rods out and lift it away (about 33 lb with its legs). Cut the 4 x 12 in opening for the vent grille in it (48 7/8 to 60 7/8 in from the leaf\'s rear end, 3 in under the hinge line, clear of the legs and cords on the back of the leaf) and glue the louvered grille on from the inside face (it has no screw holes); the sizes are on diagram C3 and in the plan\'s Air for the gear check.',
               '<b>Legs (user, 2026-12-01: wood legs, pine; no slots in the leaf):</b> four pine legs, 1x2 (3/4 x 1 1/2 in as sold), 18 5/8 in long (18 1/4 in below the 1/4 in pin) with a 1 in leveling foot set once, each lying flat on the back of the leaf along the free edge on a bracket of two pieces of 1 in angle (feet outward, uprights 1 9/16 in apart, a pin bolt and a stop bolt; user, 2026-12-04) (legs 1 and 3 are 3 1/2 in up from the free edge and land 42 in out; legs 2 and 4 are 8 in up and land 37 1/2 in out; legs 1, 2 and 3 fold toward the closet and leg 4 toward the rear doors); with the leaf level gravity drops them to upright onto their stops.',
               '<b>The cord (user, 2026-12-01: everything from the hallway at the east end):</b> one cord from each leg\'s foot through ring eyes in a corridor 5 3/4 in up from the free edge to the east end and back to one knob, with a cam cleat: pull the knob about 14 in and cleat it to fold all four legs flat, lift the cord out of the cleat once the leaf is level to drop them. Not tested: build one leg first (diagram C3 and the Couch base steps).',
               '<b>Catches:</b> two magnetic catches hold the hanging leaf against the front of the couch while driving: a block with a pot magnet on the west post and on the east post, 12 in up, and a steel plate on the leaf\'s back face in front of each (the Couch base steps page shows them).',
               '<b>Cushions:</b> the seat cushion 5 in thick, and the back cushion 5 in thick and 19 1/2 in tall in one piece, leaning back 12 degrees into the nook behind the couch, with its base about 1 3/8 in out from the wall (the seat is then about 19 1/2 in deep); check the seated headroom (a seated 6 ft head is at 62 1/2 in, 1 in into the wall cabinet over the couch, whose bottom is at 61 1/2 in up). The seat cushion stays on the deck all the time; only the back cushion moves for the bed.'],
        blocks=[C, Bd]))
    P.append(dict(slug='couch-base', nav='Couch base steps', title='Building the couch base, step by step',
        kick='The whole couch base in building order, one drawing for each step (user, 2026-11-30).',
        desc='The removable couch base built step by step with a drawing for each step: the frame, the deck, the hinge strip, the lid, the leaf, the legs, the cord and the hinges.',
        intro='<p>The couch frame, deck, lid, leaf, legs, cord and hinges on the earlier pages, put in the order you build them, with a picture for each step.</p>', steps=[],
        blocks=[CSN['couchsteps_html']()]))
    P.append(dict(slug='pan', nav='Shower pan', title='Shower pan: set it, drain it, line the stall',
        kick='Passenger side, rear end: after the walls are framed and the subfloor is down, before the toilet, the curtains and the nook.',
        intro='<p>You bought the pan (36 x 24 in), so this page is about setting it, not building it: bed it, drain it through the floor at the rear-door end, test it, then line the back wall of the stall (the plywood on the passenger wall, and the shower nook) with ONE solid 4 x 8 ft sheet of PVC paneling, with no joints, and seal every edge with flexible sealant. The shower valve is mounted on a small hinged door in the sheet, held shut by four stainless screws, so that its back, its two elbows and the lines can be reached for a leak without taking the wall apart. Only the back wall is lined: the cab end of the stall is the wall W5 (it stands just past the pan, 36 to 36 3/4 in, so the sheet stops against its face with a 1/16 in gap and a sealant line) and the other two sides, the rear end and the front, are curtains, so there is no corner to line. The lining is PVC paneling, as you chose. Two things are still guesses until you measure: how far out from the wall the drain hole is (5 in from the rear end is yours; 12 out, the middle, is mine) and how tall the pan\'s lip is against the wall; and the thickness of the sheet (5/16 in is a placeholder: a 4 x 8 sheet is often thinner). Change them in the plan\'s sizes and the drawings and checks follow.</p>' + table(['Shower \\(fixed pan', 'Shower wall paneling', 'Shower valve door']),
        steps=PN['STEPS'], blocks=[PN['pan_html']()]))
    P.append(dict(slug='bath', nav='Wet bath', title='Wet bath: stall, toilet and nook',
        kick='Passenger side, at the rear end; it needs the passenger-side furring rails and the walls first.',
        intro=table(['Shower', 'Toilet', 'Shower curtains']),
        steps=[fp.replace('<p class="sug">', '').replace('</p>', ''),
               '<b>Frame the shower nook</b> between the nook frames V1 and V2 (the furring page), 8 7/8 to 24 1/2 in from the back (15 5/8 in long; it is not centered on the 36 in stall). Its 1/4 in plywood back and two sides (NL1 to NL3, the Furring page) go in before the wall plywood and the PVC. The cab end of the stall, next to the fridge, is the wall W5.',
               '<b>The pan</b> (36 x 24 in, 3 in curb, bought, fixed) is set, drained and tested, and the back wall lined with PVC paneling, on the previous page, before this one.',
               '<b>Plumb it:</b> the shower plumbing is to the left of the nook in the passenger-wall view (the cab side), around 30 in along the wall: the head at 29 in from the back and 70 up, and the valve under it at 29 in along and 36 up, over the toilet end (the head is a hole through the paneling, sealed behind its flange; the valve is mounted on the small hinged valve door, so its back and its two elbows are behind the door, 8 to 12 in of spare PEX behind it and a shutoff on each line in the sink cabinet); the hot and cold lines rise beside the valve between the blocks of S4, and the feed to the head rises straight up from the valve between the same blocks; the drain runs from the rear-door end of the pan to a tank under the van (the grey tank\'s place is not set).',
               '<b>Curtains on two sides:</b> bend the ceiling rail to an L, 1 1/2 in inside the pan\'s edge (34 in along the front, ending 1/2 in short of the wall W5, and 22 1/2 in down the rear end), fix it up into the ceiling slats, and hang the two curtains from it so they overlap 6 in in the middle of the front, with small weights in the hems, inside the curb (diagram E3). Pull them aside to the two ends when you are not showering.',
               '<b>Toilet:</b> the Reliance Fold-To-Go stays set up on the pan at the cab end (19 1/2 to 34 in, its back about 2 in short of the cab-end wall W5), sideways.',
               '<b>Nook contents:</b> a shelf, toilet paper and bottles (no towel bar: you took it out; keep the paper out of the splash). The nook has no front lip, so water runs out over the open edge: screw an eye into each end of the nook and stretch a bungee cord across the front, about 5 1/2 in above the shelf board, to keep the bottles from falling out.'],
        blocks=[E3]))
    P.append(dict(slug='kitchen', nav='Kitchen side', title='Counter, sink, fridge and the rest of the passenger side',
        kick='After the heavy tanks, before the wall cabinets.',
        intro=table(['Cabinet / counter', 'Nook \\(P6', 'Fridge', 'Shelf over the fridge', 'Microwave', 'TV', 'Sink', 'Drawers', 'Lower drawers', 'Trash can', 'Drain jug', 'Paper towel', 'Dish towel', 'Floor-to-ceiling wall W4']),
        steps=[fp.replace('<p class="sug">', '').replace('</p>', ''),
               '<b>Stand W5</b> (36 to 36 3/4 in, 24 in out) and <b>W4</b> (58 to 58 3/4 in), and the fridge platform between them, then the tall fridge (it stands in the bay from 36 3/4 to 58 in, clear of both walls) and the shelf over it for the microwave.',
               '<b>Build the counter cabinet</b> from 58 in to the sink (the angled front) with the drawers and the trash can pull-out, and the sink cabinet over the fresh water tank.',
               '<b>Counter top, sink and faucet,</b> then the nook for the jars (72 to 90 in along, 40 to 55 up; its 1/4 in plywood back and sides NL4 to NL6 are already in, from the Furring page), the TV, the paper towel holder and the dish towel hook.',
               '<b>Fit the pump</b> under the sink, close to the water heater (on the inside of the sink cabinet\'s rear end panel), then connect the supply lines (two 1/2 in PEX lines to the shower valve).'],
        blocks=[E]))
    P.append(dict(slug='closet-dinette', nav='Closet and dinette', title='Closet and dinette',
        kick='Driver side, cab end of the couch.',
        intro=table(['^Closet$', 'Closet door', 'Dinette', 'Side window', 'Floor-to-ceiling wall W1', 'Floor-to-ceiling wall W2']),
        steps=[fp.replace('<p class="sug">', '').replace('</p>', ''),
               '<b>Closet:</b> 15 x 25 in, starting at 74 in from the back (right at the end of the couch); the side panel next to the couch is the couch\'s end panel (26 deep). It goes up to the plywood ceiling like the wall cabinets (user, 2026-11-29), so hang it right after the ceiling plywood and before the slats: the top and the sides are cut to the curve of the roof, 74 13/16 in up at the wall and 78 15/16 in up at the front (25 in out).',
               '<b>One rod</b> along the wall at 71 in up, then the four drawers under the clothes (each 7 5/16 in tall), and the one door above them on the bed-side hinge; the door goes up with the closet, 30.65 to 78.69 in up (48 1/16 in tall; it was 43 11/16).',
               '<b>Dinette:</b> two benches (19 1/2 x 28 in, seat 17 1/2 in up) and a table (26 x 28 in, 29 in up); the backrests stand at the ends, against W1 and W2.'],
        blocks=[]))
    P.append(dict(slug='cabinets', nav='Wall cabinets', title='Wall cabinets, doors and the fold-out table',
        kick='The driver side cabinets go up right after the ceiling plywood and before the slats, up to the plywood; the rest of this page comes last.',
        intro=f'<p>{H.escape(body("cabinets"))}</p>' + table(['Overhead cabinets', 'Cabinet doors', 'Fold-out table', 'Foot ledge', 'Entry']),
        steps=['<b>Hang the driver side wall cabinets as soon as the ceiling plywood is up, before the slats</b> (user, 2026-11-28): they go all the way up to the plywood. Scribe the backs to the leaning wall (or fill the wedge) and cut the tops and the sides to the curve of the plywood ceiling: it is 74 13/16 in up at the wall and 77 7/16 in up at the front of a 14 in deep cabinet, so over the couch (61 1/2 in up, user, 2026-12-12; it was 60 13/16, 14 in tall from the ceiling down, on 2026-12-10) the cabinet is 13 5/16 in tall at the wall and 16 in at the front, and over the dinette (63 in up) 11 13/16 in at the wall and 14 7/16 in at the front. The slats then stop at the cabinet fronts. The soft LED strip goes on the top front edge of these cabinets (the Ceiling page); run its feed wire before the cabinets go up.',
               '<b>Doors:</b> three per cabinet, flip-up, with 1/8 in gaps; over the couch 11 1/2 in tall (62 to 73 1/2 in up), on the dinette side 10 in tall (63 1/2 to 73 1/2 in up); the pulls are black.',
               '<b>Fold-out table</b> at the cab-side end of the sink cabinet, with its foot ledge hinged under it.'],
        blocks=[]))
    P.append(dict(slug='finish', nav='Finish and test', title='Finishing and checking',
        kick='The last things, and the checks that tell you it works.',
        intro='<p>This is a checklist more than a build step: the work is done when each line is true.</p>',
        steps=['Cushions on, the leaf hanging over the front with its four legs folded flat on its back and the magnets caught.',
               'The gear lid lifts out of the deck and back in without rocking, every unit and terminal is reachable from above, and the leaf lifts off its hinges; the couch frame lifts out in one piece and sits back over the cabinet.',
               'Every circuit tested with a meter, the GFCI outlets tested, the 120 V side inspected.',
               'The roof fan and the air conditioner run, the seals around them hold water, the window is sealed.',
               'Open every door and drawer in turn: the closet door and drawers, the trash can, the fridge door, the fold-out table; check the walkway they leave.',
               'Re-read "Does it fit?" on the interactive plan: nothing red, and you are happy with what is amber.'],
        blocks=[]))
    # ---- compose ----
    GUIDE = []
    for n, p in enumerate(P, 1):
        GUIDE.append(dict(n=n, slug=p['slug'], nav=p['nav'], title=p['title'], kick=p['kick'], ext=p.get('ext'), also=p.get('also'), desc=p.get('desc', ''),
                          file=p.get('ext') or f"{n:02d}-{p['slug']}.html"))
    head = sides[:sides.index('<body>')]
    head = re.sub(r'<title>.*?</title>', '<title>__TITLE__</title>', head, count=1)
    scripts = ''.join(re.findall(r'<script[^>]*>.*?</script>', sides[sides.index('<body>'):], re.S))
    extra_css = ('<style>.gk{color:#5F5E5A;margin:-4px 0 14px}.steps{padding-left:22px}.steps li{margin:0 0 9px}.sug{color:#5F5E5A;font-size:14px;border-left:3px solid #D3D1C7;padding:2px 12px;margin:10px 0}'
                 '.rt td,.rt th{vertical-align:top;padding:5px 12px 5px 0;font-size:13px}.rt td:last-child{min-width:260px}.gp{display:flex;flex-wrap:wrap;justify-content:space-between;gap:10px;margin:28px 0 8px}'
                 '.gp a{padding:8px 14px;border:1px solid #B4B2A9;border-radius:18px;text-decoration:none;color:#185FA5}.gp a:hover{border-color:#2C2C2A}h1 .gn{color:#5F5E5A;font-weight:400}</style>')
    def href(g, from_build=True):
        return (('../' if from_build else '') + g['file']) if g['ext'] else (g['file'] if from_build else 'build/' + g['file'])
    PAGES = {}
    for i, (p, g) in enumerate(zip(P, GUIDE)):
        if g['ext']: continue
        prev = GUIDE[i - 1] if i else None
        nxt = GUIDE[i + 1] if i + 1 < len(GUIDE) else None
        foot = '<div class="gp">' + (f'<a href="{href(prev)}">&larr; {prev["n"]}. {H.escape(prev["nav"])}</a>' if prev else '<span></span>') + (f'<a href="{href(nxt)}">{nxt["n"]}. {H.escape(nxt["nav"])} &rarr;</a>' if nxt else f'<a href="index.html">Back to the build guide</a>') + '</div>'
        parts = [f'<h1><span class="gn">Step {g["n"]} of {len(GUIDE)}</span><br>{H.escape(g["title"])}</h1><p class="gk">{H.escape(g["kick"])}</p>']
        if p['intro']: parts.append(p['intro'])
        if p['steps']:
            parts.append('<h2>Steps, in order</h2>' + ol(p['steps']))
        if p['blocks']:
            parts.append('<h2>Drawings and numbers</h2>' if p['steps'] else '')
            parts.extend(p['blocks'])
        parts.append(foot)
        doc = head.replace('__TITLE__', H.escape(g['title']) + ' - Van build guide').replace('</head>', extra_css + '</head>', 1) + '<body><!--NAVS-->' + '\n'.join(parts) + scripts + '</body></html>'
        PAGES[g['file']] = doc
    # the index: every part in order, first to last
    items = ''.join(f'<li><a href="{href(g)}"><b>{H.escape(g["title"])}</b></a><br><span class="gk">{H.escape(g["kick"])}</span></li>' for g in GUIDE)
    idx = (head.replace('__TITLE__', 'Van build guide').replace('</head>', extra_css + '</head>', 1) + '<body><!--NAVS--><h1>Van build guide</h1>'
           '<p>Every part of the build on its own page, from the first thing to do to the last. Use the numbered bar under the main bar to jump to a part, or the links at the bottom of each page to go to the next. '
           'The order is a suggestion made from the plan (the same nine steps as the Build order on the interactive plan, with the parts that came later put in their place); the numbers on each page come from the plan\'s own sizes.</p>'
           f'<ol class="steps">{items}</ol>'
           '<p class="sug">To put this online: upload everything in this folder (the files and the folders next to this one) to any web host, keeping the folder structure. There is nothing to install; open <b>index.html</b>. Every page asks search engines not to list it.</p></body></html>')
    PAGES['index.html'] = idx
    return GUIDE, PAGES


GUIDE_CSS = ('<style>.guidenav{display:flex;flex-wrap:wrap;gap:3px 5px;align-items:center;margin:0;padding:6px max(12px,env(safe-area-inset-left,0px));font:13px/1.3 -apple-system,"Segoe UI",system-ui,sans-serif;background:#fff;border-bottom:1px solid #cfcbbd;color:#26241f}'
             '.guidenav b{margin-right:4px;color:#5F5E5A;font-weight:600}.guidenav a{color:#185FA5;text-decoration:none;padding:3px 8px;border-radius:12px;white-space:nowrap}.guidenav a:hover{background:#e3e0d4}'
             '.guidenav a[aria-current=page]{background:#185FA5;color:#fff;font-weight:600}@media (prefers-color-scheme:dark){.guidenav{background:#1b1a17;border-bottom-color:#4a473e;color:#ece9e0}.guidenav a{color:#8fc2f0}.guidenav a[aria-current=page]{background:#8fc2f0;color:#1b1a17}}</style>')


def guide_nav(GUIDE, cur, from_build):
    """the numbered bar of the parts; cur is a slug, or None"""
    def hr(g): return (('../' if from_build else '') + g['file']) if g['ext'] else (g['file'] if from_build else 'build/' + g['file'])
    return ('<nav class="guidenav" aria-label="Build guide, in order"><b>Build order:</b>' +
            f'<a href="{"index.html" if from_build else "build/index.html"}"' + (' aria-current="page"' if cur == 'index' else '') + '>All</a>' +
            ''.join(f'<a href="{hr(g)}"' + (' aria-current="page"' if g['slug'] == cur else '') + f'>{g["n"]} {H.escape(g["nav"])}</a>' for g in GUIDE) + '</nav>')
