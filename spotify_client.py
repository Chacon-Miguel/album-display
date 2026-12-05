# import requests

# # GET request

# """
# curl --request GET \
#   --url https://api.spotify.com/v1/me/player/currently-playing \
#   --header 'Authorization: Bearer 1POdFZRZbvb...qqillRxMr2z'
# """

# currentlyPlayingLink = "https://api.spotify.com/v1/me/player/currently-playing"
# clientSecret = "3514883fe87343339ceb075305005ae1"

# def getAuthorization():
#     authURL = "https://accounts.spotify.com/authorize"


# def getCurrentlyPlayingTrack():
#     headers = {
#         "Authorization": f"Bearer {clientSecret}",
#     }
#     response = requests.get(currentlyPlayingLink, headers=headers)
#     print(response.json())


# getCurrentlyPlayingTrack()


import os

import spotipy
from dotenv import load_dotenv
from spotipy.oauth2 import SpotifyOAuth

load_dotenv()

SCOPE = "user-read-currently-playing"

auth_manager = SpotifyOAuth(
    client_id=os.environ["SPOTIFY_CLIENT_ID"],
    client_secret=os.environ["SPOTIFY_CLIENT_SECRET"],
    redirect_uri=os.environ["SPOTIFY_REDIRECT_URI"],
    scope=SCOPE,
    cache_path=".spotify_cache",
)

spotify = spotipy.Spotify(auth_manager=auth_manager)


def get_current_track():
    """Return the currently playing track's details, or None."""
    playback = spotify.current_user_playing_track()

    if not playback or not playback.get("item"):
        return None

    track = playback["item"]
    images = track["album"].get("images", [])

    return {
        "title": track["name"],
        "artists": [artist["name"] for artist in track["artists"]],
        "album": track["album"]["name"],
        "artwork_url": images[0]["url"] if images else None,
        "is_playing": playback["is_playing"],
        "progress_ms": playback.get("progress_ms"),
        "duration_ms": track["duration_ms"],
    }


if __name__ == "__main__":
    track = get_current_track()

    if track is None:
        print("No currently playing track found.")
    else:
        print("Title:", track["title"])
        print("Artist:", ", ".join(track["artists"]))
        print("Album:", track["album"])
        print("Artwork:", track["artwork_url"])
        print("Playing:", track["is_playing"])
