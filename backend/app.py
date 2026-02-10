from http.server import HTTPServer, BaseHTTPRequestHandler
import signal
import sys

class Handler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        sys.stdout.write(f"{self.address_string()} - [{self.log_date_time_string()}] {format % args}\n")

    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            self.wfile.write(b"Hello from Effective Mobile!")
        elif self.path == '/health':
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            self.wfile.write(b"OK")
        else:
            self.send_response(404)
            self.end_headers()

server = None

def shutdown_handler(signum, frame):
    print("\nShutting down gracefully...")
    if server:
        server.shutdown()
    sys.exit(0)

if __name__ == "__main__":
    signal.signal(signal.SIGTERM, shutdown_handler)
    signal.signal(signal.SIGINT, shutdown_handler)
    
    server = HTTPServer(("0.0.0.0", 8080), Handler)
    print("Starting server on port 8080...")
    server.serve_forever()
