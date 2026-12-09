// Piezas comunes de las escenas E02–E15: tiempos, utilidades y un escenario 3D compartido.
// Un solo contexto WebGL para todas las escenas: cada una dibuja su escena Three.js en ese
// renderer y copia el cuadro a su propio <canvas> 2D.
(function () {
  const T = window.AFT;

  // ------------------------------------------------------------ tiempos
  // e.detail.time de hf-seek es tiempo global: se pasa a tiempo local de la escena.
  function alBuscar(id, dibuja) {
    const ini = T.inicio[id], dur = T.dur[id];
    window.addEventListener("hf-seek", (e) => {
      const t = e.detail.time - ini;
      if (t >= -0.05 && t <= dur + 0.05) dibuja(Math.max(0, Math.min(dur, t)));
    });
  }
  const frase = (id, i) => T.entrada + T.frases[id][i];
  const clave = (id, k) => T.entrada + T.claves[id][k];

  // ------------------------------------------------------------ utilidades
  const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
  const lerp = (a, b, k) => a + (b - a) * k;
  const suave = (x) => { x = clamp(x); return x * x * (3 - 2 * x); };
  const muySuave = (x) => { x = clamp(x); return x * x * x * (x * (x * 6 - 15) + 10); };
  const rebote = (x) => {
    x = clamp(x); const n = 7.5625, d = 2.75;
    if (x < 1 / d) return n * x * x;
    if (x < 2 / d) return n * (x -= 1.5 / d) * x + 0.75;
    if (x < 2.5 / d) return n * (x -= 2.25 / d) * x + 0.9375;
    return n * (x -= 2.625 / d) * x + 0.984375;
  };
  // Rampa 0→1 entre a y a+d (suavizada).
  const rampa = (t, a, d = 0.6) => suave((t - a) / d);
  function mulberry32(a) {
    return function () {
      a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a);
      t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296;
    };
  }
  const fmt = (x, d = 2) => x.toFixed(d);
  const miles = (n) => n.toLocaleString("en-US");

  // ------------------------------------------------------------ renderer compartido
  let rend = null;
  function renderer() {
    if (rend) return rend;
    const c = document.createElement("canvas");
    c.width = 1920; c.height = 1080;
    rend = new THREE.WebGLRenderer({ canvas: c, antialias: true, preserveDrawingBuffer: true });
    rend.setPixelRatio(1);
    rend.setSize(1920, 1080, false);
    rend.setClearColor(0xffffff, 1);
    rend.shadowMap.enabled = true;
    rend.shadowMap.type = THREE.PCFSoftShadowMap;
    rend.outputColorSpace = THREE.SRGBColorSpace;
    return rend;
  }

  let texPunto = null;
  function texturaPunto() {
    if (texPunto) return texPunto;
    const s = document.createElement("canvas"); s.width = s.height = 64;
    const g = s.getContext("2d"); g.fillStyle = "#fff"; g.beginPath(); g.arc(32, 32, 30, 0, Math.PI * 2); g.fill();
    texPunto = new THREE.CanvasTexture(s);
    return texPunto;
  }

  // Escenario del reel: luz, piso que solo recibe sombra, rejilla de puntos y niebla blanca.
  function escenario(canvas, opts = {}) {
    const ctx = canvas.getContext("2d");
    const scene = new THREE.Scene();
    scene.fog = new THREE.Fog(0xffffff, opts.nieblaCerca ?? 16, opts.nieblaLejos ?? 40);
    const camera = new THREE.PerspectiveCamera(opts.fov ?? 32, 1920 / 1080, 0.1, 200);
    camera.up.set(0, 0, 1);
    scene.add(new THREE.HemisphereLight(0xffffff, 0xdddddd, 1.6));
    const key = new THREE.DirectionalLight(0xffffff, 2.2);
    key.position.set(-2.2, -1.6, 14);
    key.castShadow = true;
    key.shadow.mapSize.set(2048, 2048);
    key.shadow.radius = 8;
    Object.assign(key.shadow.camera, { left: -16, right: 16, top: 16, bottom: -16 });
    scene.add(key);
    const piso = new THREE.Mesh(new THREE.PlaneGeometry(120, 120), new THREE.ShadowMaterial({ opacity: 0.16 }));
    piso.receiveShadow = true;
    scene.add(piso);
    const pts = [];
    for (let x = -30; x <= 30.01; x += 0.75) for (let y = -30; y <= 30.01; y += 0.75) pts.push(x, y, 0.002);
    const geo = new THREE.BufferGeometry();
    geo.setAttribute("position", new THREE.Float32BufferAttribute(pts, 3));
    const rejilla = new THREE.Points(geo, new THREE.PointsMaterial({
      color: 0x7a7a7a, size: 0.085, map: texturaPunto(), alphaTest: 0.5, transparent: true, sizeAttenuation: true,
    }));
    scene.add(rejilla);

    const v3 = new THREE.Vector3();
    return {
      scene, camera, piso, rejilla, key,
      // Cámara en órbita: ángulo th (alrededor de z), distancia, altura y punto al que mira.
      orbita(th, dist, alto, mira = [0, 0, 0]) {
        camera.position.set(mira[0] + Math.sin(th) * dist, mira[1] - Math.cos(th) * dist, alto);
        camera.lookAt(mira[0], mira[1], mira[2]);
        camera.updateProjectionMatrix();
      },
      pantalla(x, y, z) {
        v3.set(x, y, z).project(camera);
        return [(v3.x + 1) / 2 * 1920, (1 - v3.y) / 2 * 1080];
      },
      pinta() {
        const r = renderer();
        r.render(scene, camera);
        ctx.clearRect(0, 0, 1920, 1080);
        ctx.drawImage(r.domElement, 0, 0);
      },
    };
  }

  // ------------------------------------------------------------ objetos 3D
  const matNegro = () => new THREE.MeshStandardMaterial({ color: 0x0e0e0e, roughness: 0.32, metalness: 0, transparent: true });
  function esfera(radio, mat) {
    const m = new THREE.Mesh(new THREE.SphereGeometry(radio, 48, 32), mat || matNegro());
    m.castShadow = true;
    return m;
  }
  function anillo(radio, opts = {}) {
    const n = 120, pts = [];
    for (let i = 0; i < n; i++) {
      const a = i / n * Math.PI * 2;
      pts.push(opts.horizontal ? new THREE.Vector3(radio * Math.cos(a), radio * Math.sin(a), 0)
        : new THREE.Vector3(radio * Math.cos(a), 0, radio * Math.sin(a)));
    }
    const l = new THREE.LineLoop(new THREE.BufferGeometry().setFromPoints(pts),
      new THREE.LineDashedMaterial({ color: opts.color ?? 0x111111, dashSize: opts.dash ?? 0.09, gapSize: opts.gap ?? 0.07, transparent: true, opacity: 0 }));
    l.computeLineDistances();
    return l;
  }
  function linea(a, b, opts = {}) {
    const geo = new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(...a), new THREE.Vector3(...b)]);
    const mat = opts.punteada
      ? new THREE.LineDashedMaterial({ color: opts.color ?? 0x111111, dashSize: 0.1, gapSize: 0.08, transparent: true, opacity: 0 })
      : new THREE.LineBasicMaterial({ color: opts.color ?? 0x111111, transparent: true, opacity: 0 });
    const l = new THREE.Line(geo, mat);
    if (opts.punteada) l.computeLineDistances();
    return l;
  }
  function moverLinea(l, a, b) {
    const p = l.geometry.attributes.position;
    p.setXYZ(0, a[0], a[1], a[2]); p.setXYZ(1, b[0], b[1], b[2]); p.needsUpdate = true;
    if (l.material.isLineDashedMaterial) l.computeLineDistances();
  }
  // Barra (cilindro) entre dos puntos: sirve para líneas con grosor.
  function barra(radio, mat) {
    const m = new THREE.Mesh(new THREE.CylinderGeometry(radio, radio, 1, 16), mat);
    m.castShadow = true;
    return m;
  }
  const _y = new THREE.Vector3(0, 1, 0), _d = new THREE.Vector3();
  function colocarBarra(m, a, b) {
    _d.set(b[0] - a[0], b[1] - a[1], b[2] - a[2]);
    const largo = _d.length();
    m.position.set((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2);
    m.scale.set(1, Math.max(largo, 1e-4), 1);
    m.quaternion.setFromUnitVectors(_y, _d.normalize());
  }

  // Posiciones de las 50 preguntas: revueltas y agrupadas en un pentágono (mundo 3D, z arriba).
  function centrosGrupos(radio = 3.6) {
    return [0, 1, 2, 3, 4].map((k) => {
      const a = Math.PI / 2 + k * 2 * Math.PI / 5;
      return [radio * Math.cos(a), radio * Math.sin(a)];
    });
  }
  function posicionesGrupos() {
    const rnd = mulberry32(3), c = centrosGrupos(), D = window.AFD;
    return D.items.map((_, i) => {
      const k = Math.floor(i / 10), carga = Math.abs(D.cargas[i][k]);
      const ang = rnd() * Math.PI * 2, dist = 0.35 + (1 - carga) * 1.45;
      return [c[k][0] + dist * Math.cos(ang), c[k][1] + dist * Math.sin(ang)];
    });
  }
  function posicionesRevueltas() {
    const rnd = mulberry32(7);
    return window.AFD.items.map(() => [(rnd() - 0.5) * 11, (rnd() - 0.5) * 8]);
  }

  window.AF = {
    T, alBuscar, frase, clave, clamp, lerp, suave, muySuave, rebote, rampa, mulberry32, fmt, miles,
    renderer, escenario, esfera, matNegro, anillo, linea, moverLinea, barra, colocarBarra,
    centrosGrupos, posicionesGrupos, posicionesRevueltas,
  };
})();
