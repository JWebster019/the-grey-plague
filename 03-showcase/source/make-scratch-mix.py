import json,subprocess,re,sys,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audio'))  # run: python3 make-scratch-mix.py
T=json.load(open('../timeline.json'));M=T['music'];L=T['length']
ins=['-i','the-last-music-box.mp3']+sum([['-i',v['file'].split('/')[1]] for v in T['voice']],[])
(s1,s2)=M['segments']
f=[f"[0:a]atrim={s1['from']}:{s1['to']},asetpts=PTS-STARTPTS[m1];[0:a]atrim={s2['from']}:{s2['to']},asetpts=PTS-STARTPTS[m2];[m1][m2]acrossfade=d={M['crossfade']}:c1=qsin:c2=qsin,aformat=sample_rates=48000:channel_layouts=stereo,volume=-6dB,apad=whole_dur={L}[mus]"]
labels=[]
for i,v in enumerate(T['voice'],1):
    ms=int(v['at']*1000);f.append(f"[{i}:a]loudnorm=I=-19:TP=-2:LRA=11,aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms}[v{i}]");labels.append(f"[v{i}]")
f.append("".join(labels)+f"amix=inputs={len(labels)}:normalize=0,apad=whole_dur={L},asplit=2[vo][sc]")
f.append(f"[mus][sc]sidechaincompress=threshold=0.02:ratio=6:attack=30:release=450:makeup=1,afade=t=out:st={M['fadeOutFrom']}:d={M['fadeOutLength']}:curve={M.get('fadeCurve','tri')}[duck]")
def run(post,out):
    g=f+[f"[duck][vo]amix=inputs=2:normalize=0,atrim=0:{L}{post}[out]"]
    return subprocess.run(['ffmpeg','-hide_banner','-nostats','-y',*ins,'-filter_complex',';'.join(g),'-map','[out]','-ar','48000','-b:a','192k',*out],capture_output=True,text=True)
r=run(',loudnorm=print_format=summary',['-f','null','-'])
I=float(re.search(r'Input Integrated:\s+(-?[\d.]+)',r.stderr).group(1))
gain=-16-I; print('measured',I,'gain',round(gain,2))
r=run(f',volume={gain:.2f}dB,alimiter=limit=0.84:attack=5:release=50:level=disabled',[os.environ.get('OUT','scratch-mix.mp3')]); print(r.returncode, r.stderr[-300:])
