#!/usr/bin/env python3

import time
import requests
import subprocess
import sys


class MobileClipboardClient:
    def __init__(self, server_ip=None):
        if server_ip is None:
            print("Cinnamon Mobile Client")
            print("Enter the server IP shown on your laptop:")
            server_ip = input("Server IP: ").strip()
        self.server_ip = server_ip
        self.server_url = f"http://{server_ip}:8080/clipboard"
        self.last_clipboard = ""

    def get_clipboard(self):
        try:
            result = subprocess.run(
                ["termux-clipboard-get"], capture_output=True, text=True, timeout=5
            )
            return result.stdout if result.returncode == 0 else ""
        except:
            return ""

    def set_clipboard(self, text):
        try:
            # Method 1: termux-clipboard-set
            result = subprocess.run(
                ["termux-clipboard-set"],
                input=text,
                text=True,
                timeout=5,
                capture_output=True,
            )
            if result.returncode == 0:
                return True

            # Method 2: echo to termux-clipboard-set
            result = subprocess.run(
                f'echo "{text}" | termux-clipboard-set',
                shell=True,
                timeout=5,
                capture_output=True,
            )
            return result.returncode == 0

        except Exception as e:
            print(f"Clipboard set error: {e}")
            return False

    def sync_clipboard(self):
        try:
            # Get from server
            print(f"Checking server at {self.server_url}...")
            response = requests.get(self.server_url, timeout=3)
            server_content = response.text
            print(f"Server response: '{server_content[:30]}...'")

            # Update local if different
            if server_content != self.last_clipboard and server_content.strip():
                print(f"Updating clipboard: '{server_content[:30]}...'")
                if self.set_clipboard(server_content):
                    self.last_clipboard = server_content
                    print(f"Synced: {server_content[:50]}...")
                else:
                    print("Failed to set clipboard")
            else:
                print("No update needed (same content)")

            # Send local changes to server
            local_content = self.get_clipboard()
            print(f"Local clipboard: '{local_content[:30]}...'")
            print(f"Last clipboard: '{self.last_clipboard[:30]}...'")
            print(f"Are they different? {local_content != self.last_clipboard}")

            if local_content != self.last_clipboard and local_content.strip():
                print(f"Sending to server: '{local_content[:30]}...'")
                requests.post(self.server_url, data=local_content, timeout=3)
                self.last_clipboard = local_content
                print(f"Sent: {local_content[:50]}...")
            elif not local_content.strip():
                print("Local clipboard is empty, not sending")
            else:
                print("Local clipboard same as last, not sending")

        except requests.exceptions.RequestException as e:
            print(f"Connection failed: {e}")
        except Exception as e:
            print(f"Error: {e}")

    def run(self):
        print("Cinnamon Mobile Client")
        print(f"Connecting to {self.server_ip}:8080")
        print("Clipboard sync active - press Ctrl+C to stop")
        print(
            "IMPORTANT: Keep Termux in foreground or use split screen for background clipboard access"
        )

        # Test connection first
        try:
            test_response = requests.get(self.server_url, timeout=5)
            print(f"Connected! Server has: '{test_response.text[:30]}...'")
            # Initialize with current local clipboard
            self.last_clipboard = self.get_clipboard()
            print(f"Starting with local: '{self.last_clipboard[:30]}...'")
        except Exception as e:
            print(f"Cannot connect to server: {e}")
            print(f"Make sure laptop server is running and try different IP")
            return

        while True:
            self.sync_clipboard()
            time.sleep(2)


if __name__ == "__main__":
    server_ip = sys.argv[1] if len(sys.argv) > 1 else None
    client = MobileClipboardClient(server_ip)

    try:
        client.run()
    except KeyboardInterrupt:
        print("\nCinnamon stopped")
