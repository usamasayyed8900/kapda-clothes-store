"""Full-stack server (stdlib): serves static frontend + JSON API. Run: python3 app.py 8001"""
import json,sys
from http.server import BaseHTTPRequestHandler,HTTPServer
from pathlib import Path
from store import search,Cart
ROOT=Path(__file__).parent
class H(BaseHTTPRequestHandler):
    def _json(self,obj,code=200):
        b=json.dumps(obj).encode(); self.send_response(code); self.send_header("Content-Type","application/json"); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        if self.path.startswith("/api/products"): self._json(search())
        elif self.path in ("/","/index.html"):
            b=(ROOT/"static/index.html").read_bytes(); self.send_response(200); self.send_header("Content-Type","text/html"); self.end_headers(); self.wfile.write(b)
        else: self._json({"error":"not found"},404)
    def do_POST(self):
        n=int(self.headers.get("Content-Length",0)); body=json.loads(self.rfile.read(n) or b"{}")
        try:
            cart=Cart()
            for i in body.get("items",[]): cart.add(i["id"],i["size"],i.get("qty",1))
            self._json(cart.checkout(body.get("name",""),body.get("phone",""),body.get("address","")))
        except Exception as e: self._json({"error":str(e)},400)
    def log_message(self,*a): pass
if __name__=="__main__": HTTPServer(("0.0.0.0",int(sys.argv[1]) if len(sys.argv)>1 else 8001),H).serve_forever()
