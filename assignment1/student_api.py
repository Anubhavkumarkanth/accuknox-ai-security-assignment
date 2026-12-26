from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

SCORE_FILE = Path(__file__).with_name("sample_scores.json")
SCORE_PORT = 8000


class ScoreHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/students":
            score_data = SCORE_FILE.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(score_data)))
            self.end_headers()
            self.wfile.write(score_data)
        else:
            self.send_error(404)


if __name__ == "__main__":
    print(f"Serving http://127.0.0.1:{SCORE_PORT}/students (Ctrl+C to stop)")
    try:
        score_server = HTTPServer(("127.0.0.1", SCORE_PORT), ScoreHandler)
        score_server.serve_forever()
    except KeyboardInterrupt:
        pass
