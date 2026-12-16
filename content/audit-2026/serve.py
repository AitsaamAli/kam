"""Local server that serves the site like Vercel does (cleanUrls, no trailing slash, exact redirects from vercel.json).
Used by browser_scan.js. Usage: python3 content/audit-2026/serve.py [port]"""
import http.server, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RED = {r["source"]: r["destination"] for r in json.load(open(os.path.join(ROOT, "vercel.json")))["redirects"]}


class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=ROOT, **k)

    def log_message(self, *a):
        pass

    def do_GET(self):
        path = self.path.split("?")[0].split("#")[0]
        if path in RED:
            self.send_response(308)
            self.send_header("Location", RED[path])
            self.end_headers()
            return
        if path != "/" and not os.path.splitext(path)[1]:
            f = os.path.join(ROOT, path.lstrip("/") + ".html")
            if os.path.isfile(f):
                self.path = path + ".html"
            elif os.path.isfile(os.path.join(ROOT, path.lstrip("/"), "index.html")):
                self.path = path + "/index.html"
            else:
                self.send_error(404)
                return
        super().do_GET()


if __name__ == "__main__":
    http.server.ThreadingHTTPServer(("127.0.0.1", int(sys.argv[1]) if len(sys.argv) > 1 else 8099), H).serve_forever()
