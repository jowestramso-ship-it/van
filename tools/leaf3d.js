/* Builds ../leaf3d.html: the bed leaf and its five loose-pin hinges in 3D, made at the user's word ('show me how the hinges work and how to remove the bed portion via 3d', 2026-11-30).
   It is its own small page, like tray3d.html and valve3d.html, and build.sh runs it. The page loads three.js r128 from cdnjs.
   Numbers are the plan's (shelfdata.py, leaf.py, couchmod.py, twoparts.py): deck 20 1/4 to 21 up, 26 deep, the hanging leaf 3/4 in plywood x 20 x 68 3/4, five 3 1/2 in loose-pin butt hinges
   with centers 5, 19 3/4, 34 1/2, 49 1/4 and 63 3/4 in from the rear end of the leaf, four legs (12 5/8 in bar + 7 3/4 in screw-out foot) in 1 1/2 x 13 in slots 1 in from each end and evenly
   between, the pin of each leg 3 in from the free edge. So change both if those numbers change.
   The deck's front 1 1/2 in is the hardwood hinge strip the hinge halves screw up into (user, 2026-11-30: 'Add a blocking strip under the deck edge for the hinges'; it is let into the deck edge, so the
   hinge line and the 20 in leaf do not change), the rails and posts stand behind it and the front rail runs the whole 69 in right behind it (shelfdata.py HS_*; ia_core.js L.cmod). The frame stands on the wall blocks, two posts and a cleat on the closet; the gear box (a top plate on two sides) is under the deck and does not touch it.
   Units are inches. Scene X runs along the wall like the plan's x (the rear doors at 0, the closet at 74), Y is up, Z is out from the wall into the aisle (the plan's y).
   Run:  node tools/leaf3d.js     (with SC set it also writes SC/three3d/leaf3d_local.html, which loads a local three.js for stills, and SC/leaf3d/index.html for the artifact) */
const fs = require('fs');
const CDN = 'https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js';

const css = `
:root { --bg: #f6f4ee; --fg: #23211c; --mut: #5f5e5a; --card: #fff; --line: #d3d1c7; --acc: #185FA5; }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { --bg: #1d1f23; --fg: #ecebe6; --mut: #a8a79f; --card: #272a30; --line: #3d4047; --acc: #7db4ff; color-scheme: dark; } }
:root[data-theme="dark"] { --bg: #1d1f23; --fg: #ecebe6; --mut: #a8a79f; --card: #272a30; --line: #3d4047; --acc: #7db4ff; color-scheme: dark; }
body { margin: 0; background: var(--bg); color: var(--fg); font: 15px/1.5 -apple-system, "Segoe UI", system-ui, sans-serif; }
.wrap { max-width: 1180px; margin: 0 auto; padding-block: 16px; padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); }
h1 { font-size: 24px; margin: 4px 0 2px; } .lead { color: var(--mut); margin: 4px 0 12px; max-width: 74ch; }
.bar { display: flex; flex-wrap: wrap; gap: 8px 10px; align-items: center; margin: 8px 0; }
.bar button { font: inherit; padding: 6px 12px; border: 1px solid var(--line); border-radius: 8px; background: var(--card); color: var(--fg); cursor: pointer; text-align: left; }
.bar button.on { border-color: var(--acc); color: var(--acc); font-weight: 600; }
.bar .sep { color: var(--mut); font-size: 13px; margin-left: 6px; }
.bar label { display: inline-flex; gap: 6px; align-items: center; }
.stage { position: relative; border: 1px solid var(--line); border-radius: 10px; overflow: hidden; background: #e9eef3; touch-action: none; }
.stage canvas { display: block; width: 100%; height: 100%; }
.lbl { position: absolute; transform: translate(-50%, -100%); padding: 0 5px; font-size: 11px; line-height: 1.3; font-weight: 600; background: rgba(255,255,255,.93); color: #1b1a17; border: 1px solid #888; border-radius: 4px; pointer-events: none; white-space: nowrap; }
.lbl.hng { border-color: #B45309; } .lbl.leaf { border-color: #185FA5; } .lbl.fix { border-color: #555; } .lbl.pin { border-color: #d93025; }
.step { margin: 10px 0; padding: 10px 14px; border-left: 4px solid var(--acc); background: var(--card); border-radius: 0 8px 8px 0; max-width: 90ch; }
.step b { display: block; margin-bottom: 2px; }
.key { display: flex; flex-wrap: wrap; gap: 6px 18px; font-size: 13px; color: var(--mut); margin: 8px 0; }
.sw { display: inline-block; width: 12px; height: 12px; border-radius: 3px; vertical-align: -1px; margin-right: 5px; border: 1px solid #555; }
.note { font-size: 13.5px; color: var(--mut); max-width: 86ch; }
`;

const body = `<div class="wrap">
  <h1>The bed leaf and its hinges, in 3D</h1>
  <p class="lead">The driver side couch seen from the aisle (the rear doors on the left, the closet on the right). The leaf, the 20 in plywood part that makes the bed, hangs from five loose-pin hinges under the front edge of the deck. Click the four steps to see how it swings up and how it comes off, then drag to turn the view.</p>
  <div class="bar" id="steps">
    <button type="button" data-s="1" class="on">1 &nbsp;Day: it hangs</button>
    <button type="button" data-s="2">2 &nbsp;Bed: swing it up</button>
    <button type="button" data-s="3">3 &nbsp;Take it off: pull the pins</button>
    <button type="button" data-s="4">4 &nbsp;Take it off: lift it away</button>
  </div>
  <div class="bar"><span class="sep">View:</span>
    <button type="button" data-v="front">The whole front</button><button type="button" data-v="side">From the rear doors (the swing)</button><button type="button" data-v="close">One hinge, close up</button><button type="button" data-v="above">From above</button>
    <label><input type="checkbox" id="cFrame" checked> frame and gear box</label><label><input type="checkbox" id="cLab" checked> labels</label>
  </div>
  <div class="stage" id="stage"><canvas id="c"></canvas><div id="labels"></div></div>
  <div class="step" id="stepText"></div>
  <div class="key"><span><i class="sw" style="background:#e0a94b"></i>the leaf (goes with you when it comes off)</span><span><i class="sw" style="background:#9aa1a8"></i>hinge halves: the half on the deck stays, the half on the leaf goes</span><span><i class="sw" style="background:#d93025"></i>pins and their clips</span><span><i class="sw" style="background:#2b2d31"></i>the four legs</span><span><i class="sw" style="background:#d9bf86"></i>the deck and frame (they stay until the couch base is lifted out)</span><span><i class="sw" style="background:#2f6b4f"></i>the two hold-down straps (undone first)</span><span><i class="sw" style="background:#e6d2a4"></i>the half-moon backboard at the rear end</span></div>
  <p class="note">Drawn from the plan: the 3/4 in leaf is 20 x 68 3/4 in and hangs 1/4 in off the floor; the five 3 1/2 in hinges are 14 3/4 in apart (centers 5, 19 3/4, 34 1/2, 49 1/4 and 63 3/4 in from the rear end of the leaf); the four legs are 12 5/8 in bars with a 7 3/4 in screw-out foot, each on a pin 3 in from the free edge, folded into a 1 1/2 x 13 in slot in the leaf. The hinge opens from 90 degrees (hanging) to 180 (level). The hinge shown is a simple one: the real knuckle sizes depend on the hinge you buy. <b>The hinge strip</b> (your idea: a blocking strip for the hinges) is a 3/4 x 1 1/2 in hardwood board that forms the front rim of the deck, glued edge to edge to the plywood and flush with it, so the hinge line stays where it was and the leaf stays 20 in; the hinge halves screw up into it, the front rail and the posts stand 1 1/2 in behind it so the halves lie on bare strip, and the front rail runs the whole 69 in right behind it, so the strip has no unsupported span. The frame stands on the wall blocks, two posts and a cleat on the closet; the gear box under the deck (a top plate on two sides) does not touch it. The leaf weighs about 33 lb with its legs (an estimate).</p>
</div>`;

const script = `
(function () {
  const stage = document.getElementById('stage'), canvas = document.getElementById('c'), labelsEl = document.getElementById('labels');
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0xe9eef3);
  const camera = new THREE.PerspectiveCamera(34, 1.6, 1, 900);
  scene.add(new THREE.HemisphereLight(0xffffff, 0x7c8590, .66)); const dl = new THREE.DirectionalLight(0xffffff, .55); dl.position.set(-60, 120, 140); scene.add(dl);
  const mat = (c, o) => new THREE.MeshLambertMaterial(Object.assign({ color: c }, o || {}));
  function edges(m, g, op) { m.add(new THREE.LineSegments(new THREE.EdgesGeometry(g), new THREE.LineBasicMaterial({ color: 0x22262b, transparent: true, opacity: op == null ? .4 : op }))); }
  // a box in scene coordinates (X along the wall, Y up, Z out from the wall)
  function box(x0, x1, y0, y1, z0, z1, c, parent, o) {
    const g = new THREE.BoxGeometry(x1 - x0, y1 - y0, z1 - z0), m = new THREE.Mesh(g, mat(c, o));
    m.position.set((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2); edges(m, g); (parent || scene).add(m); return m;
  }
  function cylX(x0, x1, y, z, r, c, parent, seg) { const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, Math.abs(x1 - x0), seg || 14), mat(c)); m.rotation.z = Math.PI / 2; m.position.set((x0 + x1) / 2, y, z); (parent || scene).add(m); return m; }

  const WOOD = 0xd9bf86, WOOD2 = 0xc9a468, HARD = 0xc79a52, DECK = 0xe6d2a4, LEAFC = 0xe0a94b, STEEL = 0x9aa1a8, DARK = 0x2b2d31, RED = 0xd93025;
  // ---- the plan's numbers
  const DU = 20.25, DT = 21, FRONT = 26, SET = 1.5, FR = FRONT - SET;          // deck underside and top, the front edge, the rails' front face (behind the 1 1/2 in hinge strip)
  const YB = DU - .12, ZB = FRONT;                                               // the hinge axis: at the front edge, a hair under the deck
  const LX0 = 5.125, LW = 68.75, LH = 19.88, LT = .75, LZ = .12;                 // the leaf: x from its rear end, 3/4 thick, its inner face .12 out from the axis
  const HC = [5, 19.75, 34.5, 49.25, 63.75].map(v => LX0 + v), HL = 3.5;         // the hinge centers
  const SLOTC = [1.75, 23.5, 45.25, 67].map(v => LX0 + v), SW = 1.5, PIN3 = 3;   // the leg slots and the leg pin, 3 in from the free edge
  const BAR = 12.625, FOOT = 7.75, SLOT0 = -(LH - PIN3) - .2, SLOT1 = SLOT0 + 13; // slot from the free edge's side up toward the hinge (leaf coordinates, down is negative)

  // ---- the room: floor and wall, and the frame and gear box (the gear box stays in the van; the frame and deck lift out)
  box(-8, 88, -.3, 0, -4, 72, 0xe3dfd2, null);
  const wall = box(-8, 88, 0, 62, -.7, -.1, 0xcfd5db, null, { transparent: true, opacity: .55, depthWrite: false });
  const frameG = new THREE.Group(); scene.add(frameG);
  [8, 20, 41].forEach(b => box(b - .75, b + .75, 0, 16.75, 0, 1.5, WOOD2, frameG));                       // the wall blocks
  box(5, 74, 16.75, DU, 0, .75, WOOD, frameG);                                                              // back rail, full length
  [5, 73.25, 26, 46].forEach(x => box(x, x + .75, 16.75, DU, .75, FR - .75, WOOD, frameG));                 // two end rails and two cross rails
  box(5, 74, 16.75, DU, FR - .75, FR, WOOD, frameG);                                                        // front rail, full length, 1 1/2 in behind the hinge strip
  box(5, 6.5, 0, 16.75, FR - 1, FR + .5, WOOD2, frameG); box(41.5, 43, 0, 16.75, FR - 1, FR + .5, WOOD2, frameG);    // the two posts, 1/2 in proud of the rail's face
  box(73.25, 74, 15.75, 16.75, 0, FR, HARD, frameG);                                                        // the cleat on the closet's west face
  box(74, 74.75, 0, 40, 0, FRONT - 1, 0xc9ccd1, frameG, { transparent: true, opacity: .5, depthWrite: false });   // the closet's side (stays)
  box(49, 49.75, 0, 11.75, 0, 20, WOOD2, frameG); box(73.25, 74, 0, 11.75, 0, 20, WOOD2, frameG); box(49, 74, 11.75, 12.5, 0, 20, 0xd6b27a, frameG);   // the gear box: two sides and the top plate (stays)
  box(5, 50, DU, DT, 0, FR, DECK, frameG); box(72.5, 74, DU, DT, 0, FR, DECK, frameG);                      // the deck plywood around the lid
  box(50, 72.5, DU, DT, 0, 1.5, DECK, frameG); box(50, 72.5, DU, DT, 21.5, FR, DECK, frameG);
  box(5, 74, DU, DT, FR, FRONT, HARD, frameG);                                                              // the hinge strip: 3/4 x 1 1/2 hardwood, the deck's front rim
  [[49.25, 73.25, .75, 2.25], [49.25, 73.25, 20.75, 22.25], [49.25, 50.75, 2.25, 20.75], [71.75, 73.25, 2.25, 20.75]].forEach(r => box(r[0], r[1], DU - .75, DU, r[2], r[3], HARD, frameG));   // the four lid ledges under the deck
  box(50.125, 72.375, DU, DT, 1.625, 21.375, 0xf0e2bd, frameG); box(58.75, 63.75, DT, DT + .02, 18.25, 19.75, 0x2b2d31, frameG);       // the finger slot in the lid: 1 1/2 x 5 in                                             // the gear lid

  { // the half-moon backboard at the rear end of the couch (user, 2026-11-30; size and fixing mine, shelfdata.py BB_*): 3/4 in plywood on the deck over the west end rail, 26 wide, 13 high, it lifts out with the frame
    const sh = new THREE.Shape(); sh.moveTo(-13, 0); sh.absarc(0, 0, 13, Math.PI, 0, true); sh.lineTo(-13, 0);
    const g = new THREE.ExtrudeGeometry(sh, { depth: .75, bevelEnabled: false, curveSegments: 40 }); g.rotateY(-Math.PI / 2);
    const m = new THREE.Mesh(g, mat(DECK)); m.position.set(5.75, DT, 13); edges(m, g); frameG.add(m);
    [5, 21].forEach(py => box(4.88, 5, DT - 3, DT + 3, py - .75, py + .75, 0xb9bcc2, frameG));               // the two mending plates on its rear face
  }
  // the two hold-down straps (my suggestion, user 2026-11-30: 'show me'): wall pad eye, across the deck under the cushion, over the strip's corner, down the leaf's face to a floor ring; they are off while the leaf swings up or comes off
  const strapsG = new THREE.Group(); scene.add(strapsG);
  [14, 44].forEach(sx => {
    box(sx - .5, sx + .5, DT, DT + .12, 0, FRONT, 0x2f6b4f, strapsG); box(sx - .5, sx + .5, .4, DU, FRONT + .75, FRONT + .87, 0x2f6b4f, strapsG);
    box(sx - .5, sx + .5, 21.1, 22.1, 0, 1, 0x173d2b, strapsG); box(sx - .5, sx + .5, 0, .5, 27.25, 28.25, 0x173d2b, strapsG);
  });
  // ---- the hinges: the deck half and its knuckles stay; the leaf half goes with the leaf
  const leafOuter = new THREE.Group(); scene.add(leafOuter);                    // lifts the leaf away
  const leafG = new THREE.Group(); leafG.position.set(0, YB, ZB); leafOuter.add(leafG);   // swings about the hinge axis (rotation.x: 0 hanging, -pi/2 level)
  const pinGs = [], clipGs = [];
  HC.forEach((xc, i) => {
    box(xc - HL / 2, xc + HL / 2, DU - .1, DU, FRONT - 1.5, FRONT, STEEL, null);                               // the deck half: a plate screwed up into the underside of the hinge strip
    const lp = new THREE.Mesh(new THREE.BoxGeometry(HL, 1.6, .1), mat(STEEL)); lp.position.set(xc, -.8, LZ - .05); edges(lp, lp.geometry); leafG.add(lp);   // the leaf half: a plate on the leaf's inner face
    for (let j = 0; j < 5; j++) {                                                                               // five knuckles, the 1st, 3rd and 5th on the deck half, the 2nd and 4th on the leaf half
      const x0 = xc - HL / 2 + j * (HL / 5), x1 = x0 + HL / 5 - .03;
      if (j % 2 === 0) cylX(x0, x1, YB, ZB, .17, 0x7f868e, null, 14);
      else cylX(x0, x1, 0, 0, .17, 0x6b7279, leafG, 14);
    }
    const pg = new THREE.Group(); pg.position.set(0, YB, ZB); scene.add(pg);                                   // the loose pin, with its head at the rear-door end
    cylX(xc - HL / 2, xc + HL / 2 + .28, 0, 0, .085, 0xeeeeee, pg, 10); cylX(xc - HL / 2 - .13, xc - HL / 2, 0, 0, .15, 0xcfd2d6, pg, 12);
    pinGs.push(pg);
    const cg = new THREE.Group(); cg.position.set(xc + HL / 2 + .14, YB, ZB); scene.add(cg);                   // the hairpin clip through the other end of the pin
    const ring = new THREE.Mesh(new THREE.TorusGeometry(.16, .028, 6, 14), mat(RED)); ring.rotation.y = Math.PI / 2; ring.position.set(0, .16, 0); cg.add(ring);
    const wire = new THREE.Mesh(new THREE.CylinderGeometry(.03, .03, .42, 6), mat(RED)); wire.position.set(0, 0, 0); cg.add(wire);
    clipGs.push(cg);
  });

  // ---- the leaf: 3/4 in plywood with four slots for the legs (built from pieces round each slot)
  function lbox(x0, x1, dy0, dy1, c) {   // a piece of the leaf in leaf coordinates (dy is up from the hinge axis, so the leaf hangs at -19.88 to 0)
    const g = new THREE.BoxGeometry(x1 - x0, dy1 - dy0, LT), m = new THREE.Mesh(g, mat(c)); m.position.set((x0 + x1) / 2, (dy0 + dy1) / 2, LZ + LT / 2); edges(m, g, .45); leafG.add(m); return m;
  }
  // the vent (user, 2026-11-30: 'The vent in the leaf'): a 4 x 14 in opening, 53 to 67 along, its top 3 in under the hinge line, between the third and fourth slots (shelfdata.py VENT_*; ia_core.js L.vent)
  const VX0 = 53, VX1 = 67, VDROP = 3, VH = 4;
  const span = (a, b) => { if (VX0 > a && VX1 < b) { lbox(a, VX0, -LH, 0, LEAFC); lbox(VX1, b, -LH, 0, LEAFC); lbox(VX0, VX1, -LH, -(VDROP + VH), LEAFC); lbox(VX0, VX1, -VDROP, 0, LEAFC); } else lbox(a, b, -LH, 0, LEAFC); };
  let xp = LX0;
  SLOTC.forEach(sc => { span(xp, sc - SW / 2); lbox(sc - SW / 2, sc + SW / 2, -LH, SLOT0, LEAFC); lbox(sc - SW / 2, sc + SW / 2, SLOT1, 0, LEAFC); xp = sc + SW / 2; });
  span(xp, LX0 + LW);
  { const gm = new THREE.Mesh(new THREE.BoxGeometry(VX1 - VX0, VH, .02), mat(0x2b2d31)); gm.position.set((VX0 + VX1) / 2, -VDROP - VH / 2, LZ + LT / 2 + .02); leafG.add(gm);       // the grille's opening, set back (it is fitted from the inside face)
    for (let k = 0; k < 5; k++) { const lv = new THREE.Mesh(new THREE.BoxGeometry(VX1 - VX0 - .3, .22, .05), mat(0x9aa1a8)); lv.position.set((VX0 + VX1) / 2, -VDROP - (k + .5) * VH / 5, LZ + LT / 2 + .04); lv.rotation.x = .35; leafG.add(lv); } }
  // legs: a dark bar lying in each slot, pivoting on a pin 3 in from the free edge; folded it points up toward the hinge, unfolded it points out of the underside of the level leaf (down to the floor)
  const legs = SLOTC.map(sc => {
    const g = new THREE.Group(); g.position.set(sc, -(LH - PIN3), LZ + LT / 2); leafG.add(g);
    const bar = new THREE.Mesh(new THREE.BoxGeometry(1.25, BAR, .375), mat(DARK)); bar.position.y = BAR / 2; g.add(bar);
    const rod = new THREE.Mesh(new THREE.CylinderGeometry(.19, .19, FOOT, 10), mat(0x6b7077)); g.add(rod);
    const pad = new THREE.Mesh(new THREE.CylinderGeometry(.85, .85, .24, 18), mat(0x151618)); g.add(pad);
    const pivot = new THREE.Mesh(new THREE.CylinderGeometry(.14, .14, .9, 10), mat(0xdddddd)); pivot.rotation.z = Math.PI / 2; g.add(pivot);
    return { g, rod, pad };
  });

  // ---- the motion: four numbers, each 0 to 1
  const P = { swing: 0, legs: 0, pins: 0, lift: 0 };
  const ss = (a, b, v) => { const t = Math.max(0, Math.min(1, (v - a) / (b - a))); return t * t * (3 - 2 * t); };
  function apply() {
    leafG.rotation.x = -P.swing * Math.PI / 2;
    legs.forEach(l => {
      l.g.rotation.x = -P.legs * Math.PI / 2;
      const ext = FOOT * P.legs; l.rod.visible = P.legs > .02; l.rod.scale.y = Math.max(.001, P.legs); l.rod.position.y = BAR + ext / 2; l.pad.visible = P.legs > .02; l.pad.position.y = BAR + ext + .12;
    });
    pinGs.forEach(pg => { pg.position.x = -ss(.3, 1, P.pins) * 6.2; });
    clipGs.forEach((cg, i) => { const k = ss(0, .3, P.pins); cg.position.y = YB + k * 3.2; cg.position.z = ZB + k * 2; cg.visible = k < .99; });
    leafOuter.position.set(0, 30 * ss(.18, 1, P.lift), 3 * ss(0, .3, P.lift) + 9 * P.lift);
    strapsG.visible = P.swing < .02 && P.pins < .02 && P.lift < .02 && P.legs < .02;      // the straps are the first thing undone
  }
  const SPEED = { swing: .8, legs: 1.2, pins: .9, lift: .7 };
  let queue = [], cur = null, step = 1;
  const STEPS = {
    1: [{ lift: 0 }, { pins: 0 }, { legs: 0 }, { swing: 0 }],
    2: [{ lift: 0 }, { pins: 0 }, { swing: 1 }, { legs: 1 }],
    3: [{ legs: 0 }, { swing: 0 }, { lift: 0 }, { pins: 1 }],
    4: [{ legs: 0 }, { swing: 0 }, { pins: 1 }, { lift: 1 }]
  };
  const TEXT = {
    1: ['Day: the leaf hangs straight down', 'The leaf hangs from the five hinges over the front of the couch and the gear box, its lower edge 1/4 in off the floor. The four legs lie folded inside slots in the leaf. Two turn buttons or magnets on the two front posts hold its lower edge against the front while driving. (Tap step 4 to see it come off; tap this step again later to put it back.)'],
    2: ['Bed: swing the leaf up on the hinges', 'Release the catches and swing the leaf up on the hinges until it is level with the deck: the hinge opens from 90 to 180 degrees. Then fold the four legs down out of their slots and screw the feet out to the floor (each leg is a 12 5/8 in bar plus a 7 3/4 in foot, on a pin 3 in from the free edge, so it stands 43 in out from the wall). The back cushion goes on the leaf; the bed is 69 x 46 in.'],
    3: ['Take it off, 1: pull the five pins', 'With the leaf hanging and the legs folded, take the hairpin clip off the end of each of the five pins (red), then pull each pin out sideways toward the rear doors with pliers, by its head. Hold the leaf up while you do the last ones: it weighs about 33 lb with its legs, and with the pins out nothing but your hands keeps it on.'],
    4: ['Take it off, 2: lift it away', 'Lift the leaf forward and straight up off the hinges. The knuckles of its two leaf halves slide out from between the three knuckles on the deck, so the hinge half on the deck stays screwed to the deck and the other half goes with the leaf. Carry it out through the rear doors. To put it back, hang it on the deck halves, line up the knuckles and push the five pins in, head toward the rear doors, then fit the clips.']
  };
  function setText() { document.getElementById('stepText').innerHTML = '<b>' + TEXT[step][0] + '</b>' + TEXT[step][1]; document.querySelectorAll('#steps [data-s]').forEach(b => b.classList.toggle('on', +b.dataset.s === step)); }
  const VIEWFOR = { 1: 'front', 2: 'side', 3: 'close', 4: 'wide' };
  function go(s, noCam) { step = s; queue = STEPS[s].slice(); cur = queue.shift(); setText(); if (!noCam) setView(VIEWFOR[s]); }
  let last = 0, dirty = true;
  function advance(ts) {
    const dt = last ? Math.min(.05, (ts - last) / 1000) : .016; last = ts; let moved = false;
    if (cur) {
      let done = true;
      Object.keys(cur).forEach(k => {
        const d = cur[k] - P[k]; if (Math.abs(d) < .0015) { if (P[k] !== cur[k]) { P[k] = cur[k]; moved = true; } return; }
        done = false; moved = true; P[k] += Math.sign(d) * Math.min(Math.abs(d), SPEED[k] * dt);
      });
      if (done) cur = queue.shift() || null;
    }
    if (moved) apply(); return moved;
  }

  // ---- labels (each one only while it means something)
  const wp = (g, x, y, z) => g.localToWorld(new THREE.Vector3(x, y, z));
  const V = (x, y, z) => new THREE.Vector3(x, y, z);
  // [text, class, where it points, when it shows, the views it shows in, pixel offset x, y]
  const FW = ['front', 'wide'];
  const LAB = [
    ['deck: 3/4 in plywood on the frame', 'fix', () => V(12, DT + .1, 10), () => true, ['front', 'wide', 'side', 'above'], 0, -8],
    ['gear lid (sits in its opening)', 'fix', () => V(60, DT + .1, 14), () => true, ['front', 'wide', 'above'], 0, -8],
    ['gear box (stays): a top plate on two sides', 'fix', () => V(61, 12.5, 18), () => true, ['front', 'wide'], 0, 30],
    ['front rail: 1 1/2 in behind the hinge strip', 'fix', () => V(14, 17.5, FR), () => true, ['side', 'wide'], -80, 70],
    ['hinge strip: the deck\\'s hardwood front rim, 3/4 x 1 1/2', 'hng', () => V(30, DT, FRONT - .75), () => true, ['side', 'wide', 'front'], 0, 24],
    ['hinge half screwed up into the strip: it stays', 'hng', () => V(HC[1], DU - .25, FRONT - .8), () => true, ['close'], -70, -50],
    ['hinge half on the leaf: it goes with the leaf', 'hng', () => wp(leafG, HC[1], -1.0, LZ), () => P.swing < .5 && P.lift < .5, ['close'], 40, 56],
    ['hinge half on the leaf: it goes with the leaf', 'hng', () => wp(leafG, HC[1], -1.0, LZ), () => P.lift >= .5, ['close', 'wide', 'front'], 40, 20],
    ['loose pin: head toward the rear doors', 'pin', () => pinGs[1].localToWorld(V(HC[1] - 1.9, 0, 0)), () => P.pins < .3, ['close'], -40, -34],
    ['pulled-out pin', 'pin', () => pinGs[1].localToWorld(V(HC[1] - 1.9, 0, 0)), () => P.pins >= .3, ['close'], -10, -26],
    ['hairpin clip', 'pin', () => clipGs[1].localToWorld(V(0, .25, 0)), () => P.pins < .25, ['close'], 40, -40],
    ['knuckles: 3 on the deck half, 2 on the leaf half', 'hng', () => V(HC[1], YB - .2, ZB + .2), () => P.lift < .5, ['close'], 120, 70],
    ['the leaf: 3/4 in plywood, 20 x 68 3/4 in', 'leaf', () => wp(leafG, 40, P.swing > .5 ? -8 : -9, LZ + LT), () => P.lift < .5, ['front', 'wide', 'above'], 0, 0],
    ['slot: the leg lies in it', 'leaf', () => wp(leafG, SLOTC[1], -12, LZ + LT), () => P.legs < .1 && P.swing < .5 && P.lift < .5, ['front', 'wide'], 0, 0],
    ['the leaf, lifted off', 'leaf', () => wp(leafG, 40, -9, LZ + LT), () => P.lift > .8, ['front', 'wide'], 0, 0],
    ['leaf level with the deck, 69 x 46 in with the seat', 'leaf', () => wp(leafG, 40, -3, LZ + LT), () => P.swing > .9 && P.lift < .5, ['side', 'wide', 'front'], 0, -14],
    ['leg: 12 5/8 in bar + 7 3/4 in foot, pin 3 in from the free edge', 'leaf', () => wp(legs[0].g, 0, BAR * .5, -.3), () => P.legs > .9, ['side'], 50, 30]
  ].map(a => { const d = document.createElement('div'); d.className = 'lbl ' + a[1]; d.textContent = a[0]; labelsEl.appendChild(d); return { el: d, get: a[2], when: a[3], views: a[4], dx: a[5], dy: a[6] }; });

  // ---- the camera: orbit around a target
  const view = { yaw: 22, pitch: 14, dist: 150, tx: 40, ty: 12, tz: 22 }, goal = Object.assign({}, view);
  const PRESET = {
    front: { yaw: 18, pitch: 13, dist: 150, tx: 40, ty: 11, tz: 24 },
    side: { yaw: -80, pitch: 10, dist: 100, tx: 14, ty: 13, tz: 26 },
    close: { yaw: 22, pitch: 26, dist: 15, tx: 24.9, ty: 20, tz: 26 },
    above: { yaw: 10, pitch: 72, dist: 130, tx: 40, ty: 14, tz: 24 },
    wide: { yaw: 30, pitch: 18, dist: 190, tx: 40, ty: 22, tz: 28 }
  };
  let vname = 'front';
  function setView(name) { vname = name; Object.assign(goal, PRESET[name]); document.querySelectorAll('[data-v]').forEach(x => x.classList.toggle('on', x.dataset.v === name)); }
  function setCam() {
    const yaw = view.yaw * Math.PI / 180, pit = view.pitch * Math.PI / 180;
    const dist = view.dist * Math.max(1, 1.5 / camera.aspect);                     // stand back a little on a narrow phone screen
    camera.position.set(view.tx + dist * Math.cos(pit) * Math.sin(yaw), view.ty + dist * Math.sin(pit), view.tz + dist * Math.cos(pit) * Math.cos(yaw));
    camera.lookAt(view.tx, view.ty, view.tz);
  }
  function resize() { const w = stage.clientWidth, h = Math.max(380, Math.min(680, Math.round(w * .6))); stage.style.height = h + 'px'; renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2)); renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix(); dirty = true; }
  function frame(ts) {
    let moving = advance(ts);
    ['yaw', 'pitch', 'dist', 'tx', 'ty', 'tz'].forEach(k => { if (Math.abs(goal[k] - view[k]) > .01) { view[k] += (goal[k] - view[k]) * .12; moving = true; } else view[k] = goal[k]; });
    if (moving || dirty) {
      setCam(); renderer.render(scene, camera); dirty = false;
      const w = stage.clientWidth, h = stage.clientHeight, show = document.getElementById('cLab').checked;
      LAB.forEach(l => { const p = l.get(); p.project(camera); const ok = show && p.z < 1 && l.views.indexOf(vname) >= 0 && l.when(); l.el.style.display = ok ? '' : 'none'; if (ok) { l.el.style.left = ((p.x + 1) / 2 * w + l.dx) + 'px'; l.el.style.top = ((1 - p.y) / 2 * h + l.dy) + 'px'; } });
    }
    requestAnimationFrame(frame);
  }
  // ---- controls
  let pinch = null; const pts = new Map();
  stage.addEventListener('pointerdown', e => { stage.setPointerCapture(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]); });
  stage.addEventListener('pointermove', e => {
    if (!pts.has(e.pointerId)) return; const prev = pts.get(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]);
    if (pts.size === 2) { const a = [...pts.values()], d = Math.hypot(a[0][0] - a[1][0], a[0][1] - a[1][1]); if (pinch) goal.dist = Math.max(14, Math.min(320, goal.dist * pinch / d)); pinch = d; return; }
    goal.yaw -= (e.clientX - prev[0]) * .4; goal.pitch = Math.max(-5, Math.min(88, goal.pitch + (e.clientY - prev[1]) * .3)); view.yaw = goal.yaw; view.pitch = goal.pitch; dirty = true;
  });
  const up = e => { pts.delete(e.pointerId); pinch = null; };
  stage.addEventListener('pointerup', up); stage.addEventListener('pointercancel', up);
  stage.addEventListener('wheel', e => { e.preventDefault(); goal.dist = Math.max(14, Math.min(320, goal.dist * (1 + Math.sign(e.deltaY) * .08))); }, { passive: false });
  document.querySelectorAll('#steps [data-s]').forEach(b => b.addEventListener('click', () => go(+b.dataset.s)));
  document.querySelectorAll('[data-v]').forEach(b => b.addEventListener('click', () => setView(b.dataset.v)));
  document.getElementById('cFrame').addEventListener('change', e => { frameG.visible = e.target.checked; dirty = true; });
  document.getElementById('cLab').addEventListener('change', () => { dirty = true; });
  window.addEventListener('resize', resize); resize(); apply(); setText(); setCam(); requestAnimationFrame(frame);
  window.__leaf3d = { P, view, goal, PRESET, go, setView, jump: s => { cur = null; queue = []; step = s; Object.assign(P, { 1: { swing: 0, legs: 0, pins: 0, lift: 0 }, 2: { swing: 1, legs: 1, pins: 0, lift: 0 }, 3: { swing: 0, legs: 0, pins: 1, lift: 0 }, 4: { swing: 0, legs: 0, pins: 1, lift: 1 } }[s]); apply(); setText(); dirty = true; } };
})();
`;

const title = 'Bed Leaf Hinges';
const page = lib => `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${title}</title><style>${css}</style></head><body>${body}<script src="${lib}"></script><script>${script}</script></body></html>`;
fs.writeFileSync(__dirname + '/../leaf3d.html', page(CDN));
if (process.env.SC) {
  const SC = process.env.SC;
  fs.mkdirSync(SC + '/three3d', { recursive: true }); fs.mkdirSync(SC + '/leaf3d', { recursive: true });
  fs.writeFileSync(SC + '/three3d/leaf3d_local.html', page(SC + '/three3d/node_modules/three/build/three.min.js'));
  // the artifact page: written without the document wrapper, the title first
  fs.writeFileSync(SC + '/leaf3d/index.html', `<title>${title}</title><style>${css}</style>${body}<script src="${CDN}"></script><script>${script}</script>`);
}
console.log('leaf3d.html written');
