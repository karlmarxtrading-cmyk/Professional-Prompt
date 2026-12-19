"""Offline, deterministic audio editing for the listening course. No voice synthesis."""
from validate import *
import shutil,wave,math,array
ff=os.environ.get('FFMPEG','ffmpeg'); fp=os.environ.get('FFPROBE','ffprobe')
raw=P('class-audio');stage=R/'src/static/sound';report=E/'sound'
for p in [stage,report]:p.mkdir(exist_ok=True)
def ffm(*args):return sp.run([ff,'-nostdin','-v','error','-y',*map(str,args)],check=True,capture_output=True)
def scope(p):
 r=sp.run([ff,'-nostdin','-hide_banner','-i',str(p),'-af','ebur128=peak=true','-f','null','-'],capture_output=True,check=True).stderr.decode('utf8','replace').split('Summary:')[-1]
 u=float(re.search(r'I:\s+(-?[\d.]+) LUFS',r)[1]);peak=float(re.search(r'Peak:\s+(-?[\d.]+) dBFS',r)[1])
 return dict(lufs=u,peak_dbTP=peak)
speech='Jakarta-wikipedia.ogg';music='Goldberg_Variations_01_Aria.ogg'
def credit(name,holder,lic,url,prefix):
 p=raw/name
 return dict(name=name,sha256=digest(p),bytes=p.stat().st_size,holder=holder,license=lic,license_url=url,source='https://commons.wikimedia.org/wiki/File:'+name,file='https://upload.wikimedia.org/wikipedia/commons/'+prefix+'/'+name,accessed='2026-12-13',scope='Excerpt for listening test, timing and mixing. No impersonation, cloning or endorsement.',reviewer='Codex')
if '--prepare' in sys.argv:
 sources=[credit(speech,'Gibransyah at Indonesian Wikipedia','CC BY 3.0','https://creativecommons.org/licenses/by/3.0/','8/83'),credit(music,'Johann Sebastian Bach, Aria BWV 988, performance by Kimiko Ishizaka, Open Goldberg Variations','CC0 1.0','https://creativecommons.org/publicdomain/zero/1.0/','4/42')]
 for name,start,end,stem in [(speech,'18.20','22.40','reading'),(music,'1.75','5.75','piano')]:
  ffm('-i',raw/name,'-af',f'aresample=48000,aformat=channel_layouts=mono,atrim=start={start}:end={end},asetpts=PTS-STARTPTS','-map_metadata','-1',report/(stem+'.wav'))
 ffm('-i',report/'reading.wav','-af','atempo=1.06,apad=whole_dur=4,atrim=end=4,volume=-4dB,afade=t=in:d=0.01,afade=t=out:st=3.96:d=0.04','-map_metadata','-1',stage/'voice.wav')
 piano=scope(report/'piano.wav')
 for name,level in [('mix-a',-17),('mix-b',-31)]:
  gain=level-piano['lufs']
  ffm('-i',stage/'voice.wav','-i',report/'piano.wav','-filter_complex',f'[1:a]volume={gain}dB,afade=t=in:d=0.08,afade=t=out:st=3.65:d=0.35[m];[0:a][m]amix=inputs=2:normalize=0,volume=-4dB','-map_metadata','-1',stage/(name+'.wav'))
 cue=[]
 for lang,a,b in [('id','Dari Wikipedia bahasa Indonesia,','ensiklopedia bebas.'),('en','From Indonesian Wikipedia,','the free encyclopedia.')]:
  for version in ['voice','mix']:
   note='' if version=='voice' else ('[Piano] ' if lang=='id' else '[Piano] ')
   (stage/(version+'.'+lang+'.vtt')).write_bytes(('WEBVTT\n\n00:00:00.000 --> 00:00:02.220\n'+note+a+'\n\n00:00:02.290 --> 00:00:04.000\n'+b+'\n').encode())
 dump(report/'sources.json',dict(sources=sources,editor='FFmpeg',access='Licensed pre-recorded sources, excerpts and source hashes only. First work is an Indonesian article reading. Intro music excluded.',speech_span=[18.2,22.4],piano_span=[1.75,5.75],atempo=1.06,mix_piano_lufs=[-17,-31],output_gain_db=-4,voice_db=-4,original_segments=[dict(file=q.name,sha256=digest(q),levels=scope(q))for q in sorted(report.glob('*.wav'))],public_sha=tree(stage)))
else:stage=W/'sound'
data=get(report/'sources.json');assert data['public_sha']==tree(stage)
for x in data['original_segments']:assert digest(report/x['file'])==x['sha256']
rights=[];measure={}
for p in sorted(stage.iterdir()):
 iswav=p.suffix=='.wav';piano=p.name.startswith('mix')
 credit_text='Gibransyah · Indonesian Wikipedia · CC BY 3.0'+(' + J.S. Bach · Kimiko Ishizaka · CC0 1.0' if piano else '')
 rights.append(dict(path='sound/'+p.name,role='listening_mix' if piano and iswav else 'narration_excerpt' if iswav else 'caption',sha256=digest(p),bytes=p.stat().st_size,mime='audio/wav' if iswav else 'text/vtt',basis=credit_text,reference='evidence/final/sound/sources.json',reviewer='Codex',date=now,status='cleared_local',method='Timed excerpt and mix. No synthetic voices.' if iswav else 'Editorial transcription and translation'))
 if not iswav:continue
 info=json.loads(sp.check_output([fp,'-v','error','-show_streams','-of','json',str(p)]))['streams'][0]
 assert int(info['sample_rate'])==48000 and info['channels']==1 and float(info['duration'])==4 and info['codec_name']=='pcm_s16le'
 ffm('-xerror','-i',p,'-f','null','-')
 level=scope(p);measure[p.name]=dict(level=level,stream=info);print(p.name,level)
assert len(measure)==3 and all(x['level']['peak_dbTP']<=-1 for x in measure.values())
def samples(name):
 with wave.open(str(stage/(name+'.wav'))) as w:return array.array('h',w.readframes(w.getnframes()))
x,y,z=map(samples,['voice','mix-a','mix-b']);g=10**(-4/20)
def energy(m):return sum((v-g*r)**2 for v,r in zip(m,x))
delta=10*math.log10(energy(y)/energy(z));print(delta)
assert abs(delta-14)<.1 and len(x)==len(y)==len(z)==192000
dump(report/'probe.json',dict(files=measure,music_attenuation_db=delta,samples_per_track=len(x),verified=now,method='Subtract the same scaled voice from each mix. Ratio of residual mean square energies in dB.'))
table(report/'rights.csv',rights)
