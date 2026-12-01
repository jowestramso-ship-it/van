/* Builds ../foot3d.html: the foot of a leaf leg and its screw eye, in 3D (user, 2026-12-01: 'show me the foot and screw eye in 3D').
   The foot is the bottom end of one of the four pine legs of the bed leaf (shelfdata.py LEG_*, FOOT_*, EYE_*): a 1/4-20 stainless rod epoxied 1 1/2 in into a 17/64 in hole in the end grain, a pad nut (3/4 in across) on the 1 in that sticks out, and a small screw eye in the
   end grain .42 in beside the rod that the cord is tied to. It is MY SKETCH (nothing is bought or tested). Drawing it in 3D found four things that are now in the plan: a 3/8-16 rod in a 3/8 in hole would leave only 5/32 in of pine each side of the 11/16 in leg, so the rod is
   1/4-20 in a 17/64 in hole; a 1 1/2 in pad would poke .3 in into the leaf when the leg folds (the leg lies only .45 in under it), so the pad is 3/4 in; the cord's tie point is a screw eye in the end grain beside the rod; and the pad nut has only about 1/5 in of travel because the rod
   ends inside it, so the foot is set at its shortest and turned out to level. Units are inches. Scene X is across the leg's thickness (the leg folds toward +x), Y is up (the leaf's back face is y = 0, the pin is .45 under it), Z runs across the leaf toward the free edge.
   Run:  SC=<scratchpad> node tools/foot3d.js  (writes ../foot3d.html, and with SC set SC/three3d/foot3d_local.html for stills and SC/foot3d/index.html for the artifact) */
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
.lbl.st { border-color: #555; } .lbl.wd { border-color: #8a6a1f; } .lbl.bo { border-color: #185FA5; } .lbl.lf { border-color: #b45309; } .lbl.cd { border-color: #c0392b; color: #8f1d12; } .lbl.dm { background: #1b1a17; color: #fff; border-color: #1b1a17; }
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
  <h1>The foot and screw eye, in 3D</h1>
  <p class="lead">The bottom end of one of the four pine legs of the bed leaf (RB13): a stainless rod epoxied into the end grain, the pad nut on it that stands on the floor, and the small screw eye that the cord is tied to. Drag to turn it, cut it open, take it apart, or fold the leg flat under the leaf to see that the pad clears it. This is my sketch: nothing is bought or tested, so check it against the real parts.</p>
  <div class="bar" id="modes">
    <button type="button" data-m="stand" class="on">On the floor (the bed)</button>
    <button type="button" data-m="cut">Cut open</button>
    <button type="button" data-m="apart">Taken apart</button>
    <button type="button" data-m="fold">Folded under the leaf (by day)</button>
    <label>pad nut turned out <input type="range" id="sw" min="0" max="100" value="0"></label><span class="sep" id="swv"></span>
  </div>
  <div class="bar"><span class="sep">View:</span>
    <button type="button" data-v="foot" class="on">Close up</button><button type="button" data-v="sideA">Side, eye face on</button><button type="button" data-v="sideB">Thin side</button><button type="button" data-v="below">From below, pad off</button><button type="button" data-v="whole">The whole leg</button>
    <label><input type="checkbox" id="cLab" checked> labels</label>
  </div>
  <div class="stage" id="stage"><canvas id="c"></canvas><div id="labels"></div></div>
  <div class="step" id="stepText"></div>
  <h2>The parts</h2>
  <div class="tbl"><table>
    <tr><th>Tag</th><th>Part</th><th>Size and place</th></tr>
    <tr><td>RB13</td><td>The leg: pine</td><td>11/16 x 1 1/4 in, 19 1/8 in long, 18 3/4 in of wood below the pin. A <b>17/64 in hole 1 1/2 in deep</b> in the middle of the bottom end (end grain) for the rod, and a <b>1/16 in pilot hole 5/8 in deep</b> {EYE} in toward the cord side of it for the screw eye.</td></tr>
    <tr><td>HW15</td><td>Rod and pad nut</td><td>A 1/4-20 stainless threaded rod 2 1/2 in long, roughened and epoxied 1 1/2 in into the hole, so 1 in sticks out; a pad nut on it: a 1/4-20 nut about 3/8 in tall with a 3/4 in rubber disc under it, tapped about 3/8 in deep so the rod ends inside it. The foot is 1.05 in out at its shortest and turns out about 1/5 in more; you set it once with the leaf level.</td></tr>
    <tr><td>HW29</td><td>Screw eye (and the ring eyes in the leaf)</td><td>A small zinc or stainless screw eye, about 1/4 in ring, 5/8 in of thread, turned into the pilot hole with a dab of epoxy. The cord is tied to it (a figure eight knot or a bowline, snug).</td></tr>
    <tr><td>HW32</td><td>Cord</td><td>Low-stretch cord about 1/8 in thick (the red line): from the knot on the screw eye up to the ring eye in the leaf 11 in along from the pin, then along the corridor to the knob.</td></tr>
  </table></div>
  <div class="open"><b>What drawing it in 3D found (all in the plan now):</b>
    <ul>
      <li>A 3/8-16 rod in a 3/8 in hole would leave only 5/32 in of pine on each thin side of the 11/16 in leg, and no room for the screw eye. The rod is 1/4-20 in a 17/64 in hole: 7/32 in of pine on each thin side, and 1/2 in on each wide side.</li>
      <li>A folded leg lies only .45 in under the leaf, so a pad wider than .9 in would poke into it: the pad is 3/4 in across and clears the leaf by about 1/16 in.</li>
      <li>The cord is tied to a screw eye in the end grain {EYE} in beside the rod, toward the corridor, so the pull is straight along the leaf when the leg is folded and the cord never rubs the pad.</li>
      <li>The rod ends inside the pad nut, so the nut only has about 1/5 in of travel. Cut the pine so that the foot sits near its shortest, then turn the pad out to level the leaf.</li>
      <li>Rough load: the leg pushes down through the rod's glue line, about 1 1/2 x 3/4 x 3 = 3.5 sq in? No: the rod is 1/4 in across, so the glue line is about 1.2 sq in; at 600 psi that is over 700 lb for a leg that carries about 50 lb. The screw eye only has to take about 7 lb of cord pull (my figure).</li>
    </ul></div>
  <p class="note">Not settled: whether a ready-made pad nut of this size exists (a 3/4 in rubber foot with a 1/4-20 tapped insert, or a 1/4-20 acorn nut with a rubber disc glued under it, would do), the epoxy (a slow 2-part, with the rod roughened and the holes cleaned), how well a small screw eye holds in end grain (an epoxied one should hold far more than the cord's pull, but pull on the first one to see), and whether a jam nut is needed to keep the foot from turning while the leg folds.</p>
</div>`.replace(/\{EYE\}/g, '7/16');

const script = `
(function () {
  const stage = document.getElementById("stage"), canvas = document.getElementById("c"), labelsEl = document.getElementById("labels");
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true }); renderer.localClippingEnabled = true;
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0xe9eef3);
  const camera = new THREE.PerspectiveCamera(34, 1.6, .2, 600);
  scene.add(new THREE.HemisphereLight(0xffffff, 0x8a929c, .8));
  const dl = new THREE.DirectionalLight(0xffffff, .5); dl.position.set(40, 50, 60); scene.add(dl);
  const dl2 = new THREE.DirectionalLight(0xffffff, .4); dl2.position.set(-40, -50, 30); scene.add(dl2);
  const mat = (c, o) => new THREE.MeshStandardMaterial(Object.assign({ color: c, roughness: .55, metalness: 0 }, o || {}));
  const STEELM = mat(0xd5dae0, { roughness: .35, metalness: .15 }), NUTM = mat(0x9aa1a9, { roughness: .4, metalness: .15 }), WOODM = mat(0xd6b56f, { roughness: .8 }), PLYM = mat(0xcfae78, { roughness: .85 });
  const RUBM = mat(0x1a1b1d, { roughness: .9 }), CORDM = mat(0xd93025, { roughness: .8 }), EPOXM = mat(0xe3a417, { roughness: .5, transparent: true, opacity: .9 });
  const edge = (m, op) => { m.add(new THREE.LineSegments(new THREE.EdgesGeometry(m.geometry, 30), new THREE.LineBasicMaterial({ color: 0x22262b, transparent: true, opacity: op == null ? .35 : op }))); return m; };

  // ---- the numbers (shelfdata.py LEG_*, FOOT_*, EYE_*): the pin is .45 under the leaf's back face (y = 0); 18 3/4 in of pine below it; the rod 2 1/2 in, 1 1/2 in of it in the leg; the pad nut .45 tall
  const PIN = .45, LEGT = .6875, LEGW = 1.25, BAR = 18.75, TOP = .4, FOOT = 1.05, PADR = .375, PADH = .45, NUTH = .35, NUTR = .25, RUBH = .1, TRAVEL = .2;
  const ROD_R = .125, ROD_L = 2.5, EMBED = 1.5, HOLE_R = 17 / 128, T = ROD_L - EMBED, EYEOFF = .42, PILOT_R = 1 / 32, SHANK_R = .035, SHANK_L = .625, RING_R = .13, WIRE = .035, PINH = .13;
  const world = new THREE.Group(); scene.add(world);

  // ---- a piece of the leaf: 3/4 in plywood, its back face down at y = 0, the free edge toward +z (the pin is 3 1/2 in in from it); the ring eye in the corridor 11 in along from the pin, 2 1/4 in further in
  const leafMat = PLYM.clone(); leafMat.transparent = true;
  const ctx = new THREE.Group(); world.add(ctx);
  const leaf = new THREE.Mesh(new THREE.BoxGeometry(28.5, .75, 8.5), leafMat); leaf.position.set(8.75, .375, -.75); edge(leaf, .4); ctx.add(leaf);
  const leafLbl = new THREE.Object3D(); leafLbl.position.set(-3, .4, 2.6); world.add(leafLbl);
  const RING_PT = new THREE.Vector3(11, -.26, -2.25);
  { const g = new THREE.Group(); g.position.set(11, 0, -2.25); ctx.add(g);
    const sh = new THREE.Mesh(new THREE.CylinderGeometry(.03, .03, .5, 8), STEELM); sh.position.y = .25; g.add(sh);
    const rg = new THREE.Mesh(new THREE.TorusGeometry(.12, .03, 8, 16), STEELM); rg.position.y = -.15; g.add(rg); }

  // ---- the bracket, simplified (its own page shows it in full): the plate and the two ears with the pin through them
  const bracket = new THREE.Group(); ctx.add(bracket);
  { const pl = edge(new THREE.Mesh(new THREE.BoxGeometry(2.4, .0625, 1.9), STEELM), .5); pl.position.set(0, -.03, 0); bracket.add(pl);
    [-1, 1].forEach(sg => { const e = edge(new THREE.Mesh(new THREE.BoxGeometry(1.5, .75 - .0625, .125), STEELM), .4); e.position.set(-.15, -.0625 - (.75 - .0625) / 2, sg * .7175); bracket.add(e); });
    const pn = new THREE.Mesh(new THREE.CylinderGeometry(.125, .125, 1.9, 12), STEELM); pn.rotation.x = Math.PI / 2; pn.position.set(0, -PIN, 0); bracket.add(pn); }
  const aBrk = new THREE.Object3D(); aBrk.position.set(1.1, -.0625, .5); bracket.add(aBrk);

  // ---- the leg: pine, the top end rounded round the pin; it hangs from the pin and folds toward +x
  const legG = new THREE.Group(); legG.position.set(0, -PIN, 0); world.add(legG);
  const wood = (function () { const s = new THREE.Shape(), r = LEGT / 2, c = TOP - r;
    s.moveTo(-r, -BAR); s.lineTo(r, -BAR); s.lineTo(r, c); s.absarc(0, c, r, 0, Math.PI, false); s.lineTo(-r, -BAR);
    const h = new THREE.Path(); h.absarc(0, 0, PINH, 0, Math.PI * 2, true); s.holes.push(h);
    const g = new THREE.ExtrudeGeometry(s, { depth: LEGW, bevelEnabled: false, curveSegments: 24 }); g.translate(0, 0, -LEGW / 2);
    const m = edge(new THREE.Mesh(g, WOODM), .3); legG.add(m); return m; })();

  // the rod: 2 1/2 in long, 1 1/2 in in the hole (its top at BAR - 1.5 up), its end 1 in below the wood
  const rodG = new THREE.Group(); legG.add(rodG);
  const rod = new THREE.Mesh(new THREE.CylinderGeometry(ROD_R, ROD_R, ROD_L, 16), STEELM); rod.position.y = -BAR + EMBED - ROD_L / 2; rodG.add(rod);
  // the pad nut: a hex nut with the rubber disc under it, its top (toward the wood) n below the wood's end
  const nutG = new THREE.Group(); legG.add(nutG);
  const nut = edge(new THREE.Mesh(new THREE.CylinderGeometry(NUTR, NUTR, NUTH, 6), NUTM), .4); nut.position.y = -NUTH / 2; nutG.add(nut);
  const rub = new THREE.Mesh(new THREE.CylinderGeometry(PADR, PADR, RUBH, 32), RUBM); rub.position.y = -NUTH - RUBH / 2; nutG.add(rub);
  // the screw eye: its thread in the end grain .42 in toward the cord side (-z) of the rod, the ring below it in the plane of the leg's width (the cord pulls along the leaf)
  const eyeG = new THREE.Group(); eyeG.position.set(0, 0, -EYEOFF); legG.add(eyeG);
  const shank = new THREE.Mesh(new THREE.CylinderGeometry(SHANK_R, SHANK_R, SHANK_L, 8), STEELM); shank.position.y = -BAR + SHANK_L / 2; eyeG.add(shank);
  const ring = new THREE.Mesh(new THREE.TorusGeometry(RING_R, WIRE, 8, 20), STEELM); ring.rotation.y = Math.PI / 2; ring.position.y = -BAR - WIRE - RING_R; eyeG.add(ring);
  const knot = new THREE.Mesh(new THREE.SphereGeometry(.07, 10, 8), CORDM); knot.position.y = -BAR - WIRE - 2 * RING_R + WIRE + .04; eyeG.add(knot);
  const cord1 = new THREE.Mesh(new THREE.CylinderGeometry(.04, .04, 1, 6), CORDM), cord2 = new THREE.Mesh(new THREE.CylinderGeometry(.04, .04, 1, 6), CORDM); world.add(cord1, cord2);
  const Yax = new THREE.Vector3(0, 1, 0);
  function setSeg(m, a, b) { const d = new THREE.Vector3().subVectors(b, a), len = d.length(); m.position.copy(a).addScaledVector(d, .5); m.scale.set(1, Math.max(.001, len), 1); m.quaternion.setFromUnitVectors(Yax, d.normalize()); }

  const mouth = new THREE.Mesh(new THREE.CircleGeometry(HOLE_R, 24), new THREE.MeshBasicMaterial({ color: 0xe3a417, side: THREE.DoubleSide })); mouth.rotation.x = Math.PI / 2; mouth.position.y = -BAR - .003; legG.add(mouth);   // the hole's mouth in the end grain: epoxy round the rod, or the empty hole when the rod is out
  const pilot = new THREE.Mesh(new THREE.CircleGeometry(PILOT_R, 12), new THREE.MeshBasicMaterial({ color: 0x4a3412, side: THREE.DoubleSide })); pilot.rotation.x = Math.PI / 2; pilot.position.set(0, -BAR - .003, -EYEOFF); legG.add(pilot);

  // ---- the floor
  const floor = new THREE.Mesh(new THREE.BoxGeometry(60, .3, 30), mat(0xe3dfd2, { transparent: true, opacity: .85 })); world.add(floor);

  // ---- the cut: everything on the foot is clipped at x = 0 (the half toward the viewer is gone) and a flat face is drawn at the cut
  const clip = new THREE.Plane(new THREE.Vector3(-1, 0, 0), 0);
  const CUTM = [wood.material, STEELM, NUTM, RUBM], capG = new THREE.Group(); legG.add(capG);
  const cap = (z0, z1, y0, y1, c, x) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(z1 - z0, y1 - y0), new THREE.MeshBasicMaterial({ color: c, side: THREE.DoubleSide })); m.rotation.y = Math.PI / 2; m.position.set(x, (y0 + y1) / 2, (z0 + z1) / 2); capG.add(m); return m; };
  let capNut, capRub, capRod, capEpoxy;
  cap(-LEGW / 2, LEGW / 2, -BAR, TOP - .4, 0xe6cb94, .002);                                                  // the pine, cut across
  capEpoxy = cap(-.17, .17, -BAR, -BAR + EMBED, 0xe3a417, .004);                                      // the epoxy in the hole (drawn wider than the real gap so it shows)
  cap(-EYEOFF - SHANK_R, -EYEOFF + SHANK_R, -BAR, -BAR + SHANK_L, 0xc9ced4, .004);                          // the screw eye's thread
  capRod = cap(-ROD_R, ROD_R, -BAR + EMBED - ROD_L, -BAR + EMBED, 0xc9d0d7, .007);                           // the rod
  capNut = cap(-NUTR, NUTR, -NUTH, 0, 0x8d939b, .004); capRub = cap(-PADR, PADR, -NUTH - RUBH, -NUTH, 0x2b2c2f, .004);
  nutG.add(capNut, capRub);
  function setCut(on) { CUTM.forEach(m => { m.clippingPlanes = on ? [clip] : null; m.side = on ? THREE.DoubleSide : THREE.FrontSide; m.needsUpdate = true; }); capG.visible = on; capNut.visible = capRub.visible = on; }

  // ---- the motion: fold (0 standing .. 1 folded flat), ex (0 together .. 1 apart), out (0 foot at its shortest .. 1 turned out the whole travel)
  const P = { fold: 0, ex: 0, out: 0 };
  const dims = [];
  function dim(a, b, tick, text, views) {      // a and b are functions that give world points; tick is a unit vector for the end ticks
    const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(new Float32Array(18), 3));
    const l = new THREE.LineSegments(g, new THREE.LineBasicMaterial({ color: 0x1b1a17 })); l.frustumCulled = false; world.add(l);
    const o = new THREE.Object3D(); world.add(o); dims.push({ l, a, b, tick, text, views, o }); return o;
  }
  function apply() {
    legG.rotation.z = P.fold * Math.PI / 2;
    const n = FOOT - PADH + P.out * TRAVEL;                    // the nut's top below the wood
    nutG.position.y = -BAR - n - P.ex * 5.4; rodG.position.y = -P.ex * 2.3; eyeG.position.y = -P.ex * 1.1;
    floor.position.set(0, -PIN - BAR - n - PADH - .15, 0); mouth.material.color.setHex(P.ex > .05 ? 0x4a3412 : 0xe3a417);
    document.getElementById("swv").textContent = "foot " + (n + PADH).toFixed(2) + " in out";
    scene.updateMatrixWorld(true);
    const a = knot.getWorldPosition(new THREE.Vector3()), b = RING_PT.clone();
    setSeg(cord1, a, b); setSeg(cord2, b, new THREE.Vector3(b.x + 4, b.y, b.z)); cord1.visible = cord2.visible = P.ex < .05 && mode !== "cut";
    dims.forEach(d => { const A = d.a(), B = d.b(), p = d.l.geometry.attributes.position, t = d.tick; [A, B, A.clone().addScaledVector(t, -.12), A.clone().addScaledVector(t, .12), B.clone().addScaledVector(t, -.12), B.clone().addScaledVector(t, .12)].forEach((v, i) => p.setXYZ(i < 2 ? i : i, v.x, v.y, v.z));
      const q = d.l.geometry.attributes.position; q.setXYZ(0, A.x, A.y, A.z); q.setXYZ(1, B.x, B.y, B.z); q.setXYZ(2, A.x - t.x * .12, A.y - t.y * .12, A.z - t.z * .12); q.setXYZ(3, A.x + t.x * .12, A.y + t.y * .12, A.z + t.z * .12); q.setXYZ(4, B.x - t.x * .12, B.y - t.y * .12, B.z - t.z * .12); q.setXYZ(5, B.x + t.x * .12, B.y + t.y * .12, B.z + t.z * .12); q.needsUpdate = true; d.o.position.copy(A).add(B).multiplyScalar(.5); });
    dirty = true;
  }
  const SPEED = { fold: .9, ex: .9, out: 2 };
  let goalP = { fold: 0, ex: 0, out: 0 }, mode = "stand", dirty = true, floorOn = true;

  const TEXT = {
    stand: ["On the floor: the bed", "The leaf is level and the leg has dropped to upright, so the pad nut stands on the floor, 1.05 in below the end of the pine. The rod is 1 in out of the wood and ends inside the nut. The small screw eye sits in the end grain 7/16 in beside the rod, and the red cord is tied to it: from the knot it runs up to the ring eye in the leaf, 11 in along from the pin, then along the leaf to the knob. With the bed made up the cord hangs slack and the leg's load goes straight down the rod."],
    cut: ["Cut open", "A section through the middle of the foot, seen from the side: the 17/64 in hole 1 1/2 in deep in the end grain, filled with epoxy (amber, drawn wider than the 1/128 in it really is), with the 1/4-20 rod in it; the pad nut threaded onto the rod's last 3/8 in, with the rubber disc under it; and the screw eye's 5/8 in thread in its pilot hole beside it, with 1/4 in of pine between its pilot hole and the rod's hole."],
    apart: ["Taken apart", "From the top: the leg's end with the hole in the middle and the pilot hole beside it; the stainless rod; the pad nut with its rubber disc; and the screw eye. The rod and the screw eye are epoxied in (roughen the rod and clean the holes); the nut is the only part that turns."],
    fold: ["By day: the leg lies flat under the leaf", "The cord has pulled the foot up and the leg lies along the back of the leaf, 0.11 in below it. The pad is 3/4 in across, so its top is about 1/16 in below the leaf: it clears. The cord now runs only a short way from the screw eye back to the ring eye in the leaf. A 1 1/2 in pad would have poked .3 in into the leaf."]
  };
  function setMode(m) { mode = m; goalP = { stand: { fold: 0, ex: 0 }, cut: { fold: 0, ex: 0 }, apart: { fold: 0, ex: 1 }, fold: { fold: 1, ex: 0 } }[m]; goalP.out = P.out;
    setCut(m === "cut"); floorOn = m === "stand" || m === "cut";
    apply(); document.getElementById("stepText").innerHTML = "<b>" + TEXT[m][0] + "</b>" + TEXT[m][1]; document.querySelectorAll("#modes [data-m]").forEach(b => b.classList.toggle("on", b.dataset.m === m));
    const foldViews = { fold: "fold" }; if (m === "fold") setView(vname === "whole" ? "whole" : "foldend"); else if (m === "cut") setView("cut"); else if (m === "apart") setView("apart"); else if (["fold", "foldend", "cut", "apart"].indexOf(vname) >= 0) setView("foot"); }

  // ---- labels and dimensions
  const V = (x, y, z) => new THREE.Vector3(x, y, z), wp = o => o.getWorldPosition(new THREE.Vector3());
  const lblObj = (parent, x, y, z) => { const o = new THREE.Object3D(); o.position.set(x, y, z); parent.add(o); return o; };
  const aWood = lblObj(legG, 0, -BAR + .7, LEGW / 2), aRod = lblObj(rodG, ROD_R, -BAR - .5, 0), aNut = lblObj(nutG, NUTR, -.18, 0), aRub = lblObj(nutG, PADR, -NUTH - RUBH / 2, 0), aEye = lblObj(eyeG, 0, -BAR - WIRE - 2 * RING_R, 0), aShank = lblObj(eyeG, 0, -BAR + .35, 0), aHole = lblObj(legG, 0, -BAR + 1.2, 0), aEpoxy = lblObj(legG, 0, -BAR + 1.45, HOLE_R), aEnd = lblObj(legG, 0, -BAR, LEGW / 2), aPilot = lblObj(eyeG, 0, -BAR + .5, 0);
  const endPt = () => wp(aEnd), footPt = () => { const e = wp(legG).clone(); return e; };
  // the two dimension lines: how far the foot sticks out (beside the leg, +x +z), how deep the hole is (in the cut view)
  const dFoot = dim(() => { const p = legG.localToWorld(V(.8, -BAR, .9)); return p; }, () => { const n = FOOT - PADH + P.out * TRAVEL; return legG.localToWorld(V(.8, -BAR - n - PADH, .9)); }, V(1, 0, 0), "foot", ["foot", "sideA", "sideB", "cut"]);
  const dHole = dim(() => legG.localToWorld(V(0, -BAR, .95)), () => legG.localToWorld(V(0, -BAR + EMBED, .95)), V(0, 0, 1), "hole", ["cut"]);
  const dOff = dim(() => legG.localToWorld(V(.55, -BAR - .02, 0)), () => legG.localToWorld(V(.55, -BAR - .02, -EYEOFF)), V(1, 0, 0), "off", ["below"]);
  const dGap = dim(() => legG.localToWorld(V(0, -PIN * 0, 0)).setY(0).setX(legG.localToWorld(V(0, -BAR - FOOT + PADH * .5, 0)).x).setZ(.55), () => legG.localToWorld(V(0, -BAR - FOOT + PADH * .5, 0)).setZ(.55).setY(-.075), V(1, 0, 0), "gap", ["foldend"]);

  // [text, class, anchor, when, {view: [dx, dy]}]: a label shows only in the views listed, at that pixel offset from its anchor
  const LAB = [
    ["pine leg 11/16 x 1 1/4", "wd", () => wp(aWood), () => P.ex < .5 && P.fold < .5, { foot: [-120, 0], sideA: [-130, 0], sideB: [-120, 0], whole: [-110, -70] }],
    ["1/4-20 stainless rod, 1 in out", "st", () => wp(aRod), () => P.fold < .5 && P.ex < .5, { foot: [150, -25], sideA: [140, -20], sideB: [140, -20], whole: [120, -35], below: [140, 20] }],
    ["rod: 2 1/2 in long, 1 1/2 in goes in the hole", "st", () => wp(aRod), () => P.ex > .5, { apart: [150, 0] }],
    ["pad nut: 1/4-20 nut with a 3/4 in rubber disc", "st", () => wp(aNut), () => vname !== "below" || P.ex > .5, { foot: [150, 45], sideA: [150, 45], sideB: [150, 45], cut: [-120, 55], apart: [-150, 10], whole: [150, 5], foldend: [150, 40] }],
    ["screw eye, 7/16 in beside the rod", "lf", () => wp(aEye), () => true, { foot: [-150, -15], sideA: [-150, -25], below: [-150, 30], apart: [-170, 20], whole: [-160, -25], foldend: [-170, 40], fold: [-150, 30] }],
    ["screw eye: 5/8 in of thread in a 1/16 in hole", "lf", () => wp(aShank), () => true, { cut: [170, -30] }],
    ["17/64 in hole, 1 1/2 in deep, epoxied", "wd", () => wp(aEpoxy), () => true, { cut: [170, -70] }],
    ["rod: ends inside the nut", "st", () => wp(aRod), () => true, { cut: [170, 40] }],
    ["cord, knotted to the eye", "cd", () => wp(knot), () => P.ex < .05, { foot: [-140, 40], sideA: [-150, 30], sideB: [-150, 30], whole: [-160, 10], foldend: [140, -50], fold: [-130, -50] }],
    ["foot: 1.05 in out (shortest)", "dm", () => wp(dFoot), () => P.ex < .05 && P.fold < .5, { foot: [-90, 90], sideA: [-80, 0], sideB: [-80, 0], cut: [-100, 0] }],
    ["hole: 1 1/2 in", "dm", () => wp(dHole), () => P.ex < .05 && P.fold < .5, { cut: [-70, 0] }],
    ["7/16 in off center", "dm", () => wp(dOff), () => true, { below: [90, -10] }],
    ["about 1/16 in clear of the leaf", "dm", () => wp(dGap), () => P.fold > .5, { foldend: [130, 20] }],
    ["wood ends here: the end grain", "wd", () => wp(aEnd), () => P.ex > .5, { apart: [120, -40] }],
    ["the leaf: 3/4 in plywood (back face down)", "lf", () => wp(leafLbl), () => true, { foldend: [-170, -30], fold: [120, -30], whole: [-190, 0] }],
    ["bracket (RB21)", "st", () => wp(aBrk), () => true, { whole: [-120, 35] }],
    ["ring eye in the leaf: the cord turns here", "cd", () => V(RING_PT.x, RING_PT.y, RING_PT.z), () => P.ex < .05, { fold: [100, 40], whole: [80, -20] }],
    ["floor", "lf", () => wp(floor).add(V(5, .2, 3)), () => floorOn, { whole: [110, 30] }]
  ].map(a => { const d = document.createElement("div"); d.className = "lbl " + a[1]; d.textContent = a[0]; labelsEl.appendChild(d); return { el: d, get: a[2], when: a[3], offs: a[4] }; });

  // ---- the camera
  const TY = -PIN - BAR - .5;
  const view = { yaw: 40, pitch: 16, dist: 7, tx: 0, ty: TY, tz: 0 }, goal = Object.assign({}, view);
  const PRESET = {
    foot: { yaw: 40, pitch: 16, dist: 7, tx: 0, ty: TY, tz: 0 },
    sideA: { yaw: 90, pitch: 3, dist: 6.5, tx: 0, ty: TY, tz: 0 },
    sideB: { yaw: 0, pitch: 3, dist: 6.5, tx: 0, ty: TY, tz: 0 },
    below: { yaw: 20, pitch: -80, dist: 4.4, tx: 0, ty: -PIN - BAR, tz: 0 },
    cut: { yaw: 90, pitch: 2, dist: 6.2, tx: 0, ty: -PIN - BAR + .2, tz: 0 },
    apart: { yaw: 40, pitch: -22, dist: 15.5, tx: 0, ty: -PIN - BAR - 3.1, tz: 0 },
    fold: { yaw: -8, pitch: -62, dist: 21, tx: 11, ty: -.4, tz: -1.2 },
    foldend: { yaw: 90, pitch: 4, dist: 4.4, tx: 19.8, ty: -.3, tz: 0 },
    whole: { yaw: 28, pitch: -8, dist: 62, tx: 4, ty: -10, tz: 0 }
  };
  let vname = "foot";
  function setView(name) { vname = name; ctx.visible = ["whole", "fold", "foldend"].indexOf(name) >= 0; Object.assign(goal, PRESET[name]); document.querySelectorAll("[data-v]").forEach(x => x.classList.toggle("on", x.dataset.v === name)); nutG.visible = name !== "below" || P.ex > .5 ? true : false; dirty = true; }
  function setCam() {
    const yaw = view.yaw * Math.PI / 180, pit = view.pitch * Math.PI / 180, dist = view.dist * Math.max(1, 1.5 / camera.aspect);
    camera.position.set(view.tx + dist * Math.cos(pit) * Math.sin(yaw), view.ty + dist * Math.sin(pit), view.tz + dist * Math.cos(pit) * Math.cos(yaw));
    camera.up.set(0, 1, Math.abs(view.pitch) > 85 ? -1 : 0); camera.lookAt(view.tx, view.ty, view.tz);
    floor.visible = floorOn && camera.position.y > floor.position.y + .2;
  }
  function resize() { const w = stage.clientWidth, h = Math.max(380, Math.min(680, Math.round(w * .58))); stage.style.height = h + "px"; renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2)); renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix(); dirty = true; }
  let last = 0;
  function frame(ts) {
    const dt = last ? Math.min(.05, (ts - last) / 1000) : .016; last = ts; let moving = false;
    Object.keys(goalP).forEach(k => { const d = goalP[k] - P[k]; if (Math.abs(d) > .002) { P[k] += Math.sign(d) * Math.min(Math.abs(d), SPEED[k] * dt); moving = true; } else if (P[k] !== goalP[k]) { P[k] = goalP[k]; moving = true; } });
    if (moving) apply();
    ["yaw", "pitch", "dist", "tx", "ty", "tz"].forEach(k => { if (Math.abs(goal[k] - view[k]) > .01) { view[k] += (goal[k] - view[k]) * .12; moving = true; } else view[k] = goal[k]; });
    if (moving || dirty) {
      setCam(); const show = document.getElementById("cLab").checked;
      dims.forEach(d => { d.l.visible = show && d.views.indexOf(vname) >= 0 && P.ex < .05 && (d.views[0] === "foldend" ? P.fold > .5 : P.fold < .5); });
      renderer.render(scene, camera); dirty = false;
      const w = stage.clientWidth, h = stage.clientHeight; scene.updateMatrixWorld(true);
      LAB.forEach(l => { const p = l.get(); p.project(camera); const o = l.offs[vname], ok = show && p.z < 1 && o && l.when(); l.el.style.display = ok ? "" : "none"; if (ok) { l.el.style.left = ((p.x + 1) / 2 * w + o[0]) + "px"; l.el.style.top = ((1 - p.y) / 2 * h + o[1]) + "px"; } });
    }
    requestAnimationFrame(frame);
  }
  let pinch = null; const pts = new Map();
  stage.addEventListener("pointerdown", e => { stage.setPointerCapture(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]); });
  stage.addEventListener("pointermove", e => {
    if (!pts.has(e.pointerId)) return; const prev = pts.get(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]);
    if (pts.size === 2) { const a = [...pts.values()], d = Math.hypot(a[0][0] - a[1][0], a[0][1] - a[1][1]); if (pinch) goal.dist = Math.max(1.8, Math.min(120, goal.dist * pinch / d)); pinch = d; return; }
    goal.yaw -= (e.clientX - prev[0]) * .4; goal.pitch = Math.max(-89, Math.min(89, goal.pitch + (e.clientY - prev[1]) * .3)); view.yaw = goal.yaw; view.pitch = goal.pitch; dirty = true;
  });
  const up = e => { pts.delete(e.pointerId); pinch = null; };
  stage.addEventListener("pointerup", up); stage.addEventListener("pointercancel", up);
  stage.addEventListener("wheel", e => { e.preventDefault(); goal.dist = Math.max(1.8, Math.min(120, goal.dist * (1 + Math.sign(e.deltaY) * .08))); }, { passive: false });
  document.querySelectorAll("#modes [data-m]").forEach(b => b.addEventListener("click", () => setMode(b.dataset.m)));
  document.querySelectorAll("[data-v]").forEach(b => b.addEventListener("click", () => setView(b.dataset.v)));
  document.getElementById("sw").addEventListener("input", e => { goalP.out = P.out = e.target.value / 100; apply(); });
  document.getElementById("cLab").addEventListener("change", () => { dirty = true; });
  window.addEventListener("resize", resize); resize(); apply(); setMode("stand"); setCam(); requestAnimationFrame(frame);
  window.__foot3d = { P, view, goal, PRESET, setMode, setView, set: (f, e, o) => { goalP = { fold: f, ex: e, out: o || 0 }; P.fold = f; P.ex = e; P.out = o || 0; apply(); } };
})();
`;

const title = 'Foot and Screw Eye in 3D';
const page = lib => `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${title}</title><style>${css}</style></head><body>${body}<script src="${lib}"></script><script>${script}</script></body></html>`;
fs.writeFileSync(__dirname + '/../foot3d.html', page(CDN));
if (process.env.SC) {
  const SC = process.env.SC;
  fs.mkdirSync(SC + '/three3d', { recursive: true }); fs.mkdirSync(SC + '/foot3d', { recursive: true });
  fs.writeFileSync(SC + '/three3d/foot3d_local.html', page(SC + '/three3d/node_modules/three/build/three.min.js'));
  fs.writeFileSync(SC + '/foot3d/index.html', `<title>${title}</title><meta name="claude:viewport-fit-sides" content="cover"><style>${css}</style>${body}<script src="${CDN}"></script><script>${script}</script>`);
}
console.log('foot3d.html written');
