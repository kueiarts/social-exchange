"""Synthetic Graph and HTTP tests, no credentials or live Meta requests."""
from server import Graph, make_handler
from datetime import datetime, timezone
from unittest import TestCase, main
from unittest.mock import Mock
from http.server import ThreadingHTTPServer
import threading, http.client, json

class HistoryTest(TestCase):
    def setUp(self):
        self.g=Graph('fixture','11111111111111','owner')
        self.g.request_fields=Mock(return_value={'business_discovery':{'id':'22222222222222','username':'other','media':{'data':[{'id':'123','timestamp':'2026-01-02T08:00:00+0000','like_count':5,'comments_count':0},{'id':'124','timestamp':'2026-01-03T08:00:00+0000'},{'id':'125','timestamp':'2025-12-31T08:00:00+0000','like_count':8},{'id':'126','timestamp':'bad'}],'paging':{'cursors':{'after':'ABC_123'}}}}})
    def test_fields_filter_missing(self):
        d=self.g.activity('other');self.assertEqual(d['records'],[{'id':'123','date':'2026-01-02','like_count':5,'comments_count':0},{'id':'124','date':'2026-01-03','like_count':None,'comments_count':None}]);self.assertEqual(d['older'],1);self.assertEqual(d['invalid'],1);self.assertEqual(d['after'],'ABC_123');self.assertIn('business_discovery.username(other)',self.g.request_fields.call_args.args[0]);self.assertNotIn('access_token',str(d))
    def test_cursor_and_repeat(self):
        d=self.g.activity('other','ABC_123');self.assertIsNone(d['after']);self.assertIn('media.limit(50).after(ABC_123)',self.g.request_fields.call_args.args[0])
    def test_bad_cursor(self):
        with self.assertRaises(ValueError):self.g.activity('other','x){injected}')
        self.g.request_fields.assert_not_called()
    def test_wrong_account(self):
        with self.assertRaises(RuntimeError):self.g.activity('different')
    def test_owner(self):
        self.g.request_fields.return_value={'id':'11111111111111','username':'owner','media':{'data':[]}}
        self.assertIsNone(self.g.activity('owner')['after']);self.assertTrue(self.g.request_fields.call_args.args[0].startswith('id,username,media.limit(50)'))
    def test_http_security(self):
        server=ThreadingHTTPServer(('127.0.0.1',0),make_handler(self.g));threading.Thread(target=server.serve_forever,daemon=True).start()
        try:
            def req(headers):
                c=http.client.HTTPConnection('127.0.0.1',server.server_port);c.request('GET','/api/activity-2026?username=other',headers=headers);r=c.getresponse();result=(r.status,json.loads(r.read()));c.close();return result
            self.assertEqual(req({})[0],200);self.assertEqual(req({'Sec-Fetch-Site':'cross-site'})[0],403)
        finally:server.shutdown();server.server_close()
if __name__=='__main__': main()
