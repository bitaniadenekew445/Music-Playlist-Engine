"""Assertion-based tests for the Music Playlist Engine."""
import unittest
from music_playlist import (
    Song, SinglyLinkedPlaylist, DoublyLinkedPlaylist, CircularLinkedPlaylist
)

def sample_songs():
    return [
        Song(101, "Song A", "Artist A", "Album A", 180),
        Song(102, "Song B", "Artist B", "Album B", 240),
        Song(103, "Song C", "Artist C", "Album C", 200),
    ]

class PlaylistTests(unittest.TestCase):
    def variants(self):
        return [SinglyLinkedPlaylist(), DoublyLinkedPlaylist(),
                CircularLinkedPlaylist()]

    def ids(self, playlist):
        return [song.song_id for song in playlist.display_playlist()]

    def test_required_example_all_variants(self):
        for playlist in self.variants():
            for song in sample_songs():
                playlist.add_song(song)
            self.assertEqual(self.ids(playlist), [101, 102, 103])
            self.assertEqual(playlist.total_duration(), 620)
            playlist.next_song()  # select B, as in the assignment example
            self.assertTrue(playlist.remove_song(102))
            self.assertEqual(self.ids(playlist), [101, 103])
            self.assertEqual(playlist.current_song().song_id, 103)
            playlist.reverse_playlist()
            self.assertEqual(self.ids(playlist), [103, 101])
            self.assertEqual(playlist.current_song().song_id, 103)
            self.assertEqual(playlist.total_duration(), 380)

    def test_insert_head_middle_tail(self):
        for playlist in self.variants():
            playlist.add_song(sample_songs()[0])
            playlist.add_song(sample_songs()[2])
            playlist.insert_song(1, sample_songs()[1])
            self.assertEqual(self.ids(playlist), [101, 102, 103])
            playlist.insert_song(0, Song(100, "First", "X", "Y", 10))
            playlist.insert_song(4, Song(104, "Last", "X", "Y", 10))
            self.assertEqual(self.ids(playlist), [100, 101, 102, 103, 104])

    def test_search_case_insensitive_and_duration(self):
        for playlist in self.variants():
            for song in sample_songs():
                playlist.add_song(song)
            self.assertEqual(len(playlist.search_song("sOnG b")), 1)
            self.assertEqual(playlist.total_duration(), 620)

    def test_duplicate_and_bad_duration(self):
        for playlist in self.variants():
            playlist.add_song(sample_songs()[0])
            with self.assertRaises(ValueError):
                playlist.add_song(Song(101, "Other", "X", "Y", 10))
        with self.assertRaises(ValueError):
            Song(1, "Bad", "X", "Y", 0)

    def test_invalid_position_and_missing_id(self):
        for playlist in self.variants():
            with self.assertRaises(IndexError):
                playlist.insert_song(1, sample_songs()[0])
            self.assertFalse(playlist.remove_song(999))

    def test_empty_and_single_node(self):
        for playlist in self.variants():
            self.assertIsNone(playlist.current_song())
            self.assertEqual(playlist.total_duration(), 0)
            self.assertEqual(playlist.display_playlist(), [])
            playlist.add_song(sample_songs()[0])
            self.assertEqual(len(playlist.display_playlist()), 1)
            self.assertTrue(playlist.remove_song(101))
            self.assertIsNone(playlist.current_song())
            self.assertEqual(playlist.display_playlist(), [])

    def test_navigation_boundaries(self):
        singly = SinglyLinkedPlaylist()
        singly.add_song(sample_songs()[0])
        selected = singly.current_song()
        self.assertEqual(singly.next_song().song_id, selected.song_id)

        doubly = DoublyLinkedPlaylist()
        for song in sample_songs():
            doubly.add_song(song)
        self.assertEqual(doubly.previous_song().song_id, 101)
        doubly.next_song()
        self.assertEqual(doubly.current_song().song_id, 102)

        circular = CircularLinkedPlaylist()
        for song in sample_songs():
            circular.add_song(song)
        circular.next_song()
        circular.next_song()
        self.assertEqual(circular.next_song().song_id, 101)

    def test_circular_traversal_visits_each_node_once(self):
        circular = CircularLinkedPlaylist()
        for song in sample_songs():
            circular.add_song(song)
        self.assertEqual(self.ids(circular), [101, 102, 103])
        self.assertEqual(len(circular.search_song("not found")), 0)
        self.assertEqual(circular.total_duration(), 620)
        self.assertIs(circular.tail.next, circular.head)

if __name__ == "__main__":
    unittest.main(verbosity=2)
