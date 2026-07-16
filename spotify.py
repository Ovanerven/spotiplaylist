import spotipy
from spotipy.oauth2 import SpotifyOAuth
from dotenv import load_dotenv
import os
import requests
import re
from bs4 import BeautifulSoup


load_dotenv()

scope = "user-library-read"

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=os.getenv("SPOTIFY_CLIENT_ID"),
    client_secret=os.getenv("SPOTIFY_CLIENT_SECRET"),
    redirect_uri=os.getenv("SPOTIFY_REDIRECT_URI"),
    scope=scope
),
retries=3)

def get_preview_mp3(track,filename):
    id = track['id']
    track_url = 'https://open.spotify.com/track/' + id
    r = requests.get(track_url, headers={'User-Agent': 'Mozilla/5.0'})
    soup = BeautifulSoup(r.text, 'html.parser')
    tag = soup.find("meta", property="og:audio")['content']
    if not tag: 
        return None
    preview_url = tag
    
    # print(preview_url)
    r = requests.get(preview_url, headers={'User-Agent': 'Mozilla/5.0'})
    with open(filename + '.mp3', 'wb') as f:
        f.write(r.content)
    # return preview_url

results = sp.current_user_saved_tracks(limit = 50)

for idx, item in enumerate(results['items']):
    track = item['track']
    filename =  track['name'] + '_' + track['artists'][0]['name'].strip() +'.mp3'
    if not os.path.isfile(filename):
        get_preview_mp3(track, filename)