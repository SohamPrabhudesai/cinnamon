#!/usr/bin/env python3

import threading
import time
import socket
from flask import Flask, request
import pyperclip

class CinnamonServer:
    def __init__(self):
        self.clipboard_data = ""
        self.last_clipboard = ""
        self.app = Flask(__name__)
        self.setup_routes()
        
    def setup_routes(self):
        @self.app.route('/clipboard', methods=['GET'])
        def get_clipboard():
            return self.clipboard_data
            
        @self.app.route('/clipboard', methods=['POST'])
        def set_clipboard():
            data = request.get_data(as_text=True)
            self.clipboard_data = data
            self.last_clipboard = data
            
            try:
                pyperclip.copy(data)
                print(f"Received from mobile: {data[:50]}...")
            except Exception as e:
                print(f"Failed to copy to clipboard: {e}")
                
            return "OK"
    
    def monitor_clipboard(self):
        """Monitor local clipboard changes"""
        while True:
            try:
                current = pyperclip.paste()
                if current and current != self.last_clipboard:
                    self.last_clipboard = current
                    self.clipboard_data = current
                    print(f"Clipboard changed: {current[:50]}...")
            except Exception as e:
                print(f"Clipboard error: {e}")
            time.sleep(1)
    
    def get_local_ip(self):
        """Get local IP address"""
        try:
            # Connect to a remote address to determine local IP
            with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
                s.connect(("8.8.8.8", 80))
                return s.getsockname()[0]
        except:
            return "localhost"
    
    def start(self):
        local_ip = self.get_local_ip()
        print("Cinnamon Clipboard Server")
        print(f"Server IP: {local_ip}")
        print(f"Running on: http://{local_ip}:8080")
        print("\nOn mobile, run: python mobile_client.py")
        print(f"Enter this IP when prompted: {local_ip}")
        print("\nPress Ctrl+C to stop")
        print("-" * 40)
        
        # Start clipboard monitoring
        threading.Thread(target=self.monitor_clipboard, daemon=True).start()
        
        # Start Flask server
        self.app.run(host='0.0.0.0', port=8080, debug=False)

if __name__ == '__main__':
    server = CinnamonServer()
    try:
        server.start()
    except KeyboardInterrupt:
        print("\nServer stopped")