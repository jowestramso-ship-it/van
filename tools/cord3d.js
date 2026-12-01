/* Builds ../cord3d.html: the cord, the knob, the ring eyes, the turn-around eye and the cam cleat of the bed leaf's legs in 3D (user, 2026-12-01: 'show me the cord and knob in 3D').
   Seen from underneath the LEVEL leaf (that is where all of it is worked: you reach in under the free edge from the hallway at the east end). The legs, brackets and the leaf come from legparts3d.js (also used by leaf3d.js and
   legfold3d.js; its own cords are hidden here); this page draws the cord system again in detail: four cords in four colors, each from its leg's foot through a ring eye in the corridor, east along it through the guide eyes to the
   turn-around eye at the east end, round it and back west to the knob (a wood ball where the four are tied), then the pull cord on west through the cam cleat to a guide eye and a stopper knot. The numbers are the plan's
   (shelfdata.py CORR_U, CORD_*, CCL_X, EYES_X); the strands are drawn side by side in two lanes (going east and coming back) so they can be told apart, and the knob hangs a little below the cords, as it would.
   Everything here is MY SKETCH and untested. Run:  SC=<scratchpad> node tools/cord3d.js  (writes ../cord3d.html, and with SC set SC/three3d/cord3d_local.html for stills and SC/cord3d/index.html for the artifact) */
const fs = require('fs');
const CDN = 'https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js';
const legparts = fs.readFileSync(__dirname + '/legparts3d.js', 'utf8');

const css = `
:root { --bg: #f6f4ee; --fg: #23211c; --mut: #5f5e5a; --card: #fff; --line: #d3d1c7; --acc: #185FA5; --warn: #b45309; }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { --bg: #1d1f23; --fg: #ecebe6; --mut: #a8a79f; --card: #272a30; --line: #3d4047; --acc: #7db4ff; --warn: #f0a04b; color-scheme: dark; } }
:root[data-theme="dark"] { --bg: #1d1f23; --fg: #ecebe6; --mut: #a8a79f; --card: #272a30; --line: #3d4047; --acc: #7db4ff; --warn: #f0a04b; color-scheme: dark; }
body { margin: 0; background: var(--bg); color: var(--fg); font: 15px/1.5 -apple-system, "Segoe UI", system-ui, sans-serif; }
.wrap { max-width: 1180px; margin: 0 auto; padding-block: 16px; padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); }
h1 { font-size: 24px; margin: 4px 0 2px; } h2 { font-size: 17px; margin: 18px 0 6px; } .lead { color: var(--mut); margin: 4px 0 12px; max-width: 78ch; }
.bar { display: flex; flex-wrap: wrap; gap: 8px 10px; align-items: center; margin: 8px 0; }
.bar button { font: inherit; padding: 6px 12px; border: 1px solid var(--line); border-radius: 8px; background: var(--card); color: var(--fg); cursor: pointer; text-align: left; }
.bar button.on { border-color: var(--acc); color: var(--acc); font-weight: 600; }
.bar .sep { color: var(--mut); font-size: 13px; margin-left: 6px; }
.bar label { display: inline-flex; gap: 6px; align-items: center; }
.stage { position: relative; border: 1px solid var(--line); border-radius: 10px; overflow: hidden; background: #e9eef3; touch-action: none; }
.stage canvas { display: block; width: 100%; height: 100%; }
.lbl { position: absolute; transform: translate(-50%, -100%); padding: 0 5px; font-size: 11px; line-height: 1.3; font-weight: 600; background: rgba(255,255,255,.94); color: #1b1a17; border: 1px solid #888; border-radius: 4px; pointer-events: none; white-space: nowrap; }
.lbl.cd { border-color: #d93025; } .lbl.hw { border-color: #555; } .lbl.lg { border-color: #8a6a1f; } .lbl.kn { border-color: #a8794a; }
.step { margin: 10px 0; padding: 10px 14px; border-left: 4px solid var(--acc); background: var(--card); border-radius: 0 8px 8px 0; max-width: 92ch; }
.step b { display: block; margin-bottom: 2px; }
.key { display: flex; flex-wrap: wrap; gap: 6px 18px; font-size: 13px; color: var(--mut); margin: 8px 0; }
.sw { display: inline-block; width: 12px; height: 12px; border-radius: 3px; vertical-align: -1px; margin-right: 5px; border: 1px solid #555; }
.open { margin: 12px 0; padding: 10px 14px; border: 1px solid var(--warn); border-radius: 8px; background: var(--card); max-width: 92ch; font-size: 14px; }
.open b { color: var(--warn); } .open ul { margin: 6px 0 0 18px; padding: 0; }
table { border-collapse: collapse; width: 100%; max-width: 980px; font-size: 14px; }
th, td { border-bottom: 1px solid var(--line); padding: 6px 8px; text-align: left; vertical-align: top; }
th { color: var(--mut); font-weight: 600; font-size: 12.5px; text-transform: uppercase; letter-spacing: .04em; }
.tbl { overflow-x: auto; }
.note { font-size: 13.5px; color: var(--mut); max-width: 90ch; }
`;

const body = `<div class="wrap">
  <h1>The cord and the knob, in 3D</h1>
  <p class="lead">The back of the bed leaf seen from underneath, with the leaf level and the four legs on it. Each leg has its own cord; they run east along a corridor between the two rows of legs, turn round at the east end and come back west to one knob. A pull cord runs on from the knob through the cam cleat. You reach all of it from the hallway next to the closet, under the free edge. Click the four steps, pick one leg's cord to follow, and drag to turn the view. This is my sketch: nothing here is bought or tested.</p>
  <div class="bar" id="steps">
    <button type="button" data-s="1" class="on">1 &nbsp;The bed: legs down, knob at rest</button>
    <button type="button" data-s="2">2 &nbsp;Pull the knob: the legs lift</button>
    <button type="button" data-s="3">3 &nbsp;Press the cord into the cleat: held</button>
    <button type="button" data-s="4">4 &nbsp;Lift the cord out: the legs drop</button>
  </div>
  <div class="bar"><span class="sep">Follow:</span>
    <button type="button" data-c="all" class="on">All the cords</button><button type="button" data-c="0">Leg 1</button><button type="button" data-c="1">Leg 2</button><button type="button" data-c="2">Leg 3</button><button type="button" data-c="3">Leg 4</button><button type="button" data-c="pull">The pull cord</button>
  </div>
  <div class="bar"><span class="sep">View:</span>
    <button type="button" data-v="under" class="on">The back of the leaf</button><button type="button" data-v="east">The east end</button><button type="button" data-v="knob">The knob and the cleat</button><button type="button" data-v="turn">The turn-around eye</button><button type="button" data-v="foot">A foot and its screw eye</button><button type="button" data-v="hall">From the hallway</button>
    <label><input type="checkbox" id="cLab" checked> labels</label>
  </div>
  <div class="stage" id="stage"><canvas id="c"></canvas><div id="labels"></div></div>
  <div class="step" id="stepText"></div>
  <div class="key"><span><i class="sw" style="background:#e8782a"></i>leg 1</span><span><i class="sw" style="background:#2f78d0"></i>leg 2</span><span><i class="sw" style="background:#2f9e5a"></i>leg 3</span><span><i class="sw" style="background:#8a4fc0"></i>leg 4</span><span><i class="sw" style="background:#d93025"></i>the pull cord</span><span><i class="sw" style="background:#a8794a"></i>the knob</span><span><i class="sw" style="background:#2f7d4f"></i>the cam cleat when it grips</span></div>
  <h2>How the four cords run</h2>
  <div class="tbl"><table id="tbl"></table></div>
  <div class="open"><b>What is not settled (all my figures, nothing here is tested):</b>
    <ul>
      <li><b>Friction.</b> A leg weighs about 6 oz. If the cord rubs more than that in the eyes, the legs will not drop when you let go: use smooth ring eyes or tiny pulleys and a slippery cord.</li>
      <li><b>The turn-around eye</b> has eight strands through it (four cords going and coming back), so it wants a bigger ring, about 5/8 in, than the 3/8 in guide eyes (the parts list says so now).</li>
      <li><b>The pull</b> is about 14 in, about 7 lb a leg at the very end of the fold. A low-stretch cord keeps the stretch from eating the pull.</li>
      <li><b>The stopper knot</b> at the end of the pull cord stops against the guide eye when the knob runs back, so it sets the knob's rest place; tie it with the legs standing and the cords just taut.</li>
      <li><b>The tail.</b> The pull cord feeds through the cleat as you pull, so the stopper knot travels about 14 in west; the loose tail hangs under the leaf there. A second guide eye can hold it up.</li>
    </ul></div>
</div>`;

const script = `
(function () {
  const stage = document.getElementById("stage"), canvas = document.getElementById("c"), labelsEl = document.getElementById("labels");
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0xe9eef3);
  const camera = new THREE.PerspectiveCamera(34, 1.6, .4, 700);
  scene.add(new THREE.HemisphereLight(0xffffff, 0x8a929c, .8)); const dl = new THREE.DirectionalLight(0xffffff, .45); dl.position.set(-30, 60, 60); scene.add(dl);
  const dl2 = new THREE.DirectionalLight(0xffffff, .5); dl2.position.set(30, -80, 50); scene.add(dl2);     // from below: the back of the leaf is what we look at
  const mat = (c, o) => new THREE.MeshStandardMaterial(Object.assign({ color: c, roughness: .6, metalness: 0 }, o || {}));
  function edges(m, g, op) { m.add(new THREE.LineSegments(new THREE.EdgesGeometry(g), new THREE.LineBasicMaterial({ color: 0x22262b, transparent: true, opacity: op == null ? .4 : op }))); }
  function box(x0, x1, y0, y1, z0, z1, c, parent, o) {
    const g = new THREE.BoxGeometry(x1 - x0, y1 - y0, z1 - z0), m = new THREE.Mesh(g, mat(c, o));
    m.position.set((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2); edges(m, g); (parent || scene).add(m); return m;
  }
  function cylX(x0, x1, y, z, r, c, parent, seg) { const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, Math.abs(x1 - x0), seg || 14), mat(c)); m.rotation.z = Math.PI / 2; m.position.set((x0 + x1) / 2, y, z); (parent || scene).add(m); return m; }

  const WOOD = 0xd9bf86, WOOD2 = 0xc9a468, HARD = 0xc79a52, DECK = 0xe6d2a4, LEAFC = 0xe0a94b, STEEL = 0xb4bac2, LEGC = 0xd6b56f, RED = 0xd93025;
  const DU = 20.25, DT = 21, FRONT = 26, FR = FRONT - 1.5, YB = DU - .12, ZB = FRONT;
  const LX0 = 5.125, LW = 68.75, LH = 19.88, LT = .75, LZ = .12;
  const HC = [5, 19.75, 34.5, 49.25, 63.75].map(v => LX0 + v), HL = 3.5;

  // ---- a little of the room: the frame's front, the closet's side, the floor
  const floor = box(-12, 112, -.3, 0, -4, 92, 0xe3dfd2, null);
  box(74, 74.75, 0, 78, 0, 25, 0xc9ccd1, null, { transparent: true, opacity: .5, depthWrite: false });
  box(74.75, 99, 0, 78, 0, 25, 0xc9ccd1, null, { transparent: true, opacity: .25, depthWrite: false });   // the closet
  box(5, 74, 16.75, DU, FR - .75, FR, WOOD, null); box(5, 74, DU, DT, 0, FR, DECK, null); box(5, 74, DU, DT, FR, FRONT, HARD, null);
  [5, 6.5, 41.5, 43, 71.75, 73.25].forEach((x, i) => { if (i % 2 === 0) box(x, x + 1.5, 0, 16.75, FR - 1, FR + .5, WOOD2, null); });

  // ---- the leaf, level (it is worked level): rotation.x = -pi/2
  const leafG = new THREE.Group(); leafG.position.set(0, YB, ZB); leafG.rotation.x = -Math.PI / 2; scene.add(leafG);
  { const g = new THREE.BoxGeometry(LW, LH, LT), m = new THREE.Mesh(g, mat(0xcfae78, { roughness: .85 })); m.position.set(LX0 + LW / 2, -LH / 2, LZ + LT / 2); edges(m, g, .45); leafG.add(m); }
  { const gm = new THREE.Mesh(new THREE.BoxGeometry(14, 4, .06), mat(0x2b2d31)); gm.position.set(60, -5, LZ - .03); leafG.add(gm); }
  HC.forEach(xc => { const lp = new THREE.Mesh(new THREE.BoxGeometry(HL, 1.6, .1), mat(STEEL)); lp.position.set(xc, -.8, LZ - .05); edges(lp, lp.geometry); leafG.add(lp); });

  // ---- the legs on their brackets (legparts3d.js); its own cord pieces are hidden, this page draws the cord system itself
${legparts}
  legs.forEach(l => { l.segs.forEach(s => { s.visible = false; }); l.dot.visible = false; });
  pullSeg.visible = false; knob.visible = false; leafG.children.forEach(o => { if (o.geometry && o.geometry.type === "BoxGeometry" && o.position.x === CLV.x) o.visible = false; });

  // ---- the cord system: lanes side by side (the strands going east at yC - .25, coming back at yC + .25), rings, the knob, the cleat, the tail
  const ZC = LZ - .33, YO = yC - .25, YR = yC + .25, GUIDE_X = EYES[3], CORDR = .0625;
  const COLORS = [0xe8782a, 0x2f78d0, 0x2f9e5a, 0x8a4fc0], PULLC = 0xd93025;
  const cordMats = COLORS.map(c => new THREE.MeshStandardMaterial({ color: c, roughness: .7, transparent: true })), pullMat = new THREE.MeshStandardMaterial({ color: PULLC, roughness: .7, transparent: true });
  function seg(mt) { const m = new THREE.Mesh(new THREE.CylinderGeometry(CORDR, CORDR, 1, 6), mt); leafG.add(m); return m; }
  function put(m, a, b) { const d = new THREE.Vector3().subVectors(b, a), len = d.length(); m.position.copy(a).addScaledVector(d, .5); m.scale.set(1, Math.max(.001, len), 1); m.quaternion.setFromUnitVectors(Yax, d.normalize()); }
  function ring(x, y, r, hw) {                   // a ring eye screwed into the leaf: a short shank, then a ring hanging from it with its hole facing along the corridor
    const g = new THREE.Group(); g.position.set(x, y, LZ); leafG.add(g);
    const sh = new THREE.Mesh(new THREE.CylinderGeometry(.05, .05, .16, 8), mat(STEEL)); sh.rotation.x = Math.PI / 2; sh.position.z = -.08; g.add(sh);
    const t = new THREE.Mesh(new THREE.TorusGeometry(r, .035, 8, 24), mat(0xe2e6ea, { metalness: .2, roughness: .35 })); t.rotation.y = Math.PI / 2; t.position.z = -.16 - r; g.add(t); return g; }
  const rings = EYES.map((x, i) => i === EYES.length - 1 ? ring(x, yC, .5) : ring(x, YO, .3));           // the last is the turn-around eye: bigger, eight strands go through it
  const tailGuide = ring(GUIDE_X - .15, YR, .3);
  const cleatBase = new THREE.Mesh(new THREE.BoxGeometry(2.4, 1.0, .5), mat(0x9aa1a8)); cleatBase.position.set(CCLX, YR, LZ - .25); edges(cleatBase, cleatBase.geometry, .5); leafG.add(cleatBase);
  const camMat = new THREE.MeshStandardMaterial({ color: 0x4a4f56, roughness: .5 }), cams = [-1, 1].map(s => { const c = new THREE.Mesh(new THREE.BoxGeometry(.9, .32, .3), camMat); c.position.set(CCLX, YR + s * .32, LZ - .55); leafG.add(c); return c; });
  const knobBall = new THREE.Mesh(new THREE.SphereGeometry(.72, 20, 14), mat(0xa8794a, { roughness: .55 })); leafG.add(knobBall);
  const stopKnot = new THREE.Mesh(new THREE.SphereGeometry(.2, 12, 8), new THREE.MeshStandardMaterial({ color: PULLC, roughness: .7, transparent: true })); leafG.add(stopKnot);
  const cordS = legs.map((l, i) => { const a = []; for (let k = 0; k < 8; k++) a.push(seg(cordMats[i])); return a; });
  const pullS = [seg(pullMat), seg(pullMat), seg(pullMat), seg(pullMat), seg(pullMat)];
  const footEyes = legs.map((l, i) => { const t = new THREE.Mesh(new THREE.TorusGeometry(.13, .035, 8, 16), new THREE.MeshStandardMaterial({ color: 0xe2e6ea, metalness: .2, roughness: .35 })); leafG.add(t); return t; });   // the screw eye in each leg's end
  const lane = i => (i - 1.5) * .12;

  const P = { legs: 0, open: 0 };                // legs: 0 folded .. 1 standing; open: 0 the cord is in the cleat's jaws .. 1 lifted out
  let follow = "all";
  const KNOT0 = GUIDE_X - .45;
  function layout() {
    placeLegs(P.legs); legs.forEach(l => { l.segs.forEach(s => { s.visible = false; }); l.dot.visible = false; }); pullSeg.visible = false; knob.visible = false;
    const q = P.legs * P.legs, th = i => -LEGS[i].dir * (Math.PI / 2) * (1 - q);
    let s = 0; legs.forEach((l, i) => { s += g0[i] - padPt(l, th(i)).distanceTo(eyeOf(l)); }); s /= legs.length;       // how far the knob has been pulled west
    const J = new THREE.Vector3(J0 - s, YR, ZC - .62); knobBall.position.copy(J);
    legs.forEach((l, i) => {
      const o = lane(i), pad = padPt(l, th(i)); footEyes[i].position.copy(pad); footEyes[i].rotation.set(0, Math.PI / 2, 0);
      const E = new THREE.Vector3(EYES[l.L.e], YO + o, ZC), pts = [pad, E];
      for (let k = l.L.e + 1; k < EYES.length - 1; k++) pts.push(new THREE.Vector3(EYES[k], YO + o, ZC));      // the guide rings on the way east: the cord runs straight through them
      pts.push(new THREE.Vector3(XT, YO + o, ZC), new THREE.Vector3(XT, YR + o, ZC), new THREE.Vector3(J.x + .45, YR + o * .5, J.z + .1));   // round the turn-around ring and back west to the knob
      cordS[i].forEach((m, k) => { if (k < pts.length - 1) { put(m, pts[k], pts[k + 1]); m.visible = true; } else m.visible = false; });
    });
    // the pull cord: out of the knob's west side, into the cleat's jaws (or lifted out of them), on west to the tail guide and the stopper knot, which has travelled as far as the knob
    const lift = P.open, zj = LZ - .55 - lift * .6;
    const jw = new THREE.Vector3(J.x - .6, YR, J.z + .12), cIn = new THREE.Vector3(CCLX + 1.2, YR, zj), cOut = new THREE.Vector3(CCLX - 1.2, YR, zj);
    const tg = new THREE.Vector3(GUIDE_X - .15, YR, ZC), xk = KNOT0 - s, kn = new THREE.Vector3(xk, YR, ZC - Math.min(1.6, (GUIDE_X - xk) * .07));
    put(pullS[0], jw, cIn); put(pullS[1], cIn, cOut); put(pullS[2], cOut, tg);
    const mid = new THREE.Vector3((tg.x + kn.x) / 2, YR, kn.z - .3); put(pullS[3], tg, mid); put(pullS[4], mid, kn);
    stopKnot.position.copy(kn);
    cams.forEach((c, k) => { c.rotation.z = (k ? 1 : -1) * (.32 - lift * .75); });
    cleatBase.material.color.setHex(P.open < .05 ? 0x2f7d4f : 0x9aa1a8);
    const dim = (m, on) => { m.opacity = on ? 1 : .14; };                     // following one cord: the others fade
    cordMats.forEach((m, i) => dim(m, follow === "all" || +follow === i)); dim(pullMat, follow === "all" || follow === "pull"); dim(stopKnot.material, follow === "all" || follow === "pull");
    window.__cordS = s;
  }
  const SPEED = { legs: .5, open: 1.6 };
  let queue = [], cur = null, step = 1;
  const STEPS = { 1: [{ open: 0 }, { legs: 1 }], 2: [{ open: 0 }, { legs: 0 }], 3: [{ legs: 0 }, { open: 0 }], 4: [{ legs: 0 }, { open: 1 }, { legs: 1 }] };
  const TEXT = {
    1: ["The bed: the legs are down, the knob is at rest", "With the leaf level and the legs standing, the knob hangs near the east end of the leaf, 1 3/8 in from the turn-around ring, and the cam cleat is open. The cords are just taut: from each foot up to its ring eye, east along the corridor through the other rings, round the big turn-around ring and back west to the knob. The stopper knot on the pull cord sits against the guide eye west of the cleat."],
    2: ["Pull the knob: the legs lift", "Reach in under the free edge at the east end, take the knob in your hand and pull it west, about 14 in, toward the cleat. The cords run through their rings and lift each foot up to its ring eye, so all four legs swing up flat against the leaf (legs 1, 2 and 3 toward the closet, leg 4 toward the rear doors). The pull cord slides through the cleat, and the stopper knot travels west with it."],
    3: ["Press the cord into the cleat: held", "With the knob about 2 1/2 in from the cleat, press the pull cord down into the cleat's jaws: the two cams grip it when it tries to run back east, so the legs stay folded. The knob just hangs by the cleat. Now you can lower the leaf: the legs go up with it."],
    4: ["Lift the cord out: the legs drop", "With the leaf level again, lift the pull cord out of the cam cleat's jaws. Nothing holds the cords now, so gravity drops the legs to upright, pulling the cords back through the rings; the knob runs back east to its rest place and the stopper knot comes back to the guide eye and stops there."]
  };
  const CTXT = { all: "All four cords and the pull cord.", 0: "Leg 1 (orange): from its foot, back west to its ring eye (17 7/8 in), then 55 in east along the corridor through the other rings to the turn-around ring, round it and 15 in back to the knob: the longest cord.", 1: "Leg 2 (blue): from its foot back west to its ring eye (39 5/8 in), then east to the turn-around ring and back to the knob.", 2: "Leg 3 (green): from its foot back west to the shared ring eye (61 1/4 in), then 12 in east to the turn-around ring and back to the knob.", 3: "Leg 4 (purple): the leg folds toward the rear doors, so its foot is west of the shared ring eye and its cord runs east to it, on to the turn-around ring and back to the knob.", pull: "The pull cord (red): from the knob west through the cam cleat, on to the guide eye and the stopper knot." };
  function setText() { document.getElementById("stepText").innerHTML = "<b>" + TEXT[step][0] + "</b>" + TEXT[step][1] + (follow !== "all" ? "<br><i>" + CTXT[follow] + "</i>" : ""); document.querySelectorAll("#steps [data-s]").forEach(b => b.classList.toggle("on", +b.dataset.s === step)); }
  const VIEWFOR = { 1: "east", 2: "east", 3: "knob", 4: "east" };
  function go(s) { step = s; queue = STEPS[s].slice(); cur = queue.shift(); setText(); setView(VIEWFOR[s]); }
  let last = 0, dirty = true;
  function advance(ts) {
    const dt = last ? Math.min(.05, (ts - last) / 1000) : .016; last = ts; let moved = false;
    if (cur) {
      let done = true;
      Object.keys(cur).forEach(k => { const d = cur[k] - P[k]; if (Math.abs(d) < .0015) { if (P[k] !== cur[k]) { P[k] = cur[k]; moved = true; } return; } done = false; moved = true; P[k] += Math.sign(d) * Math.min(Math.abs(d), SPEED[k] * dt); });
      if (done) cur = queue.shift() || null;
    }
    if (moved) layout(); return moved;
  }

  // ---- labels
  const V = (x, y, z) => new THREE.Vector3(x, y, z), wp = (x, y, z) => leafG.localToWorld(new THREE.Vector3(x, y, z));
  const LAB = [
    ["ring eye for leg 1's cord", "cd", () => wp(EYES[0], YO, ZC - .3), () => true, { under: [-10, -30] }],
    ["guide ring eyes: the cords pass through them", "hw", () => wp(EYES[1], YO, ZC - .3), () => true, { under: [10, -58] }],
    ["ring eye for leg 2", "cd", () => wp(EYES[2], YO, ZC - .3), () => true, { under: [30, -30] }],
    ["shared ring eye for legs 3 and 4", "cd", () => wp(EYES[4], YO, ZC - .3), () => true, { east: [-50, 40], foot: [-20, 40] }],
    ["turn-around ring eye: eight strands, so a bigger ring (5/8 in)", "hw", () => wp(XT, yC, ZC - .5), () => true, { under: [10, -50], east: [60, -50], turn: [-80, -50] }],
    ["knob: the four cords are tied here", "kn", () => knobBall.localToWorld(V(0, 0, 0)), () => true, { under: [-70, 56], east: [-60, 50], knob: [-80, 70], hall: [0, 50] }],
    ["cam cleat: grips the pull cord", "hw", () => wp(CCLX, YR, LZ - .6), () => true, { under: [50, 60], east: [-20, -44], knob: [10, -50], hall: [-20, -40] }],
    ["pull cord", "cd", () => wp(CCLX + 1.5, YR, ZC - .3), () => true, { knob: [60, 40] }],
    ["guide eye for the tail", "hw", () => wp(GUIDE_X - .15, YR, ZC - .5), () => true, { under: [-60, -34], knob: [-60, -40] }],
    ["stopper knot", "cd", () => stopKnot.localToWorld(V(0, 0, 0)), () => true, { under: [-40, 36], knob: [-60, 40] }],
    ["screw eye in the leg's end: the cord is tied here", "lg", () => legs[2].a ? legs[2].dot.localToWorld(V(0, 0, 0)) : wp(70, yC, 0), () => true, { foot: [100, -40] }],
    ["leg 3, folded toward the closet", "lg", () => wp(LEGS[2].x + 5, legs[2].yp, ZPIV), () => P.legs < .1, { foot: [-70, 30], east: [-60, 30] }],
    ["leg 4, folded toward the rear doors", "lg", () => wp(LEGS[3].x - 5, legs[3].yp, ZPIV), () => P.legs < .1, { foot: [-30, -60], east: [-30, -40] }]
  ].map(a => { const d = document.createElement("div"); d.className = "lbl " + a[1]; d.textContent = a[0]; labelsEl.appendChild(d); return { el: d, get: a[2], when: a[3], offs: a[4] }; });

  // ---- the camera
  const view = { yaw: 10, pitch: -62, dist: 60, tx: 50, ty: 19, tz: 38 }, goal = Object.assign({}, view);
  const PRESET = {
    under: { yaw: 6, pitch: -66, dist: 72, tx: 44, ty: 19, tz: 38 },
    east: { yaw: 18, pitch: -52, dist: 34, tx: 62, ty: 19, tz: 38 },
    knob: { yaw: -12, pitch: -48, dist: 15, tx: 62, ty: 19.6, tz: 39 },
    turn: { yaw: 40, pitch: -40, dist: 13, tx: 71.5, ty: 19.6, tz: 39.5 },
    foot: { yaw: 30, pitch: -42, dist: 13, tx: 66, ty: 19.5, tz: 41 },
    hall: { yaw: 88, pitch: -12, dist: 26, tx: 63, ty: 19.5, tz: 39.5 }
  };
  let vname = "under";
  function setView(name) { vname = name; Object.assign(goal, PRESET[name]); document.querySelectorAll("[data-v]").forEach(x => x.classList.toggle("on", x.dataset.v === name)); }
  function setCam() {
    const yaw = view.yaw * Math.PI / 180, pit = view.pitch * Math.PI / 180, dist = view.dist * Math.max(1, 1.5 / camera.aspect);
    camera.position.set(view.tx + dist * Math.cos(pit) * Math.sin(yaw), view.ty + dist * Math.sin(pit), view.tz + dist * Math.cos(pit) * Math.cos(yaw));
    camera.up.set(0, 1, 0); camera.lookAt(view.tx, view.ty, view.tz);
    floor.visible = camera.position.y > .6 && view.pitch > -20;
  }
  function resize() { const w = stage.clientWidth, h = Math.max(380, Math.min(700, Math.round(w * .6))); stage.style.height = h + "px"; renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2)); renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix(); dirty = true; }
  function frame(ts) {
    let moving = advance(ts);
    ["yaw", "pitch", "dist", "tx", "ty", "tz"].forEach(k => { if (Math.abs(goal[k] - view[k]) > .01) { view[k] += (goal[k] - view[k]) * .12; moving = true; } else view[k] = goal[k]; });
    if (moving || dirty) {
      setCam(); renderer.render(scene, camera); dirty = false; scene.updateMatrixWorld(true);
      const w = stage.clientWidth, h = stage.clientHeight, show = document.getElementById("cLab").checked;
      LAB.forEach(l => { const p = l.get(); p.project(camera); const o = l.offs[vname], ok = show && p.z < 1 && o && l.when(); l.el.style.display = ok ? "" : "none"; if (ok) { l.el.style.left = ((p.x + 1) / 2 * w + o[0]) + "px"; l.el.style.top = ((1 - p.y) / 2 * h + o[1]) + "px"; } });
    }
    requestAnimationFrame(frame);
  }
  let pinch = null; const pts = new Map();
  stage.addEventListener("pointerdown", e => { stage.setPointerCapture(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]); });
  stage.addEventListener("pointermove", e => {
    if (!pts.has(e.pointerId)) return; const prev = pts.get(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]);
    if (pts.size === 2) { const a = [...pts.values()], d = Math.hypot(a[0][0] - a[1][0], a[0][1] - a[1][1]); if (pinch) goal.dist = Math.max(5, Math.min(200, goal.dist * pinch / d)); pinch = d; return; }
    goal.yaw -= (e.clientX - prev[0]) * .4; goal.pitch = Math.max(-89, Math.min(60, goal.pitch + (e.clientY - prev[1]) * .3)); view.yaw = goal.yaw; view.pitch = goal.pitch; dirty = true;
  });
  const up = e => { pts.delete(e.pointerId); pinch = null; };
  stage.addEventListener("pointerup", up); stage.addEventListener("pointercancel", up);
  stage.addEventListener("wheel", e => { e.preventDefault(); goal.dist = Math.max(5, Math.min(200, goal.dist * (1 + Math.sign(e.deltaY) * .08))); }, { passive: false });
  document.querySelectorAll("#steps [data-s]").forEach(b => b.addEventListener("click", () => go(+b.dataset.s)));
  document.querySelectorAll("[data-v]").forEach(b => b.addEventListener("click", () => setView(b.dataset.v)));
  document.querySelectorAll("[data-c]").forEach(b => b.addEventListener("click", () => { follow = b.dataset.c; document.querySelectorAll("[data-c]").forEach(x => x.classList.toggle("on", x === b)); layout(); setText(); dirty = true; }));
  document.getElementById("cLab").addEventListener("change", () => { dirty = true; });

  // ---- the table of cord lengths, worked out from the same numbers (folded and pulled: the cord is taut)
  { const rows = [], inch = v => { const f = Math.floor(v / 12), r = Math.round(v - f * 12); return (f ? f + " ft " : "") + r + " in"; };
    let tot = 0; legs.forEach((l, i) => { const pad = padPt(l, -LEGS[i].dir * Math.PI / 2), E = eyeOf(l), a = pad.distanceTo(E), b = XT - E.x, c = XT - (J0 - PULL), len = a + b + c + 1.5 + 6; tot += len;
      rows.push("<tr><td><i class='sw' style='background:#" + COLORS[i].toString(16).padStart(6, "0") + "'></i>Leg " + (i + 1) + "</td><td>" + (a).toFixed(1) + " in: the foot back to its ring eye</td><td>" + b.toFixed(1) + " in east to the turn-around ring, " + c.toFixed(1) + " in back to the knob</td><td>about " + inch(len) + "</td></tr>"); });
    const pc = (J0 - PULL) - (KNOT0 - PULL) + 6; tot += pc;
    rows.push("<tr><td><i class='sw' style='background:#d93025'></i>Pull cord</td><td>knob to cleat 2 1/2 in, on to the guide eye and the stopper knot</td><td>the knot travels 14 in west</td><td>about " + inch(pc) + "</td></tr>");
    document.getElementById("tbl").innerHTML = "<tr><th>Cord</th><th>Foot to its ring eye</th><th>Along the corridor, round the turn-around ring, back to the knob</th><th>Length (with 6 in for the knots)</th></tr>" + rows.join("") + "<tr><td><b>Total</b></td><td colspan='2'>the plan buys about 25 ft, which leaves a spare</td><td><b>about " + inch(tot) + "</b></td></tr>"; }

  window.addEventListener("resize", resize); resize(); layout(); setText(); setCam(); requestAnimationFrame(frame);
  window.__cord3d = { P, view, goal, PRESET, go, setView, set: (lg, op, f) => { cur = null; queue = []; P.legs = lg; P.open = op; follow = f || "all"; layout(); dirty = true; } };
})();
`;

const title = 'Cord and Knob in 3D';
const page = lib => `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${title}</title><style>${css}</style></head><body>${body}<script src="${lib}"></script><script>${script}</script></body></html>`;
fs.writeFileSync(__dirname + '/../cord3d.html', page(CDN));
if (process.env.SC) {
  const SC = process.env.SC;
  fs.mkdirSync(SC + '/three3d', { recursive: true }); fs.mkdirSync(SC + '/cord3d', { recursive: true });
  fs.writeFileSync(SC + '/three3d/cord3d_local.html', page(SC + '/three3d/node_modules/three/build/three.min.js'));
  fs.writeFileSync(SC + '/cord3d/index.html', `<title>${title}</title><meta name="claude:viewport-fit-sides" content="cover"><style>${css}</style>${body}<script src="${CDN}"></script><script>${script}</script>`);
}
console.log('cord3d.html written');
