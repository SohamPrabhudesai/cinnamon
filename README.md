# Cinnamon

Universal clipboard synchronization between laptop and mobile devices over local network.

## Features

- Real-time clipboard sync between devices
- Works on any local network (WiFi, hotspot)
- Lightweight Python implementation
- Cross-platform support (Windows, macOS, Linux, Android)
- No external dependencies beyond Python packages

## Requirements

### Laptop (Server)
- Python 3.6+
- `pip install flask pyperclip`

### Mobile (Android)
- Termux app from F-Droid or Play Store
- Termux:API app (for clipboard access)
- Python and packages: `pkg install python && pip install requests`

## Quick Start

### 1. Setup Laptop Server

```bash
git clone https://github.com/SohamPrabhudesai/cinnamon.git
cd cinnamon
pip install flask pyperclip
python server.py
```

The server will display its IP address. Note this IP for mobile setup.

### 2. Setup Mobile Client

Install Termux and Termux:API, then:

```bash
pkg update && pkg install python termux-api
pip install requests
curl -O https://raw.githubusercontent.com/SohamPrabhudesai/cinnamon/main/client.py
python client.py
```

Enter the server IP when prompted.

### 3. Usage

- Copy text on laptop → appears on mobile clipboard
- Copy text on mobile → appears on laptop clipboard
- Keep Termux in foreground or use split-screen for best mobile performance

## Network Setup

Both devices must be on the same network:

- **Same WiFi**: Connect both to same router
- **Laptop Hotspot**: Enable laptop hotspot, connect mobile
- **Mobile Hotspot**: Enable mobile hotspot, connect laptop

## Troubleshooting

### Mobile clipboard not working
```bash
termux-setup-storage
pkg install termux-api
```
Ensure Termux:API app is installed and has clipboard permissions.

### Connection issues
- Verify both devices on same network
- Check firewall settings on laptop
- Try different IP if auto-detection fails

### Background sync on mobile
Android restricts background clipboard access. Solutions:
- Keep Termux visible in split-screen
- Use `termux-wake-lock` before running client
- Switch to Termux after copying to trigger sync

## Security Notice

This tool is designed for personal use on trusted local networks. It does not include encryption or authentication. Do not use on public or untrusted networks.

## License

MIT License - see LICENSE file for details.

## Contributing

Pull requests welcome. Please ensure code follows existing style and includes appropriate tests.
