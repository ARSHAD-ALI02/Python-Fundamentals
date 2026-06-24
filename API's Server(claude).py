# Understanding API and write script

from http.server import BaseHTTPRequestHandler, HTTPServer
import json

students = [
    {"name": "Ali", "marks": 87},
    {"name": "Sara", "marks": 92}
]
 
class MyAPI(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == '/students':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(students).encode()) 

        else:
            self.send_response(404)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({"error": "Not Found"}).encode())

def log_message(self, format, *args):
        pass         

HTTPServer(('localhost', 8080), MyAPI).serve_forever()  