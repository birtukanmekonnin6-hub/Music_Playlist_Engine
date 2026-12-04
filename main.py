
from singly_linked_playlist import SinglyLinkedPlaylist
from doubly_linked_playlist import DoublyLinkedPlaylist
from circulary_linked_playlist import CircularSinglyLinkedPlaylist


# ==========================================
# SINGLY LINKED PLAYLIST
# ==========================================

print("\n========== SINGLY LINKED PLAYLIST ==========")

singly_playlist = SinglyLinkedPlaylist()

singly_playlist.add_song(101, "Song A", "Artist A", "Album A", 180)
singly_playlist.add_song(102, "Song B", "Artist B", "Album B", 240)
singly_playlist.add_song(103, "Song C", "Artist C", "Album C", 200)

print("\nInitial playlist:")
singly_playlist.display_playlist()

print("\nTotal duration:", singly_playlist.total_duration())

print("\nCurrent song:", singly_playlist.current_song().title)

print("\nNext song:", singly_playlist.next_song().title)

print("\nSearch result:")
for song in singly_playlist.search_song("Song B"):
    print(song.title)

print("\nRemoving Song B:")
singly_playlist.remove_song(102)
singly_playlist.display_playlist()

print("\nReversed playlist:")
singly_playlist.reverse_playlist()
singly_playlist.display_playlist()

print("\nFinal duration:", singly_playlist.total_duration())


# ==========================================
# DOUBLY LINKED PLAYLIST
# ==========================================

print("\n========== DOUBLY LINKED PLAYLIST ==========")

doubly_playlist = DoublyLinkedPlaylist()

doubly_playlist.add_song(101, "Song A", "Artist A", "Album A", 180)
doubly_playlist.add_song(102, "Song B", "Artist B", "Album B", 240)
doubly_playlist.add_song(103, "Song C", "Artist C", "Album C", 200)

print("\nInitial playlist:")
doubly_playlist.display_playlist()

print("\nTotal duration:", doubly_playlist.total_duration())

print("\nCurrent song:", doubly_playlist.current_song().title)

print("\nNext song:", doubly_playlist.next_song().title)

print("\nPrevious song:", doubly_playlist.previous_song().title)

print("\nSearch result:")
for song in doubly_playlist.search_song("Song B"):
    print(song.title)

print("\nRemoving Song B:")
doubly_playlist.remove_song(102)
doubly_playlist.display_playlist()

print("\nReversed playlist:")
doubly_playlist.reverse_playlist()
doubly_playlist.display_playlist()

print("\nFinal duration:", doubly_playlist.total_duration())


# ==========================================
# CIRCULAR SINGLY LINKED PLAYLIST
# ==========================================

print("\n========== CIRCULAR SINGLY LINKED PLAYLIST ==========")

circular_playlist = CircularSinglyLinkedPlaylist()

circular_playlist.add_song(101, "Song A", "Artist A", "Album A", 180)
circular_playlist.add_song(102, "Song B", "Artist B", "Album B", 240)
circular_playlist.add_song(103, "Song C", "Artist C", "Album C", 200)

print("\nInitial playlist:")
circular_playlist.display_playlist()

print("\nTotal duration:", circular_playlist.total_duration())

print("\nCurrent song:", circular_playlist.current_song().title)

print("\nMoving to next song:")
circular_playlist.next_song()
print("Current song:", circular_playlist.current_song().title)

print("\nMoving to next song:")
circular_playlist.next_song()
print("Current song:", circular_playlist.current_song().title)

print("\nMoving to next song (circular navigation):")
circular_playlist.next_song()
print("Current song:", circular_playlist.current_song().title)

print("\nSearch result:")
for song in circular_playlist.search_song("Song B"):
    print(song.title)

print("\nRemoving Song B:")
circular_playlist.remove_song(102)
circular_playlist.display_playlist()

print("\nReversed playlist:")
circular_playlist.reverse_playlist()
circular_playlist.display_playlist()

print("\nFinal duration:", circular_playlist.total_duration())

print("\nCircular connection:", circular_playlist.tail.next == circular_playlist.head)


# ==========================================
# END OF DEMONSTRATION
# ==========================================

print("\n========== PROJECT DEMONSTRATION COMPLETED ==========")
