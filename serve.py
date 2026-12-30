"""Drop and Create: run the app locally.

    python serve.py            starts on http://127.0.0.1:7869 and opens your browser
    python serve.py --port 8000 --no-browser

Only this computer can reach it (it listens on 127.0.0.1). Close this window to stop it.
"""
import argparse, json, mimetypes, os, sys, threading, webbrowser
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs, unquote

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "server"))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from cs_core import Library  # noqa: E402
import get_lists  # noqa: E402

WEB = os.path.join(ROOT, "web")


def load_config():
    p = os.path.join(ROOT, "drop_and_create.config.json")
    try:
        return json.load(open(p, encoding="utf-8-sig"))
    except Exception:
        return {}


class Handler(BaseHTTPRequestHandler):
    lib = None

    def log_message(self, fmt, *args):  # keep the console quiet
        pass

    def _send(self, status, body, ctype="application/json; charset=utf-8"):
        data = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def _api(self, method):
        u = urlparse(self.path)
        q = {k: v[0] for k, v in parse_qs(u.query).items()}
        body = None
        if method == "POST":
            n = int(self.headers.get("Content-Length") or 0)
            try:
                body = json.loads(self.rfile.read(n) or b"{}")
            except json.JSONDecodeError:
                return self._send(400, {"error": "bad JSON"})
        status, obj = self.lib.handle(method, u.path[len("/api/"):], q, body)
        self._send(status, obj)

    def do_POST(self):
        if self.path.startswith("/api/"):
            return self._api("POST")
        self._send(404, {"error": "not found"})

    def do_GET(self):
        if self.path.startswith("/api/"):
            return self._api("GET")
        path = unquote(urlparse(self.path).path)
        if path in ("/", ""):
            path = "/index.html"
        full = os.path.normpath(os.path.join(WEB, path.lstrip("/")))
        if not full.startswith(WEB) or not os.path.isfile(full):
            return self._send(404, b"Not found", "text/plain")
        ctype = mimetypes.guess_type(full)[0] or "application/octet-stream"
        if ctype.startswith("text/") or ctype.endswith("javascript"):
            ctype += "; charset=utf-8"
        with open(full, "rb") as f:
            self._send(200, f.read(), ctype)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=7869)
    ap.add_argument("--no-browser", action="store_true")
    a = ap.parse_args()
    cfg = load_config()
    wc = os.path.join(ROOT, cfg.get("wildcardsDir", "wildcards"))
    if not get_lists.have_lists(wc):
        try:
            get_lists.get_lists(wc)
        except RuntimeError as e:
            sys.exit(f"{e}\nCheck your internet connection and start Drop and Create again.")
    lib = Library(ROOT,
                  wildcards_dir=wc,
                  index_dir=os.path.join(ROOT, cfg.get("indexDir", "wildcards_index")),
                  saved_dir=os.path.join(ROOT, cfg.get("savedDir", "saved_prompts")))
    if not lib.loaded:
        print("Building the wildcards index (first run, two or three minutes)...", flush=True)
        lib.rebuild()
    Handler.lib = lib
    # The page asks for all its files at once; the standard queue of 5 turns some away on a busy computer.
    ThreadingHTTPServer.request_queue_size = 128
    srv = ThreadingHTTPServer(("127.0.0.1", a.port), Handler)
    url = f"http://127.0.0.1:{a.port}/"
    print(f"Drop and Create is running at {url}  (close this window to stop it)", flush=True)
    if not a.no_browser:
        threading.Timer(0.8, lambda: webbrowser.open(url)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
