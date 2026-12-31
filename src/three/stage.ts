// Plays the 3D models made in Blender (see models/ in this repository) with one WebGL renderer.
// Their light is already painted into their textures, so drawing them is cheap, even on a phone.
// Each view is drawn off screen, then copied into its own canvas, so models scroll with the text around them.
// Until this runs, and wherever 3D isn't available, the page shows a still picture of each model.
import { CanvasTexture, Mesh, MeshBasicMaterial, PerspectiveCamera, Scene, Texture, Vector3, WebGLRenderer, type Group, type MeshStandardMaterial, type Object3D } from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';

// Each line lists [time, value or x, y, z, eased]. Blender's z is up, and three.js's y is up.
type Line = number[][];
interface Moves { length: number; marks: number[]; still: number; moves: Record<string, { loc?: Line; turn?: Line; size?: Line }> }

interface Model {
  group: Group;
  length: number;
  marks: number[]; // when each step starts, in seconds
  still: number; // the moment shown in the still picture
  outline: Vector3[]; // the outermost points of the scene, for framing it
  textures: Texture[];
  update(time: number): void;
}

interface View {
  el: HTMLElement;
  ctx: CanvasRenderingContext2D;
  model: Model | null;
  loading: boolean;
  steps: HTMLButtonElement[];
  time: number;
  yaw: number;
  push: number;
  width: number;
  height: number;
  shown: boolean;
  dirty: boolean;
}

const files = import.meta.glob<string>('../assets/models/*.glb', { query: '?url', import: 'default', eager: true });
const YAW = -0.5;
const PITCH = 0.56;
const FOV = 20;
const KEEP = 3; // models whose pictures stay in graphics memory

/** The value of a line at a moment, written into `out`. */
function at(line: Line, time: number, out: number[]) {
  const size = line[0].length - 2;
  let i = 0;
  while (i < line.length - 1 && line[i + 1][0] < time) i++;
  const [a, b] = [line[i], line[Math.min(i + 1, line.length - 1)]];
  let k = b[0] > a[0] ? Math.min(1, Math.max(0, (time - a[0]) / (b[0] - a[0]))) : 0;
  if (b[size + 1]) k = k * k * (3 - 2 * k);
  for (let j = 0; j < 3; j++) out[j] = a[size === 1 ? 1 : j + 1] + (b[size === 1 ? 1 : j + 1] - a[size === 1 ? 1 : j + 1]) * k;
}

const [right, up, toward, middle] = [0, 1, 2, 3].map(() => new Vector3());

/** Moves the camera back just far enough for the whole scene to fill the view from this angle. */
function frameModel(camera: PerspectiveCamera, outline: Vector3[], yaw: number, margin: number) {
  toward.set(Math.sin(yaw) * Math.cos(PITCH), Math.sin(PITCH), Math.cos(yaw) * Math.cos(PITCH));
  right.set(Math.cos(yaw), 0, -Math.sin(yaw));
  up.crossVectors(toward, right);
  const tall = Math.tan((FOV * Math.PI) / 360) / margin;
  const wide = tall * camera.aspect;
  middle.set(0, 0.6, 0);
  let far = 0;
  for (let pass = 0; pass < 3; pass++) {
    far = 0;
    for (const p of outline) {
      const [x, y, z] = [p.dot(right) - middle.dot(right), p.dot(up) - middle.dot(up), p.dot(toward) - middle.dot(toward)];
      far = Math.max(far, Math.abs(x) / wide + z, Math.abs(y) / tall + z);
    }
    // Centre what is actually seen, so the space on opposite sides matches.
    let [low, high, near, off] = [Infinity, -Infinity, Infinity, -Infinity];
    for (const p of outline) {
      const depth = far - p.dot(toward) + middle.dot(toward);
      const [x, y] = [(p.dot(right) - middle.dot(right)) / depth, (p.dot(up) - middle.dot(up)) / depth];
      low = Math.min(low, y);
      high = Math.max(high, y);
      near = Math.min(near, x);
      off = Math.max(off, x);
    }
    middle.addScaledVector(up, ((low + high) / 2) * far).addScaledVector(right, ((near + off) / 2) * far);
  }
  camera.position.copy(middle).addScaledVector(toward, far);
  camera.lookAt(middle);
  camera.updateProjectionMatrix();
}

/** The few points of a scene that stick out furthest, looking from every side. */
function outermost(points: Vector3[]) {
  const best = new Set<Vector3>();
  for (let i = 0; i < 60; i++) {
    const y = 1 - (i / 59) * 2;
    const r = Math.sqrt(1 - y * y);
    const side = new Vector3(Math.cos(i * 2.4) * r, y, Math.sin(i * 2.4) * r);
    let [top, most] = [points[0], -Infinity];
    for (const p of points) { const d = p.dot(side); if (d > most) { most = d; top = p; } }
    best.add(top);
  }
  return [...best];
}

/** A soft round shadow for things that move, because the painted light can't follow them. */
function softShadow() {
  const c = document.createElement('canvas');
  c.width = c.height = 64;
  const pen = c.getContext('2d')!;
  const fade = pen.createRadialGradient(32, 32, 0, 32, 32, 32);
  fade.addColorStop(0, 'rgba(0,0,0,.62)');
  fade.addColorStop(0.5, 'rgba(0,0,0,.4)');
  fade.addColorStop(1, 'rgba(0,0,0,0)');
  pen.fillStyle = fade;
  pen.fillRect(0, 0, 64, 64);
  return new MeshBasicMaterial({ map: new CanvasTexture(c), transparent: true, depthWrite: false });
}

export function start(root: ParentNode = document) {
  const renderer = new WebGLRenderer({ antialias: true, alpha: true });
  renderer.setScissorTest(true);
  renderer.setClearColor(0x000000, 0);
  const scene = new Scene();
  const camera = new PerspectiveCamera(FOV, 1, 1, 120);
  const loader = new GLTFLoader().setMeshoptDecoder(MeshoptDecoder);
  const shade = softShadow();
  const phone = matchMedia('(max-width: 759px)').matches;
  const recent: Model[] = [];
  const views: View[] = [];
  let playing = !matchMedia('(prefers-reduced-motion: reduce)').matches;

  async function load(name: string): Promise<Model> {
    const { scene: group } = await loader.loadAsync(files[`../assets/models/${name}.glb`]);
    const plan: Moves = JSON.parse(group.getObjectByName('fixed')!.userData.scene);
    const plain = new Map<string, MeshBasicMaterial>();
    const textures: Texture[] = [];
    const points: Vector3[] = [];
    for (const o of group.children) { o.updateMatrix(); o.matrixAutoUpdate = o.name in plan.moves; }
    group.updateMatrixWorld(true);
    const meshes: Mesh[] = [];
    group.traverse((o) => { if (o instanceof Mesh) meshes.push(o); });
    for (const mesh of meshes) {
      const old = mesh.material as MeshStandardMaterial;
      if (old.name.startsWith('shade')) { mesh.material = shade; mesh.renderOrder = 1; continue; }
      let material = plain.get(old.uuid);
      if (!material) {
        const map = old.emissiveMap ?? old.map;
        if (map) {
          map.anisotropy = 8;
          if (phone && map.image instanceof ImageBitmap && map.image.width > 1400) {
            const small = await createImageBitmap(map.image, { resizeWidth: 1400, resizeHeight: 1400, resizeQuality: 'high' });
            map.image.close();
            map.image = small;
          }
          textures.push(map);
        }
        material = new MeshBasicMaterial({ map });
        plain.set(old.uuid, material);
      }
      mesh.material = material;
      if (mesh.name === 'fixed') {
        const spots = mesh.geometry.getAttribute('position');
        for (let i = 0; i < spots.count; i += 2) points.push(new Vector3().fromBufferAttribute(spots, i).applyMatrix4(mesh.matrixWorld));
      }
    }

    const parts = Object.entries(plan.moves).map(([key, moves]) => ({ o: group.getObjectByName(key) as Object3D, moves })).filter((p) => p.o);
    const v = [0, 0, 0];
    const update = (time: number) => {
      for (const { o, moves } of parts) {
        if (moves.size) { at(moves.size, time, v); o.scale.set(v[0], v[2], v[1]); o.visible = Math.max(...v) > 0.004; }
        if (!o.visible) continue;
        if (moves.loc) { at(moves.loc, time, v); o.position.set(v[0], v[2], -v[1]); }
        if (moves.turn) { at(moves.turn, time, v); o.rotation.y = (v[0] * Math.PI) / 180; }
      }
    };
    // Moving parts count towards the frame too, at a few moments along the way.
    for (let t = 0; t < plan.length; t += plan.length / 12) {
      update(t);
      for (const { o } of parts) {
        if (!o.visible || !(o instanceof Mesh)) continue;
        o.updateMatrixWorld();
        o.geometry.computeBoundingBox();
        const { min, max } = o.geometry.boundingBox!;
        for (const x of [min.x, max.x]) for (const y of [min.y, max.y]) for (const z of [min.z, max.z]) points.push(new Vector3(x, y, z).applyMatrix4(o.matrixWorld));
      }
    }
    scene.add(group);
    return { group, ...plan, outline: outermost(points), textures, update };
  }

  function fetchModel(view: View) {
    if (view.loading) return;
    view.loading = true;
    load(view.el.dataset.model!).then((model) => {
      view.model = model;
      view.time = playing ? 0 : model.still;
      view.dirty = true;
      view.steps.forEach((b) => (b.disabled = false));
      wake();
    }).catch(() => {}); // the still picture stays
  }

  const near = new IntersectionObserver((entries) => {
    for (const e of entries) if (e.isIntersecting) fetchModel(views.find((v) => v.el === e.target)!);
  }, { rootMargin: '900px' });

  const seen = new IntersectionObserver((entries) => {
    for (const e of entries) {
      const view = views.find((v) => v.el === e.target)!;
      view.shown = e.isIntersecting;
      view.dirty = true;
    }
    wake();
  }, { rootMargin: '60px' });

  const sized = new ResizeObserver((entries) => {
    for (const e of entries) {
      const view = views.find((v) => v.el === e.target)!;
      const sharp = Math.min(2, Math.max(1.5, devicePixelRatio)); // at least 1.5, so edges stay smooth on ordinary screens
      view.width = Math.round(e.contentRect.width * sharp);
      view.height = Math.round(e.contentRect.height * sharp);
      view.ctx.canvas.width = view.width;
      view.ctx.canvas.height = view.height;
      view.dirty = true;
      const size = renderer.domElement;
      if (size.width < view.width || size.height < view.height) {
        renderer.setSize(Math.max(size.width, view.width), Math.max(size.height, view.height), false);
      }
    }
    wake();
  });

  root.querySelectorAll<HTMLElement>('[data-model]').forEach((el) => {
    const ctx = document.createElement('canvas').getContext('2d');
    if (!ctx) return;
    const steps = [...(el.closest('figure')?.querySelectorAll<HTMLButtonElement>('[data-step]') ?? [])];
    const view: View = { el, ctx, model: null, loading: false, steps, time: 0, yaw: 0, push: 0, width: 0, height: 0, shown: false, dirty: true };
    views.push(view);
    el.append(ctx.canvas);
    near.observe(el);
    seen.observe(el);
    sized.observe(el);

    steps.forEach((button, i) => button.addEventListener('click', () => {
      const model = view.model;
      if (!model) return;
      // When motion is off, jump to the end of the step, where its result is visible.
      const next = model.marks[i + 1] ?? model.still + 0.05;
      view.time = playing ? model.marks[i] + 0.01 : next - 0.05;
      view.dirty = true;
      wake();
    }));

    let from: number | null = null;
    el.addEventListener('pointerdown', (e) => { from = e.clientX; el.setPointerCapture(e.pointerId); });
    el.addEventListener('pointermove', (e) => {
      if (from === null) return;
      view.push = (e.clientX - from) * -0.007;
      view.yaw += view.push;
      from = e.clientX;
      view.dirty = true;
      wake();
    });
    for (const stop of ['pointerup', 'pointercancel']) el.addEventListener(stop, () => (from = null));
  });

  let clock = 0; // runs only while the models do, so pausing holds exactly what is on screen
  function draw(view: View, model: Model) {
    const { width, height } = view;
    if (recent[0] !== model) {
      if (recent.includes(model)) recent.splice(recent.indexOf(model), 1);
      recent.unshift(model);
      if (recent.length > KEEP) recent.pop()!.textures.forEach((t) => t.dispose());
    }
    model.update(view.time);
    for (const child of scene.children) child.visible = child === model.group;

    camera.aspect = width / height;
    frameModel(camera, model.outline, YAW + view.yaw + Math.sin(clock * 0.35) * 0.1, 1.07);
    renderer.setViewport(0, 0, width, height);
    renderer.setScissor(0, 0, width, height);
    renderer.render(scene, camera);
    view.ctx.globalCompositeOperation = 'copy';
    view.ctx.drawImage(renderer.domElement, 0, renderer.domElement.height - height, width, height, 0, 0, width, height);
    view.el.classList.add('live');
    view.dirty = false;

    let now = 0;
    model.marks.forEach((m, i) => { if (view.time >= m) now = i; });
    view.steps.forEach((b, i) => {
      if (i === now) b.setAttribute('aria-current', 'step');
      else b.removeAttribute('aria-current');
    });
  }

  let frame = 0;
  let last = 0;
  let lost = false; // the browser can take the graphics card back at any time
  function tick(ms: number) {
    frame = 0;
    if (lost) return;
    const gap = Math.min(0.1, (ms - last) / 1000);
    last = ms;
    const live = views.filter((v) => v.shown && v.model && v.width > 0 && v.height > 0);
    const moving = playing && !document.hidden;
    if (moving) clock += gap;
    for (const v of live) {
      if (moving) v.time = (v.time + gap) % v.model!.length;
      if (Math.abs(v.push) > 0.0005) { v.push *= 0.9; v.yaw += v.push * 0.5; v.dirty = true; }
      if (moving || v.dirty) draw(v, v.model!);
    }
    const more = live.some((v) => moving || v.dirty || Math.abs(v.push) > 0.0005);
    if (more) frame = requestAnimationFrame(tick);
  }
  function wake() {
    if (frame) return;
    last = performance.now();
    frame = requestAnimationFrame(tick);
  }
  document.addEventListener('visibilitychange', wake);

  const toggles = root.querySelectorAll<HTMLButtonElement>('[data-motion]');
  const label = () => toggles.forEach((b) => {
    b.hidden = false;
    b.setAttribute('aria-pressed', String(!playing));
  });
  toggles.forEach((b) => b.addEventListener('click', () => { playing = !playing; views.forEach((v) => (v.dirty = true)); label(); wake(); }));
  label();

  renderer.domElement.addEventListener('webglcontextlost', () => {
    lost = true;
    views.forEach((v) => v.el.classList.remove('live')); // the still pictures take over
  });
  renderer.domElement.addEventListener('webglcontextrestored', () => {
    lost = false;
    views.forEach((v) => (v.dirty = true));
    wake();
  });

  // For making the still pictures in src/assets/models (see the README).
  return {
    async still(name: string, width = 1400, height = 1000, time?: number) {
      playing = false;
      clock = 0;
      const view = views.find((v) => v.el.dataset.model === name);
      if (!view) return null;
      const model = (view.model ??= await load(name));
      if (renderer.domElement.width < width || renderer.domElement.height < height) renderer.setSize(width, height, false);
      Object.assign(view, { width, height, yaw: 0, time: time ?? model.still, loading: true });
      Object.assign(view.ctx.canvas, { width, height });
      draw(view, model);
      return view.ctx.canvas.toDataURL('image/png');
    },
  };
}
