# Name: Chester Gabriel A. Rivera

class Song:
    def __init__(self, title, artist, album, duration, genre):
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration
        self.genre = genre
        
    def __str__(self):
        return f"{self.title} - {self.artist}"
