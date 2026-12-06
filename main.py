# Lumen Christi S. Cato

from Rivera import Song
from Valera import Playlist

playlist = Playlist()
action = "none"

while action.lower() != "exit":
    action = input("\nWhat do you want to do? (add, get, get all, remove, count, or exit) ")
    
    if action.lower() == "add":
        title = input("What is the title? ")
        artist = input("Who is the artist? ")
        album = input("What is the album? ")
        duration = input("How long is it? (in minutes) ")
        genre = input("What is its genre? ")
        song = Song(title, artist, album, duration, genre)
        playlist.add(song)
        print("Song added")
        print(f"You now have {playlist.count()} song/s in your playlist.")
        
    elif action.lower() == "get":
        title = input("What is the title of the song you want to get? ")
        song = playlist.getByTitle(title)
        if song:
            print(f"Title: {song.title}")
            print(f"Artist: {song.artist}")
            print(f"Album: {song.album}")
            print(f"Duration: {song.duration}")
            print(f"Genre: {song.genre}")
        else:
            print("Song not included in playlist")

    elif action.lower() == "get all":
        if playlist.count() == 0:
            print("There is nothing inside your playlist.")
        else:
            for song in playlist.getAll():
                print(song)

    elif action.lower() == "remove":
        title = input("What is the title of the song you want to remove? ")
        if playlist.removeByTitle(title):
            print(f"{title} is removed from your playlist.")
            print(f"You now have {playlist.count()} song/s in your playlist.")
        else:
            print("Song not included in playlist")
        
    elif action.lower() == "count":
        print("Songs in playlist:", playlist.count())

    elif action.lower() == "exit":
        print("Exited")
        break
        
    else:
        print("Please enter a valid action.")