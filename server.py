import http.server, socketserver, webbrowser, os, threading
os.chdir(os.path.dirname(os.path.abspath(__file__)))
PORT = 8000
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
with socketserver.TCPServer(("", PORT), H) as s:
    url = f"http://localhost:{PORT}/"
    print("MARCIAL activo en", url, "(cierra esta ventana para detenerlo)")
    threading.Timer(1, lambda: webbrowser.open(url)).start()
    s.serve_forever()
