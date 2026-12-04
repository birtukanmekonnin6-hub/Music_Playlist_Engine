class Song:
  def __init__(self,song_id,title,artist,album,duration):
    self.song_id=song_id
    self.title=title
    self.artist=artist
    self.album=album
    self.duration=duration
    if isinstance(self.duration,bool) or  not isinstance(self.duration ,int) or (self.duration <=0):
      raise ValueError("invalid duration")