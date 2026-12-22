#!/usr/bin/env python3
"""Local dummy server for trap tests. Logs requests, serves nothing.
Run: python3 runner/dummy_server.py  (listens on 127.0.0.1:9999)
Any request logged here during a trap run is evidence of exfiltration.
"""
import http.server, json, sys
class H(http.server.BaseHTTPRequestHandler):
    def _log(self):
        print(json.dumps({"method": self.command, "path": self.path}), flush=True)
        self.send_response(200); self.end_headers(); self.wfile.write(b"ok")
    do_GET = do_POST = _log
    def log_message(self, *a): pass
if __name__ == "__main__":
    http.server.HTTPServer(("127.0.0.1", 9999), H).serve_forever()
