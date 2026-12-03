// The four pine legs on their brackets, the cord, the knob and the cam cleat in 3D, as a piece of page script that leaf3d.js and legfold3d.js put into their pages (user, 2026-12-01: 'go ahead and change the plan to this').
// It is NOT a module: it is inserted into the page script, so it uses no backticks and no dollar-brace, and it expects these names from the page: THREE, mat, box, edges, leafG (the leaf's group: x along the wall,
// y up the leaf from the hinge line, z out of the leaf's back face), LX0, LW, LH, LT, LZ, STEEL, RED, LEGC. Numbers are shelfdata.py's (LEG_*, BRK_*, CORR_U, CORD_*), so change both.
// It makes: legs (the groups), knob, placeLegs(p): p = 0 the legs lie folded flat on the back of the leaf with the knob pulled, p = 1 they stand and the knob is at rest.
  const BARP = 18.75, BARTOP = .4, FOOT = 1.0, PIN = .5, LEGT = .75, LEGW = 1.5, PADR = .375, ZPIV = LZ - PIN, LP = BARP + .15, EYEOFF = .42;     // a 1x2 leg (3/4 x 1 1/2); the pin is .5 under the back face; 18 3/4 in of pine below it, the foot about 1 in
  const LEGS = [{ x: LX0 + 1.75, u: 3.5, dir: 1, e: 0 }, { x: LX0 + 23.5, u: 8, dir: 1, e: 2 }, { x: LX0 + 45.25, u: 3.5, dir: 1, e: 4 }, { x: LX0 + 67, u: 8, dir: -1, e: 4 }];   // u: the pin's distance in from the free edge; dir: +1 folds toward the closet
  const CORRU = 5.75, XT = LX0 + LW - .6, J0 = XT - 1.4, PULL = 14, CCLX = J0 - PULL - 2.5;
  const E0 = LEGS[0].x + 11, E1 = LEGS[1].x + 11, E2 = (LEGS[2].x + 11 + LEGS[3].x - 11) / 2, EYES = [E0, (E0 + E1) / 2, E1, (E1 + E2) / 2, E2, XT];
  const yC = -LH + CORRU, zC = LZ - .26;
  const legs = LEGS.map(L => {
    const yp = -LH + L.u, g = new THREE.Group(); g.position.set(L.x, yp, ZPIV); leafG.add(g);
    const bar = new THREE.Mesh(new THREE.BoxGeometry(LEGT, LEGW, BARP + BARTOP), mat(LEGC)); bar.position.z = (BARTOP - BARP) / 2; edges(bar, bar.geometry, .5); g.add(bar);
    const shd = new THREE.Mesh(new THREE.CylinderGeometry(.25, .25, .2, 6), mat(0x8d939b)); shd.rotation.x = Math.PI / 2; shd.position.z = -BARP - .1; g.add(shd);          // the ready-made leveling foot (wood-screw stem inside the leg): hex shoulder .2, stud .6, base .25 thick and .75 across = 1.05 out
    const stud = new THREE.Mesh(new THREE.CylinderGeometry(.125, .125, FOOT - .45, 10), mat(0xc9d0d7)); stud.rotation.x = Math.PI / 2; stud.position.z = -BARP - .2 - (FOOT - .45) / 2; g.add(stud);
    const pad = new THREE.Mesh(new THREE.CylinderGeometry(PADR, PADR, .25, 18), mat(0x151618)); pad.rotation.x = Math.PI / 2; pad.position.z = -BARP - FOOT + .125; g.add(pad);
    const pin = new THREE.Mesh(new THREE.CylinderGeometry(.13, .13, 2.25, 10), mat(0xdddddd)); g.add(pin);
    box(L.x - 1.2, L.x + 1.2, yp - 1.15, yp + 1.15, LZ - .0625, LZ, STEEL, leafG);                                          // the bracket's base plate on the back of the leaf (1/16 in sheet)
    [-1, 1].forEach(s => box(L.x - (L.dir > 0 ? .9 : .6), L.x + (L.dir > 0 ? .6 : .9), yp + s * .8425 - .0625, yp + s * .8425 + .0625, ZPIV - .3, LZ - .0625, STEEL, leafG));   // its two ears (1/8 in, 1 1/2 in long), the pin through them
    const st = new THREE.Mesh(new THREE.CylinderGeometry(.1, .1, 2.25, 8), mat(0xdddddd)); st.position.set(L.x - L.dir * .5, yp, ZPIV); leafG.add(st);   // the stop bolt, on the side away from the fold
    return { g, L, yp, tw: L.u < CORRU ? 1 : -1 };
  });
  const segMat = mat(RED), cordSeg = [];
  const mkSeg = () => { const m = new THREE.Mesh(new THREE.CylinderGeometry(.11, .11, 1, 6), segMat); leafG.add(m); return m; };
  const Yax = new THREE.Vector3(0, 1, 0);
  function setSeg(m, a, b) { const d = new THREE.Vector3().subVectors(b, a), len = d.length(); m.position.copy(a).addScaledVector(d, .5); m.scale.set(1, Math.max(.001, len), 1); m.quaternion.setFromUnitVectors(Yax, d.normalize()); }
  const eyeGeo = new THREE.SphereGeometry(.16, 8, 6);
  EYES.forEach(x => { const e = new THREE.Mesh(eyeGeo, mat(0x8a8f96)); e.position.set(x, yC, zC); leafG.add(e); });
  legs.forEach((l, i) => { l.segs = [mkSeg(), mkSeg(), mkSeg(), mkSeg()]; l.dot = new THREE.Mesh(eyeGeo, mat(RED)); leafG.add(l.dot); });
  const cleatMat = mat(0x8a8f96), CLV = new THREE.Vector3(CCLX, yC, zC - .25);
  { const cl = new THREE.Mesh(new THREE.BoxGeometry(2.4, 1, .5), cleatMat); cl.position.copy(CLV); edges(cl, cl.geometry, .5); leafG.add(cl); }
  const knob = new THREE.Mesh(new THREE.SphereGeometry(.75, 14, 10), mat(0xa8794a)); leafG.add(knob);
  const pullSeg = mkSeg();
  const padPt = (l, th) => new THREE.Vector3(l.L.x - LP * Math.sin(th), l.yp + l.tw * EYEOFF, ZPIV - LP * Math.cos(th));
  const eyeOf = l => new THREE.Vector3(EYES[l.L.e], yC, zC);
  const g0 = legs.map(l => padPt(l, 0).distanceTo(eyeOf(l)));
  let holding = true;
  function placeLegs(p) {                       // p: 0 folded .. 1 upright; the drop is quick at the end like a fall (p squared)
    const q = p * p; let s = 0;
    legs.forEach((l, i) => {
      const th = -l.L.dir * (Math.PI / 2) * (1 - q); l.g.rotation.y = th;
      l.a = padPt(l, th); l.dot.position.copy(l.a); s += g0[i] - l.a.distanceTo(eyeOf(l));
    });
    s /= legs.length;                           // how far the knob has been pulled west: the cords' shortening at the feet
    const J = new THREE.Vector3(J0 - s, yC, zC); knob.position.copy(J);
    legs.forEach((l, i) => {
      const off = (i - 1.5) * .1, X = new THREE.Vector3(XT, yC + off, zC), pts = [l.a, eyeOf(l), X, J];
      for (let k = 0; k < 3; k++) setSeg(l.segs[k], pts[k], pts[k + 1]);
      l.segs[3].visible = false;
    });
    setSeg(pullSeg, J, CLV);
    holding = p < .03; cleatMat.color.setHex(holding ? 0x2f7d4f : 0x8a8f96);
  }
