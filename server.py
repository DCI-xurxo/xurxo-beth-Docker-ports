from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-Type', 'text/plain; charset=utf-8')
        self.end_headers()
        self.wfile.write(b'Hello from web service\n')

    def log_message(self, format, *args):
        return

def run():
    server = HTTPServer(('0.0.0.0', 5000), Handler)
    print("Serving on 0.0.0.0:5000")
    server.serve_forever()

if __name__ == '__main__':
    run()