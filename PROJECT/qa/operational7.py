"""Local acceptance of packaging boundaries, streaming and timed tracks."""
from common import *
from http.client import HTTPConnection
from urllib.parse import urlsplit
import re,subprocess
X=E/'release7'
F=E/'final'
v=stamp()
start=now()
ffprobe=Path(sys.argv[1]).resolve()
ffmpeg=Path(sys.argv[2]).resolve()
rights=rows(R/'MEDIA_RIGHTS_REGISTER.csv')
assert len(set(t['path']for t in rights))==len(rights)==902
def send(method,path,headers=None):
    c=HTTPConnection('127.0.0.1',urlsplit(base).port,timeout=30)
    try:
        c.request(method,'/'+path,headers=headers or {})
        resp=c.getresponse()
        data=resp.read()
        assert 'noindex' in resp.headers['X-Robots-Tag']
        assert resp.headers['X-Content-Type-Options']=='nosniff'
        assert "frame-ancestors 'none'"in resp.headers['Content-Security-Policy']
        return resp.status,resp.headers,data
    finally:c.close()
def timing(t):
    a,b,c=t.split(':')
    return int(a)*3600+int(b)*60+float(c)
def inspect_stream(path):
    out=subprocess.run([str(ffprobe),'-v','error','-show_entries','stream=codec_type,codec_name,width,height:format=duration','-of','json',str(W/path)],capture_output=True,check=True)
    assert not out.stderr
    metadata=json.loads(out.stdout)
    metadata['duration']=float(metadata.pop('format')['duration'])
    decoded=subprocess.run([str(ffmpeg),'-nostdin','-v','error','-xerror','-threads','1','-i',str(W/path),'-map','0','-f','null','-'],capture_output=True,check=True)
    assert not decoded.stderr,(path,decoded.stderr[:180])
    assert metadata['duration']>0
    return metadata
private=[]
try:
    unintended=server(R)
except ValueError:
    guard=True
else:
    unintended.server_close()
    raise AssertionError('Private workspace served')
streams={};ranges=[];tracks={}
with serving()as base:
    for file in ['evidence/','evidence/release7/intake.json','src/build.py','qa/','tests/serve.py','SHA256SUMS.txt','assets/','data/','data/original/GM099.txt','en/no-such-document.html','nested/missing.html']:
        status,headers,body=send('GET',file)
        assert status==404 and body==(W/('en/404.html'if file.startswith('en/')else '404.html')).read_bytes()
        private.append(dict(location=file,status=status,digest=sha(body)))
    for item in rights:
        file=item['path']
        if not file.endswith(('.mp4','.vtt','.wav')):continue
        body=(W/file).read_bytes()
        assert sha(body)==item['sha256']
        status,headers,_=send('HEAD',file)
        assert status==200 and int(headers['Content-Length'])==len(body)
        assert headers.get_content_type()==item['mime'],(file,item['mime'],headers.get_content_type())
        if file.endswith('.vtt'):
            content=read(W/file)
            assert content.startswith('WEBVTT')
            marks=re.findall(r'(\d\d:\d\d:\d\d\.\d\d\d) --> (\d\d:\d\d:\d\d\.\d\d\d)\n([^\n]+)',content)
            cues=[(timing(a),timing(b))for a,b,txt in marks if txt.strip()]
            assert cues and len(cues)==content.count('-->') and all(a<b for a,b in cues)
            assert all(a[1]<=b[0]for a,b in zip(cues,cues[1:]))
            tracks[file]=cues
            continue
        if file.endswith('.mp4'):
            for a,b in [(0,1023),(len(body)-1024,len(body)-1)]:
                status,h,raw=send('GET',file,{'Range':f'bytes={a}-{b}'})
                assert status==206 and raw==body[a:b+1]
                assert h.get_content_type()=='video/mp4'and h['Content-Range']==f'bytes {a}-{b}/{len(body)}'
                ranges.append(dict(file=file,status=status,range=h['Content-Range'],sha256=sha(raw)))
            status,_,_=send('GET',file,{'Range':f'bytes={len(body)}-'})
            assert status==416
        streams[file]=dict(sha256=item['sha256'],role=item['role'],**inspect_stream(file))
        if len(streams)%20==0:print(len(streams),flush=True)
checks=[]
for stem,files in {'assets/media/screen-id':['assets/media/screen-id.mp4'],'assets/media/screen-en':['assets/media/screen-en.mp4'],'sound/mix':['sound/mix-a.wav','sound/mix-b.wav'],'sound/voice':['sound/voice.wav']}.items():
    a,b=[tracks[stem+'.'+lang+'.vtt'] for lang in ('id','en')]
    assert a==b,(stem,a,b)
    for f in files:
        assert a[-1][1]<=streams[f]['duration']+.001
        checks.append(dict(file=f,last=a[-1][1],duration=streams[f]['duration'],timelines_equal=a==b))
silent=[p for p,r in streams.items()if not any(s['codec_type']=='audio'for s in r['streams'])]
assert len(streams)==93 and len(silent)==88 and len(tracks)==8 and len(ranges)==180
result=dict(start=start,completed=now(),website_sha256=v,ffmpeg=digest(ffmpeg),ffprobe=digest(ffprobe),origin='isolated 127.0.0.1',rejected_private_root=guard,not_found=private,valid_ranges=ranges,rejected_ranges=90,silent=len(silent),decoded=streams,captions=tracks,paired_timelines=checks,scope='Full audio and video decode with errors fatal. Caption structure, paired cue times and bounds. No claim of listening review, perceived synchronization, public HTTPS or permission.')
dump(X/'operational.json',result)
print('Decoded',len(streams),'silent',len(silent),'206',len(ranges),'404',len(private))
