import secrets
"""Local-only, read-only Instagram Graph API adapter. Python 3 standard library."""
import getpass, json, re, sys, webbrowser, threading, subprocess, ssl, socket
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlencode, urlsplit, parse_qs
from urllib.request import Request, build_opener, HTTPRedirectHandler
from urllib.error import HTTPError, URLError

VERSION = 'v27.0'
EXT_ORIGIN = 'chrome-extension://makniehoeddgohomnlfihfahemjdhicb'
EXT_ID = 'makniehoeddgohomnlfihfahemjdhicb'
FIELDS = 'id,username,name,biography,followers_count,follows_count,media_count,profile_picture_url,media.limit(5){id,caption,media_type,media_url,permalink,timestamp,like_count,comments_count}'
USERNAME = re.compile(r'[A-Za-z0-9_.]{1,30}\Z')
class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs): return None

def decode_response(body, status):
    try:
        raw = json.loads(body)
    except (ValueError, UnicodeError):
        raise RuntimeError(f'Meta HTTP {status}: non-JSON response. Check network/proxy.') from None
    if not isinstance(raw, dict):
        raise RuntimeError(f'Meta HTTP {status}: unexpected response format.')
    if status >= 300 or 'error' in raw:
        err = raw.get('error', {})
        if not isinstance(err, dict): err = {}
        code = err.get('code')
        sub = err.get('error_subcode')
        code = code if isinstance(code, int) else 'unknown'
        suffix = f', subcode {sub}' if isinstance(sub, int) else ''
        raise RuntimeError(f'Meta HTTP {status}, Graph error {code}{suffix}. Check token, permissions or account eligibility.')
    return raw


def curl_json(url, token):
    # Use macOS's built-in curl with normal certificate verification.
    # Token is sent via stdin, never a command-line argument or URL.
    if not re.fullmatch(r'[A-Za-z0-9_\-]+', token):
        raise RuntimeError('Invalid access token format.')
    args = ['/usr/bin/curl', '-q', '--silent', '--show-error', '--proto', '=https',
            '--connect-timeout', '8', '--max-time', '22', '--compressed',
            '--header', '@-', '--write-out', '\n%{http_code}', '--url', url]
    try:
        out = subprocess.run(args, input=('Authorization: Bearer '+token+'\nAccept: application/json\n').encode(),
                             capture_output=True, timeout=24, check=False)
    except subprocess.TimeoutExpired:
        raise RuntimeError('Meta connection timed out (curl).') from None
    except OSError:
        raise RuntimeError('Cannot launch macOS curl (/usr/bin/curl).') from None
    if out.returncode:
        reasons = {5:'proxy DNS lookup failed',6:'DNS lookup failed',7:'connection refused or unreachable',28:'connection timed out',35:'TLS handshake failed',51:'certificate verification failed',60:'certificate verification failed',77:'certificate store unavailable'}
        raise RuntimeError(f'Meta connection failed (curl {out.returncode}: {reasons.get(out.returncode, "transport error")}).')
    body, sep, status = out.stdout.rpartition(b'\n')
    if not sep or not re.fullmatch(rb'[0-9]{3}', status):
        raise RuntimeError('Meta connection returned no HTTP status.')
    return decode_response(body, int(status))


class Graph:
    def __init__(self, token, account_id, owner='' , opener=None):
        if not re.fullmatch(r'\d{10,25}',account_id): raise ValueError('Invalid Instagram account ID')
        self.token, self.account_id, self.owner = token, account_id, owner.lower()
        self.use_curl = opener is None and sys.platform == 'darwin' and Path('/usr/bin/curl').is_file()
        self.opener = opener or build_opener(NoRedirect())
    def request_fields(self, fields):
        url = f'https://graph.facebook.com/{VERSION}/{self.account_id}?'+urlencode({'fields':fields})
        if self.use_curl:
            raw = curl_json(url, self.token)
        else:
            request=Request(url,headers={'Authorization':'Bearer '+self.token,'Accept':'application/json'})
            try:
                with self.opener.open(request,timeout=22) as r: raw=decode_response(r.read(), getattr(r,'status',200))
            except HTTPError as e:
                raw=decode_response(e.read(), e.code)
            except URLError as e:
                reason=e.reason
                if isinstance(reason, ssl.SSLCertVerificationError): label='TLS certificate verification failed'
                elif isinstance(reason, socket.gaierror): label='DNS lookup failed'
                elif isinstance(reason, TimeoutError): label='connection timed out'
                else: label='network connection failed'
                raise RuntimeError('Meta '+label+' (Python HTTPS).') from None
            except (TimeoutError,OSError):
                raise RuntimeError('Meta connection interrupted (Python HTTPS).') from None
        return raw

    def profile(self, username):
        if not USERNAME.fullmatch(username): raise ValueError('Enter an exact Instagram username.')
        fields = FIELDS if username.lower()==self.owner else f'business_discovery.username({username}){{{FIELDS}}}'
        raw = self.request_fields(fields)
        p=raw if username.lower()==self.owner else raw.get('business_discovery')
        if not isinstance(p,dict) or not isinstance(p.get('followers_count'),int) or not p.get('id') or not p.get('username'): raise RuntimeError('Profile or follower count not available.')
        # Only return selected fields. No paging cursors or access tokens to browser.
        result={k:p[k] for k in ('id','username','name','biography','followers_count','follows_count','media_count','profile_picture_url') if k in p}
        if type(p.get('is_private')) is bool: result['is_private']=p['is_private']
        result['id']=str(result['id']); result['observed_at']=datetime.now(timezone.utc).isoformat()
        result['media']={'data':[{k:m[k] for k in ('id','caption','media_type','media_url','permalink','timestamp','like_count','comments_count') if k in m} for m in p.get('media',{}).get('data',[])[:5]]}
        return result

    def activity(self, username, cursor=''):
        # Explicit, bounded paging. Never follow an upstream URL or expose its token.
        if not USERNAME.fullmatch(username): raise ValueError('Enter an exact Instagram username.')
        if cursor and not re.fullmatch(r'[A-Za-z0-9_+=/\-]{1,2048}',cursor): raise ValueError('Invalid history cursor.')
        edge='media.limit(50)'+(f'.after({cursor})' if cursor else '')+'{id,timestamp,like_count,comments_count}'
        fields='id,username,'+edge
        if username.lower()!=self.owner: fields=f'business_discovery.username({username}){{{fields}}}'
        raw=self.request_fields(fields)
        profile=raw if username.lower()==self.owner else raw.get('business_discovery')
        if not isinstance(profile,dict) or not profile.get('id') or str(profile.get('username','')).lower()!=username.lower(): raise RuntimeError('History account unavailable.')
        media=profile.get('media')
        if not isinstance(media,dict) or not isinstance(media.get('data'),list): raise RuntimeError('History media unavailable.')
        records=[]; older=0; invalid=0
        now=datetime.now(timezone.utc)
        for item in media['data']:
            if not isinstance(item,dict): invalid+=1; continue
            try: t=datetime.fromisoformat(item['timestamp'].replace('Z','+00:00')).astimezone(timezone.utc)
            except (ValueError,TypeError,KeyError,AttributeError): invalid+=1; continue
            if t.year!=2026 or t>now:
                if t.year<2026: older+=1
                else: invalid+=1
                continue
            if not re.fullmatch(r'\d{1,25}',str(item.get('id',''))): invalid+=1;continue
            record={'id':str(item['id']),'date':t.date().isoformat()}
            for k in ('like_count','comments_count'):
                v=item.get(k);record[k]=v if type(v) is int and v>=0 else None
            records.append(record)
        after=media.get('paging',{}).get('cursors',{}).get('after')
        after=after if isinstance(after,str) and re.fullmatch(r'[A-Za-z0-9_+=/\-]{1,2048}',after) and after!=cursor and media['data'] else None
        return {'id':str(profile['id']),'username':profile['username'],'records':records,'after':after,'older':older,'invalid':invalid,'scanned':len(media['data']),'observed_at':now.isoformat()}

def make_handler(graph):
    from build_local import compose_local
    html=compose_local().encode('utf-8')
    session_token=secrets.token_urlsafe(32)
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args): pass
        def send_bytes(self, status, body, kind):
            self.send_response(status); self.send_header('Content-Type',kind);
            if self.headers.get('Origin')==EXT_ORIGIN and urlsplit(self.path).path in ('/api/panel','/api/panel-identity'): self.send_header('Access-Control-Allow-Origin',EXT_ORIGIN)
            self.send_header('Cache-Control','no-store'); self.send_header('X-Content-Type-Options','nosniff'); self.send_header('Referrer-Policy','no-referrer'); self.send_header('Content-Security-Policy',"default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' https: data:; connect-src 'self'; frame-ancestors "+(EXT_ORIGIN if kind.startswith("text/html") else "'none'")+"; base-uri 'none'; form-action 'self'"); self.end_headers();self.wfile.write(body)
        def reply(self,status,payload):self.send_bytes(status,json.dumps(payload,ensure_ascii=False).encode(),'application/json; charset=utf-8')
        def do_OPTIONS(self):
            if self.headers.get('Host')!=f'127.0.0.1:{self.server.server_port}' or self.headers.get('Origin')!=EXT_ORIGIN or urlsplit(self.path).path not in ('/api/panel','/api/panel-identity'):
                return self.reply(403,{'error':'Panel requests only.'})
            self.send_response(204); self.send_header('Access-Control-Allow-Origin',EXT_ORIGIN); self.send_header('Access-Control-Allow-Methods','GET'); self.send_header('Access-Control-Allow-Headers','X-Social-Exchange-Panel'); self.send_header('Cache-Control','no-store'); self.end_headers()
        def do_GET(self):
            host=f'127.0.0.1:{self.server.server_port}'
            u=urlsplit(self.path)
            origin=self.headers.get('Origin')
            panel=u.path in ('/api/panel','/api/panel-identity')
            if self.headers.get('Host')!=host:return self.reply(403,{'error':'Local requests only.'})
            if panel:
                if self.headers.get('X-Social-Exchange-Panel')!=EXT_ID or origin not in (None,EXT_ORIGIN):return self.reply(403,{'error':'Panel requests only.'})
            elif (self.headers.get('Sec-Fetch-Site')=='cross-site' or (origin and origin!='http://'+host)) and not (u.path=='/' and parse_qs(u.query).get('panel')==['1'] and self.headers.get('Sec-Fetch-Dest')=='iframe'):return self.reply(403,{'error':'Local requests only.'})
            if u.path=='/':return self.send_bytes(200,html,'text/html; charset=utf-8')
            if u.path in ('/RIGHTS.md','/LICENSE','/README.md','/ROADMAP.md','/VALIDATION.md'):return self.send_bytes(200,Path(__file__).with_name(u.path[1:]).read_bytes(),'text/plain; charset=utf-8')
            if u.path in ('/docs/platform-loop.svg','/docs/membership-and-listing.svg','/docs/valuation-curve.svg','/docs/transaction-settlement.svg','/docs/temporal-provenance.svg','/docs/attention-feedback.svg','/docs/risk-and-performance.svg','/docs/system-boundaries.svg'):
                return self.send_bytes(200,(Path(__file__).parent / u.path[1:]).read_bytes(),'image/svg+xml; charset=utf-8')
            if u.path not in ('/api/profile','/api/identity','/api/panel','/api/panel-identity','/api/activity-2026','/api/session'):return self.reply(404,{'error':'Not found.'})
            if u.path in ('/api/identity','/api/panel-identity') and parse_qs(u.query).get('username',[''])[0].lower()!=graph.owner.lower():return self.reply(403,{'error':'Enter the username of your own authorised local account.'})
            if u.path=='/api/session' and not secrets.compare_digest(self.headers.get('X-Social-Exchange-Session',''),session_token):return self.reply(403,{'error':'Local session expired or unavailable.'})
            q=graph.owner if u.path in ('/api/identity','/api/panel-identity','/api/session') else parse_qs(u.query).get('username',[''])[0]
            try:
                if u.path=='/api/activity-2026':return self.reply(200,graph.activity(q,parse_qs(u.query).get('after',[''])[0]))
                result=graph.profile(q)
                if u.path in ('/api/identity','/api/panel-identity','/api/session') and (result['id']!=graph.account_id or result['username'].lower()!=graph.owner):raise RuntimeError('Authorised identity does not match configured account.')
                if panel or u.path in ('/api/identity','/api/session'):result={k:result[k] for k in ('id','username','name','followers_count','follows_count','media_count','profile_picture_url','observed_at','is_private') if k in result}
                if u.path=='/api/identity':result['local_session']=session_token
                return self.reply(200,result)
            except ValueError as e:return self.reply(400,{'error':str(e)})
            except RuntimeError as e:return self.reply(502,{'error':str(e)})
            except Exception:return self.reply(502,{'error':'Unexpected adapter error; no data changed.'})
    return Handler

def main():
    print('SOCIAL EXCHANGE / Instagram Market Study 0.8.6 / Public Research Preview\nPrivate local prototype. Never upload tokens.')
    token=getpass.getpass('Paste your Meta System User Access Token (hidden), then Enter: ').strip()
    if not token or not re.fullmatch(r'[A-Za-z0-9_\-]+',token):sys.exit('No valid-looking token entered.')
    # Save only the public identity selection locally; never save credentials.
    config=Path(__file__).with_name('local-settings.json')
    try: saved=json.loads(config.read_text())
    except (OSError,ValueError): saved={}
    if not isinstance(saved,dict): saved={}
    saved={k:v for k,v in saved.items() if isinstance(v,str)}
    aid=input('Instagram account ID'+(' ['+saved['account_id']+']' if saved.get('account_id') else '')+': ').strip() or saved.get('account_id','')
    owner=(input('Authorised username'+(' ['+saved['username']+']' if saved.get('username') else '')+': ').strip() or saved.get('username','')).lstrip('@')
    if not re.fullmatch(r'\d{10,25}',aid) or not USERNAME.fullmatch(owner):sys.exit('Enter your authorised account ID and exact username.')
    try: config.write_text(json.dumps({'account_id':aid,'username':owner},indent=2))
    except OSError: print('Could not save local identity defaults. Continue without saving.')
    graph=Graph(token,aid,owner)
    try: server=ThreadingHTTPServer(('127.0.0.1',8765),make_handler(graph))
    except OSError:sys.exit('Port 8765 is occupied. Close the earlier Social Exchange window and retry.')
    print('Transport: '+('macOS curl' if graph.use_curl else 'Python HTTPS'))
    url='http://127.0.0.1:8765/';print('Open '+url+'\nPress Control+C to stop. Token stays in process memory.')
    threading.Timer(.3,lambda:webbrowser.open(url)).start()
    try:server.serve_forever()
    except KeyboardInterrupt:pass
    finally:server.server_close()
if __name__=='__main__':main()
