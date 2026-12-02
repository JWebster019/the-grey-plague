#!/usr/bin/env python3
"""Cut each shot in edit.json from the raw OBS clips into remotion/public/clips.
Usage: python3 make-shots.py RAW_FOLDER [shot numbers...]   (RAW_FOLDER holds p1-brindle-dusk-pan.mkv and the rest)"""
import json, os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
raw = sys.argv[1]
only = {int(x) for x in sys.argv[2:]}
E = json.load(open(os.path.join(here, 'edit.json'))); S = E['shots']
out = os.path.join(here, 'remotion/public/clips'); os.makedirs(out, exist_ok=True)
for i, s in enumerate(S):
    if only and i not in only: continue
    end = S[i + 1]['at'] if i + 1 < len(S) else E['length']
    nxt_fade = S[i + 1].get('fade', 0) / E['fps'] if i + 1 < len(S) else 0
    dur = (end - s['at'] + nxt_fade + 0.2) * s.get('rate', 1)
    vf = ['scale=1280:720'] + (['eq=brightness=0.05:gamma=1.35:saturation=1.1'] if s.get('bright') else [])
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(s['in']), '-i', os.path.join(raw, s['clip'] + '.mkv'), '-t', f'{dur:.3f}', '-an',
                    '-vf', ','.join(vf), '-r', str(E['fps']), '-c:v', 'libx264', '-preset', 'fast', '-crf', '16', '-pix_fmt', 'yuv420p',
                    '-movflags', '+faststart', os.path.join(out, f'shot{i:02d}.mp4')], check=True)
    print(i, s['clip'], s['in'], round(dur, 2))
