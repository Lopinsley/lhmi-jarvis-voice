import http.server
import json
import os

class DynamicJarvisHandler(http.server.BaseHTTPRequestHandler):
    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        user_msg = json.loads(post_data).get('message', '')
        
        # Logique de réponse basique (Junior/Jarvis)
        reply = "Je suis opérationnel, Monsieur. Comment puis-je vous aider ?"
        
        if 'junior' in user_msg.lower():
            reply = "Junior est votre assistant polyvalent. Je collabore avec lui pour gérer LHMI."

        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps({'reply': reply}).encode())

if __name__ == '__main__':
    port = 8080
    print(f"Pont Jarvis actif sur le port {port}...")
    server = http.server.HTTPServer(('0.0.0.0', port), DynamicJarvisHandler)
    server.serve_forever()
