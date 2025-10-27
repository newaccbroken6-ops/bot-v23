import os
import json
from http.server import HTTPServer, BaseHTTPRequestHandler

class BotHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            response = {
                'message': 'Free Fire Bot is running!',
                'status': 'online',
                'application': 'linux',
                'note': 'This is a Python-based Free Fire bot deployed on Render'
            }
            
            self.wfile.write(json.dumps(response).encode())
            
        elif self.path == '/health':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            response = {
                'status': 'healthy',
                'application': 'linux'
            }
            
            self.wfile.write(json.dumps(response).encode())
            
        elif self.path == '/info':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            response = {
                'application': 'linux',
                'description': 'Free Fire Bot',
                'version': '1.0.0',
                'platform': 'Render'
            }
            
            self.wfile.write(json.dumps(response).encode())
            
        else:
            self.send_response(404)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            
            response = {
                'error': 'Not found'
            }
            
            self.wfile.write(json.dumps(response).encode())

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    server = HTTPServer(('', port), BotHandler)
    print(f"Server running on port {port}")
    server.serve_forever()