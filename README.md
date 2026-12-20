# PenBridge

PenBridge lets you draw on a browser page with your tablet's stylus. The strokes appear on the tablet and in a pygame window on your PC.

## Getting started

1. Find your PC's IPv4 address with `ipconfig` and put it in `Client/JS/app.js` as `ws://YOUR_IP:8765`.
2. Start the drawing server. In a terminal, from the `server` folder:
3. Serve the web page. In a second terminal, from the `Client` folder:
4. On the tablet, open `http://YOUR_IP:8000/PenBridge.html`. Once the status shows "Connected," start drawing.

## Requirements

- Python 3.12 (pygame does not install on newer versions yet)
- `pip install -r server/requirements.txt`