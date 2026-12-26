"""InferHub Profit Calculator — local server.
Jalanin:  python serve.py   (atau double-click start.bat)
Buka http://127.0.0.1:8790
"""
import http.server, socketserver, threading, webbrowser, os, sys, socket

PORT = 8790
ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)


def lan_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return None


class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, *a):
        pass


def main():
    global PORT
    if len(sys.argv) > 1 and sys.argv[1].isdigit():
        PORT = int(sys.argv[1])
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.ThreadingTCPServer(("0.0.0.0", PORT), Handler) as httpd:
        url = f"http://127.0.0.1:{PORT}/"
        ip = lan_ip()
        print(f"Kalkulator Profit InferHub jalan di {url}")
        if ip:
            print(f"Dari HP (Wi-Fi sama): http://{ip}:{PORT}/")
        print("Ctrl+C untuk stop.")
        if os.environ.get("NO_OPEN") != "1":
            threading.Timer(0.6, lambda: webbrowser.open(url)).start()
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nstop.")


if __name__ == "__main__":
    main()
