#!/usr/bin/env python3
"""
Simple HTTP server to serve the Minecraft-style cottage floor plan.
Run this script and open http://localhost:8000/cottage-floorplan.html in your browser.
"""

import http.server
import socketserver
import webbrowser
import os

PORT = 8000

os.chdir(os.path.dirname(os.path.abspath(__file__)) or '.')

Handler = http.server.SimpleHTTPRequestHandler

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    url = f"http://localhost:{PORT}/cottage-floorplan.html"
    print(f"🏠 Minecraft Cottage Floor Plan Server")
    print(f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print(f"Serving at: {url}")
    print(f"Press Ctrl+C to stop the server")
    print()
    
    try:
        webbrowser.open(url)
    except Exception:
        pass
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n✓ Server stopped")
