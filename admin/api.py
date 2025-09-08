#!/usr/bin/env python3
import json
import sqlite3
import os
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

# Menentukan path database
DB_PATH = os.path.join(os.path.dirname(__file__), "users.db")

def get_users():
    """Mengambil semua pengguna dari database"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, username, password, notes FROM users")
    users = cursor.fetchall()
    conn.close()
    return [{"id": u[0], "username": u[1], "password": u[2], "notes": u[3]} for u in users]

def add_user(username, password, notes):
    """Menambahkan pengguna baru ke database"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO users (username, password, notes) VALUES (?, ?, ?)", 
                      (username, password, notes))
        conn.commit()
        success = True
        message = "User added successfully"
    except sqlite3.IntegrityError:
        success = False
        message = "Username already exists"
    except Exception as e:
        success = False
        message = str(e)
    finally:
        conn.close()
    return {"success": success, "message": message}

def delete_user(user_id):
    """Menghapus pengguna dari database"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
        conn.commit()
        success = True
        message = "User deleted successfully"
    except Exception as e:
        success = False
        message = str(e)
    finally:
        conn.close()
    return {"success": success, "message": message}

class APIHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/api/users":
            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.end_headers()
            users = get_users()
            self.wfile.write(json.dumps(users).encode())
        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"Not Found")

    def do_POST(self):
        if self.path == "/api/users":
            content_length = int(self.headers["Content-Length"])
            post_data = self.rfile.read(content_length)
            data = json.loads(post_data.decode())
            
            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.end_headers()
            
            result = add_user(data.get("username"), data.get("password"), data.get("notes", ""))
            self.wfile.write(json.dumps(result).encode())
        elif self.path == "/api/users/delete":
            content_length = int(self.headers["Content-Length"])
            post_data = self.rfile.read(content_length)
            data = json.loads(post_data.decode())
            
            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.end_headers()
            
            result = delete_user(data.get("id"))
            self.wfile.write(json.dumps(result).encode())
        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"Not Found")

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

if __name__ == "__main__":
    if len(sys.argv) > 1:
        port = int(sys.argv[1])
    else:
        port = 8001
        
    server = HTTPServer(("localhost", port), APIHandler)
    print(f"Starting API server on port {port}...")
    print(f"API server running on http://localhost:{port}")
    print("Press Ctrl+C to stop the server")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down API server...")
        server.shutdown()
