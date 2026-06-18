import base64
import json
from time import sleep
from requests import post
from requests import get

import sys
import paho.mqtt.client as paho
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from io             import BytesIO
from PIL            import Image

SLEEP_TIME = 2

if len(sys.argv) < 3 or len(sys.argv) > 4:
    print ("usage: main.py <client_id> <client_secret> [update-time (in seconds)]")
    sys.exit(1)

if len(sys.argv) == 4:
    SLEEP_TIME = int(sys.argv[3])

CLIENT_ID = sys.argv[1]
CLIENT_SECRET = sys.argv[2]
currently_playing_url = "https://api.spotify.com/v2/me/player/currently-playing"

def get_authorization_code():
    url = "https://accounts.spotify.com/authorize"
    headers = {
        "client_id" : CLIENT_ID,
        "response-type" : "code",
        "redirect_uri" : "https://open.spotify.com/collection/playlists",
        "scope" : "user-read-currently-playing",
    }
    auth_code = get(url, headers=headers)
    return auth_code

def get_token(auth_code):
    print (auth_code)
    auth_string = CLIENT_ID + ":" + CLIENT_SECRET
    auth_bytes  = auth_string.encode("utf-8")
    auth_base64 = str(base64.b64encode(auth_bytes), "utf-8")

    auth_header = base64.urlsafe_b64encode((CLIENT_ID + ":" + CLIENT_SECRET).encode())
    
    url = "https://accounts.spotify.com/api/token"
    headers = {
        "Authorization" : "Basic %s" % auth_header.decode('ascii') ,
        "Content-Type"  : "application/x-www-form-urlencoded"
    }
    data = {
        "grant_type" : "authorization_code",
        "code" : auth_code,
        "redirect_uri" : "https://open.spotify.com/collection/playlists",
        "client_id" : CLIENT_ID,
        "client_secret" : CLIENT_SECRET,
    }
    result = post(url, headers=headers, data=data)
    json_result = json.loads(result.content)
 
    #token = json_result["access_token"]
    token = ""
    return token

def get_auth_header(token):
    return {"Authorization" : "Bearer " + token}

def printImage(image,heigth, width,threshold):
    for y in range(0,heigth):
        line = ""
        for x in range(0, width):
            idx = (y * width + x) 

            r = image[idx]
            g = image[idx + 1]
            b = image[idx + 2]

            gray = (r * 30 + g * 59 + b * 11) / 100
            if (gray > threshold):
                line = line + "*"
            else:
                line = line + " "
        print(line)


def main():

    client = paho.Client(client_id=CLIENT_ID, userdata=None, protocol=paho.MQTTv5)
    client.connect("broker.hivemq.com", 1883)
    print("Client Connected")
    sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id=CLIENT_ID, client_secret=CLIENT_SECRET, redirect_uri="https://127.0.0.1/",scope="user-read-currently-playing"))

    # bucle que envia por mqtt los datos a los receptores
    while True:

        currentTrack = sp.currently_playing()

        imageData = currentTrack["item"]["album"]["images"][2]["url"]

        response = get(imageData)
        img = Image.open(BytesIO(response.content))
        img = img.convert("L")

        binary_img = img.point(lambda p: 255 if p > 128 else 0)
        binary_data = binary_img.tobytes()


        # Codigo para comprobar que la imagen esta bien almacenada 
        o = 0
        line = ""
        for i in range(0,len(binary_data)):
            o = o+1
            if binary_data[i] == 0:
                line = line + '  '
            else:
                line = line + '**'
            if o == 64:
                o = 0
                print(line)
                line = ""

        print(len(binary_data))
        client.publish("esp32/cover", payload=binary_data)
        sleep(SLEEP_TIME);

if __name__ == '__main__':
    main()
