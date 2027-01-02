// 15 s test: "Tay, para! Para na!" - real moving characters in a 3D jeepney (long side benches, open aisle).
import React from 'react';
import {registerRoot, Composition, AbsoluteFill, Audio, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import * as THREE from 'three';
import {Character, setCharTint, seq, type PersonP} from '../engine/chars/rig';
import {setStorySkin, type Vis} from '../engine/chars/charparts';
import {Jeep} from './jeep';
import {World, WindowDrops} from './world';
import V from './voice.json';
setStorySkin('look');
type V3 = [number, number, number];
const cl = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x)), sm = (x: number) => { x = cl(x); return x * x * (3 - 2 * x); };
const mix = (a: V3, b: V3, k: number): V3 => [0, 1, 2].map((i) => a[i] + (b[i] - a[i]) * k) as V3;
export const CUT = {ext: 0, teka: 2.6, para: 6.1, tatay: 8.9, ulan: 10.9, dulo: 13.0, end: 15};
const vis = (w: 'mia' | 'tatay', f: number): Vis => 'MAEO'[(V as any)[w][f] ?? 0] as Vis;
/** rain clock: normal, slows when Tatay says it, then runs backwards */
const rainClock = (t: number) => t < 10.4 ? t : t < 11.5 ? 10.4 + 0.55 * Math.sin(Math.PI * (t - 10.4) / 2.2) * 1 : 10.95 - 0.55 * (t - 11.5);
type Shot = {p: V3; l: V3; fov: number; roll?: number; people: PersonP[]; inside: boolean; light?: number; drops?: boolean; noFront?: boolean};
function shot(t: number, f: number): Shot {
  const at = (n: keyof typeof CUT) => Math.round(CUT[n] * 30), jig = (a: number): V3 => [a * Math.sin(t * 7.1) * 0.5, a * (Math.sin(t * 11.3) + 0.6 * Math.sin(t * 17.9)), 0];
  const mv = vis('mia', f), tv = vis('tatay', f);
  const tatay = (o: Partial<PersonP> = {}): PersonP => ({who: 'tatay', p: [0.42, 0, 0.72], act: 'drive', expr: 'guilt', sit: true, seat: 0.43, view: 'front', turn: 0, look: 0, vis: tv, seed: 3, ...o});
  if (t < CUT.teka) { const k = sm(t / 2.6), c = mix([-6.0, 0.5, 9.6], [-3.9, 0.85, 7.0], k);
    return {p: c, l: [-0.1, 0.62, 0.5], fov: 37, inside: false, people: [tatay({expr: 'guilt'}), {who: 'mia', p: [-0.1, 0, -1.1], act: 'idle', expr: 'worried', view: 'front', seed: 2}]}; }
  if (t < CUT.para) { const lf = f - at('teka'), up = sm((lf - 20) / 14), go = sm((lf - 46) / 30), k = lf / 105;       // seated -> gets up -> steps forward, hand out
    const p = mix([0.56, 0, -0.55], [0.1, 0, -0.35], up), q = mix(p, [0.05, 0, -0.02], go);
    return {p: mix([-0.5, 1.12, -2.5], [-0.34, 1.16, -2.05], k), l: mix([0.12, 0.84, 0], [0.1, 0.9, 0.4], k), fov: 62, inside: true, people: [tatay({view: 'back', act: 'drive', turn: 0}),
      {who: 'mia', p: q, ...seq(lf, [[0, 'idle', 'worried'], [30, 'plead', 'worried'], [66, 'plead', 'shout']], 8), view: 'side', dir: 1, vis: mv, sit: 1 - up, seat: 0.45, seed: 2, look: 0.5,
        mod: (z) => { z.lean += 0.12 * up * (1 - 0.4 * go); z.hd += -0.06 * up; if (go > 0 && go < 1) { const w = lf * 0.42; z.lR = [0.3 * Math.sin(w), -0.25 * Math.max(0, Math.cos(w)), 0, 0]; z.lL = [-0.3 * Math.sin(w), -0.25 * Math.max(0, -Math.cos(w)), 0, 0]; } }}]}; }
  if (t < CUT.tatay) { const lf = f - at('para'), k = sm(lf / 84), go = sm(lf / 26), c = mix([-0.04, 1.14, 3.05], [-0.02, 1.13, 2.62], k), j = jig(0.006), s = lf > 40 ? 0.008 * Math.exp(-((lf - 40) % 9) / 3) : 0;
    return {p: [c[0] + j[0], c[1] + j[1] + s, c[2]], l: [0.05, 0.98, 0], fov: 54, inside: true, noFront: true, people: [
      {who: 'mia', p: mix([-0.16, 0, -1.05], [-0.1, 0, 0.14], go), ...seq(lf, [[0, 'walk', 'shout'], [14, 'knock', 'shout']], 7), view: 'front', vis: mv, turn: 0.28, look: 0.45, tear: cl((lf - 20) / 12), seed: 2, pace: 2.2},
      tatay({expr: 'guilt', mod: (z) => { z.hy -= 0.012 * sm((lf - 12) / 8); z.sh += 0.016 * sm((lf - 12) / 8); z.hd += 0.05 * sm((lf - 50) / 12); }})]}; }
  if (t < CUT.ulan) { const lf = f - at('tatay'), k = sm(lf / 60);
    return {p: mix([0.16, 1.12, 2.55], [0.2, 1.13, 2.3], k), l: mix([0.27, 1.02, 0.5], [0.31, 1.05, 0.5], k), fov: 42, inside: true, noFront: true, people: [
      {who: 'mia', p: [-0.16, 0, 0.1], act: 'plead', expr: 'cry', view: 'front', tear: 1, turn: 0.3, look: 0.6, seed: 2, lf: 30 + lf},
      tatay({tear: cl((lf - 30) / 20) * 0.9, mod: (z) => { z.lookY -= 0.006; z.hd += -0.05 * sm(lf / 20); z.hy -= 0.01; }})]}; }
  if (t < CUT.dulo) { const lf = f - at('ulan'), k = sm(lf / 63), tr = sm((lf - 8) / 12);
    return {p: mix([0.93, 1.08, -0.84], [0.8, 1.09, -0.86], k), l: mix([-0.95, 1.05, -0.88], [-0.95, 1.07, -0.9], k), fov: 56, inside: true, drops: true, people: [
      {who: 'mia', p: [-0.42, 0, -0.58], ...seq(lf, [[0, 'idle', 'cry'], [18, 'plead', 'awe']], 10), view: 'front', turn: 0.9 * tr, look: 0.95 * tr, tear: 1, seed: 2, vis: 'M', dir: 1,
        mod: (z) => { z.hd += -0.07 * tr; z.aL = [0.1, 0.1, 0]; z.aR = [z.aR[0] * 1.25, z.aR[1] * 1.1, 0.1]; }}]}; }
  const k = sm((t - CUT.dulo) / 2.1);
  return {p: mix([0.25, 0.72, -5.0], [0.55, 1.5, -8.6], k), l: [0, 0.72, 0], fov: 44, inside: false, light: 0.5 + 0.9 * k, people: [tatay({view: 'back'}), {who: 'mia', p: [0.02, 0, -1.6], act: 'idle', expr: 'cry', view: 'front', gaze: 'cam', tear: 1, seed: 2, mod: (z) => { z.look = 0; }}]};
}
const Rig: React.FC<{s: Shot}> = ({s}) => { const {camera} = useThree(), c = camera as THREE.PerspectiveCamera; c.layers.enableAll(); c.position.set(...s.p); c.up.set(0, 1, 0); c.lookAt(...s.l); c.rotateZ(s.roll ?? 0); c.fov = s.fov; c.near = 0.05; c.far = 260; c.updateProjectionMatrix(); return null; };
const Scene: React.FC<{f: number}> = ({f}) => { const t = f / 30, s = shot(t, f), dist = 20 + t * 9.5, cam = new THREE.Vector3(...s.p), bump = 0.012 * Math.sin(t * 9.3) + 0.008 * Math.sin(t * 15.7), R = rainClock(t);
  setCharTint(new THREE.Color(s.inside ? '#ffe2bd' : '#c9cbe6'));
  const jp: V3 = s.inside ? [0, 0, 0] : [0, bump, 0], jr: V3 = s.inside ? [0, 0, 0] : [0.006 * Math.sin(t * 7), 0, 0.01 * Math.sin(t * 5.1)];
  return (<>
    <fog attach="fog" args={['#3a5080', 14, 62]} /><Rig s={s} />
    <ambientLight intensity={0.75} color="#8fa0e0" /><hemisphereLight args={['#8ea6ee', '#3a3048', 0.9]} />
    <directionalLight position={[-6, 9, 8]} intensity={1.5} color="#b6c8ff" /><pointLight position={[0, 1.36, -0.55]} intensity={s.inside ? 3.4 : 2.2} distance={5} decay={1.3} color="#ffbe6e" /><pointLight position={[0, 1.25, 0.95]} intensity={1.1} distance={2.6} decay={1.4} color="#ffcf90" />
    <World dist={dist} rainS={R} cam={cam} light={s.light ?? 0} />
    <group position={jp} rotation={jr}><Jeep t={t} roll={dist / 0.3} inside={s.inside} front={!s.noFront} />{s.drops && <WindowDrops rainS={R} x={-0.972} up={t > 11.5} />}{s.people.map((p, i) => <Character key={p.who + i} c={p} f={f} cam={cam} vel={null} />)}</group>
  </>); };
const CAP = (V as any).caps as [string, number, number, number][];
const Caption: React.FC<{t: number; k: number}> = ({t, k}) => { const c = CAP.find((q) => t >= q[1] && t < q[2]); if (!c) return null; const e = cl((t - c[1]) / 0.1);
  return <div style={{position: 'absolute', left: 0, right: 0, top: '76%', textAlign: 'center', fontFamily: '"DejaVu Sans"', fontWeight: 700, fontSize: (c[0].length > 18 ? 70 : 84) * k, color: c[3] ? '#ffd34d' : '#fff', WebkitTextStroke: `${16 * k}px #1a1020`, paintOrder: 'stroke fill', transform: `scale(${0.86 + 0.14 * e})`}}>{c[0]}</div>; };
const Film: React.FC = () => { const f = useCurrentFrame(), {width, height} = useVideoConfig();
  return <AbsoluteFill style={{backgroundColor: '#0f1838'}}><Audio src={staticFile('jeep/mix.wav')} /><ThreeCanvas width={width} height={height} camera={{fov: 45, near: 0.05, far: 260}}><Scene f={f} /></ThreeCanvas>
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 46%, rgba(0,0,0,0) 52%, rgba(8,8,30,.5) 100%)'}} /><Caption t={f / 30} k={width / 1080} /></AbsoluteFill>; };
registerRoot(() => <><Composition id="Full" component={Film} durationInFrames={450} fps={30} width={1080} height={1920} /><Composition id="Small" component={Film} durationInFrames={450} fps={30} width={432} height={768} /></>);
