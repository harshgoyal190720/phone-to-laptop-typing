import random
import time

import pyautogui
import requests

# Replace this with your public Flask server URL after deployment.
SERVER_URL = "https://your-server-url.onrender.com/get"
POLL_INTERVAL = 2.5


def type_like_human(text):
    for char in text:
        pyautogui.write(char)
        time.sleep(random.uniform(0.05, 0.15))


def main():
    print("Polling server for new text...")
    print("Click into the app where you want the text typed.")
    print("Press Ctrl+C here to stop.")

    while True:
        try:
            response = requests.get(SERVER_URL, timeout=10)
            response.raise_for_status()
            data = response.json()
            text = data.get("text", "")

            if text:
                print(f"Typing {len(text)} characters...")
                type_like_human(text)

        except Exception as error:
            print(f"Polling error: {error}")

        time.sleep(POLL_INTERVAL)


if __name__ == "__main__":
    main()
