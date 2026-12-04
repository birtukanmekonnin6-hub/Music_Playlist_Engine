from song import Song
from node import Node
class DoublyLinkedPlaylist:
  def __init__(self):
     self.head=None
     self.tail=None
     self.current=None
  def add_song(self,song_id,title,artist,album,duration):
      new_song=Song(song_id,title,artist,album,duration)
      new_node=Node(new_song)
      current=self.head
      while current is not None:
        if current.data.song_id==new_node.data.song_id:
          raise ValueError("song is already exist")
        current =current.next
      
      if self.head is None:
        self.head= new_node
        self.tail=new_node
        self.current=new_node
      else:
        self.tail.next=new_node
        new_node.prev=self.tail
        self.tail=new_node
  def insert_song(self,position,song_id,title,artist,album,duration):
      new_song=Song(song_id,title,artist,album,duration)
      new_node=Node(new_song)
      if position <0 :
        raise IndexError("invalid position")
      current=self.head
      size=0
      while current is not None:
        if current.data.song_id==new_node.data.song_id:
          raise ValueError("song is already exist")
        size +=1
        current=current.next
      if position > size:
         raise IndexError("position is out of range")
      if position==0:
        if self.head  is  None:
            self.head=new_node
            self.tail=new_node
            self.current=new_node
            return
        else:
          new_node.next=self.head
          self.head.prev=new_node
          self.head=new_node
          return
      current=self.head
      for i in range(position-1):
        current=current.next

      nextone=current.next
      current.next=new_node
      new_node.prev=current
      new_node.next=nextone
      if nextone is not None:
        nextone.prev=new_node
      else:
        self.tail=new_node

  
  def remove_song(self, song_id):
    if self.head is None:
        return None

    current = self.head
    previous = None

    while current is not None:
        if current.data.song_id == song_id:
            next_song = current.next

            if self.current == current:
                if next_song is not None:
                    self.current = next_song
                else:
                    self.current = previous

            if previous is None:
                self.head = current.next
            else:
                previous.next = current.next

            if next_song is not None:
                next_song.prev = previous

            if current == self.tail:
                self.tail = previous

            if self.head is None:
                self.head = None
                self.tail = None
                self.current = None

            return current.data

        previous = current
        current = current.next

    return None

  def search_song(self, title):
    result = []
    current = self.head

    while current is not None:
        if current.data.title.lower() == title.lower():
            result.append(current.data)

        current = current.next

    return result
  def current_song(self):
     if self.current is None:
       return None
     else:
       return self.current.data
  def next_song(self):
    if self.current is None:
      return None
    if self.current.next is  not None:
      self.current=self.current.next
    else:
        print("You have reached the end of the playlist.")

    return self.current.data
  def previous_song(self):
   if self.current is None:
      return None
   if self.current.prev is  not None:
      self.current=self.current.prev
   else:
        print("You have reached the beginning of the playlist.")
   return self.current.data
  def display_playlist(self):
    if self.head is None:
      return None
    current=self.head
    while current is not None:
      print("Song ID:", current.data.song_id, end=",")
      print("Title:", current.data.title, end=",")
      print("Artist:", current.data.artist, end=",")
      print("Album:", current.data.album, end=",")
      print("Duration:", current.data.duration, "seconds")
      print("--------------------")
      current=current.next
  def total_duration(self):
    if self.head is None:
      return 0
    current=self.head
    total=0
    while current is not None:
      total += current.data.duration
      current=current.next
    return total
  def reverse_playlist(self):
    if self.head is None:
        return

    current = self.head

    while current is not None:
        next_node = current.next

        current.next = current.prev
        current.prev = next_node

        current = next_node

    self.head, self.tail = self.tail, self.head