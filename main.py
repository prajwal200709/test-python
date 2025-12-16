import tkinter as tk
from tkinter import messagebox, simpledialog
import pygame
import os

pygame.mixer.init()

SONG_FOLDER = "songs/"
PLAYLIST_FOLDER = "playlists/"
current_playlist = "default.txt"

if not os.path.exists(PLAYLIST_FOLDER):
    os.mkdir(PLAYLIST_FOLDER)

if not os.path.exists(PLAYLIST_FOLDER + current_playlist):
    open(PLAYLIST_FOLDER + current_playlist, "w").close()

def load_playlists():
    playlist_menu.delete(0, tk.END)
    for file in os.listdir(PLAYLIST_FOLDER):
        if file.endswith(".txt"):
            playlist_menu.insert(tk.END, file)

def load_songs():
    song_list.delete(0, tk.END)
    with open(PLAYLIST_FOLDER + current_playlist, "r") as f:
        for song in f:
            song_list.insert(tk.END, song.strip())

def create_playlist():
    global current_playlist
    name = simpledialog.askstring("New Playlist", "Enter playlist name:")
    if name:
        filename = name + ".txt"
        path = PLAYLIST_FOLDER + filename
        if not os.path.exists(path):
            open(path, "w").close()
            current_playlist = filename
            load_playlists()
            load_songs()
        else:
            messagebox.showerror("Error", "Playlist already exists")

def select_playlist():
    global current_playlist
    try:
        current_playlist = playlist_menu.get(tk.ACTIVE)
        load_songs()
    except:
        messagebox.showerror("Error", "Select a playlist")

def add_song():
    song = song_entry.get()
    if os.path.exists(SONG_FOLDER + song):
        with open(PLAYLIST_FOLDER + current_playlist, "a") as f:
            f.write(song + "\n")
        song_entry.delete(0, tk.END)
        load_songs()
    else:
        messagebox.showerror("Error", "Song not found")

def play_song():
    try:
        song = song_list.get(tk.ACTIVE)
        pygame.mixer.music.load(SONG_FOLDER + song)
        pygame.mixer.music.play()
    except:
        messagebox.showerror("Error", "Select a song")

def pause_song():
    pygame.mixer.music.pause()

def resume_song():
    pygame.mixer.music.unpause()

def stop_song():
    pygame.mixer.music.stop()

root = tk.Tk()
root.title("PyBeats - Playlist Manager")
root.geometry("520x420")
root.resizable(False, False)

tk.Label(root, text="🎧 PyBeats Music Playlist Manager",
         font=("Arial", 16, "bold")).pack(pady=5)

frame = tk.Frame(root)
frame.pack()

tk.Label(frame, text="Playlists").grid(row=0, column=0)
playlist_menu = tk.Listbox(frame, height=6, width=20)
playlist_menu.grid(row=1, column=0, padx=5)

tk.Button(frame, text="Create Playlist", command=create_playlist)\
    .grid(row=2, column=0, pady=2)
tk.Button(frame, text="Select Playlist", command=select_playlist)\
    .grid(row=3, column=0, pady=2)

tk.Label(frame, text="Songs").grid(row=0, column=1)
song_list = tk.Listbox(frame, height=10, width=30)
song_list.grid(row=1, column=1, rowspan=4, padx=10)

song_entry = tk.Entry(root, width=40)
song_entry.pack(pady=5)
song_entry.insert(0, "Enter song name (song.mp3)")

tk.Button(root, text="Add Song to Playlist", command=add_song).pack(pady=3)

controls = tk.Frame(root)
controls.pack(pady=5)

tk.Button(controls, text="Play", width=10, command=play_song)\
    .grid(row=0, column=0, padx=5)

tk.Button(controls, text="Pause", width=10, command=pause_song)\
    .grid(row=0, column=1, padx=5)

tk.Button(controls, text="Resume", width=10, command=resume_song)\
    .grid(row=0, column=2, padx=5)

tk.Button(controls, text="Stop", width=10, command=stop_song)\
    .grid(row=0, column=3, padx=5)
load_playlists()
load_songs()

root.mainloop()