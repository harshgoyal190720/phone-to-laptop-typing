# Phone to Laptop Cloud Typing

This is a simple cloud-based system that lets you send text from your phone to a server, and then have your laptop fetch that text and type it automatically.

## Files

- `server.py` - Flask server with `/send` and `/get`
- `client.py` - Laptop polling client using `requests` and `pyautogui`
- `index.html` - Simple phone page with textarea and send button
- `requirements.txt` - Python dependencies for server deployment

## How it works

1. Your phone sends text to the Flask server with `POST /send`
2. Your laptop polls the server every few seconds with `GET /get`
3. If text exists, the laptop types it automatically
4. After the server returns the text once, it clears it

## Run locally

Install server dependencies:

```bash
pip install -r requirements.txt
```

Run the Flask server:

```bash
python server.py
```

Install laptop client dependencies:

```bash
pip install requests pyautogui
```

Run the laptop client:

```bash
python client.py
```

Open `index.html` in your phone browser, or open the deployed server root URL after deployment.

## Deploy

Use Render or Railway:

- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn server:app`

After deployment, replace the placeholder server URLs in:

- `client.py`
- `index.html`

## Notes

- This project stores only the latest text in memory
- If the server restarts, the text is lost
- The laptop types into the currently focused window
