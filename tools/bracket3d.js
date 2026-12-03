/* Builds ../bracket3d.html: one of the four locking leg brackets of the bed leaf, with its leg, in 3D (user, 2026-12-01: 'show me the leg brackets in 3D').
   It is a close-up of the part the plan calls RB21 (shelfdata.py BRK_*, LEG_*): a 1/16 in stainless base plate screwed to the back of the leaf, two 1/8 in ears either side of the pine leg, a 1/4-20 x 2 1/4 in bolt with a nyloc nut as the pin and a
   second one beside it as the stop, four #6 x 1/2 in screws. The bracket is MY SKETCH (nothing is bought or tested); drawing it in 3D found three things that are now in the plan: a 1/8 in plate would touch the top of a folded leg (the 1x2 leg
   lies .125 in under the leaf), so the plate is 1/16 in; the stop bolt is only .5 in from the pin, so the ears need to be 1 1/2 in long to leave metal round both holes; and the screws go at the corners, outside the leg's path.
   Drawn for legs 1, 2 and 3 (they fold toward the closet); leg 4's bracket is the mirror image. Units are inches. Scene X runs along the leaf (the leg folds toward +x), Y is up (the leaf is level, its back face down at y = 0),
   Z is toward the free edge. Run:  SC=<scratchpad> node tools/bracket3d.js  (writes ../bracket3d.html, and with SC set SC/three3d/bracket3d_local.html for stills and SC/bracket3d/index.html for the artifact) */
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
.bar .sep { color: var(--mut); font-size: 13px; margin-left: 6px; }
.bar label { display: inline-flex; gap: 6px; align-items: center; }
.bar input[type=range] { width: 150px; }
.stage { position: relative; border: 1px solid var(--line); border-radius: 10px; overflow: hidden; background: #e9eef3; touch-action: none; }
.stage canvas { display: block; width: 100%; height: 100%; }
.lbl { position: absolute; transform: translate(-50%, -100%); padding: 0 5px; font-size: 11px; line-height: 1.3; font-weight: 600; background: rgba(255,255,255,.94); color: #1b1a17; border: 1px solid #888; border-radius: 4px; pointer-events: none; white-space: nowrap; }
.lbl.st { border-color: #555; } .lbl.wd { border-color: #8a6a1f; } .lbl.bo { border-color: #185FA5; } .lbl.lf { border-color: #b45309; }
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
  <h1>A leg bracket, in 3D</h1>
  <p class="lead">One of the four brackets (part RB21) that hold the bed leaf's pine legs, seen from underneath the level leaf: the leaf's back face is the grey-brown plywood at the top, the leg hangs from the bracket and folds flat along it. Drag to turn it, slide the leg through its swing, or take it apart. This is my sketch of the bracket: nothing is bought or tested, so check it against the real parts.</p>
  <div class="bar" id="modes">
    <button type="button" data-m="stand" class="on">The bed: leg standing on its stop</button>
    <button type="button" data-m="fold">By day: leg folded flat</button>
    <button type="button" data-m="ex">Take it apart</button>
    <label>swing <input type="range" id="sw" min="0" max="100" value="0"></label>
  </div>
  <div class="bar"><span class="sep">View:</span>
    <button type="button" data-v="close" class="on">Close up</button><button type="button" data-v="foldv">Folded, from the stop side</button><button type="button" data-v="swing">The swing, face on</button><button type="button" data-v="under">From directly underneath</button><button type="button" data-v="end">From the end</button><button type="button" data-v="whole">The whole leg</button>
    <label><input type="checkbox" id="cX"> see into the leaf</label><label><input type="checkbox" id="cLab" checked> labels</label>
  </div>
  <div class="stage" id="stage"><canvas id="c"></canvas><div id="labels"></div></div>
  <div class="step" id="stepText"></div>
  <h2>The parts</h2>
  <div class="tbl"><table>
    <tr><th>Tag</th><th>Part</th><th>Size and place</th></tr>
    <tr><td>RB21</td><td>Bracket: base plate and two ears</td><td>Stainless steel. Plate 2 3/8 x 2 5/16 in, <b>1/16 in</b> thick; two 1/8 in ears 1 1/2 in long, 3/4 in tall, bent up from the plate or welded, 1 9/16 in apart inside (the leg is 1 1/2 in wide). The pin holes are 1/2 in under the leaf. Four brackets, legs 1 and 3 3 1/2 in up from the free edge and legs 2 and 4 8 in up; leg 4's is the mirror image.</td></tr>
    <tr><td>HW14</td><td>Pin and stop: 1/4-20 x 2 1/4 in stainless bolts with nyloc nuts</td><td>The pin goes through both ears and the leg's 1/4 in hole, 3/8 in from its rounded top end; the nut is snug but not tight so the leg swings freely. The stop is a second bolt 1/2 in from the pin on the side away from the fold: the leg rests on it at 90 degrees. Eight in all.</td></tr>
    <tr><td>HW28</td><td>#6 x 1/2 in stainless pan head screws</td><td>Four to a plate, one at each corner, outside the leg's path, into pilot holes: 1/2 in into the 3/4 in plywood, so nothing comes through to the sleeping face.</td></tr>
    <tr><td>RB13</td><td>The leg</td><td>Pine 1x2 (3/4 x 1 1/2 in as sold), 19 1/8 in long, the top end rounded, 18 3/4 in of wood below the pin, then a ready-made leveling foot with a wood-screw stem (a 3/16 in pilot hole 1 in deep, a drop of epoxy; 3/4 in base, about 1 in out, set once) and a small screw eye beside it for the cord (HW29).</td></tr>
  </table></div>
  <div class="open"><b>What drawing it in 3D found (all in the plan now):</b>
    <ul>
      <li>A folded 1x2 leg lies 1/8 in under the back of the leaf, so a 1/8 in plate would touch it: the plate is 1/16 in sheet. The screw heads would touch it too, so the screws sit at the corners, outside the leg's path.</li>
      <li>The stop bolt is only 1/2 in from the pin, so the ears are 1 1/2 in long (3/4 in more on the stop side) to leave metal round both holes.</li>
      <li>Every load on a leg pushes the bracket up into the leaf, so the ears and the plate are in compression; the screws mostly hold it in place.</li>
    </ul></div>
  <p class="note">Not settled: whether a ready-made bracket of this shape exists (a 1/16 in plate with 1/8 in ears is easy to bend or have cut and bent from 16 gauge stainless sheet), whether the stop bolt holds the leg at exactly 90 degrees (it only has to hold it from tipping further), and the clearance of about 1 in to the posts when the leg is folded.</p>
</div>`;

const script = `
(function () {
  const stage = document.getElementById("stage"), canvas = document.getElementById("c"), labelsEl = document.getElementById("labels");
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0xe9eef3);
  const camera = new THREE.PerspectiveCamera(34, 1.6, .5, 600);
  scene.add(new THREE.HemisphereLight(0xffffff, 0x8a929c, .75));
  const dl = new THREE.DirectionalLight(0xffffff, .5); dl.position.set(-30, 50, 60); scene.add(dl);
  const dl2 = new THREE.DirectionalLight(0xffffff, .45); dl2.position.set(25, -60, 40); scene.add(dl2);     // from below: the bracket is seen from underneath
  const mat = (c, o) => new THREE.MeshStandardMaterial(Object.assign({ color: c, roughness: .55, metalness: 0 }, o || {}));
  const STEELM = mat(0xd5dae0, { roughness: .4, metalness: .12 }), WOODM = mat(0xd6b56f, { roughness: .8 }), PLYM = mat(0xcfae78, { roughness: .85 });
  const edge = (m, op) => { m.add(new THREE.LineSegments(new THREE.EdgesGeometry(m.geometry, 30), new THREE.LineBasicMaterial({ color: 0x22262b, transparent: true, opacity: op == null ? .35 : op }))); return m; };

  // ---- the numbers (shelfdata.py LEG_*, BRK_*): the pin is .5 under the leaf's back face (y = 0), 18 3/4 in of wood below it, the stop bolt .5 from the pin on the side away from the fold
  const PIN = .5, LEGT = .75, LEGW = 1.5, BAR = 18.75, TOP = .4, FOOT = 1.0, PADR = .375, STOP = .5, PLATE_T = .0625, PLATE_W = 2.4, PLATE_U = 2.3, EAR_T = .125, EAR_X0 = -.9, EAR_X1 = .6, EAR_Z = .8425, HOLE = .13;
  const world = new THREE.Group(); scene.add(world);

  // ---- a piece of the leaf: 3/4 in plywood, its back face down at y = 0, the free edge toward +z (the pin is 3 1/2 in in from it)
  const leafMat = PLYM.clone(); leafMat.transparent = true;
  const leaf = new THREE.Mesh(new THREE.BoxGeometry(31, .75, 8.5), leafMat); leaf.position.set(10, .375, -.75); edge(leaf, .4); world.add(leaf);
  const leafLbl = new THREE.Object3D(); leafLbl.position.set(-3.5, .4, 2.6); world.add(leafLbl);

  // ---- the bracket: base plate, two ears with two holes each (the pin at the origin and the stop at -.5), four screws
  const bracket = new THREE.Group(); world.add(bracket);
  const plate = edge(new THREE.Mesh(new THREE.BoxGeometry(PLATE_W, PLATE_T, PLATE_U), STEELM), .5); plate.position.set(0, -PLATE_T / 2, 0); bracket.add(plate);
  function earShape() {
    const x0 = EAR_X0, x1 = EAR_X1, yt = -PLATE_T, yb = -PIN - .3, r = .25, s = new THREE.Shape();
    s.moveTo(x0, yt); s.lineTo(x1, yt); s.lineTo(x1, yb + r); s.absarc(x1 - r, yb + r, r, 0, -Math.PI / 2, true); s.lineTo(x0 + r, yb); s.absarc(x0 + r, yb + r, r, -Math.PI / 2, -Math.PI, true); s.lineTo(x0, yt);
    [[0, -PIN], [-STOP, -PIN]].forEach(h => { const p = new THREE.Path(); p.absarc(h[0], h[1], HOLE, 0, Math.PI * 2, true); s.holes.push(p); });
    return s;
  }
  const earGeo = new THREE.ExtrudeGeometry(earShape(), { depth: EAR_T, bevelEnabled: false, curveSegments: 20 });
  const ears = [-1, 1].map(sg => { const m = edge(new THREE.Mesh(earGeo, STEELM), .4); m.position.z = sg * EAR_Z - EAR_T / 2; bracket.add(m); return m; });
  const screws = []; [[-1.05, -.95], [-1.05, .95], [1.05, -.95], [1.05, .95]].forEach(c => {
    const g = new THREE.Group(); g.position.set(c[0], -PLATE_T, c[1]); bracket.add(g);
    const head = new THREE.Mesh(new THREE.CylinderGeometry(.135, .135, .08, 16), STEELM); head.position.y = -.04; g.add(head);
    const shaft = new THREE.Mesh(new THREE.CylinderGeometry(.05, .05, .5, 8), STEELM); shaft.position.y = .25; g.add(shaft);      // 1/2 in into the plywood (seen when you tick "see into the leaf")
    screws.push(g);
  });

  // ---- the leg: pine, the top end rounded round the pin, a 1/4 in hole, the leveling foot, the screw eye for the cord
  const legG = new THREE.Group(); legG.position.set(0, -PIN, 0); world.add(legG);             // the pin axis is z; the leg swings about it, folding toward +x
  { const s = new THREE.Shape(), r = LEGT / 2, c = TOP - r;
    s.moveTo(-r, -BAR); s.lineTo(r, -BAR); s.lineTo(r, c); s.absarc(0, c, r, 0, Math.PI, false); s.lineTo(-r, -BAR);
    const h = new THREE.Path(); h.absarc(0, 0, HOLE, 0, Math.PI * 2, true); s.holes.push(h);
    const g = new THREE.ExtrudeGeometry(s, { depth: LEGW, bevelEnabled: false, curveSegments: 24 }); g.translate(0, 0, -LEGW / 2);
    const m = edge(new THREE.Mesh(g, WOODM), .3); legG.add(m); }
  const shd = new THREE.Mesh(new THREE.CylinderGeometry(.25, .25, .2, 6), STEELM); shd.position.set(0, -BAR - .1, 0); legG.add(shd);                                    // the leveling foot: hex shoulder .2, stud .6, base .25 thick and .75 across = 1.05 out
  const stud = new THREE.Mesh(new THREE.CylinderGeometry(.125, .125, FOOT - .45, 12), STEELM); stud.position.set(0, -BAR - .2 - (FOOT - .45) / 2, 0); legG.add(stud);
  const pad = new THREE.Mesh(new THREE.CylinderGeometry(PADR, PADR, .25, 24), mat(0x151618)); pad.position.set(0, -BAR - FOOT + .125, 0); legG.add(pad);
  const eye = new THREE.Mesh(new THREE.TorusGeometry(.13, .035, 8, 16), mat(0xd93025)); eye.position.set(0, -BAR - .02, -.42); eye.rotation.y = Math.PI / 2; legG.add(eye);

  // ---- the two bolts (head on the +z side, the free edge side; the nyloc nut on the other): the pin through the leg, the stop beside it
  function bolt(x, y) {
    const head = new THREE.Group(), nut = new THREE.Group(), bolt = new THREE.Group();
    const hx = new THREE.Mesh(new THREE.CylinderGeometry(.25, .25, .17, 6), STEELM); hx.rotation.x = Math.PI / 2; hx.position.z = .17 / 2; head.add(hx);
    const shaft = new THREE.Mesh(new THREE.CylinderGeometry(.125, .125, 2.25, 14), STEELM); shaft.rotation.x = Math.PI / 2; shaft.position.z = -1.125; head.add(shaft);   // 1/4-20 x 2 1/4 in
    const nx = new THREE.Mesh(new THREE.CylinderGeometry(.25, .25, .3, 6), STEELM); nx.rotation.x = Math.PI / 2; nx.position.z = -.15; nut.add(nx);
    const dome = new THREE.Mesh(new THREE.CylinderGeometry(.2, .22, .12, 14), mat(0x3a5ba0)); dome.rotation.x = Math.PI / 2; dome.position.z = -.36; nut.add(dome);       // the nylon insert
    head.position.set(x, y, EAR_Z + EAR_T / 2); nut.position.set(x, y, -EAR_Z - EAR_T / 2);
    bracket.parent.add(head, nut); return { head, nut, x, y };
  }
  const pinB = bolt(0, -PIN), stopB = bolt(-STOP, -PIN);

  // ---- a floor for the whole-leg view
  const floor = new THREE.Mesh(new THREE.BoxGeometry(60, .3, 30), mat(0xe3dfd2, { transparent: true, opacity: .8 })); floor.position.set(8, -BAR - FOOT - .25 - .15, 0); world.add(floor);

  // ---- the motion: fold (0 standing .. 1 folded flat), ex (0 together .. 1 taken apart)
  const P = { fold: 0, ex: 0 };
  function apply() {
    legG.rotation.z = P.fold * Math.PI / 2; legG.position.set(0, -PIN - 4.2 * P.ex, 0);
    bracket.position.y = -1.4 * P.ex; screws.forEach(g => { g.position.y = -PLATE_T - 2.4 * P.ex; });
    [pinB, stopB].forEach(b => { b.head.position.set(b.x, b.y - 1.4 * P.ex, EAR_Z + EAR_T / 2 + 2.8 * P.ex); b.nut.position.set(b.x, b.y - 1.4 * P.ex, -EAR_Z - EAR_T / 2 - 2.6 * P.ex); });
    leaf.position.y = .375;
  }
  const SPEED = { fold: .9, ex: .8 };
  let goalP = { fold: 0, ex: 0 }, mode = "stand";
  const TEXT = {
    stand: ["The bed: the leg stands on its stop", "With the leaf level the leg has dropped by gravity to upright: it hangs from the pin bolt (through both ears and its hole) and its left side rests against the stop bolt, so it cannot swing on past vertical. The load of the bed pushes the leg up into the bracket and the bracket up into the leaf, so the ears and the plate are pressed, not pulled."],
    fold: ["By day: the leg lies flat", "The cord pulls the foot up and the leg swings about the pin until it lies along the leaf, between the two ears and under the plate, about 3/16 in below the plate and 1/8 to 3/4 in under the leaf. The four corner screws are outside the leg's path. Nothing is forced: the leg is held up by the cord, not by the bracket."],
    ex: ["Taken apart", "From the top: the leaf; the four #6 screws; the base plate with its two ears (leg 4's is the mirror image); the pin bolt and the stop bolt (heads toward the free edge) and their nyloc nuts; the leg with its 1/4 in hole, the foot rod and pad and the screw eye for the cord."]
  };
  function setMode(m) { mode = m; goalP = { stand: { fold: 0, ex: 0 }, fold: { fold: 1, ex: 0 }, ex: { fold: 0, ex: 1 } }[m]; document.getElementById("sw").value = Math.round(goalP.fold * 100);
    document.getElementById("stepText").innerHTML = "<b>" + TEXT[m][0] + "</b>" + TEXT[m][1]; document.querySelectorAll("#modes [data-m]").forEach(b => b.classList.toggle("on", b.dataset.m === m)); setView(m === "ex" ? "explode" : m === "fold" ? "foldv" : (vname === "explode" || vname === "foldv") ? "close" : vname); }

  // ---- labels
  const V = (x, y, z) => new THREE.Vector3(x, y, z), wp = o => o.getWorldPosition(new THREE.Vector3());
  const lblObj = (parent, x, y, z) => { const o = new THREE.Object3D(); o.position.set(x, y, z); parent.add(o); return o; };
  const aPlate = lblObj(bracket, 1.1, -PLATE_T, .2), aEar = lblObj(bracket, .6, -.55, EAR_Z + EAR_T), aScrew = lblObj(screws[3], 0, -.1, 0), aPin = lblObj(pinB.head, 0, 0, .2), aStop = lblObj(stopB.head, 0, 0, .2), aNut = lblObj(pinB.nut, 0, 0, -.4), aLeg = lblObj(legG, 0, -5, LEGW / 2), aEnd = lblObj(legG, 0, TOP - .1, LEGW / 2), aEye = lblObj(legG, 0, -BAR, -.5), aPad = lblObj(legG, .6, -BAR - FOOT - .12, .1);
  
  // [text, class, anchor, when, {view: [dx, dy]}]: a label shows only in the views listed, at that pixel offset from its anchor
  const LAB = [
    ["base plate: 1/16 in stainless, 2 3/8 x 2 5/16", "st", () => wp(aPlate), () => true, { close: [120, -70], foldv: [60, -120], under: [130, -90], end: [120, -60], explode: [110, -34] }],
    ["ear: 1/8 in stainless, 1 1/2 long, two holes", "st", () => wp(aEar), () => true, { close: [-150, 60], end: [-130, 50], explode: [-130, 40] }],
    ["#6 x 1/2 screw: four, at the corners", "st", () => wp(aScrew), () => true, { close: [140, 20], foldv: [170, -40], under: [150, 40], explode: [-120, 70] }],
    ["pin bolt 1/4-20 x 2 1/4", "bo", () => wp(aPin), () => true, { close: [-110, -10], foldv: [-160, 20], swing: [-60, -30], end: [-120, -20], explode: [-110, -40] }],
    ["stop bolt: the leg rests on it", "bo", () => wp(aStop), () => true, { close: [-150, -50], foldv: [-150, -60], swing: [-100, -70], end: [-120, -64], explode: [-150, -78] }],
    ["nyloc nuts (on the other side)", "bo", () => wp(aNut), () => true, { foldv: [90, 60], under: [-140, 60], explode: [110, 30] }],
    ["pine 1x2 leg, 3/4 x 1 1/2, top end rounded", "wd", () => wp(aEnd), () => P.fold < .5, { close: [150, 70], swing: [120, 40], end: [130, 80] }],
    ["pine leg, 18 3/4 in below the pin", "wd", () => wp(aLeg), () => true, { whole: [110, 0], explode: [100, 30] }],
    ["screw eye for the cord", "lf", () => wp(aEye), () => true, { whole: [-100, 0], explode: [-110, 30] }],
    ["foot: leveling foot, wood-screw stem, 3/4 in base", "wd", () => wp(aPad), () => true, { whole: [110, 14], explode: [100, 20] }],
    ["the leaf: 3/4 in plywood (its back face is down)", "lf", () => wp(leafLbl), () => true, { close: [-30, -90], swing: [0, -20], whole: [0, -20], explode: [0, -30] }]
  ].map(a => { const d = document.createElement("div"); d.className = "lbl " + a[1]; d.textContent = a[0]; labelsEl.appendChild(d); return { el: d, get: a[2], when: a[3], offs: a[4] }; });

  // ---- the camera
  const view = { yaw: 30, pitch: -22, dist: 13, tx: 0, ty: -.6, tz: 0 }, goal = Object.assign({}, view);
  const PRESET = {
    close: { yaw: 38, pitch: -20, dist: 6.5, tx: 0, ty: -.6, tz: 0 },
    foldv: { yaw: -48, pitch: -26, dist: 8.5, tx: 1.5, ty: -.5, tz: 0 },
    swing: { yaw: 6, pitch: -6, dist: 34, tx: 7, ty: -5, tz: 0 },
    under: { yaw: 15, pitch: -72, dist: 9, tx: 0, ty: 0, tz: 0 },
    end: { yaw: 90, pitch: -6, dist: 12, tx: 0, ty: -1.5, tz: 0 },
    whole: { yaw: 28, pitch: -8, dist: 56, tx: 4, ty: -9, tz: 0 },
    explode: { yaw: 34, pitch: -12, dist: 20, tx: 0, ty: -3, tz: 0 }
  };

  let vname = "close";
  function setView(name) { vname = name; Object.assign(goal, PRESET[name]); document.querySelectorAll("[data-v]").forEach(x => x.classList.toggle("on", x.dataset.v === name)); }
  function setCam() {
    const yaw = view.yaw * Math.PI / 180, pit = view.pitch * Math.PI / 180, dist = view.dist * Math.max(1, 1.5 / camera.aspect);
    camera.position.set(view.tx + dist * Math.cos(pit) * Math.sin(yaw), view.ty + dist * Math.sin(pit), view.tz + dist * Math.cos(pit) * Math.cos(yaw));
    camera.up.set(0, 1, Math.abs(view.pitch) > 85 ? -1 : 0); camera.lookAt(view.tx, view.ty, view.tz);
    floor.visible = view.dist > 40 && camera.position.y > floor.position.y + .5;
  }
  function resize() { const w = stage.clientWidth, h = Math.max(380, Math.min(680, Math.round(w * .58))); stage.style.height = h + "px"; renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2)); renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix(); dirty = true; }
  let last = 0, dirty = true, userSw = false;
  function frame(ts) {
    const dt = last ? Math.min(.05, (ts - last) / 1000) : .016; last = ts; let moving = false;
    Object.keys(goalP).forEach(k => { const d = goalP[k] - P[k]; if (Math.abs(d) > .002) { P[k] += Math.sign(d) * Math.min(Math.abs(d), SPEED[k] * dt); moving = true; } else if (P[k] !== goalP[k]) { P[k] = goalP[k]; moving = true; } });
    if (moving) apply();
    ["yaw", "pitch", "dist", "tx", "ty", "tz"].forEach(k => { if (Math.abs(goal[k] - view[k]) > .01) { view[k] += (goal[k] - view[k]) * .12; moving = true; } else view[k] = goal[k]; });
    if (moving || dirty) {
      setCam(); renderer.render(scene, camera); dirty = false;
      const w = stage.clientWidth, h = stage.clientHeight, show = document.getElementById("cLab").checked; scene.updateMatrixWorld(true);
      LAB.forEach(l => { const p = l.get(); p.project(camera); const o = l.offs[vname], ok = show && p.z < 1 && o && l.when(); l.el.style.display = ok ? "" : "none"; if (ok) { l.el.style.left = ((p.x + 1) / 2 * w + o[0]) + "px"; l.el.style.top = ((1 - p.y) / 2 * h + o[1]) + "px"; } });
    }
    requestAnimationFrame(frame);
  }
  let pinch = null; const pts = new Map();
  stage.addEventListener("pointerdown", e => { stage.setPointerCapture(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]); });
  stage.addEventListener("pointermove", e => {
    if (!pts.has(e.pointerId)) return; const prev = pts.get(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]);
    if (pts.size === 2) { const a = [...pts.values()], d = Math.hypot(a[0][0] - a[1][0], a[0][1] - a[1][1]); if (pinch) goal.dist = Math.max(4, Math.min(120, goal.dist * pinch / d)); pinch = d; return; }
    goal.yaw -= (e.clientX - prev[0]) * .4; goal.pitch = Math.max(-89, Math.min(89, goal.pitch + (e.clientY - prev[1]) * .3)); view.yaw = goal.yaw; view.pitch = goal.pitch; dirty = true;
  });
  const up = e => { pts.delete(e.pointerId); pinch = null; };
  stage.addEventListener("pointerup", up); stage.addEventListener("pointercancel", up);
  stage.addEventListener("wheel", e => { e.preventDefault(); goal.dist = Math.max(4, Math.min(120, goal.dist * (1 + Math.sign(e.deltaY) * .08))); }, { passive: false });
  document.querySelectorAll("#modes [data-m]").forEach(b => b.addEventListener("click", () => setMode(b.dataset.m)));
  document.querySelectorAll("[data-v]").forEach(b => b.addEventListener("click", () => setView(b.dataset.v)));
  document.getElementById("sw").addEventListener("input", e => { goalP = { fold: e.target.value / 100, ex: 0 }; P.fold = goalP.fold; P.ex = 0; apply(); dirty = true; document.querySelectorAll("#modes [data-m]").forEach(b => b.classList.remove("on")); });
  function xray() { const on = document.getElementById("cX").checked; leafMat.opacity = on ? .22 : 1; leafMat.depthWrite = !on; leafMat.needsUpdate = true; dirty = true; }
  document.getElementById("cX").addEventListener("change", xray);
  document.getElementById("cLab").addEventListener("change", () => { dirty = true; });
  window.addEventListener("resize", resize); resize(); apply(); setMode("stand"); setCam(); requestAnimationFrame(frame);
  window.__bracket3d = { P, view, goal, PRESET, setMode, setView, set: (f, e) => { goalP = { fold: f, ex: e }; P.fold = f; P.ex = e; apply(); dirty = true; }, xray: on => { document.getElementById("cX").checked = on; xray(); } };
})();
`;

const title = 'Leg Bracket in 3D';
const page = lib => `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${title}</title><style>${css}</style></head><body>${body}<script src="${lib}"></script><script>${script}</script></body></html>`;
fs.writeFileSync(__dirname + '/../bracket3d.html', page(CDN));
if (process.env.SC) {
  const SC = process.env.SC;
  fs.mkdirSync(SC + '/three3d', { recursive: true }); fs.mkdirSync(SC + '/bracket3d', { recursive: true });
  fs.writeFileSync(SC + '/three3d/bracket3d_local.html', page(SC + '/three3d/node_modules/three/build/three.min.js'));
  fs.writeFileSync(SC + '/bracket3d/index.html', `<title>${title}</title><meta name="claude:viewport-fit-sides" content="cover"><style>${css}</style>${body}<script src="${CDN}"></script><script>${script}</script>`);
}
console.log('bracket3d.html written');
