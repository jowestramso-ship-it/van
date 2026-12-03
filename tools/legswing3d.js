/* Builds ../legswing3d.html: ONE whole leaf leg folding in 3D, from standing on the floor to lying flat under the level leaf (user, 2026-12-02: 'show me the whole leg folding in 3D').
   It is the plan's leg 1 (shelfdata.py LEG_*, BRK_*, FOOT_*, CORD_*): the pine leg on its bracket and pin, the leveling foot, the screw eye and the cord that runs from it to the ring eye in the leaf and on east to the knob. Pull the knob and the leg swings up
   about the pin and lies along the back of the leaf; lift the cord out of the cleat and gravity swings it back down. Side view first (the swing is in the plane along the wall), with the path of the foot and ghost positions of the leg, then three-quarter, from below,
   and close-ups of the bracket and of the foot as it moves. MY SKETCH (nothing built or tested). Units are inches. Scene X runs along the wall (the leg folds toward +x), Y is up (the leaf's back face is y = 0, the pin is .5 under it, the floor 19.75 under the pin),
   Z runs across the leaf toward the free edge. Run:  SC=<scratchpad> node tools/legswing3d.js  (writes ../legswing3d.html, and with SC set SC/three3d/legswing3d_local.html for stills and SC/legswing3d/index.html for the artifact) */
const fs = require('fs');
const CDN = 'https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js';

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
.bar button.go { border-color: var(--acc); background: var(--acc); color: #fff; font-weight: 600; }
.bar .sep { color: var(--mut); font-size: 13px; margin-left: 6px; }
.bar label { display: inline-flex; gap: 6px; align-items: center; }
.bar input[type=range] { width: 200px; }
.stage { position: relative; border: 1px solid var(--line); border-radius: 10px; overflow: hidden; background: #e9eef3; touch-action: none; }
.stage canvas { display: block; width: 100%; height: 100%; }
.hud { position: absolute; left: 10px; top: 8px; padding: 3px 9px; font: 600 13px/1.4 ui-monospace, "SF Mono", Menlo, Consolas, monospace; background: rgba(27,26,23,.82); color: #fff; border-radius: 6px; pointer-events: none; }
.lbl { position: absolute; transform: translate(-50%, -100%); padding: 0 5px; font-size: 11px; line-height: 1.3; font-weight: 600; background: rgba(255,255,255,.94); color: #1b1a17; border: 1px solid #888; border-radius: 4px; pointer-events: none; white-space: nowrap; }
.lbl.st { border-color: #555; } .lbl.wd { border-color: #8a6a1f; } .lbl.bo { border-color: #185FA5; } .lbl.lf { border-color: #b45309; } .lbl.cd { border-color: #c0392b; color: #8f1d12; }
.step { margin: 10px 0; padding: 10px 14px; border-left: 4px solid var(--acc); background: var(--card); border-radius: 0 8px 8px 0; max-width: 92ch; }
.step b { display: block; margin-bottom: 2px; }
.open { margin: 12px 0; padding: 10px 14px; border: 1px solid var(--warn); border-radius: 8px; background: var(--card); max-width: 92ch; font-size: 14px; }
.open b { color: var(--warn); } .open ul { margin: 6px 0 0 18px; padding: 0; }
table { border-collapse: collapse; width: 100%; max-width: 980px; font-size: 14px; }
th, td { border-bottom: 1px solid var(--line); padding: 6px 8px; text-align: left; vertical-align: top; }
th { color: var(--mut); font-weight: 600; font-size: 12.5px; text-transform: uppercase; letter-spacing: .04em; }
.tbl { overflow-x: auto; }
.note { font-size: 13.5px; color: var(--mut); max-width: 90ch; }
`;

const body = `<div class="wrap">
  <h1>One leg folding, in 3D</h1>
  <p class="lead">The whole of leg 1 of the bed leaf, from the floor to the leaf: the pine leg on its bracket and pin, the foot, and the red cord that folds it. Press <b>Pull the knob</b> and watch the cord shorten as the leg swings up about the pin until it lies flat under the leaf; press <b>Release</b> and it drops by its own weight. Drag to turn the view, or slide the angle yourself. This is my sketch: nothing is built or tested.</p>
  <div class="bar">
    <button type="button" class="go" id="bFold">Pull the knob: the leg folds</button>
    <button type="button" class="go" id="bDrop">Release the cord: the leg drops</button>
    <label>angle <input type="range" id="sw" min="0" max="100" value="0"></label>
    <label><input type="checkbox" id="cPath" checked> path of the foot</label><label><input type="checkbox" id="cLab" checked> labels</label>
  </div>
  <div class="bar"><span class="sep">View:</span>
    <button type="button" data-v="side" class="on">Side, the whole swing</button><button type="button" data-v="three">Three-quarter</button><button type="button" data-v="under">From underneath</button><button type="button" data-v="bracket">The bracket</button><button type="button" data-v="foot">Follow the foot</button>
  </div>
  <div class="stage" id="stage"><canvas id="c"></canvas><div class="hud" id="hud"></div><div id="labels"></div></div>
  <div class="step" id="stepText"></div>
  <h2>What happens, in order</h2>
  <div class="tbl"><table>
    <tr><th>Step</th><th>Leg</th><th>Cord</th></tr>
    <tr><td>1. The bed is made up (leaf level)</td><td>Hangs from the pin and rests on the stop bolt, upright. The foot stands on the floor, 19.75 in below the pin; the leaf's back face is .5 in above the pin.</td><td>Slack: the knot on the screw eye runs up to the ring eye in the leaf (11 in along from the pin, 2 1/4 in toward the wall) and on east along the leaf to the knob.</td></tr>
    <tr><td>2. Pull the knob 14 in west and cleat it</td><td>The cord pulls the foot up and back toward the pin; the leg swings about the pin, its foot rising along a circle 19.75 in across.</td><td>It runs east through the ring eye, around the turn-around eye at the east end and back west to the knob: pulling the knob west feeds the cord east, 14 in in all (the yellow bead).</td></tr>
    <tr><td>3. Folded</td><td>The leg lies flat along the back of the leaf, .125 in under it, its foot 19 3/4 in east of the pin and the 3/4 in base .125 in under the leaf. The cleat holds it there while the leaf swings down for the day.</td><td>Taut and short: about 8 in from the screw eye to the ring eye. It is held by the cam cleat, not by the bracket.</td></tr>
    <tr><td>4. Lift the cord out of the cleat (leaf level)</td><td>Gravity swings the leg down about the pin until it rests on the stop bolt, upright, in about a second.</td><td>It runs back out through the ring eye as the leg falls; the stopper knot sets how much is left slack.</td></tr>
  </table></div>
  <div class="open"><b>What to look at (all my figures, nothing tested):</b>
    <ul>
      <li>The foot rises 19.75 in along an arc, so the cord has to shorten by about 14 in: the pull is steepest at the start, when the leg hangs straight down and the cord is almost vertical, and it gets easy toward the end. About 7 lb at the worst point for a 6 oz pine leg is my rough figure.</li>
      <li>The leg's top end, rounded round the pin, stays clear of the leaf all the way (the pin is .5 in under it) and the foot's base never comes within 1/8 in of it.</li>
      <li>Only the leg's own weight swings it down, so friction in the ring eyes matters; smooth eyes or tiny pulleys are the fix if a leg sticks.</li>
    </ul></div>
  <p class="note">Not settled: the friction of the eyes against the cord, the pull (a test with the first leg will show it), whether something small (a magnet or a turn button at the foot) should hold the folded leg while driving, and about 1/3 in of clearance between a folded leg and bracket and the three posts behind the hanging leaf.</p>
</div>`;

const script = `
(function () {
  const stage = document.getElementById("stage"), canvas = document.getElementById("c"), labelsEl = document.getElementById("labels"), hud = document.getElementById("hud");
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0xe9eef3);
  const camera = new THREE.PerspectiveCamera(34, 1.6, .3, 800);
  scene.add(new THREE.HemisphereLight(0xffffff, 0x8a929c, .8));
  const dl = new THREE.DirectionalLight(0xffffff, .5); dl.position.set(40, 50, 60); scene.add(dl);
  const dl2 = new THREE.DirectionalLight(0xffffff, .4); dl2.position.set(-40, -50, 30); scene.add(dl2);
  const mat = (c, o) => new THREE.MeshStandardMaterial(Object.assign({ color: c, roughness: .55, metalness: 0 }, o || {}));
  const STEELM = mat(0xd5dae0, { roughness: .35, metalness: .15 }), NUTM = mat(0x9aa1a9, { roughness: .4, metalness: .15 }), WOODM = mat(0xd6b56f, { roughness: .8 }), PLYM = mat(0xcfae78, { roughness: .85 });
  const RUBM = mat(0x1a1b1d, { roughness: .9 }), CORDM = mat(0xd93025, { roughness: .8 });
  const edge = (m, op) => { m.add(new THREE.LineSegments(new THREE.EdgesGeometry(m.geometry, 30), new THREE.LineBasicMaterial({ color: 0x22262b, transparent: true, opacity: op == null ? .35 : op }))); return m; };

  // ---- the numbers (shelfdata.py LEG_*, FOOT_*, BRK_*, EYE_*): the pin is .5 under the leaf's back face (y = 0), 18 3/4 in of pine below it, the foot 1.0 out (hex shoulder .2, stud .6, base .25), the stop bolt .47 on the side away from the fold
  const PIN = .5, LEGT = .75, LEGW = 1.5, BAR = 18.75, TOP = .4, FOOT = 1.0, PADR = .375, SHR = .25, SHH = .2, BASEH = .25;
  const EYEOFF = .42, RING_R = .13, WIRE = .035, PINH = .13, STOP = .5, R = BAR + FOOT, EYE_LP = BAR + WIRE + RING_R;     // R: pin to the floor (19.75)
  const world = new THREE.Group(); scene.add(world);

  // ---- the leaf, level: 3/4 in plywood, its back face down at y = 0, 20 in deep (the free edge at z = 3.5, the pin 3 1/2 in in from it), and the ring eye in the cord corridor 11 in along from the pin, 2 1/4 in further in
  const leafMat = PLYM.clone(); leafMat.transparent = true; leafMat.opacity = .92;
  const leaf = edge(new THREE.Mesh(new THREE.BoxGeometry(40, .75, 20), leafMat), .4); leaf.position.set(14, .375, -6.5); world.add(leaf);
  const RING_PT = new THREE.Vector3(11, -.26, -2.25), CORD_END = 33;
  { const sh = new THREE.Mesh(new THREE.CylinderGeometry(.03, .03, .5, 8), STEELM); sh.position.set(11, .25, -2.25); world.add(sh);
    const rg = new THREE.Mesh(new THREE.TorusGeometry(.12, .03, 8, 16), STEELM); rg.position.set(11, -.15, -2.25); world.add(rg); }
  const aLeaf = new THREE.Object3D(); aLeaf.position.set(27, .4, 3.5); world.add(aLeaf);

  // ---- the bracket (plate, two ears, pin bolt, stop bolt) on the back of the leaf
  const bracket = new THREE.Group(); world.add(bracket);
  { const pl = edge(new THREE.Mesh(new THREE.BoxGeometry(2.4, .0625, 2.3), STEELM), .5); pl.position.set(0, -.03, 0); bracket.add(pl);
    [-1, 1].forEach(sg => { const e = edge(new THREE.Mesh(new THREE.BoxGeometry(1.5, .8125 - .0625, .125), STEELM), .4); e.position.set(-.15, -.0625 - (.8125 - .0625) / 2, sg * .8425); bracket.add(e); });
    [[0, "pin"], [-STOP, "stop"]].forEach(b => { const bo = new THREE.Mesh(new THREE.CylinderGeometry(.11, .11, 2.25, 12), STEELM); bo.rotation.x = Math.PI / 2; bo.position.set(b[0], -PIN, 0); bracket.add(bo);
      const hd = new THREE.Mesh(new THREE.CylinderGeometry(.25, .25, .17, 6), STEELM); hd.rotation.x = Math.PI / 2; hd.position.set(b[0], -PIN, 1.03); bracket.add(hd); }); }
  const aPin = new THREE.Object3D(); aPin.position.set(0, -PIN, 1.1); world.add(aPin);
  const aStop = new THREE.Object3D(); aStop.position.set(-STOP, -PIN, 1.1); world.add(aStop);

  // ---- the leg, hanging from the pin (legG's origin) and swinging toward +x; its foot and screw eye on it
  const legG = new THREE.Group(); legG.position.set(0, -PIN, 0); world.add(legG);
  { const s = new THREE.Shape(), r = LEGT / 2, c = TOP - r;
    s.moveTo(-r, -BAR); s.lineTo(r, -BAR); s.lineTo(r, c); s.absarc(0, c, r, 0, Math.PI, false); s.lineTo(-r, -BAR);
    const h = new THREE.Path(); h.absarc(0, 0, PINH, 0, Math.PI * 2, true); s.holes.push(h);
    const g = new THREE.ExtrudeGeometry(s, { depth: LEGW, bevelEnabled: false, curveSegments: 24 }); g.translate(0, 0, -LEGW / 2);
    legG.add(edge(new THREE.Mesh(g, WOODM), .3)); }
  const shd = edge(new THREE.Mesh(new THREE.CylinderGeometry(SHR, SHR, SHH, 6), NUTM), .4); shd.position.y = -BAR - SHH / 2; legG.add(shd);                                  // the leveling foot: hex shoulder, stud, base (wood-screw stem inside the leg)
  const stud = new THREE.Mesh(new THREE.CylinderGeometry(.125, .125, FOOT - BASEH - SHH, 12), STEELM); stud.position.y = -BAR - SHH - (FOOT - BASEH - SHH) / 2; legG.add(stud);
  const rub = new THREE.Mesh(new THREE.CylinderGeometry(PADR, PADR, BASEH, 32), RUBM); rub.position.y = -BAR - FOOT + BASEH / 2; legG.add(rub);
  const eyeG = new THREE.Group(); eyeG.position.set(0, 0, -EYEOFF); legG.add(eyeG);
  const ring = new THREE.Mesh(new THREE.TorusGeometry(RING_R, WIRE, 8, 20), STEELM); ring.rotation.y = Math.PI / 2; ring.position.y = -BAR - WIRE - RING_R; eyeG.add(ring);
  const knot = new THREE.Mesh(new THREE.SphereGeometry(.09, 10, 8), CORDM); knot.position.y = -BAR - WIRE - 2 * RING_R + WIRE + .05; eyeG.add(knot);
  const aLeg = new THREE.Object3D(); aLeg.position.set(LEGT / 2, -9, 0); legG.add(aLeg);
  const aFoot = new THREE.Object3D(); aFoot.position.set(PADR, -BAR - FOOT + .15, 0); legG.add(aFoot);
  const footPt = new THREE.Object3D(); footPt.position.set(0, -BAR - FOOT + .1, 0); legG.add(footPt);

  // ---- the cord: knot to the ring eye in the leaf, on east along the corridor to the far end; a yellow bead rides the stub to show how far the cord has run
  const cord1 = new THREE.Mesh(new THREE.CylinderGeometry(.045, .045, 1, 6), CORDM), cord2 = new THREE.Mesh(new THREE.CylinderGeometry(.045, .045, 1, 6), CORDM), cone = new THREE.Mesh(new THREE.ConeGeometry(.28, .7, 12), CORDM);
  cone.rotation.z = -Math.PI / 2; cone.position.set(CORD_END + .3, RING_PT.y, RING_PT.z); world.add(cord1, cord2, cone);
  const bead = new THREE.Mesh(new THREE.SphereGeometry(.17, 12, 10), mat(0xffd23f, { roughness: .4 })); world.add(bead);
  const Yax = new THREE.Vector3(0, 1, 0);
  function setSeg(m, a, b) { const d = new THREE.Vector3().subVectors(b, a), len = d.length(); m.position.copy(a).addScaledVector(d, .5); m.scale.set(1, Math.max(.001, len), 1); m.quaternion.setFromUnitVectors(Yax, d.normalize()); }
  setSeg(cord2, RING_PT, new THREE.Vector3(CORD_END, RING_PT.y, RING_PT.z));
  const aCordEnd = new THREE.Object3D(); aCordEnd.position.set(CORD_END, RING_PT.y, RING_PT.z); world.add(aCordEnd);

  // ---- the floor, and the path of the foot (a dashed arc) with three ghost positions of the leg
  const floor = new THREE.Mesh(new THREE.BoxGeometry(90, .3, 40), mat(0xe3dfd2, { transparent: true, opacity: .9 })); floor.position.set(10, -PIN - R - .15, -4); world.add(floor);
  const pathG = new THREE.Group(); world.add(pathG);
  { const pts = []; for (let i = 0; i <= 60; i++) { const a = i / 60 * Math.PI / 2; pts.push(new THREE.Vector3(R * Math.sin(a), -PIN - R * Math.cos(a), 0)); }
    const arc = new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), new THREE.LineDashedMaterial({ color: 0x185FA5, dashSize: .5, gapSize: .35 })); arc.computeLineDistances(); pathG.add(arc);
    [.25, .5, .75].forEach(f => { const gh = new THREE.Mesh(new THREE.BoxGeometry(LEGT, R - .3, LEGW), mat(0xd6b56f, { transparent: true, opacity: .22, depthWrite: false })); gh.position.set(0, -(R - .3) / 2 - .3, 0);
      const gg = new THREE.Group(); gg.position.set(0, -PIN, 0); gg.rotation.z = f * Math.PI / 2; gg.add(gh); pathG.add(gg);
      const dot = new THREE.Mesh(new THREE.SphereGeometry(.14, 10, 8), mat(0x185FA5)); dot.position.set(R * Math.sin(f * Math.PI / 2), -PIN - R * Math.cos(f * Math.PI / 2), 0); pathG.add(dot); }); }
  const aArc = new THREE.Object3D(); aArc.position.set(R * Math.sin(Math.PI / 5), -PIN - R * Math.cos(Math.PI / 5), 0); world.add(aArc);

  // ---- the motion: th is the swing, 0 hanging down .. 1 lying flat (90 degrees)
  const P = { th: 0 };
  let L0 = 0;
  function apply() {
    legG.rotation.z = P.th * Math.PI / 2; scene.updateMatrixWorld(true);
    const a = knot.getWorldPosition(new THREE.Vector3()); setSeg(cord1, a, RING_PT);
    if (!L0) { const t = P.th; legG.rotation.z = 0; scene.updateMatrixWorld(true); L0 = knot.getWorldPosition(new THREE.Vector3()).distanceTo(RING_PT); legG.rotation.z = t * Math.PI / 2; scene.updateMatrixWorld(true); }
    const s = L0 - a.distanceTo(RING_PT); bead.position.set(RING_PT.x + 3.5 + s, RING_PT.y, RING_PT.z);
    const th = P.th * 90, lift = R * (1 - Math.cos(P.th * Math.PI / 2));
    hud.textContent = "angle " + th.toFixed(0) + " deg  |  foot " + lift.toFixed(1) + " in above the floor  |  cord pulled " + s.toFixed(1) + " in";
    const k = P.th < .02 ? 0 : P.th > .98 ? 2 : 1; if (k !== phase) { phase = k; document.getElementById("stepText").innerHTML = "<b>" + TEXT[k][0] + "</b>" + TEXT[k][1]; }
    dirty = true;
  }
  let phase = -1, dirty = true, anim = null;
  const TEXT = [
    ["Standing: the bed is made up", "The leaf is level and the leg hangs from the pin through both ears of the bracket, resting against the stop bolt on its left so it cannot swing on past upright. The foot stands on the floor 19.75 in below the pin. The red cord is slack: from the knot on the screw eye it runs up to the ring eye in the leaf and on east to the knob. Press Pull the knob."],
    ["Swinging", "The cord shortens and pulls the foot up and back toward the pin, so the leg swings about the pin and the foot follows the dashed circle. The yellow bead on the cord shows how far the cord has run east through the ring eye: that is how far the knob has been pulled west. Nothing else moves: the bracket, the pin and the stop stay put."],
    ["Folded: the leg lies flat under the leaf", "The leg lies along the back of the leaf, .125 in under it, between the two ears of the bracket and under its plate; the 3/4 in base is .125 in under the leaf. The cord has run 14 in and the cam cleat holds it, which is all that keeps the leg up. Press Release the cord and gravity swings the leg back down."]
  ];
  const SPEED = { fold: 6, drop: 1.1 };
  function play(kind) { const to = kind === "fold" ? 1 : 0, d = Math.abs(to - P.th); if (d < .005) return; anim = { kind, from: P.th, to, t: 0, dur: SPEED[kind] * d }; }

  // ---- labels
  const V = (x, y, z) => new THREE.Vector3(x, y, z), wp = o => o.getWorldPosition(new THREE.Vector3());
  // [text, class, anchor, when, {view: [dx, dy]}]: a label shows only in the views listed, at that pixel offset from its anchor
  const LAB = [
    ["bed leaf, level: 3/4 in plywood", "lf", () => wp(aLeaf), () => true, { side: [0, -34], three: [70, -30], under: [-60, 60] }],
    ["bracket and pin (RB21)", "st", () => wp(aPin), () => true, { side: [-96, -26], three: [-100, -30], under: [-100, 30], bracket: [-120, -50] }],
    ["stop bolt: the leg rests on it", "bo", () => wp(aStop), () => P.th < .3, { bracket: [-170, 10] }],
    ["pine 1x2 leg (3/4 x 1 1/2), 19 1/8 long", "wd", () => wp(aLeg), () => true, { side: [-120, 0], three: [-120, 0], under: [-130, 20], bracket: [150, 60] }],
    ["foot: leveling foot, wood-screw stem, 3/4 in base", "st", () => wp(aFoot), () => true, { side: [110, 40], three: [110, 30], under: [60, 30], foot: [120, 40] }],
    ["screw eye and knot", "cd", () => wp(knot), () => true, { foot: [-110, 20], three: [-110, 30], under: [-150, 50] }],
    ["cord", "cd", () => wp(cord1).clone(), () => true, { side: [-60, 0], three: [-60, 0] }],
    ["ring eye in the leaf: the cord turns here", "cd", () => V(RING_PT.x, RING_PT.y, RING_PT.z), () => true, { side: [60, -44], three: [80, -40], under: [100, 20] }],
    ["cord runs on east to the turn-around eye and the knob", "cd", () => wp(aCordEnd), () => true, { side: [-100, -30], three: [-120, -30] }],
    ["bead: how far the cord has run (14 in at the end)", "bo", () => wp(bead), () => true, { side: [10, 34], three: [30, 40] }],
    ["path of the foot: a circle 19.75 in across", "bo", () => wp(aArc), () => pathG.visible, { side: [140, 90], three: [110, 30] }],
    ["floor", "lf", () => V(30, -PIN - R, 3), () => floor.visible, { side: [0, 20], three: [0, 20] }]
  ].map(a => { const d = document.createElement("div"); d.className = "lbl " + a[1]; d.textContent = a[0]; labelsEl.appendChild(d); return { el: d, get: a[2], when: a[3], offs: a[4] }; });
  LAB[6].get = () => wp(cord1);

  // ---- the camera; 'follow' presets keep the target on the foot
  const view = { yaw: 0, pitch: 2, dist: 50, tx: 13, ty: -9.5, tz: 0 }, goal = Object.assign({}, view);
  const PRESET = {
    side: { yaw: 0, pitch: 2, dist: 50, tx: 13, ty: -9.5, tz: 0 },
    three: { yaw: 38, pitch: 12, dist: 52, tx: 13, ty: -9.5, tz: -2 },
    under: { yaw: -28, pitch: -40, dist: 46, tx: 11, ty: -6, tz: -3 },
    bracket: { yaw: 30, pitch: -12, dist: 8, tx: 0, ty: -.9, tz: 0 },
    foot: { yaw: 25, pitch: 10, dist: 9, follow: 1 }
  };
  let vname = "side";
  function setView(name) { vname = name; const p = PRESET[name]; Object.assign(goal, p); document.querySelectorAll("[data-v]").forEach(x => x.classList.toggle("on", x.dataset.v === name)); dirty = true; }
  function setCam() {
    if (PRESET[vname].follow) { const f = wp(footPt); goal.tx = f.x; goal.ty = f.y; goal.tz = f.z; view.tx = f.x; view.ty = f.y; view.tz = f.z; }
    const yaw = view.yaw * Math.PI / 180, pit = view.pitch * Math.PI / 180, dist = view.dist * Math.max(1, 1.5 / camera.aspect);
    camera.position.set(view.tx + dist * Math.cos(pit) * Math.sin(yaw), view.ty + dist * Math.sin(pit), view.tz + dist * Math.cos(pit) * Math.cos(yaw));
    camera.up.set(0, 1, Math.abs(view.pitch) > 85 ? -1 : 0); camera.lookAt(view.tx, view.ty, view.tz);
    floor.visible = camera.position.y > floor.position.y + .2;
  }
  function resize() { const w = stage.clientWidth, h = Math.max(380, Math.min(680, Math.round(w * .58))); stage.style.height = h + "px"; renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2)); renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix(); dirty = true; }
  let last = 0;
  function frame(ts) {
    const dt = last ? Math.min(.05, (ts - last) / 1000) : .016; last = ts; let moving = false;
    if (anim) { anim.t += dt; const u = Math.min(1, anim.t / Math.max(.001, anim.dur)), e = anim.kind === "fold" ? u * u * (3 - 2 * u) : u * u; P.th = anim.from + (anim.to - anim.from) * e; document.getElementById("sw").value = Math.round(P.th * 100); if (u >= 1) anim = null; apply(); moving = true; }
    ["yaw", "pitch", "dist", "tx", "ty", "tz"].forEach(k => { if (Math.abs(goal[k] - view[k]) > .01) { view[k] += (goal[k] - view[k]) * .12; moving = true; } else view[k] = goal[k]; });
    if (PRESET[vname].follow && (anim || dirty)) moving = true;
    if (moving || dirty) {
      pathG.visible = document.getElementById("cPath").checked; setCam(); renderer.render(scene, camera); dirty = false;
      const w = stage.clientWidth, h = stage.clientHeight, show = document.getElementById("cLab").checked; scene.updateMatrixWorld(true);
      LAB.forEach(l => { const p = l.get(); p.project(camera); const o = l.offs[vname], ok = show && p.z < 1 && o && l.when(); l.el.style.display = ok ? "" : "none"; if (ok) { l.el.style.left = ((p.x + 1) / 2 * w + o[0]) + "px"; l.el.style.top = ((1 - p.y) / 2 * h + o[1]) + "px"; } });
    }
    requestAnimationFrame(frame);
  }
  let pinch = null; const pts = new Map();
  stage.addEventListener("pointerdown", e => { stage.setPointerCapture(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]); });
  stage.addEventListener("pointermove", e => {
    if (!pts.has(e.pointerId)) return; const prev = pts.get(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]);
    if (pts.size === 2) { const a = [...pts.values()], d = Math.hypot(a[0][0] - a[1][0], a[0][1] - a[1][1]); if (pinch) goal.dist = Math.max(4, Math.min(150, goal.dist * pinch / d)); pinch = d; return; }
    goal.yaw -= (e.clientX - prev[0]) * .4; goal.pitch = Math.max(-89, Math.min(89, goal.pitch + (e.clientY - prev[1]) * .3)); view.yaw = goal.yaw; view.pitch = goal.pitch; dirty = true;
  });
  const up = e => { pts.delete(e.pointerId); pinch = null; };
  stage.addEventListener("pointerup", up); stage.addEventListener("pointercancel", up);
  stage.addEventListener("wheel", e => { e.preventDefault(); goal.dist = Math.max(4, Math.min(150, goal.dist * (1 + Math.sign(e.deltaY) * .08))); }, { passive: false });
  document.querySelectorAll("[data-v]").forEach(b => b.addEventListener("click", () => setView(b.dataset.v)));
  document.getElementById("bFold").addEventListener("click", () => play("fold"));
  document.getElementById("bDrop").addEventListener("click", () => play("drop"));
  document.getElementById("sw").addEventListener("input", e => { anim = null; P.th = e.target.value / 100; apply(); });
  document.getElementById("cPath").addEventListener("change", () => { dirty = true; }); document.getElementById("cLab").addEventListener("change", () => { dirty = true; });
  window.addEventListener("resize", resize); resize(); apply(); setCam(); requestAnimationFrame(frame);
  window.__legswing3d = { P, view, goal, PRESET, setView, play, set: t => { anim = null; P.th = t; document.getElementById("sw").value = Math.round(t * 100); apply(); } };
})();
`;

const title = 'Leg Folding in 3D';
const page = lib => `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${title}</title><style>${css}</style></head><body>${body}<script src="${lib}"></script><script>${script}</script></body></html>`;
fs.writeFileSync(__dirname + '/../legswing3d.html', page(CDN));
if (process.env.SC) {
  const SC = process.env.SC;
  fs.mkdirSync(SC + '/three3d', { recursive: true }); fs.mkdirSync(SC + '/legswing3d', { recursive: true });
  fs.writeFileSync(SC + '/three3d/legswing3d_local.html', page(SC + '/three3d/node_modules/three/build/three.min.js'));
  fs.writeFileSync(SC + '/legswing3d/index.html', `<title>${title}</title><meta name="claude:viewport-fit-sides" content="cover"><style>${css}</style>${body}<script src="${CDN}"></script><script>${script}</script>`);
}
console.log('legswing3d.html written');
