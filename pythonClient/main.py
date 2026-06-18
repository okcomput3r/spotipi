import paho.mqtt.client as paho
import spotipy
import sys

from spotipy.oauth2 import SpotifyOAuth
from io             import BytesIO
from time           import sleep
from PIL            import Image
from requests       import get

SLEEP_TIME = 2

if len(sys.argv) < 3 or len(sys.argv) > 4:
    print ("usage: main.py <client_id> <client_secret> [update-time (in seconds)]")
    sys.exit(1)

if len(sys.argv) == 4:
    SLEEP_TIME = int(sys.argv[3])

CLIENT_ID = sys.argv[1]
CLIENT_SECRET = sys.argv[2]

def main():

    client = paho.Client(client_id=CLIENT_ID, userdata=None, protocol=paho.MQTTv5)
    client.connect("broker.hivemq.com", 1883)
    print("[spotipi] Client Connected")
    sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id=CLIENT_ID, client_secret=CLIENT_SECRET, redirect_uri="https://127.0.0.1/",scope="user-read-currently-playing"))
    print("[spotipi] Connection with spotify established")

    # bucle que envia por mqtt los datos a los receptores
    while True:

        currentTrack = sp.currently_playing()
        print(f"[debug] currentTrack -  '{currentTrack}'")
        if currentTrack is None:
            pass
        else:
            imageData = currentTrack["item"]["album"]["images"][2]["url"]

            response = get(imageData)
            img = Image.open(BytesIO(response.content))
            img = img.convert("L")

            binary_img = img.point(lambda p: 255 if p > 128 else 0)
            binary_data = binary_img.tobytes()

            client.publish("esp32/cover", payload=binary_data)
            print("[spotipi] updated")
        sleep(SLEEP_TIME);

if __name__ == '__main__':
    main()
