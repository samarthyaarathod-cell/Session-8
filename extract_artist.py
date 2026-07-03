def extract_artist(song_title):
    dash_index = song_title.index("-")
    artist = song_title[dash_index + 1:].strip()
    return artist

# Example
print(extract_artist("Shape of You - Ed Sheeran"))