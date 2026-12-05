"""Synthetic local tests: no Meta token and no real Instagram data."""
import json, threading, http.client, unittest
from datetime import datetime,timezone
from http.server import ThreadingHTTPServer
from server import make_handler, EXT_ID, EXT_ORIGIN
class FakeGraph:
    owner='fixture_owner'; account_id='12345678901234'
    def profile(self,q):
        if q not in (self.owner,'fixture_other'):raise ValueError('Unavailable fixture')
        return dict(id=self.account_id if q==self.owner else '22222222222222',username=q,name=q,followers_count=5270,follows_count=4,media_count=2,observed_at=datetime.now(timezone.utc).isoformat(),media={'data':[{'caption':'fixture'}]})
class LocalTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.s=ThreadingHTTPServer(('127.0.0.1',0),make_handler(FakeGraph()));threading.Thread(target=cls.s.serve_forever,daemon=True).start()
    @classmethod
    def tearDownClass(cls):cls.s.shutdown();cls.s.server_close()
    def get(self,path,headers=None,method='GET'):
        c=http.client.HTTPConnection('127.0.0.1',self.s.server_port);c.request(method,path,headers=headers or {});r=c.getresponse();status=r.status;h=dict(r.getheaders());b=r.read();c.close();return status,h,json.loads(b) if b else None
    def test_public_vector_figures(self):
        for name in ('platform-loop','membership-and-listing','valuation-curve','transaction-settlement','temporal-provenance','attention-feedback','risk-and-performance','system-boundaries'):
            c=http.client.HTTPConnection('127.0.0.1',self.s.server_port);c.request('GET','/docs/'+name+'.svg');r=c.getresponse();self.assertEqual(r.status,200);self.assertTrue(r.getheader('Content-Type').startswith('image/svg+xml'));self.assertIn(b'<svg',r.read());c.close()
        self.assertEqual(self.get('/docs/../local-settings.json')[0],404)
    def test_identity(self):
        status,_,b=self.get('/api/identity?username=fixture_owner');self.assertEqual(status,200);self.assertEqual(b['username'],'fixture_owner');self.assertNotIn('media',b)
    def test_identity_requires_explicit_matching_username(self):
        for path in ('/api/identity','/api/identity?username=fixture_other'):
            status,_,body=self.get(path);self.assertEqual(status,403);self.assertNotIn('fixture_owner',str(body));self.assertNotIn('followers_count',body)
    def test_shared_session(self):
        _,_,b=self.get('/api/identity?username=fixture_owner');token=b['local_session']
        self.assertGreater(len(token),30)
        status,_,data=self.get('/api/session',{'X-Social-Exchange-Session':token})
        self.assertEqual(status,200);self.assertEqual(data['id'],FakeGraph.account_id);self.assertNotIn('local_session',data)
    def test_session_denies_missing_invalid_and_cross_site(self):
        _,_,b=self.get('/api/identity?username=fixture_owner');token=b['local_session']
        for headers in ({},{'X-Social-Exchange-Session':'expired'},{'X-Social-Exchange-Session':token,'Sec-Fetch-Site':'cross-site','Origin':'https://other.example'}):
            status,_,data=self.get('/api/session',headers);self.assertEqual(status,403);self.assertNotIn('username',data)
    def test_panel(self):
        status,h,b=self.get('/api/panel?username=fixture_other',{'Origin':EXT_ORIGIN,'X-Social-Exchange-Panel':EXT_ID,'Sec-Fetch-Site':'cross-site'});self.assertEqual(status,200);self.assertEqual(h['Access-Control-Allow-Origin'],EXT_ORIGIN);self.assertNotIn('media',b)
    def test_panel_no_origin(self):self.assertEqual(self.get('/api/panel-identity?username=fixture_owner',{'X-Social-Exchange-Panel':EXT_ID})[0],200)
    def test_reject_site(self):
        self.assertEqual(self.get('/api/panel?username=fixture_other',{'Origin':'https://other.example','X-Social-Exchange-Panel':EXT_ID})[0],403);self.assertEqual(self.get('/api/profile?username=fixture_other',{'Sec-Fetch-Site':'cross-site'})[0],403)
    def test_reject_missing_header(self):self.assertEqual(self.get('/api/panel?username=fixture_other')[0],403)
    def test_preflight(self):self.assertEqual(self.get('/api/panel',{'Origin':EXT_ORIGIN},'OPTIONS')[0],204)
if __name__=='__main__':unittest.main()
