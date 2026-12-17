"""Simple HTTP server for DevOps Lab 11."""

import http.server
import socketserver

PORT = 8000

class TestMe:
    """Class for unit testing."""

    def take_five(self):
        """Return five."""
        return 5

    def port(self):
        """Return server port."""
        return PORT

if __name__ == "__main__":
    Handler = http.server.SimpleHTTPRequestHandler
    with socketserver.TCPServer(("", PORT), Handler) as http:
        print("Serving at port", PORT)
        http.serve_forever()
