# Helping method API

from http.server import BaseHTTPRequestHandler, HTTPServer
import json

students = [
    {"name" : "Arshad Ali","marks": 89},
    {"name": "Ali" , "marks": 78}
]

class MyHandler(BaseHTTPRequestHandler):

    def send_json(self, status, data):
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

    def send_text(self, status, message):
        self.send_response(status)
        self.send_header('Content-Type', 'text/plain')
        self.end_headers()
        self.wfile.write(message.encode())

    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        body = self.rfile.read(content_length)
        data = json.loads(body.decode()) 

        if 'name' not in data or 'marks' not in data:
            self.send_json(400, {"error": "Invalid Data"})
            return

        if data['marks'] < 0 or data['marks'] > 100:
            self.send_json(400, {"error": "Invalid Marks"})
            return
        
        students.append(data)
        self.send_json(201, data)

    def do_PUT(self):
        index = self.get_student_index()
        content_length = int(self.headers['Content-Length'])
        body = self.rfile.read(content_length)
        data = json.loads(body.decode())

        try:
            students[index] = data             
            self.send_json(200, students[index])
        except IndexError:
            self.send_json(404, {"error": "Invalid Student"})


    def do_PATCH(self):
        index = self.get_student_index()
        content_length = int(self.headers['Content-Length'])
        body = self.rfile.read(content_length)
        data = json.loads(body.decode())

        try:
            students[index].update(data)         # which dict method merges keys in?
            self.send_json(200, students[index])
        except IndexError:
            self.send_json(404, {"error": "Invalid Number"})

    def do_GET(self):
        if self.path == '/':
            self.send_json(200, {"message": "Welcome to my API"})
        elif self.path == '/hello':
            self.send_json(200, {"message" : "heyy, This Velle town owner ground"})
        elif self.path == '/students':
            self.send_json(200, students)
        else:
            self.send_json(404, {"message" : "Not Found velle town, Enter correct point"})

    def do_DELETE(self):
        index = self.get_student_index()

        try:
            removed = students.pop(index)     # which list method removes and returns?
            self.send_json(200, {"message": "Deleted", "student": removed})
        except IndexError:
            self.send_json(404, {"error": "Invalid Index"})

    def get_student_index(self):
        parts = self.path.split('/')
        return int(parts[-1])  
     
server = HTTPServer(('localhgit branch -M mainost', 8000), MyHandler)
server.serve_forever()