# Music Playlist Engine

## Introduction

The Music Playlist Engine is a Python project that demonstrates how linked lists can be used to organize and manage a music playlist.

The project implements three different types of linked lists: singly linked lists, doubly linked lists, and circular singly linked lists.

Each playlist stores information about songs, including their ID, title, artist, album, and duration. The project focuses on understanding how nodes are connected and how different linked-list structures behave when songs are added, removed, searched, or rearranged.

## Project Objectives

The main objectives of this project are:

- To understand how linked lists work.
- To implement singly, doubly, and circular singly linked lists.
- To practice adding, inserting, and removing nodes.
- To implement song searching and playlist navigation.
- To calculate the total duration of a playlist.
- To understand how reversing a linked list works.
- To compare the operations of different linked-list types.

## Features

The project includes the following features:

- **Add songs:** Add new songs to a playlist.
- **Insert songs:** Insert a song at a specified position.
- **Remove songs:** Remove a song using its ID.
- **Search songs:** Search for songs by title without considering uppercase or lowercase letters.
- **Current song:** Display the currently selected song.
- **Next song:** Move to the next song in the playlist.
- **Previous song:** Move to the previous song in the doubly linked playlist.
- **Display playlist:** Show all songs in the playlist.
- **Total duration:** Calculate the total duration of all songs.
- **Reverse playlist:** Change the order of songs.
- **Circular navigation:** Move from the last song back to the first song in the circular playlist.

The project also checks song IDs to prevent duplicate IDs within the same playlist.

## Project Structure

The project is organized into separate Python files to make the code easier to understand and maintain.

```text
Music Playlist Engine/
│
├── song.py
├── node.py
├── singly_linked.py
├── doubly_linked.py
├── circular_linked.py
├── main.py
└── README.md
```

### File Description

- `song.py`: Contains the Song class, which stores information about each song.
- `node.py`: Contains the Node class used to connect songs.
- `singly_linked.py`: Contains the singly linked playlist implementation.
- `doubly_linked.py`: Contains the doubly linked playlist implementation.
- `circular_linked.py`: Contains the circular singly linked playlist implementation.
- `main.py`: Runs the demonstrations of all three playlist types.

## Technologies Used

- Python
- Visual Studio Code

## How to Run the Project

1. Make sure Python is installed on your computer.
2. Open the project folder in Visual Studio Code.
3. Open the terminal inside the project folder.
4. Run the following command:

```bash
python main.py
```

The program will demonstrate the three playlist implementations and their main operations.

## Testing

The project was tested by creating playlists and performing different operations on them.

The demonstration includes adding songs, displaying playlists, searching for songs, moving between songs, removing songs, and reversing playlists.

For the circular linked playlist, navigation was also tested to confirm that moving forward from the last song returns to the first song.

## Conclusion

Working on this project helped me understand the differences between singly linked lists, doubly linked lists, and circular singly linked lists.

Each structure has its own advantages. A singly linked list is simple and uses one link per node, a doubly linked list supports movement in both directions, and a circular singly linked list allows continuous navigation through the playlist.

Through this project, I gained practical experience with nodes, pointers, traversal, insertion, deletion, and reversing linked lists.
