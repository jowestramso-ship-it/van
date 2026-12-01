/* Builds ../legfold3d.html: a PROPOSAL page, not part of the plan and not run by build.sh (user, 2026-12-01: 'how can we have the foots for the bed portion to open and close on its own',
   'the problem is theres no room on the end of the bed where the shower and fridge is to close them by hand', 'I only have the area in the hallway in front of the bed next to the closet and fridge',
   'show me how this would work via 3d').
   It shows the idea worked out in the chat: the four pine legs lie FLAT on the back of the leaf (the face toward the couch while it hangs), along the free edge, each on a locking 90 degree
   leg bracket whose pin points ACROSS the leaf (up the leaf's width). Hanging, the pins are vertical, so gravity cannot drop the legs; level, the pins are horizontal, so gravity swings every
   leg down to vertical when the cord is let go. One cord per leg runs through eyes along the underside to the east end, the four cords tie at one knob, and a cam cleat holds the pull.
   Numbers are the plan's where the plan has them (leaf 3/4 x 20 x 68 3/4, hinge line, leg places 1 3/4, 23 1/2, 45 1/4 and 67 in along the leaf, pine legs 11/16 x 1 1/4); the rest is MY sketch
   and untested: the leg is 19 3/8 in + a 1 in leveling foot (as told in the chat), legs 1 and 3 sit 3 in from the free edge and legs 2 and 4 sit 7 1/2 in from it so that folded legs never
   meet (1, 2 and 3 fold east, 4 folds west), the cord eyes sit 11 in from each pivot, the pull is about 14 in. If the user says go ahead, the plan, the drawings, the parts and the other 3D pages change.
   Units are inches. Scene X runs along the wall (rear doors 0, closet 74), Y is up, Z is out from the wall.
   Run:  SC=<scratchpad> node tools/legfold3d.js   (writes ../legfold3d.html, and with SC set SC/three3d/legfold3d_local.html for stills and SC/legfold3d/index.html for the artifact) */
const fs = require('fs');
const CDN = 'https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js';

const css = `
:root { --bg: #f6f4ee; --fg: #23211c; --mut: #5f5e5a; --card: #fff; --line: #d3d1c7; --acc: #185FA5; --warn: #b45309; }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { --bg: #1d1f23; --fg: #ecebe6; --mut: #a8a79f; --card: #272a30; --line: #3d4047; --acc: #7db4ff; --warn: #f0a04b; color-scheme: dark; } }
:root[data-theme="dark"] { --bg: #1d1f23; --fg: #ecebe6; --mut: #a8a79f; --card: #272a30; --line: #3d4047; --acc: #7db4ff; --warn: #f0a04b; color-scheme: dark; }
body { margin: 0; background: var(--bg); color: var(--fg); font: 15px/1.5 -apple-system, "Segoe UI", system-ui, sans-serif; }
.wrap { max-width: 1180px; margin: 0 auto; padding-block: 16px; padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); }
h1 { font-size: 24px; margin: 4px 0 2px; } .lead { color: var(--mut); margin: 4px 0 12px; max-width: 76ch; }
.tag { display: inline-block; font-size: 12px; font-weight: 700; letter-spacing: .04em; text-transform: uppercase; color: var(--warn); border: 1px solid var(--warn); border-radius: 5px; padding: 0 7px; margin-right: 8px; vertical-align: 3px; }
.bar { display: flex; flex-wrap: wrap; gap: 8px 10px; align-items: center; margin: 8px 0; }
.bar button { font: inherit; padding: 6px 12px; border: 1px solid var(--line); border-radius: 8px; background: var(--card); color: var(--fg); cursor: pointer; text-align: left; }
.bar button.on { border-color: var(--acc); color: var(--acc); font-weight: 600; }
.bar .sep { color: var(--mut); font-size: 13px; margin-left: 6px; }
.bar label { display: inline-flex; gap: 6px; align-items: center; }
.stage { position: relative; border: 1px solid var(--line); border-radius: 10px; overflow: hidden; background: #e9eef3; touch-action: none; }
.stage canvas { display: block; width: 100%; height: 100%; }
.lbl { position: absolute; transform: translate(-50%, -100%); padding: 0 5px; font-size: 11px; line-height: 1.3; font-weight: 600; background: rgba(255,255,255,.93); color: #1b1a17; border: 1px solid #888; border-radius: 4px; pointer-events: none; white-space: nowrap; }
.lbl.leg { border-color: #8a6a1f; } .lbl.leaf { border-color: #185FA5; } .lbl.fix { border-color: #555; } .lbl.cord { border-color: #d93025; } .lbl.you { border-color: #1a7f37; background: rgba(230,255,235,.95); }
.step { margin: 10px 0; padding: 10px 14px; border-left: 4px solid var(--acc); background: var(--card); border-radius: 0 8px 8px 0; max-width: 92ch; }
.step b { display: block; margin-bottom: 2px; }
.key { display: flex; flex-wrap: wrap; gap: 6px 18px; font-size: 13px; color: var(--mut); margin: 8px 0; }
.sw { display: inline-block; width: 12px; height: 12px; border-radius: 3px; vertical-align: -1px; margin-right: 5px; border: 1px solid #555; }
.note { font-size: 13.5px; color: var(--mut); max-width: 90ch; }
.open { margin: 12px 0; padding: 10px 14px; border: 1px solid var(--warn); border-radius: 8px; background: var(--card); max-width: 92ch; font-size: 14px; }
.open b { color: var(--warn); } .open ul { margin: 6px 0 0 18px; padding: 0; }
`;

const body = `<div class="wrap">
  <h1><span class="tag">Proposal</span>Leaf legs that fold along the free edge</h1>
  <p class="lead">The bed leaf seen from the aisle (rear doors on the left, closet on the right). This is the idea to open and close the four legs from one spot, the hallway at the east end next to the closet. It is not in the plan yet: the plan still has the four slots. Click the four steps, then drag to turn the view; "From underneath" looks up at the back of the leaf, where the legs lie.</p>
  <div class="bar" id="steps">
    <button type="button" data-s="1" class="on">1 &nbsp;Day: the leaf hangs</button>
    <button type="button" data-s="2">2 &nbsp;Bed: swing the leaf up</button>
    <button type="button" data-s="3">3 &nbsp;Let the cord go: the legs drop</button>
    <button type="button" data-s="4">4 &nbsp;Pull the cord: the legs fold, lower the leaf</button>
  </div>
  <div class="bar"><span class="sep">View:</span>
    <button type="button" data-v="front">Whole bed, from the aisle</button><button type="button" data-v="east">From the hallway (where you stand)</button><button type="button" data-v="under">From underneath</button><button type="button" data-v="close">The east end, close up</button>
    <label><input type="checkbox" id="cX" checked> see through the leaf</label><label><input type="checkbox" id="cFrame" checked> frame and gear box</label><label><input type="checkbox" id="cLab" checked> labels</label>
  </div>
  <div class="stage" id="stage"><canvas id="c"></canvas><div id="labels"></div></div>
  <div class="step" id="stepText"></div>
  <div class="key"><span><i class="sw" style="background:#e0a94b"></i>the leaf</span><span><i class="sw" style="background:#d6b56f"></i>the four pine legs</span><span><i class="sw" style="background:#9aa1a8"></i>locking leg brackets and hinges</span><span><i class="sw" style="background:#d93025"></i>the cords and their eyes</span><span><i class="sw" style="background:#a8794a"></i>the knob</span><span><i class="sw" style="background:#2f7d4f"></i>the cam cleat when it is holding</span></div>
  <div class="open"><b>What is not settled (my numbers, nothing here is tested):</b>
    <ul>
      <li><b>Friction.</b> A leg weighs about 6 oz, and the cord runs through several eyes. If the friction is more than that, the legs will not drop on their own: use ring eyes or tiny pulleys, and test it on one leg before cutting four.</li>
      <li><b>The pull.</b> About 14 in of cord at about 7 lb per leg at the very end of the fold (about 28 lb on the cleat, my hand figures). Use a low-stretch cord, or the stretch eats the pull.</li>
      <li><b>Clearance.</b> A folded leg with its bracket is about 3/4 in off the back of the leaf. The three posts stand 1 1/8 in behind the hanging leaf, so that leaves about 1/3 in. It is tight where leg 2 crosses the middle post (41 1/2 to 43 in along).</li>
      <li><b>Leg places.</b> Legs 2 and 4 sit 7 1/2 in from the free edge instead of 3, so no two folded legs meet; the foot of leg 4 then lands about 38 in out, 5 in further from the shower pan than before. The east end of the leaf then overhangs 7 1/2 in past a leg.</li>
      <li><b>Hold while driving.</b> The cord keeps the folded legs against the leaf. If you want more, a small turn button or magnet at each foot can be added.</li>
    </ul></div>
  <p class="note">Numbers: the leaf is the plan's (3/4 in plywood, 20 x 68 3/4 in, hanging 1/4 in off the floor on five hinges, leg places 1 3/4, 23 1/2, 45 1/4 and 67 in along it); each leg is pine 11/16 x 1 1/4 in, 19 3/8 in long with the pin 5/8 in from the top end, plus a 1 in leveling foot, so it is 20 3/8 in from pin to floor with the leaf level, like the leg in the plan. Legs 1, 2 and 3 fold east and leg 4 folds west. The four cords tie at the knob; its pull cord runs back through the cam cleat on the leaf, which lets the cord run east when you pull and grips when it tries to run back. Releasing the cord from the cleat is all it takes to drop the legs.</p>
</div>`;

const script = `
(function () {
  const stage = document.getElementById("stage"), canvas = document.getElementById("c"), labelsEl = document.getElementById("labels");
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0xe9eef3);
  const camera = new THREE.PerspectiveCamera(34, 1.6, 1, 900);
  scene.add(new THREE.HemisphereLight(0xffffff, 0x7c8590, .7)); const dl = new THREE.DirectionalLight(0xffffff, .55); dl.position.set(-60, 120, 140); scene.add(dl);
  const dl2 = new THREE.DirectionalLight(0xffffff, .3); dl2.position.set(40, -120, 90); scene.add(dl2);   // a little light from below, so the back of the leaf is not black when you look up at it
  const mat = (c, o) => new THREE.MeshLambertMaterial(Object.assign({ color: c }, o || {}));
  function edges(m, g, op) { m.add(new THREE.LineSegments(new THREE.EdgesGeometry(g), new THREE.LineBasicMaterial({ color: 0x22262b, transparent: true, opacity: op == null ? .4 : op }))); }
  function box(x0, x1, y0, y1, z0, z1, c, parent, o) {
    const g = new THREE.BoxGeometry(x1 - x0, y1 - y0, z1 - z0), m = new THREE.Mesh(g, mat(c, o));
    m.position.set((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2); edges(m, g); (parent || scene).add(m); return m;
  }
  function cylX(x0, x1, y, z, r, c, parent, seg) { const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, Math.abs(x1 - x0), seg || 14), mat(c)); m.rotation.z = Math.PI / 2; m.position.set((x0 + x1) / 2, y, z); (parent || scene).add(m); return m; }

  const WOOD = 0xd9bf86, WOOD2 = 0xc9a468, HARD = 0xc79a52, DECK = 0xe6d2a4, LEAFC = 0xe0a94b, STEEL = 0x9aa1a8, LEGC = 0xd6b56f, RED = 0xd93025;
  // ---- the plan's numbers (leaf3d.js, shelfdata.py) and my sketch of the legs
  const DU = 20.25, DT = 21, FRONT = 26, SET = 1.5, FR = FRONT - SET;
  const YB = DU - .12, ZB = FRONT;
  const LX0 = 5.125, LW = 68.75, LH = 19.88, LT = .75, LZ = .12, XE = LX0 + LW;
  const HC = [5, 19.75, 34.5, 49.25, 63.75].map(v => LX0 + v), HL = 3.5;
  const BARF = 19.375, BARP = 18.75, FOOT = 1, LP = BARP + FOOT + .25, ZPIV = LZ - .45;      // the leg: pine bar, 5/8 in above the pin and 18 3/4 below it, then a 1 in leveling foot
  const LEGS = [
    { x: LX0 + 1.75, u: 3, dir: 1, lane: 0 }, { x: LX0 + 23.5, u: 7.5, dir: 1, lane: 1 },
    { x: LX0 + 45.25, u: 3, dir: 1, lane: 0 }, { x: LX0 + 67, u: 7.5, dir: -1, lane: 1 }
  ];                                                                                        // u: inches from the free edge up the leaf; dir: the way the leg folds along the wall (+1 east)
  const EOFF = 11, LANEU = [.7, 11.7], XEX = XE - .6, XJ0 = XE + 2.5;                       // the cord eyes sit 11 in from each pivot; lane 0 along the free edge, lane 1 up toward the hinge; the knob rests 2 1/2 in off the end

  // ---- the room
  const floor = box(-12, 112, -.3, 0, -4, 92, 0xe3dfd2, null);
  box(-12, 112, 0, 62, -.7, -.1, 0xcfd5db, null, { transparent: true, opacity: .5, depthWrite: false });
  box(74, 74.75, 0, 78, 0, 25, 0xc9ccd1, null, { transparent: true, opacity: .55, depthWrite: false });
  box(74.75, 99, 0, 78, 0, 25, 0xc9ccd1, null, { transparent: true, opacity: .3, depthWrite: false });   // the closet
  const frameG = new THREE.Group(); scene.add(frameG);
  box(5, 74, 16.75, DU, 0, .75, WOOD, frameG);
  [5, 73.25, 26, 46].forEach(x => box(x, x + .75, 16.75, DU, .75, FR - .75, WOOD, frameG));
  box(5, 74, 16.75, DU, FR - .75, FR, WOOD, frameG);
  box(5, 6.5, 0, 16.75, FR - 1, FR + .5, WOOD2, frameG); box(41.5, 43, 0, 16.75, FR - 1, FR + .5, WOOD2, frameG); box(71.75, 73.25, 0, 16.75, FR - 1, FR + .5, WOOD2, frameG);
  box(73.25, 74, 15.75, 16.75, 0, FR, HARD, frameG);
  box(49, 49.75, 0, 11.75, 0, 20, WOOD2, frameG); box(73.25, 74, 0, 11.75, 0, 20, WOOD2, frameG); box(49, 74, 11.75, 12.5, 0, 20, 0xd6b27a, frameG);
  box(5, 74, DU, DT, 0, FR, DECK, frameG);
  box(5, 74, DU, DT, FR, FRONT, HARD, frameG);

  // ---- the leaf, hanging from the hinge line and swinging up about it
  const leafG = new THREE.Group(); leafG.position.set(0, YB, ZB); scene.add(leafG);        // rotation.x: 0 hanging, -pi/2 level
  const leafMat = mat(LEAFC, { transparent: true, opacity: .3, depthWrite: false });
  { const g = new THREE.BoxGeometry(LW, LH, LT), m = new THREE.Mesh(g, leafMat); m.position.set(LX0 + LW / 2, -LH / 2, LZ + LT / 2); edges(m, g, .5); leafG.add(m); }
  { const gm = new THREE.Mesh(new THREE.BoxGeometry(14, 4, .06), mat(0x2b2d31)); gm.position.set(60, -5, LZ - .03); leafG.add(gm); }   // the vent grille on the back of the leaf (53 to 67 along, 3 to 7 in under the hinge line)
  HC.forEach(xc => {
    box(xc - HL / 2, xc + HL / 2, DU - .1, DU, FRONT - 1.5, FRONT, STEEL, null);
    const lp = new THREE.Mesh(new THREE.BoxGeometry(HL, 1.6, .1), mat(STEEL)); lp.position.set(xc, -.8, LZ - .05); edges(lp, lp.geometry); leafG.add(lp);
    for (let j = 0; j < 5; j++) { const x0 = xc - HL / 2 + j * (HL / 5), x1 = x0 + HL / 5 - .03; if (j % 2 === 0) cylX(x0, x1, YB, ZB, .17, 0x7f868e, null, 14); else cylX(x0, x1, 0, 0, .17, 0x6b7279, leafG, 14); }
  });

  // ---- the four legs, each on a locking leg bracket whose pin points up the width of the leaf
  // group axes (leaf coordinates): x along the wall, y up the leaf (the pin), z out of the back of the leaf. The leg points along -z when it stands (down to the floor with the leaf level)
  // and along +x or -x when it lies folded.
  const legs = LEGS.map((L, i) => {
    const yp = -LH + L.u;
    const g = new THREE.Group(); g.position.set(L.x, yp, ZPIV); leafG.add(g);
    const bar = new THREE.Mesh(new THREE.BoxGeometry(.6875, 1.25, BARF), mat(LEGC)); bar.position.z = -(BARP - .625) / 2 - .0; bar.position.z = (.625 - BARP) / 2; edges(bar, bar.geometry, .5); g.add(bar);
    const rod = new THREE.Mesh(new THREE.CylinderGeometry(.19, .19, FOOT, 10), mat(0x6b7077)); rod.rotation.x = Math.PI / 2; rod.position.z = -BARP - FOOT / 2; g.add(rod);
    const pad = new THREE.Mesh(new THREE.CylinderGeometry(.85, .85, .25, 18), mat(0x151618)); pad.rotation.x = Math.PI / 2; pad.position.z = -BARP - FOOT - .12; g.add(pad);
    const pin = new THREE.Mesh(new THREE.CylinderGeometry(.13, .13, 1.9, 10), mat(0xdddddd)); pin.position.set(0, 0, 0); g.add(pin);
    box(L.x - 1.2, L.x + 1.2, yp - .95, yp + .95, LZ - .12, LZ, STEEL, leafG);                    // the bracket's base plate on the back of the leaf
    [-1, 1].forEach(s => box(L.x - .55, L.x + .55, yp + s * .78 - .09, yp + s * .78 + .09, ZPIV - .06, LZ - .12, STEEL, leafG));   // its two ears, with the pin through them
    return { g, L, yp };
  });

  // ---- the cords: one per leg, from the foot, through its eye, along its lane to the east end, then out to the knob where the four are tied
  const segMat = mat(RED);
  const mkSeg = () => { const m = new THREE.Mesh(new THREE.CylinderGeometry(.11, .11, 1, 6), segMat); leafG.add(m); return m; };
  const Y = new THREE.Vector3(0, 1, 0);
  function setSeg(m, a, b) { const d = new THREE.Vector3().subVectors(b, a), len = d.length(); m.position.copy(a).addScaledVector(d, .5); m.scale.set(1, Math.max(.001, len), 1); m.quaternion.setFromUnitVectors(Y, d.normalize()); }
  const eyeG = new THREE.SphereGeometry(.14, 8, 6);
  const cordSegs = legs.map(l => {
    const L = l.L, yE = -LH + LANEU[L.lane], zE = LZ - .26, xE = L.x + L.dir * EOFF;
    l.E = new THREE.Vector3(xE, yE, zE); l.X = new THREE.Vector3(XEX, yE + (L.lane ? .12 : -.12) * (L.dir > 0 ? 1 : -1), zE);
    l.mids = []; for (let k = 1; xE + k * 15 < XEX - 8; k++) l.mids.push(new THREE.Vector3(xE + k * 15, yE, zE));
    [l.E].concat(l.mids, [l.X]).forEach(p => { const e = new THREE.Mesh(eyeG, mat(0x8a8f96)); e.position.copy(p); leafG.add(e); });
    return []; });
  // knob, cleat
  const cleatMat = mat(0x8a8f96);
  const CL = new THREE.Vector3(XE - 3.2, -LH + 6.6, LZ - .5);
  { const cl = new THREE.Mesh(new THREE.BoxGeometry(2.4, 1, .5), cleatMat); cl.position.copy(CL); edges(cl, cl.geometry, .5); leafG.add(cl);
    [-.55, .55].forEach(s => { const j = new THREE.Mesh(new THREE.BoxGeometry(.55, .3, .35), mat(0x4a4f56)); j.position.set(CL.x + s, CL.y, CL.z - .34); j.rotation.z = s * .5; leafG.add(j); }); }
  const knob = new THREE.Mesh(new THREE.SphereGeometry(.75, 14, 10), mat(0xa8794a)); leafG.add(knob);
  const cordPts = legs.map(() => null), mSeg = mkSeg();
  legs.forEach((l, i) => { l.segs = []; const n = 2 + l.mids.length + 1 + 1; for (let k = 0; k < n; k++) l.segs.push(mkSeg()); });
  const attachDot = legs.map(() => { const m = new THREE.Mesh(eyeG, mat(RED)); leafG.add(m); return m; });

  // ---- you, in the hallway
  { const m = new THREE.Mesh(new THREE.CylinderGeometry(8, 8, .1, 28), mat(0x2f7d4f, { transparent: true, opacity: .45 })); m.position.set(84, .06, 40); scene.add(m); }

  // ---- the motion: swing (0 hanging .. 1 level), legs (0 folded .. 1 standing)
  const P = { swing: 0, legs: 0 };
  const sol = new THREE.Vector3();
  function padPoint(l, th) { return new THREE.Vector3(l.L.x - LP * Math.sin(th), l.yp + (l.L.lane ? .6 : -.6), ZPIV - LP * Math.cos(th)); }
  const g0 = legs.map(l => padPoint(l, 0).distanceTo(l.E));
  let holding = true;
  function apply() {
    leafG.rotation.x = -P.swing * Math.PI / 2;
    const q = P.legs * P.legs;
    let sMean = 0;
    legs.forEach((l, i) => {
      const th = -l.L.dir * (Math.PI / 2) * (1 - q);
      l.g.rotation.y = th;
      const a = padPoint(l, th); l.a = a; attachDot[i].position.copy(a);
      sMean += g0[i] - a.distanceTo(l.E);
    });
    sMean /= legs.length;
    const J = new THREE.Vector3(XJ0 + sMean, -LH + 6.6, LZ - .5); knob.position.copy(J);
    legs.forEach((l, i) => {
      const pts = [l.a, l.E].concat(l.mids, [l.X, J]);
      for (let k = 0; k < pts.length - 1; k++) setSeg(l.segs[k], pts[k], pts[k + 1]);
    });
    setSeg(mSeg, J, CL);
    holding = P.legs < .03; cleatMat.color.setHex(holding ? 0x2f7d4f : 0x8a8f96);
  }
  const SPEED = { swing: .6, legs: .55 };
  let queue = [], cur = null, step = 1;
  const STEPS = {
    1: [{ legs: 0 }, { swing: 0 }],
    2: [{ legs: 0 }, { swing: 1 }],
    3: [{ swing: 1 }, { legs: 1 }],
    4: [{ swing: 1 }, { legs: 0 }, { swing: 0 }]
  };
  const TEXT = {
    1: ["Day: the leaf hangs, the four legs lie flat on its back", "The leaf hangs from its five hinges. On its back (the face toward the couch) each leg lies along the free edge on a locking bracket, held there by its cord, which is jammed in the cam cleat at the east end. With the leaf hanging the bracket pins stand upright, so even a loose leg could not drop. Tick or untick 'see through the leaf' to see them."],
    2: ["Bed: swing the leaf up", "You swing the leaf up on the hinges until it is level, as now. The legs stay folded: the cord holds them up as the leaf comes round, and the leaf comes up with nothing hanging under it."],
    3: ["Let the cord go: the legs drop", "With the leaf level the bracket pins now lie flat, so gravity pulls every folded leg down. Lift the cord out of the cam cleat at the east end and let it run: all four legs fall to upright and the brackets stop each at 90 degrees; the knob slides back to the end of the bed. You never go anywhere but the hallway at the east end."],
    4: ["Pull the cord: the legs fold, lower the leaf", "To put the bed away, stand in the hallway and pull the knob about 14 in; the four cords run through their eyes and lift every leg flat against the leaf (legs 1, 2 and 3 fold east, leg 4 folds west). Press the cord into the cam cleat so it holds, then lower the leaf. The legs go up with it."]
  };
  function setText() { document.getElementById("stepText").innerHTML = "<b>" + TEXT[step][0] + "</b>" + TEXT[step][1]; document.querySelectorAll("#steps [data-s]").forEach(b => b.classList.toggle("on", +b.dataset.s === step)); }
  const VIEWFOR = { 1: "front", 2: "front", 3: "front", 4: "east" };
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

  // ---- labels
  const wp = (g, x, y, z) => g.localToWorld(new THREE.Vector3(x, y, z));
  const V = (x, y, z) => new THREE.Vector3(x, y, z);
  const ALL = ["front", "east", "under", "close"];
  const LAB = [
    ["the leaf: 3/4 in plywood, 20 x 68 3/4 in", "leaf", () => wp(leafG, 36, -10, LZ + LT), () => true, ["front"], 0, 0],
    ["leg 1: lies east", "leg", () => wp(legs[0].g, 9, 0, 0), () => P.legs < .1, ["under", "front"], 0, -4],
    ["leg 2: lies east", "leg", () => wp(legs[1].g, 9, 0, 0), () => P.legs < .1, ["under", "front"], 0, -4],
    ["leg 3: lies east", "leg", () => wp(legs[2].g, 9, 0, 0), () => P.legs < .1, ["under", "front"], 0, -4],
    ["leg 4: lies west", "leg", () => wp(legs[3].g, -9, 0, 0), () => P.legs < .1, ["under", "front"], 0, -4],
    ["pine leg: 19 3/8 in + 1 in leveling foot", "leg", () => wp(legs[1].g, 0, 0, -9), () => P.legs > .9 && P.swing > .9, ["front", "east"], 70, 0],
    ["locking leg bracket: pin across the leaf, stops the leg at 90 degrees", "leg", () => wp(leafG, legs[1].L.x, legs[1].yp, LZ - .5), () => true, ["under"], 0, -30],
    ["cord eye", "cord", () => wp(leafG, legs[0].E.x, legs[0].E.y, legs[0].E.z), () => true, ["under"], 0, -4],
    ["cords run along the underside to the east end", "cord", () => wp(leafG, 66, -LH + 1.3, LZ - .3), () => true, ["under"], 0, 18],
    ["cam cleat: lets the cord run out, grips it when it tries to run back", "cord", () => wp(leafG, CL.x, CL.y, CL.z - .3), () => true, ["east", "close", "under"], -40, -52],
    ["knob: the four cords are tied here", "cord", () => knob.localToWorld(V(0, 0, 0)), () => true, ["east", "close", "front"], 20, 26],
    ["pull the knob about 14 in and press the cord into the cleat", "you", () => knob.localToWorld(V(0, 0, 0)), () => P.legs < .03 && P.swing > .5, ["east", "close"], 0, -48],
    ["you stand here, in the hallway", "you", () => V(84, 0, 40), () => true, ["east", "close", "front", "under"], 0, -4],
    ["closet", "fix", () => V(87, 50, 12), () => true, ["east", "front"], 0, 0],
    ["gear box (stays)", "fix", () => V(61, 12.5, 18), () => true, ["front"], 0, 26],
    ["posts: 1 1/8 in behind the hanging leaf", "fix", () => V(42.2, 12, 24.5), () => P.swing < .3, ["close", "front"], 0, 40]
  ].map(a => { const d = document.createElement("div"); d.className = "lbl " + a[1]; d.textContent = a[0]; labelsEl.appendChild(d); return { el: d, get: a[2], when: a[3], views: a[4], dx: a[5], dy: a[6] }; });

  // ---- the camera
  const view = { yaw: 18, pitch: 8, dist: 150, tx: 44, ty: 12, tz: 28 }, goal = Object.assign({}, view);
  const PRESET = {
    front: { yaw: 12, pitch: 3, dist: 105, tx: 46, ty: 12, tz: 30 },
    east: { yaw: 62, pitch: 8, dist: 85, tx: 66, ty: 12, tz: 34 },
    under: { yaw: 8, pitch: -50, dist: 112, tx: 50, ty: 18, tz: 36 },
    close: { yaw: 70, pitch: 14, dist: 62, tx: 72, ty: 12, tz: 32 }
  };
  let vname = "front";
  function setView(name) { vname = name; Object.assign(goal, PRESET[name]); document.querySelectorAll("[data-v]").forEach(x => x.classList.toggle("on", x.dataset.v === name)); }
  function setCam() {
    const yaw = view.yaw * Math.PI / 180, pit = view.pitch * Math.PI / 180;
    const dist = view.dist * Math.max(1, 1.5 / camera.aspect);
    camera.position.set(view.tx + dist * Math.cos(pit) * Math.sin(yaw), view.ty + dist * Math.sin(pit), view.tz + dist * Math.cos(pit) * Math.cos(yaw));
    camera.lookAt(view.tx, view.ty, view.tz);
    floor.visible = camera.position.y > .6;                 // looking up from underneath: the floor slab is let go
  }
  function resize() { const w = stage.clientWidth, h = Math.max(380, Math.min(700, Math.round(w * .6))); stage.style.height = h + "px"; renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2)); renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix(); dirty = true; }
  function frame(ts) {
    let moving = advance(ts);
    ["yaw", "pitch", "dist", "tx", "ty", "tz"].forEach(k => { if (Math.abs(goal[k] - view[k]) > .01) { view[k] += (goal[k] - view[k]) * .12; moving = true; } else view[k] = goal[k]; });
    if (moving || dirty) {
      setCam(); renderer.render(scene, camera); dirty = false;
      const w = stage.clientWidth, h = stage.clientHeight, show = document.getElementById("cLab").checked;
      LAB.forEach(l => { const p = l.get(); p.project(camera); const ok = show && p.z < 1 && l.views.indexOf(vname) >= 0 && l.when(); l.el.style.display = ok ? "" : "none"; if (ok) { l.el.style.left = ((p.x + 1) / 2 * w + l.dx) + "px"; l.el.style.top = ((1 - p.y) / 2 * h + l.dy) + "px"; } });
    }
    requestAnimationFrame(frame);
  }
  let pinch = null; const pts = new Map();
  stage.addEventListener("pointerdown", e => { stage.setPointerCapture(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]); });
  stage.addEventListener("pointermove", e => {
    if (!pts.has(e.pointerId)) return; const prev = pts.get(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]);
    if (pts.size === 2) { const a = [...pts.values()], d = Math.hypot(a[0][0] - a[1][0], a[0][1] - a[1][1]); if (pinch) goal.dist = Math.max(14, Math.min(320, goal.dist * pinch / d)); pinch = d; return; }
    goal.yaw -= (e.clientX - prev[0]) * .4; goal.pitch = Math.max(-80, Math.min(88, goal.pitch + (e.clientY - prev[1]) * .3)); view.yaw = goal.yaw; view.pitch = goal.pitch; dirty = true;
  });
  const up = e => { pts.delete(e.pointerId); pinch = null; };
  stage.addEventListener("pointerup", up); stage.addEventListener("pointercancel", up);
  stage.addEventListener("wheel", e => { e.preventDefault(); goal.dist = Math.max(14, Math.min(320, goal.dist * (1 + Math.sign(e.deltaY) * .08))); }, { passive: false });
  document.querySelectorAll("#steps [data-s]").forEach(b => b.addEventListener("click", () => go(+b.dataset.s)));
  document.querySelectorAll("[data-v]").forEach(b => b.addEventListener("click", () => setView(b.dataset.v)));
  function xray() { const on = document.getElementById("cX").checked; leafMat.opacity = on ? .3 : 1; leafMat.transparent = on; leafMat.depthWrite = !on; leafMat.needsUpdate = true; dirty = true; }
  document.getElementById("cX").addEventListener("change", xray);
  document.getElementById("cFrame").addEventListener("change", e => { frameG.visible = e.target.checked; dirty = true; });
  document.getElementById("cLab").addEventListener("change", () => { dirty = true; });
  window.addEventListener("resize", resize); resize(); apply(); setText(); setCam(); requestAnimationFrame(frame);
  window.__legfold3d = { P, view, goal, PRESET, go, setView, set: (sw, lg) => { cur = null; queue = []; P.swing = sw; P.legs = lg; apply(); dirty = true; }, xray: on => { document.getElementById("cX").checked = on; xray(); }, jump: s => { cur = null; queue = []; step = s; Object.assign(P, { 1: { swing: 0, legs: 0 }, 2: { swing: 1, legs: 0 }, 3: { swing: 1, legs: 1 }, 4: { swing: 0, legs: 0 } }[s]); apply(); setText(); dirty = true; } };
})();
`;

const title = 'Leaf Legs That Fold';
const page = lib => `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${title}</title><style>${css}</style></head><body>${body}<script src="${lib}"></script><script>${script}</script></body></html>`;
fs.writeFileSync(__dirname + '/../legfold3d.html', page(CDN));
if (process.env.SC) {
  const SC = process.env.SC;
  fs.mkdirSync(SC + '/three3d', { recursive: true }); fs.mkdirSync(SC + '/legfold3d', { recursive: true });
  fs.writeFileSync(SC + '/three3d/legfold3d_local.html', page(SC + '/three3d/node_modules/three/build/three.min.js'));
  fs.writeFileSync(SC + '/legfold3d/index.html', `<title>${title}</title><meta name="claude:viewport-fit-sides" content="cover"><style>${css}</style>${body}<script src="${CDN}"></script><script>${script}</script>`);
}
console.log('legfold3d.html written');
