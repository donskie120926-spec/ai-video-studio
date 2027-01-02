// The jeepney: two LONG side benches, open aisle, steel floor, no partition, two separate front seats. Forward = +z, driver at +x.
import React from 'react';
import * as THREE from 'three';
import {lookToon} from '../engine/look/look';
type V3 = [number, number, number];
const INK = '#1d1524';
const cache = new Map<string, any>();
const memo = <T,>(k: string, f: () => T): T => { if (!cache.has(k)) cache.set(k, f()); return cache.get(k); };
export const toon = (c: string, o: any = {}) => memo('t' + c + JSON.stringify(o), () => lookToon({color: c, ...o}));
const inkMat = memo('ink', () => new THREE.MeshBasicMaterial({color: INK, side: THREE.BackSide}));
const box = memo('box', () => new THREE.BoxGeometry(1, 1, 1));
export const canvasTex = (k: string, w: number, h: number, d: (g: CanvasRenderingContext2D) => void, rep?: [number, number]) => memo('x' + k, () => {
  const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d')!; d(g); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...rep); } return t; });
/** inked box */
export const B: React.FC<{p: V3; s: V3; c?: string; r?: V3; m?: THREE.Material; ink?: number}> = ({p, s, c = '#888', r, m, ink = 0.009}) => (
  <group position={p} rotation={r ?? [0, 0, 0]}><mesh geometry={box} material={m ?? toon(c)} scale={s} receiveShadow castShadow />
    {ink > 0 && <mesh geometry={box} material={inkMat} scale={[s[0] + ink * 2, s[1] + ink * 2, s[2] + ink * 2]} />}</group>);
/** tube between two points */
export const Tube: React.FC<{a: V3; b: V3; r?: number; c?: string; ink?: number}> = ({a, b, r = 0.014, c = '#c9ccd6', ink = 0.006}) => {
  const A = new THREE.Vector3(...a), D = new THREE.Vector3(...b).sub(A), L = D.length(), q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), D.clone().normalize()), m = A.addScaledVector(D, 0.5);
  return <group position={m} quaternion={q}><mesh material={toon(c)}><cylinderGeometry args={[r, r, L, 10]} /></mesh><mesh material={inkMat}><cylinderGeometry args={[r + ink, r + ink, L, 10]} /></mesh></group>; };
const quadGeo = (k: string, pts: V3[], uv = [0, 0, 1, 0, 1, 1, 0, 1]) => memo('q' + k, () => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pts.flat(), 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex([0, 1, 2, 0, 2, 3]); g.computeVertexNormals(); return g; });
export const Quad: React.FC<{k: string; pts: V3[]; m: THREE.Material; o?: number}> = ({k, pts, m, o}) => <mesh geometry={quadGeo(k, pts)} material={m} renderOrder={o ?? 0} />;

// ---------- painted surfaces ----------
const brand = (g: CanvasRenderingContext2D, x: number, y: number, px: number, fill = '#ffd76a', line = '#5a1420') => { g.font = `bold ${px}px "DejaVu Serif"`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; g.lineWidth = px * 0.2; g.strokeStyle = line; g.strokeText('Luhang Guhit', x, y); g.fillStyle = fill; g.fillText('Luhang Guhit', x, y); };
const sideTex = () => canvasTex('side', 2048, 560, (g) => {
  const G = g.createLinearGradient(0, 0, 2048, 0); G.addColorStop(0, '#2c3fa8'); G.addColorStop(0.5, '#6a35b0'); G.addColorStop(1, '#2b86c9'); g.fillStyle = G; g.fillRect(0, 0, 2048, 560);
  const wave = (y: number, h: number, c: string, a: number) => { g.beginPath(); g.moveTo(0, y); for (let x = 0; x <= 2048; x += 32) g.lineTo(x, y + a * Math.sin(x / 260 + y)); for (let x = 2048; x >= 0; x -= 32) g.lineTo(x, y + h + a * Math.sin(x / 230 + y)); g.closePath(); g.fillStyle = c; g.fill(); g.lineWidth = 7; g.strokeStyle = INK; g.stroke(); };
  wave(330, 46, '#f2b632', 34); wave(392, 30, '#e8467c', 34); wave(440, 20, '#f7f0e0', 34);
  for (let i = 0; i < 9; i++) { const x = 90 + i * 234, y = 105 + (i % 2) * 20; if (i > 2 && i < 6) continue; g.save(); g.translate(x, y); g.rotate(i); g.beginPath(); for (let k = 0; k < 10; k++) { const a = k * Math.PI / 5, r = k % 2 ? 26 : 62; g.lineTo(Math.cos(a) * r, Math.sin(a) * r); } g.closePath(); g.fillStyle = ['#f2b632', '#e8467c', '#5fd0e0'][i % 3]; g.fill(); g.lineWidth = 7; g.strokeStyle = INK; g.stroke(); g.restore(); }
  brand(g, 1024, 160, 150); g.fillStyle = '#d5d9e4'; g.fillRect(0, 0, 2048, 24); g.fillRect(0, 530, 2048, 30); g.fillStyle = INK; g.fillRect(0, 24, 2048, 7); g.fillRect(0, 524, 2048, 7); });
const signTex = (k: string, w: number, h: number, px: number) => canvasTex('sign' + k, w, h, (g) => { g.fillStyle = '#a5222c'; g.fillRect(0, 0, w, h); g.lineWidth = h * 0.07; g.strokeStyle = '#ffcf57'; g.strokeRect(h * 0.1, h * 0.1, w - h * 0.2, h - h * 0.2); brand(g, w / 2, h / 2 + 2, px); });
const floorTex = () => canvasTex('floor', 512, 512, (g) => { g.fillStyle = '#8b92a0'; g.fillRect(0, 0, 512, 512); g.lineCap = 'round'; for (let y = 0; y < 8; y++) for (let x = 0; x < 8; x++) { const cx = x * 64 + 32, cy = y * 64 + 32, d = (x + y) % 2 ? 1 : -1; for (const [o, c, w] of [[3, '#565c6a', 13], [0, '#c5cad6', 10]] as [number, string, number][]) { g.strokeStyle = c; g.lineWidth = w; g.beginPath(); g.moveTo(cx - 17, cy - 17 * d + o); g.lineTo(cx + 17, cy + 17 * d + o); g.stroke(); } } }, [3, 8]);
const vinyl = (k: string, c: string, n: number, w = 2048) => canvasTex('vin' + k, w, 256, (g) => { g.fillStyle = c; g.fillRect(0, 0, w, 256); for (let i = 0; i < n; i++) { const x = i * w / n, q = g.createLinearGradient(x, 0, x + w / n, 0); q.addColorStop(0, 'rgba(0,0,0,.34)'); q.addColorStop(0.16, 'rgba(0,0,0,0)'); q.addColorStop(0.5, 'rgba(255,225,200,.2)'); q.addColorStop(0.84, 'rgba(0,0,0,0)'); q.addColorStop(1, 'rgba(0,0,0,.34)'); g.fillStyle = q; g.fillRect(x, 0, w / n, 256); g.fillStyle = INK; g.fillRect(x - 3, 0, 6, 256); } g.fillStyle = 'rgba(255,235,215,.3)'; g.fillRect(0, 26, w, 15); });
const ceilTex = () => canvasTex('ceil', 1024, 512, (g) => { g.fillStyle = '#d9cba8'; g.fillRect(0, 0, 1024, 512); g.fillStyle = '#b39f78'; for (let i = 0; i < 9; i++) g.fillRect(i * 114, 0, 12, 512); g.fillStyle = INK; for (let i = 0; i < 9; i++) g.fillRect(i * 114 + 12, 0, 4, 512); });
const plasticTex = () => canvasTex('plas', 1024, 256, (g) => { g.fillStyle = 'rgba(196,214,236,.16)'; g.fillRect(0, 0, 1024, 256); for (let i = 0; i < 26; i++) { const x = (i * 397) % 1024, w = 5 + (i * 7) % 16; g.fillStyle = i % 2 ? 'rgba(255,255,255,.2)' : 'rgba(40,60,100,.16)'; g.beginPath(); g.moveTo(x, 0); g.quadraticCurveTo(x + 14, 120, x - 6, 256); g.lineTo(x - 6 + w, 256); g.quadraticCurveTo(x + 14 + w, 120, x + w, 0); g.fill(); } });

export const FLOOR = 0, Z0 = -2.55, Z1 = 1.5, WX = 0.98;
const POSTS = [-2.55, -1.68, -0.81, 0.06, 0.62];
const basicMap = (k: string, t: THREE.Texture, o: any = {}) => memo('bm' + k, () => lookToon({map: t, side: THREE.DoubleSide, ...o}));
/** steering wheel, spun by w */
export const Wheel: React.FC<{w: number}> = ({w}) => (<group position={[0.42, 0.72, 1.02]} rotation={[-0.35, 0, w]}>
  <mesh material={toon('#26222c')}><torusGeometry args={[0.2, 0.019, 10, 40]} /></mesh><mesh material={inkMat}><torusGeometry args={[0.2, 0.027, 10, 40]} /></mesh>
  {[0.3, Math.PI - 0.3, -Math.PI / 2].map((a, i) => <mesh key={i} material={toon('#3a3542')} position={[Math.cos(a) * 0.1, Math.sin(a) * 0.1, 0]} rotation={[0, 0, a]}><boxGeometry args={[0.2, 0.026, 0.014]} /></mesh>)}
  <mesh material={toon('#4a4554')} rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[0.05, 0.05, 0.035, 20]} /></mesh></group>);

export const Jeep: React.FC<{t: number; roll: number; inside: boolean; front?: boolean}> = ({t, roll, inside, front = true}) => {
  const sway = 0.06 * Math.sin(t * 2.3), L = Z1 - 0.95 - Z0, zc = (Z0 + 0.5) / 2, BL = 0.5 - Z0 - 0.1;
  const side = basicMap('side', sideTex()), fl = basicMap('floor', floorTex()), cu = basicMap('cush', vinyl('a', '#a5303a', 7)), bk = basicMap('back', vinyl('b', '#8a2732', 7)), ce = basicMap('ceil', ceilTex()), pl = basicMap('pl', plasticTex(), {transparent: true, depthWrite: false});
  const glass = memo('glass', () => new THREE.MeshBasicMaterial({color: '#a9c8f0', transparent: true, opacity: 0.07, depthWrite: false, side: THREE.DoubleSide}));
  void L;
  return (<group>
    {/* ---- floor + walls ---- */}
    <B p={[0, -0.05, -0.5]} s={[1.94, 0.1, 4.0]} c="#6d7380" />
    <Quad k="fl" m={fl} pts={[[-0.95, 0.004, Z0], [0.95, 0.004, Z0], [0.95, 0.004, 1.3], [-0.95, 0.004, 1.3]]} />
    {[-1, 1].map((s) => (<group key={s}>
      <B p={[s * WX, 0.28, (Z0 + 0.62) / 2]} s={[0.05, 1.06, 0.62 - Z0]} c="#9aa1b0" />
      <B p={[s * WX, 0.16, 1.04]} s={[0.05, 0.82, 0.8]} c="#9aa1b0" />
      {/* painted outside panels: the picture reads left to right from outside on both sides */}
      <Quad k={'sd' + s} m={side} pts={s > 0 ? [[1.016, -0.25, 1.44], [1.016, -0.25, Z0], [1.016, 0.8, Z0], [1.016, 0.8, 1.44]].map((p, i) => (i === 3 || i === 0 ? [p[0], i ? 0.8 : -0.25, 0.62] : p) as V3) : [[-1.016, -0.25, Z0], [-1.016, -0.25, 0.62], [-1.016, 0.8, 0.62], [-1.016, 0.8, Z0]]} />
      <B p={[s * 0.99, 0.825, (Z0 + 0.62) / 2]} s={[0.1, 0.035, 0.62 - Z0]} c="#d5d9e4" />
      <B p={[s * 0.965, 1.315, -0.55]} s={[0.07, 0.05, 4.0]} c="#c3c8d4" />
      {POSTS.map((z) => <B key={z} p={[s * 0.98, 1.07, z]} s={[0.04, 0.5, 0.045]} c="#c3c8d4" />)}
      {/* plastic rain curtains, lowered */}
      {POSTS.slice(0, 4).map((z, i) => <Quad key={i} k={`pl${s}${i}`} m={pl} o={5} pts={[[s * 0.99, 0.84, z], [s * 0.99, 0.84, POSTS[i + 1]], [s * 0.99, 1.3, POSTS[i + 1]], [s * 0.99, 1.3, z]]} />)}
      {/* LONG side bench: legs, cushion, back along the wall */}
      {[0, 1, 2, 3, 4].map((i) => <Tube key={i} a={[s * 0.56, 0, Z0 + 0.16 + i * 0.68]} b={[s * 0.56, 0.3, Z0 + 0.16 + i * 0.68]} r={0.013} />)}
      <Tube a={[s * 0.555, 0.29, Z0 + 0.06]} b={[s * 0.555, 0.29, 0.4]} r={0.014} />
      <B p={[s * 0.745, 0.355, zc - 0.02]} s={[0.41, 0.1, BL]} c="#a5303a" m={cu} />
      <Quad k={'cf' + s} m={cu} pts={[[s * 0.5385, 0.306, Z0 + 0.06], [s * 0.5385, 0.306, 0.43], [s * 0.5385, 0.404, 0.43], [s * 0.5385, 0.404, Z0 + 0.06]]} />
      <Quad k={'ct' + s} m={cu} pts={[[s * 0.54, 0.4065, Z0 + 0.06], [s * 0.54, 0.4065, 0.43], [s * 0.95, 0.4065, 0.43], [s * 0.95, 0.4065, Z0 + 0.06]]} />
      <B p={[s * 0.925, 0.62, zc - 0.02]} s={[0.07, 0.32, BL]} c="#8a2732" />
      <Quad k={'bf' + s} m={bk} pts={[[s * 0.8885, 0.462, Z0 + 0.06], [s * 0.8885, 0.462, 0.43], [s * 0.8885, 0.778, 0.43], [s * 0.8885, 0.778, Z0 + 0.06]]} />
      {/* roof: curved lining + long handrail */}
      <Quad k={'c1' + s} m={ce} pts={[[s * 0.95, 1.33, Z0], [s * 0.95, 1.33, 1.42], [s * 0.66, 1.475, 1.42], [s * 0.66, 1.475, Z0]]} />
      <Quad k={'c2' + s} m={ce} pts={[[s * 0.66, 1.475, Z0], [s * 0.66, 1.475, 1.42], [0, 1.53, 1.42], [0, 1.53, Z0]]} />
      <Quad k={'r1' + s} m={toon('#3a49b4', {side: THREE.DoubleSide})} pts={[[s * 1.05, 1.34, Z0 - 0.1], [s * 1.05, 1.34, 1.56], [s * 0.7, 1.54, 1.56], [s * 0.7, 1.54, Z0 - 0.1]]} />
      <Quad k={'r2' + s} m={toon('#4f62d0', {side: THREE.DoubleSide})} pts={[[s * 0.7, 1.54, Z0 - 0.1], [s * 0.7, 1.54, 1.56], [0, 1.6, 1.56], [0, 1.6, Z0 - 0.1]]} />
      <Tube a={[s * 0.34, 1.41, Z0 + 0.05]} b={[s * 0.34, 1.41, 0.5]} r={0.013} />
      {[-2.3, -1.2, 0.3].map((z) => <Tube key={z} a={[s * 0.34, 1.41, z]} b={[s * 0.34, 1.5, z]} r={0.009} />)}
      <B p={[s * 1.055, 1.335, -0.52]} s={[0.03, 0.07, 4.2]} c="#f2b632" />
      {/* front seats: two separate ones, black, headrest, open between */}
      <B p={[s * 0.42, 0.3, 0.72]} s={[0.46, 0.14, 0.42]} c="#37323f" /><B p={[s * 0.42, 0.62, 0.5]} s={[0.44, 0.5, 0.1]} c="#433d4c" r={[-0.08, 0, 0]} />
      <B p={[s * 0.42, 0.945, 0.48]} s={[0.24, 0.12, 0.08]} c="#433d4c" /><B p={[s * 0.42, 0.13, 0.72]} s={[0.38, 0.22, 0.34]} c="#8a8f9c" />
      <B p={[s * 0.945, 1.075, 1.46]} s={[0.055, 0.56, 0.06]} c="#c3c8d4" r={[-0.12, 0, 0]} />
      {/* wheels + fenders */}
      {[1.95, -1.65].map((z) => <group key={z} position={[s * 0.86, -0.3, z]} rotation={[roll, 0, 0]}><mesh rotation={[0, 0, Math.PI / 2]} material={toon('#2a2730')}><cylinderGeometry args={[0.3, 0.3, 0.2, 28]} /></mesh>
        <mesh rotation={[0, 0, Math.PI / 2]} material={toon('#d9dde6')}><cylinderGeometry args={[0.16, 0.16, 0.215, 20]} /></mesh>{[0, 1, 2, 3, 4].map((i) => <mesh key={i} position={[s * 0.11, Math.cos(i * 1.2566) * 0.1, Math.sin(i * 1.2566) * 0.1]} material={toon('#5a5f6c')}><sphereGeometry args={[0.022, 8, 8]} /></mesh>)}</group>)}
      <B p={[s * 0.8, 0.13, 1.98]} s={[0.36, 0.1, 0.98]} c="#6a35b0" /><B p={[s * 0.8, -0.02, 2.44]} s={[0.36, 0.3, 0.07]} c="#6a35b0" />
      {/* headlights */}
      <group position={[s * 0.44, 0.36, 2.53]}><mesh rotation={[Math.PI / 2, 0, 0]} material={toon('#d9dde6')}><cylinderGeometry args={[0.135, 0.12, 0.1, 28]} /></mesh><mesh position={[0, 0, 0.052]} material={memo('hl', () => new THREE.MeshBasicMaterial({color: '#fff3c4'}))}><circleGeometry args={[0.108, 28]} /></mesh>
        <mesh position={[0, 0, 0.08]} material={memo('glow', () => new THREE.MeshBasicMaterial({map: glowTex(), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, color: '#ffd98a'}))} renderOrder={9}><planeGeometry args={[1.1, 1.1]} /></mesh></group>
      {/* tail light */}
      <B p={[s * 0.84, 0.3, Z0 - 0.05]} s={[0.13, 0.13, 0.04]} m={memo('tail', () => new THREE.MeshBasicMaterial({color: '#ff3b34'}))} />
      {!inside && <mesh position={[s * 0.84, 0.3, Z0 - 0.1]} rotation={[0, Math.PI, 0]} material={memo('tglow', () => new THREE.MeshBasicMaterial({map: glowTex(), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, color: '#ff4038'}))}><planeGeometry args={[0.7, 0.7]} /></mesh>}
      {/* rear wall beside the open entrance */}
      <B p={[s * 0.75, 0.27, Z0 - 0.01]} s={[0.5, 1.06, 0.05]} c="#6a35b0" /><Tube a={[s * 0.49, 0.1, Z0 - 0.05]} b={[s * 0.49, 1.32, Z0 - 0.05]} r={0.018} />
    </group>))}
    {/* rear header with brand (outside) */}
    <B p={[0, 1.4, Z0 - 0.04]} s={[1.96, 0.16, 0.05]} c="#3a49b4" /><Quad k="rs" m={basicMap('sgr', signTex('r', 1400, 170, 108))} pts={[[0.72, 1.33, Z0 - 0.075], [-0.72, 1.33, Z0 - 0.075], [-0.72, 1.475, Z0 - 0.075], [0.72, 1.475, Z0 - 0.075]]} />
    <B p={[0, -0.2, Z0 - 0.14]} s={[0.92, 0.05, 0.3]} c="#d5d9e4" />
    {/* ceiling lamp */}
    <mesh position={[0, 1.5, -0.55]} material={memo('lamp', () => new THREE.MeshBasicMaterial({color: '#fff0c0'}))}><sphereGeometry args={[0.07, 20, 12]} /></mesh><mesh position={[0, 1.515, -0.55]} material={toon('#d9dde6')}><cylinderGeometry args={[0.095, 0.095, 0.03, 24]} /></mesh>
    {/* dashboard, one-piece windshield, sampaguita, brand inside */}
    <B p={[0, 0.6, 1.36]} s={[1.9, 0.24, 0.24]} c="#54506a" /><B p={[0, 0.735, 1.4]} s={[1.9, 0.035, 0.3]} c="#3f3a50" />
    {[0.2, 0.33, 0.5, 0.63].map((x) => <mesh key={x} position={[x, 0.63, 1.235]} rotation={[0, Math.PI, 0]} material={toon('#f4ecd0')}><circleGeometry args={[0.042, 20]} /></mesh>)}
    <Wheel w={sway} /><Tube a={[0.42, 0.7, 1.04]} b={[0.42, 0.45, 1.3]} r={0.022} c="#54506a" />
    <B p={[0, 1.36, 1.44]} s={[1.94, 0.09, 0.06]} c="#c3c8d4" /><B p={[0, 0.775, 1.5]} s={[1.9, 0.04, 0.05]} c="#c3c8d4" />
    <Quad k="ws" m={glass} o={6} pts={[[-0.92, 0.79, 1.5], [0.92, 0.79, 1.5], [0.9, 1.33, 1.43], [-0.9, 1.33, 1.43]]} />
    <B p={[0, 1.365, 1.37]} s={[0.84, 0.125, 0.02]} m={basicMap('sgi', signTex('i', 1100, 170, 104))} /><Quad k="is" m={basicMap('sgi', signTex('i', 1100, 170, 104))} pts={[[0.42, 1.303, 1.357], [-0.42, 1.303, 1.357], [-0.42, 1.428, 1.357], [0.42, 1.428, 1.357]]} />
    <group position={[-0.52, 1.3, 1.33]} rotation={[0, 0, 0.12 * Math.sin(t * 2.6)]}>{[0, 1, 2, 3, 4, 5, 6, 7, 8, 9].map((i) => { const a = i / 10 * Math.PI * 2; return <mesh key={i} position={[Math.sin(a) * 0.045, -0.1 - Math.cos(a) * 0.075, 0]} material={toon(i === 0 ? '#5f9a4a' : '#fbf8ea')}><sphereGeometry args={[0.018, 8, 8]} /></mesh>; })}<Tube a={[0, 0, 0]} b={[0, -0.03, 0]} r={0.004} ink={0.003} /></group>
    {/* front brand board, hood, grille, bumper */}
    <B p={[-0.1, 0.835, 1.45]} s={[0.44, 0.088, 0.012]} c="#a5222c" ink={0.006} /><Quad k="ds" m={basicMap('sgd', signTex('d', 900, 160, 98))} pts={[[-0.315, 0.794, 1.458], [0.115, 0.794, 1.458], [0.115, 0.876, 1.458], [-0.315, 0.876, 1.458]]} />
    {front && <><B p={[0, 1.49, 1.56]} s={[1.56, 0.23, 0.05]} c="#a5222c" /><Quad k="fs" m={basicMap('sgf', signTex('f', 1500, 220, 138))} pts={[[-0.77, 1.382, 1.59], [0.77, 1.382, 1.59], [0.77, 1.598, 1.59], [-0.77, 1.598, 1.59]]} /></>}
    <B p={[0, 0.34, 2.0]} s={[1.14, 0.66, 1.0]} c="#3f56c8" /><B p={[0, 0.69, 2.0]} s={[0.3, 0.05, 1.0]} c="#f2b632" />
    <B p={[0, 0.25, 2.51]} s={[1.02, 0.5, 0.04]} c="#d9dde6" />{[-3, -2, -1, 0, 1, 2, 3].map((i) => <B key={i} p={[i * 0.075, 0.25, 2.535]} s={[0.028, 0.42, 0.02]} c="#4a4f5e" ink={0.004} />)}
    <B p={[0, -0.14, 2.62]} s={[1.86, 0.13, 0.08]} c="#d9dde6" />{front && <Tube a={[0, 0.69, 2.4]} b={[0, 0.86, 2.4]} r={0.02} />}
  </group>);
};
export const glowTex = () => canvasTex('glowt', 256, 256, (g) => { const q = g.createRadialGradient(128, 128, 4, 128, 128, 128); q.addColorStop(0, 'rgba(255,255,255,.85)'); q.addColorStop(0.25, 'rgba(255,255,255,.3)'); q.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = q; g.fillRect(0, 0, 256, 256); });
