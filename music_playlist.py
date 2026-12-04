"""
Music Playlist Engine
Data Structures and Algorithms Mini-Project

Implements singly, doubly, and circular singly linked playlists from scratch.
No built-in collection is used to implement playlist storage or navigation.
"""

class Song:
    def __init__(self, song_id, title, artist, album, duration):
        if not isinstance(song_id, (int, str)) or isinstance(song_id, bool):
            raise ValueError("Song ID must be an integer or string.")
        if not all(isinstance(x, str) and x.strip()
                   for x in (title, artist, album)):
            raise ValueError("Title, artist, and album must be non-empty strings.")
        if not isinstance(duration, int) or isinstance(duration, bool) or duration <= 0:
            raise ValueError("Duration must be a positive integer.")
        self.song_id = song_id
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration

    def __str__(self):
        return (f"{self.title} — {self.artist} | Album: {self.album} "
                f"| {self.duration}s | ID: {self.song_id}")


def _same_id(a, b):
    return a == b


def _validate_song(song):
    if not isinstance(song, Song):
        raise TypeError("Expected a Song object.")


# ---------------------------------------------------------------------
# 1. SINGLY LINKED PLAYLIST
# ---------------------------------------------------------------------

class SNode:
    def __init__(self, song):
        self.song = song
        self.next = None


class SinglyLinkedPlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0

    def _find_id(self, song_id):
        node = self.head
        while node is not None:
            if _same_id(node.song.song_id, song_id):
                return node
            node = node.next
        return None

    def _check_new_song(self, song):
        _validate_song(song)
        if self._find_id(song.song_id) is not None:
            raise ValueError(f"Duplicate song ID: {song.song_id}")

    def add_song(self, song):
        self._check_new_song(song)
        node = SNode(song)
        if self.head is None:
            self.head = self.tail = self.current = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1

    def insert_song(self, position, song):
        if not isinstance(position, int) or isinstance(position, bool):
            raise ValueError("Position must be an integer.")
        if position < 0 or position > self.size:
            raise IndexError("Insertion position is out of range.")
        self._check_new_song(song)
        node = SNode(song)
        if position == 0:
            node.next = self.head
            self.head = node
            if self.tail is None:
                self.tail = node
                self.current = node
        elif position == self.size:
            self.tail.next = node
            self.tail = node
        else:
            previous = self.head
            for _ in range(position - 1):
                previous = previous.next
            node.next = previous.next
            previous.next = node
        self.size += 1

    def remove_song(self, song_id):
        previous = None
        node = self.head
        while node is not None and not _same_id(node.song.song_id, song_id):
            previous, node = node, node.next
        if node is None:
            return False

        successor = node.next
        if previous is None:
            self.head = successor
        else:
            previous.next = successor
        if node is self.tail:
            self.tail = previous

        if node is self.current:
            self.current = successor if successor is not None else previous

        self.size -= 1
        if self.size == 0:
            self.head = self.tail = self.current = None
        return True

    def search_song(self, title):
        matches = []
        node = self.head
        while node is not None:
            if node.song.title.casefold() == title.casefold():
                matches.append(node.song)
            node = node.next
        return matches

    def current_song(self):
        return None if self.current is None else self.current.song

    def next_song(self):
        if self.current is None:
            return None
        if self.current.next is None:
            print("End of playlist reached.")
            return self.current.song
        self.current = self.current.next
        return self.current.song

    def display_playlist(self):
        songs = []
        node = self.head
        while node is not None:
            songs.append(node.song)
            node = node.next
        return songs

    def total_duration(self):
        total = 0
        node = self.head
        while node is not None:
            total += node.song.duration
            node = node.next
        return total

    def reverse_playlist(self):
        previous = None
        node = self.head
        old_head = self.head
        while node is not None:
            following = node.next
            node.next = previous
            previous = node
            node = following
        self.head = previous
        self.tail = old_head
        # current is a node reference, so it remains on the same selected song.


# ---------------------------------------------------------------------
# 2. DOUBLY LINKED PLAYLIST
# ---------------------------------------------------------------------

class DNode:
    def __init__(self, song):
        self.song = song
        self.next = None
        self.previous = None


class DoublyLinkedPlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0

    def _find_id(self, song_id):
        node = self.head
        while node is not None:
            if _same_id(node.song.song_id, song_id):
                return node
            node = node.next
        return None

    def _check_new_song(self, song):
        _validate_song(song)
        if self._find_id(song.song_id) is not None:
            raise ValueError(f"Duplicate song ID: {song.song_id}")

    def add_song(self, song):
        self._check_new_song(song)
        node = DNode(song)
        if self.head is None:
            self.head = self.tail = self.current = node
        else:
            node.previous = self.tail
            self.tail.next = node
            self.tail = node
        self.size += 1

    def insert_song(self, position, song):
        if not isinstance(position, int) or isinstance(position, bool):
            raise ValueError("Position must be an integer.")
        if position < 0 or position > self.size:
            raise IndexError("Insertion position is out of range.")
        self._check_new_song(song)
        node = DNode(song)
        if self.size == 0:
            self.head = self.tail = self.current = node
        elif position == 0:
            node.next = self.head
            self.head.previous = node
            self.head = node
        elif position == self.size:
            node.previous = self.tail
            self.tail.next = node
            self.tail = node
        else:
            following = self.head
            for _ in range(position):
                following = following.next
            previous = following.previous
            node.previous = previous
            node.next = following
            previous.next = node
            following.previous = node
        self.size += 1

    def remove_song(self, song_id):
        node = self._find_id(song_id)
        if node is None:
            return False
        successor = node.next
        predecessor = node.previous

        if predecessor is None:
            self.head = successor
        else:
            predecessor.next = successor
        if successor is None:
            self.tail = predecessor
        else:
            successor.previous = predecessor

        if node is self.current:
            self.current = successor if successor is not None else predecessor

        self.size -= 1
        if self.size == 0:
            self.head = self.tail = self.current = None
        return True

    def search_song(self, title):
        matches = []
        node = self.head
        while node is not None:
            if node.song.title.casefold() == title.casefold():
                matches.append(node.song)
            node = node.next
        return matches

    def current_song(self):
        return None if self.current is None else self.current.song

    def next_song(self):
        if self.current is None:
            return None
        if self.current.next is None:
            print("End of playlist reached.")
            return self.current.song
        self.current = self.current.next
        return self.current.song

    def previous_song(self):
        if self.current is None:
            return None
        if self.current.previous is None:
            print("Beginning of playlist reached.")
            return self.current.song
        self.current = self.current.previous
        return self.current.song

    def display_playlist(self):
        songs = []
        node = self.head
        while node is not None:
            songs.append(node.song)
            node = node.next
        return songs

    def total_duration(self):
        total = 0
        node = self.head
        while node is not None:
            total += node.song.duration
            node = node.next
        return total

    def reverse_playlist(self):
        node = self.head
        while node is not None:
            node.previous, node.next = node.next, node.previous
            node = node.previous  # after swap, old next is now previous
        self.head, self.tail = self.tail, self.head
        # current stays on the same node.


# ---------------------------------------------------------------------
# 3. CIRCULAR SINGLY LINKED PLAYLIST
# ---------------------------------------------------------------------

class CNode:
    def __init__(self, song):
        self.song = song
        self.next = None


class CircularLinkedPlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0

    def _find_id(self, song_id):
        if self.head is None:
            return None
        node = self.head
        for _ in range(self.size):
            if _same_id(node.song.song_id, song_id):
                return node
            node = node.next
        return None

    def _check_new_song(self, song):
        _validate_song(song)
        if self._find_id(song.song_id) is not None:
            raise ValueError(f"Duplicate song ID: {song.song_id}")

    def add_song(self, song):
        self._check_new_song(song)
        node = CNode(song)
        if self.head is None:
            self.head = self.tail = self.current = node
            node.next = node
        else:
            node.next = self.head
            self.tail.next = node
            self.tail = node
        self.size += 1

    def insert_song(self, position, song):
        if not isinstance(position, int) or isinstance(position, bool):
            raise ValueError("Position must be an integer.")
        if position < 0 or position > self.size:
            raise IndexError("Insertion position is out of range.")
        self._check_new_song(song)
        node = CNode(song)
        if self.size == 0:
            self.head = self.tail = self.current = node
            node.next = node
        elif position == 0:
            node.next = self.head
            self.head = node
            self.tail.next = self.head
        elif position == self.size:
            node.next = self.head
            self.tail.next = node
            self.tail = node
        else:
            previous = self.head
            for _ in range(position - 1):
                previous = previous.next
            node.next = previous.next
            previous.next = node
        self.size += 1

    def remove_song(self, song_id):
        if self.head is None:
            return False
        previous = self.tail
        node = self.head
        for _ in range(self.size):
            if _same_id(node.song.song_id, song_id):
                successor = node.next
                if self.size == 1:
                    self.head = self.tail = self.current = None
                else:
                    previous.next = successor
                    if node is self.head:
                        self.head = successor
                    if node is self.tail:
                        self.tail = previous
                    self.tail.next = self.head
                    if node is self.current:
                        self.current = successor
                self.size -= 1
                return True
            previous, node = node, node.next
        return False

    def search_song(self, title):
        matches = []
        if self.head is None:
            return matches
        node = self.head
        for _ in range(self.size):
            if node.song.title.casefold() == title.casefold():
                matches.append(node.song)
            node = node.next
        return matches

    def current_song(self):
        return None if self.current is None else self.current.song

    def next_song(self):
        if self.current is None:
            return None
        self.current = self.current.next
        return self.current.song

    def display_playlist(self):
        songs = []
        if self.head is None:
            return songs
        node = self.head
        for _ in range(self.size):
            songs.append(node.song)
            node = node.next
        return songs

    def total_duration(self):
        total = 0
        if self.head is None:
            return total
        node = self.head
        for _ in range(self.size):
            total += node.song.duration
            node = node.next
        return total

    def reverse_playlist(self):
        if self.size <= 1:
            return
        previous = self.tail
        node = self.head
        for _ in range(self.size):
            following = node.next
            node.next = previous
            previous = node
            node = following
        self.head, self.tail = self.tail, self.head
        self.tail.next = self.head
        # current stays on the same node.


def print_playlist(label, playlist):
    print(f"\n{label}")
    for number, song in enumerate(playlist.display_playlist(), start=1):
        print(f"{number}. {song}")
    print(f"Total duration: {playlist.total_duration()} seconds")
    print(f"Currently selected: {playlist.current_song()}")


def demo():
    songs = [
        Song(101, "Song A", "Artist A", "Album A", 180),
        Song(102, "Song B", "Artist B", "Album B", 240),
        Song(103, "Song C", "Artist C", "Album C", 200),
    ]

    playlists = [
        ("SINGLY LINKED PLAYLIST", SinglyLinkedPlaylist()),
        ("DOUBLY LINKED PLAYLIST", DoublyLinkedPlaylist()),
        ("CIRCULAR LINKED PLAYLIST", CircularLinkedPlaylist()),
    ]

    for label, playlist in playlists:
        for song in songs:
            playlist.add_song(song)
        print_playlist(label, playlist)

    singly = playlists[0][1]
    singly.next_song()
    singly.next_song()
    singly.next_song()  # at the tail: reports boundary, remains on C

    doubly = playlists[1][1]
    doubly.next_song()      # B
    doubly.next_song()      # C
    doubly.previous_song()  # B

    circular = playlists[2][1]
    circular.next_song()
    circular.next_song()
    circular.next_song()  # returns to A

    print("\nREQUIRED EXAMPLE: SELECT B, DELETE B, THEN REVERSE")
    for label, playlist_class in [
        ("Singly", SinglyLinkedPlaylist),
        ("Doubly", DoublyLinkedPlaylist),
        ("Circular", CircularLinkedPlaylist),
    ]:
        example = playlist_class()
        for song in songs:
            example.add_song(song)
        example.next_song()  # select B before deleting it
        example.remove_song(102)
        print_playlist(f"{label}: after deleting B", example)
        example.reverse_playlist()
        print_playlist(f"{label}: after reversing", example)


if __name__ == "__main__":
    demo()
