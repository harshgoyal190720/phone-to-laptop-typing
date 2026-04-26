# Phone to Laptop Cloud Typing

This is a simple cloud-based system that lets you send text from your phone to a server, and then have your laptop fetch that text and type it automatically.

## Files

- `server.py` - Flask server with `/send` and `/get`
- `client.py` - Laptop polling client using `requests` and `pyautogui`
- `index.html` - Simple phone page with textarea and send button
- `requirements.txt` - Python dependencies for server deployment
- `Procfile` - Start command for Render or Railway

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

## Deploy on Render

1. Push this project to GitHub
2. In Render, click **New +** then **Web Service**
3. Connect your GitHub repo
4. Use these settings:

- Environment: `Python`
- Build Command: `pip install -r requirements.txt`
- Start Command: `gunicorn server:app`

5. Deploy the service
6. Copy the public URL, for example:

```text
https://phone-to-laptop-typing.onrender.com
```

7. Replace the placeholder URLs in:

- `client.py`
- `index.html`

Example:

- In `client.py`, change `SERVER_URL` to:

```python
SERVER_URL = "https://phone-to-laptop-typing.onrender.com/get"
```

- In `index.html`, change `SERVER_URL` to:

```javascript
const SERVER_URL = "https://phone-to-laptop-typing.onrender.com/send";
```

8. Commit and push the updated URLs

## Deploy on Railway

1. Create a new project from your GitHub repo
2. Railway will detect Python automatically
3. Use this start command if needed:

```bash
gunicorn server:app
```

4. After deploy, copy the public URL
5. Replace the placeholder URLs in `client.py` and `index.html`

## Notes

- This project stores only the latest text in memory
- If the server restarts, the text is lost
- The laptop types into the currently focused window
