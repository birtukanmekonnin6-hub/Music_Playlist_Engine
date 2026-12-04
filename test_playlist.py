
from song import Song
from singly_linked_playlist import SinglyLinkedPlaylist
from doubly_linked_playlist import DoublyLinkedPlaylist
from circulary_linked_playlist import CircularSinglyLinkedPlaylist

from contextlib import redirect_stdout
from io import StringIO


# --------------------------------------------------
# Helper functions
# --------------------------------------------------

def create_playlist(playlist_class):
    playlist = playlist_class()

    playlist.add_song(101, "A", "Artist A", "Album A", 180)
    playlist.add_song(102, "B", "Artist B", "Album B", 240)
    playlist.add_song(103, "C", "Artist C", "Album C", 200)

    return playlist


def get_titles(playlist):
    titles = []
    current = playlist.head

    while current is not None:
        titles.append(current.data.title)
        current = current.next

        if current == playlist.head:
            break

    return titles


def assert_raises(exception_type, function, *args):
    try:
        function(*args)
    except exception_type:
        return
    except Exception as error:
        raise AssertionError(
            f"Expected {exception_type.__name__}, "
            f"but received {type(error).__name__}"
        )

    raise AssertionError(
        f"Expected {exception_type.__name__}, but no error was raised"
    )


# --------------------------------------------------
# 1. Basic operations
# --------------------------------------------------

def test_basic_operations(playlist_class):
    playlist = create_playlist(playlist_class)

    assert get_titles(playlist) == ["A", "B", "C"]
    assert playlist.head.data.title == "A"
    assert playlist.tail.data.title == "C"
    assert playlist.current_song().title == "A"

    assert playlist.total_duration() == 620

    playlist.next_song()
    assert playlist.current_song().title == "B"

    results = playlist.search_song("b")
    assert len(results) == 1
    assert results[0].title == "B"

    output = StringIO()

    with redirect_stdout(output):
        playlist.display_playlist()

    assert "A" in output.getvalue()
    assert "B" in output.getvalue()
    assert "C" in output.getvalue()

    print(playlist_class.__name__, "basic operations passed!")


# --------------------------------------------------
# 2. Insertion tests
# --------------------------------------------------

def test_insertion(playlist_class):
    playlist = playlist_class()

    playlist.insert_song(0, 101, "A", "Artist", "Album", 180)
    playlist.insert_song(1, 103, "C", "Artist", "Album", 200)
    playlist.insert_song(1, 102, "B", "Artist", "Album", 240)

    assert get_titles(playlist) == ["A", "B", "C"]

    playlist.insert_song(3, 104, "D", "Artist", "Album", 150)

    assert get_titles(playlist) == ["A", "B", "C", "D"]
    assert playlist.tail.data.title == "D"

    assert_raises(
    IndexError,
    playlist.insert_song,
    -1, 105, "X", "Artist", "Album", 100
)

    assert_raises(
    IndexError,
    playlist.insert_song,
    10, 106, "Y", "Artist", "Album", 100
)
    assert get_titles(playlist) == ["A", "B", "C", "D"]

    print(playlist_class.__name__, "insertion tests passed!")


# --------------------------------------------------
# 3. Removal tests
# --------------------------------------------------

def test_removal(playlist_class):
    playlist = create_playlist(playlist_class)

    # Remove a song that is not selected
    playlist.remove_song(102)

    assert get_titles(playlist) == ["A", "C"]

    # Remove the head
    playlist.remove_song(101)

    assert get_titles(playlist) == ["C"]
    assert playlist.head.data.title == "C"
    assert playlist.tail.data.title == "C"

    # Remove the only remaining song
    playlist.remove_song(103)

    assert playlist.head is None
    assert playlist.tail is None
    assert playlist.current is None

    # Removing a missing ID should be safe
    assert playlist.remove_song(999) is None

    print(playlist_class.__name__, "removal tests passed!")


# --------------------------------------------------
# 4. Current song deletion
# --------------------------------------------------

def test_current_song_deletion(playlist_class):
    playlist = create_playlist(playlist_class)

    # Select B
    playlist.next_song()

    assert playlist.current_song().title == "B"

    # Delete selected B
    playlist.remove_song(102)

    assert get_titles(playlist) == ["A", "C"]
    assert playlist.current_song().title == "C"

    if isinstance(playlist, CircularSinglyLinkedPlaylist):
        # Circular playlist moves from C to A
        playlist.next_song()
        assert playlist.current_song().title == "A"

        # Then moves from A to C
        playlist.next_song()
        assert playlist.current_song().title == "C"

    else:
        # Linear playlist stays at C at the boundary
        playlist.next_song()
        assert playlist.current_song().title == "C"

    # Delete C while it is selected
    playlist.remove_song(103)

    # Both implementations select A
    assert playlist.current_song().title == "A"

    print(
        playlist_class.__name__,
        "current deletion tests passed!"
    )


# --------------------------------------------------
# 5. Reversal tests
# --------------------------------------------------

def test_reversal(playlist_class):
    playlist = create_playlist(playlist_class)

    # Select B
    playlist.next_song()

    assert playlist.current_song().title == "B"

    playlist.reverse_playlist()

    assert get_titles(playlist) == ["C", "B", "A"]
    assert playlist.head.data.title == "C"
    assert playlist.tail.data.title == "A"

    # Reversal must preserve the selected song
    assert playlist.current_song().title == "B"

    print(playlist_class.__name__, "reversal tests passed!")


# --------------------------------------------------
# 6. Duplicate ID tests
# --------------------------------------------------

def test_duplicate_handling(playlist_class):
    playlist = create_playlist(playlist_class)

    # Duplicate ID must be rejected
    assert_raises(
        ValueError,
        playlist.add_song,
        101, "New Song", "Artist", "Album", 180
    )

    # Duplicate titles are allowed if IDs differ
    playlist.add_song(
        104, "A", "Another Artist", "Another Album", 150
    )

    assert len(playlist.search_song("A")) == 2

    print(playlist_class.__name__, "duplicate tests passed!")


# --------------------------------------------------
# 7. Invalid duration tests
# --------------------------------------------------

def test_invalid_durations():
    invalid_durations = [0, -10, 2.5, "180", True]

    for duration in invalid_durations:
        assert_raises(
            ValueError,
            Song,
            200, "Test", "Artist", "Album", duration
        )

    print("Invalid duration tests passed!")


# --------------------------------------------------
# 8. Empty playlist tests
# --------------------------------------------------

def test_empty_playlist(playlist_class):
    playlist = playlist_class()

    assert playlist.head is None
    assert playlist.tail is None
    assert playlist.current is None

    assert playlist.current_song() is None
    assert playlist.next_song() is None
    assert playlist.total_duration() == 0
    assert playlist.search_song("Missing") == []
    assert playlist.remove_song(999) is None

    print(playlist_class.__name__, "empty playlist tests passed!")


# --------------------------------------------------
# 9. Linear playlist boundary tests
# --------------------------------------------------

def test_linear_boundaries():
    singly = create_playlist(SinglyLinkedPlaylist)

    singly.next_song()
    singly.next_song()

    assert singly.current_song().title == "C"

    # Reaching the end must not change the current song
    singly.next_song()

    assert singly.current_song().title == "C"

    doubly = create_playlist(DoublyLinkedPlaylist)

    doubly.previous_song()

    assert doubly.current_song().title == "A"

    print("Linear boundary tests passed!")


# --------------------------------------------------
# 10. Doubly linked pointer tests
# --------------------------------------------------

def test_doubly_links():
    playlist = create_playlist(DoublyLinkedPlaylist)

    assert playlist.head.prev is None
    assert playlist.tail.next is None

    current = playlist.head

    while current.next is not None:
        assert current.next.prev == current
        current = current.next

    playlist.reverse_playlist()

    assert playlist.head.prev is None
    assert playlist.tail.next is None

    current = playlist.head

    while current.next is not None:
        assert current.next.prev == current
        current = current.next

    print("Doubly linked pointer tests passed!")


# --------------------------------------------------
# 11. Circular linked pointer tests
# --------------------------------------------------

def test_circular_links():
    playlist = create_playlist(CircularSinglyLinkedPlaylist)

    assert playlist.tail.next == playlist.head

    current = playlist.head
    count = 0

    while True:
        count += 1
        current = current.next

        if current == playlist.head:
            break

    assert count == 3

    # Test circular navigation
    playlist.next_song()
    playlist.next_song()
    playlist.next_song()

    assert playlist.current_song().title == "A"

    # Test circular links after reversal
    playlist.reverse_playlist()

    assert playlist.tail.next == playlist.head

    print("Circular linked pointer tests passed!")


# --------------------------------------------------
# 12. Run all tests
# --------------------------------------------------

def run_all_tests():

    playlist_classes = [
        SinglyLinkedPlaylist,
        DoublyLinkedPlaylist,
        CircularSinglyLinkedPlaylist
    ]

    for playlist_class in playlist_classes:
        test_basic_operations(playlist_class)
        test_insertion(playlist_class)
        test_removal(playlist_class)
        test_current_song_deletion(playlist_class)
        test_reversal(playlist_class)
        test_duplicate_handling(playlist_class)
        test_empty_playlist(playlist_class)

    test_invalid_durations()
    test_linear_boundaries()
    test_doubly_links()
    test_circular_links()

    print("\n===================================")
    print("ALL PLAYLIST TESTS COMPLETED!")
    print("===================================")


if __name__ == "__main__":
    run_all_tests()
