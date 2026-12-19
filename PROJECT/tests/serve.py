"""Local static preview including host-like 404 handling. Never publishes anything."""
from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from urllib.parse import urlsplit,unquote
import functools
class Handler(SimpleHTTPRequestHandler):
 def list_directory(self,path):
  self.send_error(404)
  return None
 def copyfile(self,source,outputfile):
  try:
   if hasattr(self,'requested_bytes'):
    outputfile.write(source.read(self.requested_bytes));del self.requested_bytes
   else:super().copyfile(source,outputfile)
  except (ConnectionAbortedError,ConnectionResetError,BrokenPipeError):self.close_connection=True
 def send_head(self):
  import re
  path=Path(self.translate_path(self.path))
  if not path.resolve().is_relative_to(Path(self.directory).resolve()) or any(p.startswith('.')for p in path.relative_to(self.directory).parts):
   self.send_error(404)
   return None
  m=re.fullmatch(r'bytes=(\d+)-(\d*)',self.headers.get('Range',''))
  if m and path.suffix=='.mp4' and path.is_file():
   size=path.stat().st_size;start=int(m[1]);end=min(int(m[2] or size-1),size-1)
   if not 0<=start<=end<size:self.send_error(416);return
   h=path.open('rb');h.seek(start);self.requested_bytes=end-start+1;self.send_response(206)
   self.send_header('Content-Type','video/mp4');self.send_header('Accept-Ranges','bytes');self.send_header('Content-Length',str(self.requested_bytes));self.send_header('Content-Range',f'bytes {start}-{end}/{size}');self.end_headers();return h
  return super().send_head()
 def log_message(self,*args):pass
 def end_headers(self):
  self.send_header('X-Content-Type-Options','nosniff');self.send_header('X-Robots-Tag','noindex, follow')
  self.send_header('Content-Security-Policy',"default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self'; font-src 'self'; media-src 'self'; frame-src 'none'; connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'none'; frame-ancestors 'none'")
  super().end_headers()
 def send_error(self,code,message=None,explain=None):
  if code!=404:return super().send_error(code,message,explain)
  lang='en/' if unquote(urlsplit(self.path).path).startswith('/en/') else ''
  d=(Path(self.directory)/lang/'404.html').read_bytes();self.send_response(404);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Content-Length',str(len(d)));self.end_headers()
  if self.command!='HEAD':self.wfile.write(d)
def server(root=None,port=0):
 root=Path(root or Path(__file__).resolve().parents[1]/'website').resolve()
 if not (root/'index.html').is_file()or not (root/'data/routes.json').is_file()or any((root/p).exists() for p in ('evidence','src','tests','qa','.git')):
  raise ValueError('Select the built website directory only')
 return ThreadingHTTPServer(('127.0.0.1',port),functools.partial(Handler,directory=str(root)))
if __name__=='__main__':
 import argparse
 p=argparse.ArgumentParser();p.add_argument('--port',type=int,default=8000);p.add_argument('--root',type=Path);a=p.parse_args()
 with server(a.root,a.port) as s:
  print(f'http://127.0.0.1:{s.server_port}/',flush=True);s.serve_forever()
