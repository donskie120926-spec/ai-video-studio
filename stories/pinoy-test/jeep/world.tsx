// Night road in the rain. The jeep stays at the origin; the world slides by (dist = metres driven). rainS = signed rain clock (runs backwards when the truth is near).
import React from 'react';
import * as THREE from 'three';
import {B, Tube, toon, canvasTex, glowTex} from './jeep';
type V3 = [number, number, number];
const G = -0.6, mod = (a: number, n: number) => ((a % n) + n) % n, h = (n: number) => mod(Math.sin(n * 127.1 + 311.7) * 43758.5453, 1);
const roadTex = () => canvasTex('road', 512, 1024, (g) => { g.fillStyle = '#39415c'; g.fillRect(0, 0, 512, 1024); for (let i = 0; i < 70; i++) { g.fillStyle = i % 2 ? 'rgba(130,160,220,.12)' : 'rgba(10,14,34,.2)'; const x = h(i) * 512, y = h(i + 90) * 1024; g.beginPath(); g.ellipse(x, y, 14 + 40 * h(i + 5), 50 + 90 * h(i + 7), 0, 0, 7); g.fill(); }
  g.fillStyle = '#e9d27a'; g.fillRect(248, 80, 16, 430); g.fillRect(248, 620, 16, 330); g.fillStyle = '#d5dbe8'; g.fillRect(14, 0, 12, 1024); g.fillRect(486, 0, 12, 1024); }, [1, 20]);
const skyTex = () => canvasTex('sky', 64, 1024, (g) => { const q = g.createLinearGradient(0, 0, 0, 1024); q.addColorStop(0, '#0f1838'); q.addColorStop(0.42, '#24386b'); q.addColorStop(0.56, '#4a669c'); q.addColorStop(0.6, '#33486f'); q.addColorStop(1, '#1c2746'); g.fillStyle = q; g.fillRect(0, 0, 64, 1024); });
const Palm: React.FC<{p: V3; k: number}> = ({p, k}) => { const H = 3.4 + 1.6 * h(k), lx = (h(k + 3) - 0.5) * 1.2; return <group position={p}>
  <Tube a={[0, 0, 0]} b={[lx * 0.4, H * 0.55, 0]} r={0.1} c="#4f4250" ink={0.02} /><Tube a={[lx * 0.4, H * 0.55, 0]} b={[lx, H, 0]} r={0.075} c="#4f4250" ink={0.02} />
  {[0, 1, 2, 3, 4, 5, 6].map((i) => { const a = i / 7 * Math.PI * 2 + h(k); return <group key={i} position={[lx, H, 0]} rotation={[0, a, 0]}><mesh position={[0.62, 0.1, 0]} rotation={[0, 0, -0.12]} material={toon('#2c5a50', {side: THREE.DoubleSide})}><boxGeometry args={[1.25, 0.035, 0.28]} /></mesh><mesh position={[1.5, -0.2, 0]} rotation={[0, 0, -0.68]} material={toon('#234a46', {side: THREE.DoubleSide})}><boxGeometry args={[0.85, 0.03, 0.2]} /></mesh></group>; })}</group>; };
const House: React.FC<{p: V3; k: number}> = ({p, k}) => { const c = ['#6b5a72', '#56708a', '#7a5f58'][k % 3], s = p[0] > 0 ? -1 : 1; return <group position={p}><B p={[0, 1.1, 0]} s={[2.8, 2.2, 3.4]} c={c} ink={0.03} /><B p={[0, 2.5, 0]} s={[3.4, 0.16, 4]} c="#3a3048" r={[0, 0, 0.14 * s]} ink={0.03} />
  {[-0.9, 0.8].map((z) => <mesh key={z} position={[s * 1.42, 1.25, z]} rotation={[0, s * Math.PI / 2, 0]} material={lit}><planeGeometry args={[0.75, 0.8]} /></mesh>)}</group>; };
const lit = new THREE.MeshBasicMaterial({color: '#ffc765'});
const drop = new THREE.BoxGeometry(0.009, 0.3, 0.009), dropM = new THREE.MeshBasicMaterial({color: '#cfe2ff', transparent: true, opacity: 0.5, depthWrite: false});
const Rain: React.FC<{dist: number; rainS: number; n: number}> = ({dist, rainS, n}) => { const ref = React.useRef<THREE.InstancedMesh>(null), M = new THREE.Matrix4();
  React.useLayoutEffect(() => { const m = ref.current!; for (let i = 0; i < n; i++) { const x = (h(i) - 0.5) * 11, y = G + mod(h(i + 0.5) * 6 - rainS * (8 + 2 * h(i + 9)), 6), z = -8 + mod(h(i + 0.25) * 16 - dist * 0.35, 16); const inJ = Math.abs(x) < 1.12 && z > -2.8 && z < 2.75; M.makeTranslation(x, inJ ? -50 : y, z); m.setMatrixAt(i, M); } m.instanceMatrix.needsUpdate = true; });
  return <instancedMesh ref={ref} args={[drop, dropM, n]} frustumCulled={false} renderOrder={4} />; };
/** drops on the plastic next to Mia: they slide with the rain clock */
export const WindowDrops: React.FC<{rainS: number; x: number; up: boolean}> = ({rainS, x, up}) => <group>{Array.from({length: 210}, (_, i) => { const z = -2.5 + h(i + 3) * 3, y = 0.85 + mod(h(i) * 0.44 - rainS * (0.14 + 0.34 * h(i + 8)), 0.44), r = 0.005 + 0.0065 * h(i + 4); return <group key={i} position={[x, y, z]} rotation={[0, Math.PI / 2, 0]}>
  <mesh material={dM} renderOrder={7}><circleGeometry args={[r, 12]} /></mesh><mesh position={[0, (up ? -1 : 1) * r * 3.6, 0]} material={dT} renderOrder={7}><planeGeometry args={[r * 1.0, r * 7]} /></mesh></group>; })}</group>;
const dM = new THREE.MeshBasicMaterial({color: '#e3f0ff', transparent: true, opacity: 0.9, side: THREE.DoubleSide, depthWrite: false}), dT = new THREE.MeshBasicMaterial({color: '#cfe2ff', transparent: true, opacity: 0.35, side: THREE.DoubleSide, depthWrite: false});
export const World: React.FC<{dist: number; rainS: number; cam: THREE.Vector3; light?: number}> = ({dist, rainS, cam, light = 0}) => { const rt = roadTex(); rt.offset.y = -(dist / 8) % 1;
  return (<group>
    <mesh position={[0, 20, 0]} material={React.useMemo(() => new THREE.MeshBasicMaterial({map: skyTex(), side: THREE.BackSide, fog: false, depthWrite: false}), [])} renderOrder={-10}><cylinderGeometry args={[70, 70, 120, 40, 1, true]} /></mesh>
    <mesh position={[0, G - 0.01, 0]} rotation={[-Math.PI / 2, 0, 0]} material={toon('#2c4448')}><planeGeometry args={[140, 160]} /></mesh>
    <mesh position={[1.9, G, 0]} rotation={[-Math.PI / 2, 0, Math.PI]} material={React.useMemo(() => new THREE.MeshToonMaterial({map: rt}), [rt])} receiveShadow><planeGeometry args={[8.4, 160]} /></mesh>
    {Array.from({length: 18}, (_, i) => { const z = mod(i * 7.1 - dist, 127.8) - 64, s = i % 2 ? 1 : -1; return <Palm key={i} k={i} p={[s > 0 ? 7.6 + h(i) * 4 : -8.6 - h(i) * 4, G, z]} />; })}
    {Array.from({length: 8}, (_, i) => { const z = mod(i * 16 + 5 - dist, 128) - 64, s = i % 2 ? 1 : -1; return <House key={i} k={i} p={[s > 0 ? 11.5   : -12.5, G, z]} />; })}
    {Array.from({length: 7}, (_, i) => { const z = mod(i * 18 - dist, 126) - 63; return <group key={i} position={[-7.4, G, z]}><Tube a={[0, 0, 0]} b={[0, 4.6, 0]} r={0.07} c="#59607a" ink={0.02} /><Tube a={[0, 4.5, 0]} b={[1.9, 4.8, 0]} r={0.04} c="#59607a" ink={0.02} /><mesh position={[1.9, 4.72, 0]} material={lit}><sphereGeometry args={[0.13, 12, 10]} /></mesh>
      <mesh position={[1.9, 4.7, 0]} onUpdate={(m: any) => m.lookAt(cam)} material={lampGlow()} renderOrder={8}><planeGeometry args={[2.4, 2.4]} /></mesh></group>; })}
    {/* headlight pool on the wet road, and the white light at the end of the road */}
    <mesh position={[0, G + 0.012, 6.6]} rotation={[-Math.PI / 2, 0, 0]} material={pool()} renderOrder={2}><planeGeometry args={[4.6, 9]} /></mesh>
    {light > 0 && <mesh position={[0.6, 2.2, 40]} rotation={[0, Math.PI, 0]} scale={[light, light, 1]} material={white()} renderOrder={3}><planeGeometry args={[46, 40]} /></mesh>}
    <Rain dist={dist} rainS={rainS} n={700} /></group>); };
const once = (f: () => THREE.Material) => { let m: THREE.Material; return () => (m ??= f()); };
const add = (c: string, o = 1, fog = true) => new THREE.MeshBasicMaterial({map: glowTex(), color: c, transparent: true, opacity: o, depthWrite: false, blending: THREE.AdditiveBlending, fog});
const pool = once(() => add('#ffd48a', 0.55)), white = once(() => add('#f4f7ff', 1, false)), lampGlow = once(() => add('#ffb860', 0.6));
