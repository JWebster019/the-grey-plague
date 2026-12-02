import React from 'react';
import {AbsoluteFill, Audio, Easing, OffthreadVideo, Sequence, continueRender, delayRender, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import edit from '../../edit.json';

// Fonts ship in public/fonts (Pixelify Sans and Jersey 15 from Google Fonts, SIL Open Font License).
const PIXEL = 'Pixelify Sans';
const DIGITS = 'Jersey 15';
const fontHandle = delayRender('Loading fonts');
Promise.all([
  new FontFace(PIXEL, `url(${staticFile('fonts/pixelify-sans.woff2')}) format('woff2')`, {weight: '400 700'}).load(),
  new FontFace(DIGITS, `url(${staticFile('fonts/jersey15.woff2')}) format('woff2')`).load(),
]).then((faces) => { faces.forEach((ff) => document.fonts.add(ff)); continueRender(fontHandle); });

type Shot = {zoom?: number; origin?: string; at: number; clip: string; in: number; crop?: boolean; bright?: boolean; dim?: boolean; blur?: boolean; rate?: number; fade?: number; label?: string; title?: boolean; endcard?: boolean};
const FPS = edit.fps;
const shots = edit.shots as Shot[];
const LEN = Math.round(edit.length * FPS);
const f = (s: number) => Math.round(s * FPS);
const GOLD = '#ffcf3f';
const PARCH = '#fbf3dc';

// Pixelify Sans draws 2, 3 and 5 like 8, so digits use Jersey 15.
const Px: React.FC<{text: string}> = ({text}) => (
  <>{text.split(/(\d+)/).map((p, i) => (/^\d+$/.test(p) ? <span key={i} style={{fontFamily: DIGITS, fontWeight: 400, fontSize: '1.08em'}}>{p}</span> : <React.Fragment key={i}>{p}</React.Fragment>))}</>
);

const ShotView: React.FC<{s: Shot; i: number; dur: number}> = ({s, i, dur}) => {
  const frame = useCurrentFrame();
  const fade = s.fade ?? 0;
  const opacity = fade ? interpolate(frame, [0, fade], [0, 1], {extrapolateRight: 'clamp'}) : 1;
  const drift = interpolate(frame, [0, dur], [1, 1.045]);
  const base = s.zoom ?? (s.crop ? 1.5 : 1);
  const filter = [s.blur ? 'blur(7px) brightness(0.5)' : '', s.dim ? 'brightness(0.62)' : ''].join(' ').trim() || undefined;
  const src = staticFile(`clips/shot${String(i).padStart(2, '0')}.mp4`);
  if (!s.crop && !s.blur) {
    // Menus and dialogue: show the whole frame, a little smaller, so captions sit below it.
    return (
      <AbsoluteFill style={{opacity, overflow: 'hidden', background: '#07070d'}}>
        <OffthreadVideo src={src} muted style={{width: '100%', height: '100%', objectFit: 'cover', transform: 'scale(1.1)', filter: 'blur(26px) brightness(0.35)'}} />
        <div style={{position: 'absolute', left: '50%', top: 34, width: 1536, height: 864, marginLeft: -768, overflow: 'hidden', border: '4px solid #0c0f19', boxShadow: '0 18px 50px rgba(0,0,0,0.6)'}}>
          <OffthreadVideo src={src} muted style={{width: '100%', height: '100%', transform: `scale(${drift})`}} />
        </div>
      </AbsoluteFill>
    );
  }
  return (
    <AbsoluteFill style={{opacity, overflow: 'hidden'}}>
      <OffthreadVideo
        src={src}
        muted
        playbackRate={s.rate ?? 1}
        style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${base * drift})`, transformOrigin: s.origin ?? (s.crop ? '50% 15%' : '50% 50%'), filter}}
      />
    </AbsoluteFill>
  );
};

const Label: React.FC<{text: string; dur: number}> = ({text, dur}) => {
  const frame = useCurrentFrame();
  const x = interpolate(frame, [0, 10], [-40, 0], {extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  const o = interpolate(frame, [0, 8, dur - 8, dur], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <div style={{position: 'absolute', left: 64, top: 56, transform: `translateX(${x}px)`, opacity: o, fontFamily: PIXEL, fontWeight: 700, fontSize: 40, color: GOLD,
      background: 'rgba(14,12,28,0.78)', border: '4px solid #0c0f19', boxShadow: 'inset 3px 3px 0 rgba(255,255,255,0.14), inset -3px -3px 0 rgba(0,0,0,0.45)', padding: '10px 22px', letterSpacing: 1, textShadow: '3px 3px 0 rgba(0,0,0,0.6)'}}>
      <Px text={text} />
    </div>
  );
};

const Caption: React.FC<{text: string; who?: string; dur: number}> = ({text, who, dur}) => {
  const frame = useCurrentFrame();
  const o = interpolate(frame, [0, 5, dur - 5, dur], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const lumina = who === 'lumina';
  return (
    <div style={{position: 'absolute', left: 0, right: 0, bottom: 40, display: 'flex', justifyContent: 'center', opacity: o}}>
      <div style={{maxWidth: 1500, textAlign: 'center', fontFamily: PIXEL, fontWeight: 500, fontSize: 52, lineHeight: 1.2, color: lumina ? GOLD : PARCH,
        background: 'rgba(8,8,16,0.66)', padding: '12px 30px', textShadow: '3px 3px 0 rgba(0,0,0,0.75)'}}>
        {lumina ? <span style={{color: '#fff3a0'}}>Lumina: </span> : null}<Px text={text} />
      </div>
    </div>
  );
};

const Title: React.FC<{dur: number}> = ({dur}) => {
  const frame = useCurrentFrame();
  const flash = interpolate(frame, [0, 2, 12], [0, 0.85, 0], {extrapolateRight: 'clamp'});
  const scale = interpolate(frame, [0, 18], [1.18, 1], {extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  const o = interpolate(frame, [0, 4, dur - 10, dur], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const sub = interpolate(frame, [16, 30], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', opacity: o}}>
        <div style={{transform: `scale(${scale})`, textAlign: 'center'}}>
          <div style={{fontFamily: PIXEL, fontWeight: 700, fontSize: 170, lineHeight: 1, color: PARCH, letterSpacing: 6,
            textShadow: `6px 6px 0 #3a2a00, 0 0 40px rgba(255,207,63,0.55)`}}>THE GREY PLAGUE</div>
          <div style={{opacity: sub, marginTop: 26, fontFamily: PIXEL, fontWeight: 700, fontSize: 44, color: GOLD, letterSpacing: 10, textShadow: '3px 3px 0 rgba(0,0,0,0.7)'}}>A MINECRAFT STORY RPG</div>
        </div>
      </AbsoluteFill>
      <AbsoluteFill style={{background: '#fff', opacity: flash}} />
    </AbsoluteFill>
  );
};

const EndCard: React.FC<{dur: number}> = ({dur}) => {
  const frame = useCurrentFrame();
  const rise = (d: number) => ({
    opacity: interpolate(frame, [d, d + 12], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}),
    transform: `translateY(${interpolate(frame, [d, d + 12], [18, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)})}px)`,
  });
  const box: React.CSSProperties = {background: 'rgba(14,12,28,0.82)', border: '4px solid #0c0f19', boxShadow: 'inset 3px 3px 0 rgba(255,255,255,0.12), inset -3px -3px 0 rgba(0,0,0,0.45)'};
  return (
    <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', gap: 30, fontFamily: PIXEL, color: PARCH, textAlign: 'center'}}>
      <div style={{...rise(0), fontWeight: 700, fontSize: 104, letterSpacing: 4, textShadow: '5px 5px 0 #3a2a00, 0 0 30px rgba(255,207,63,0.45)'}}>THE GREY PLAGUE</div>
      <div style={{...rise(8), ...box, padding: '18px 40px'}}>
        <div style={{fontWeight: 700, fontSize: 34, color: GOLD, letterSpacing: 4}}>JOIN THE SERVER</div>
        <div style={{fontWeight: 500, fontSize: 58, marginTop: 6}}>chords-myself.tun.ply.gg</div>
      </div>
      <div style={{...rise(16), fontWeight: 500, fontSize: 38}}>Start here: <span style={{color: '#6ff0ee'}}>jwebster019.github.io/the-grey-plague</span></div>
      <div style={{...rise(22), fontWeight: 500, fontSize: 30, color: '#c9c6e0'}}><Px text="Minecraft Java Edition 1.21.1 · NeoForge · Whitelisted server" /></div>
      <div style={{...rise(30), position: 'absolute', bottom: 46, fontWeight: 500, fontSize: 26, color: '#a9a8c4'}}>Built by Jack and Lauren · Voice: ElevenLabs (AI) · Music: Suno (AI) · Gameplay recorded in game</div>
    </AbsoluteFill>
  );
};

export const Trailer: React.FC = () => {
  const {durationInFrames} = useVideoConfig();
  const frame = useCurrentFrame();
  const outro = interpolate(frame, [durationInFrames - 24, durationInFrames - 1], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  // group shots with the same label so a label doesn't restart on every cut
  const runs: {text: string; from: number; to: number}[] = [];
  shots.forEach((s, i) => {
    const to = i + 1 < shots.length ? shots[i + 1].at : edit.length;
    const last = runs[runs.length - 1];
    if (!s.label) return;
    if (last && last.text === s.label && Math.abs(last.to - s.at) < 0.01) last.to = to;
    else runs.push({text: s.label, from: s.at, to});
  });
  return (
    <AbsoluteFill style={{background: '#000'}}>
      {shots.map((s, i) => {
        const next = shots[i + 1];
        const end = next ? next.at : edit.length;
        const dur = f(end) - f(s.at) + (next?.fade ?? 0);
        return (
          <Sequence key={i} from={f(s.at)} durationInFrames={Math.min(dur, LEN - f(s.at))}>
            <ShotView s={s} i={i} dur={dur} />
            {s.title ? <Title dur={f(end) - f(s.at)} /> : null}
            {s.endcard ? <EndCard dur={dur} /> : null}
          </Sequence>
        );
      })}
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at center, transparent 55%, rgba(0,0,0,0.55) 100%)', pointerEvents: 'none'}} />
      {runs.map((r, i) => (
        <Sequence key={`l${i}`} from={f(r.from)} durationInFrames={f(r.to) - f(r.from)}>
          <Label text={r.text} dur={f(r.to) - f(r.from)} />
        </Sequence>
      ))}
      {(edit.captions as [number, number, string, string?][]).map(([a, b, t, who], i) => (
        <Sequence key={`c${i}`} from={f(a)} durationInFrames={f(b) - f(a)}>
          <Caption text={t} who={who} dur={f(b) - f(a)} />
        </Sequence>
      ))}
      <AbsoluteFill style={{background: '#000', opacity: outro}} />
      <Audio src={staticFile('audio/mix.mp3')} />
    </AbsoluteFill>
  );
};
