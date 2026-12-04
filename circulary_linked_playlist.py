from song import Song
from node import Node
class CircularSinglyLinkedPlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
    def add_song(self, song_id, title, artist, album, duration):
        new_song = Song(song_id, title, artist, album, duration)
        new_node = Node(new_song)

        current = self.head

        while current is not None:
            if current.data.song_id == song_id:
                raise ValueError("Song already exists")

            current = current.next

            if current == self.head:
                break

        if self.head is None:
            self.head = new_node
            self.tail = new_node
            self.current = new_node
            new_node.next = new_node

        else:
            self.tail.next = new_node
            new_node.next = self.head
            self.tail = new_node
    def insert_song(self, position, song_id, title, artist, album, duration):
        if not isinstance(position, int) or isinstance(position, bool) or position < 0:
            raise IndexError("Invalid position")

        new_song = Song(song_id, title, artist, album, duration)
        new_node = Node(new_song)

        current = self.head
        size = 0

        while current is not None:
            if current.data.song_id == song_id:
                raise ValueError("Song already exists")

            size += 1
            current = current.next

            if current == self.head:
                break

        if position > size:
            raise IndexError("Position is out of range")

        if position == 0:
            if self.head is None:
                self.head = new_node
                self.tail = new_node
                self.current = new_node
                new_node.next = new_node
            else:
                new_node.next = self.head
                self.head = new_node
                self.tail.next = self.head

            return

        current = self.head

        for i in range(position - 1):
            current = current.next

        new_node.next = current.next
        current.next = new_node

        if current == self.tail:
            self.tail = new_node
            self.tail.next = self.head
    def remove_song(self, song_id):
        if self.head is None:
            return None

        current = self.head
        previous = self.tail

        while True:
            if current.data.song_id == song_id:
                next_song = current.next

                if self.current == current:
                    self.current = next_song if next_song != current else None

                if current == self.head and current == self.tail:
                    self.head = None
                    self.tail = None
                    self.current = None

                else:
                    previous.next = current.next

                    if current == self.head:
                        self.head = current.next

                    if current == self.tail:
                        self.tail = previous

                    self.tail.next = self.head

                return current.data

            previous = current
            current = current.next

            if current == self.head:
                break

        return None
    def search_song(self, title):
        result = []

        if self.head is None:
            return result

        current = self.head

        while True:
            if current.data.title.lower() == title.lower():
                result.append(current.data)

            current = current.next

            if current == self.head:
                break

        return result
    def current_song(self):
        if self.current is None:
            return None

        return self.current.data
    def next_song(self):
        if self.current is None:
            return None

        self.current = self.current.next

        return self.current.data
    def display_playlist(self):
        if self.head is None:
            print("The playlist is empty.")
            return

        current = self.head

        while True:
            print("Song ID:", current.data.song_id, end=",")
            print("Title:", current.data.title, end=",")
            print("Artist:", current.data.artist, end=",")
            print("Album:", current.data.album, end=",")
            print("Duration:", current.data.duration, "seconds")
            print("--------------------")

            current = current.next

            if current == self.head:
                break
    def total_duration(self):
        if self.head is None:
            return 0

        total = 0
        current = self.head

        while True:
            total += current.data.duration
            current = current.next

            if current == self.head:
                break

        return total
    def reverse_playlist(self):
        if self.head is None or self.head == self.tail:
            return

        previous = self.tail
        current = self.head

        while current != self.tail:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node

        current.next = previous

        self.tail = self.head
        self.head = current