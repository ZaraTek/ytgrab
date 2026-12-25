# ytgrab

Paste in a YouTube link, pick MP3 or MP4, and it downloads to the folder you're in.

```
$ ytgrab
Paste a YouTube link: https://www.youtube.com/watch?v=jNQXAC9IVRw
Format? [1] MP3 (audio)  [2] MP4 (video): 1
Downloading: Me at the zoo
Saved: /Users/you/Music/Me at the zoo [jNQXAC9IVRw].mp3

Paste another link (or press Enter to quit):
```

## Install (macOS with Homebrew)

```bash
brew install python yt-dlp ffmpeg deno
git clone https://github.com/ZaraTek/ytgrab.git ~/ytgrab
ln -s ~/ytgrab/ytgrab "$(brew --prefix)/bin/ytgrab"
```

## Options

You can skip the questions. Put the link in quotes, because the shell treats `?` and `&` specially.

```bash
ytgrab "https://youtu.be/jNQXAC9IVRw" -f mp4 -o ~/Movies
```

| Option | What it does |
| --- | --- |
| `-f mp3` / `-f mp4` | Skip the format question |
| `-o FOLDER` | Save somewhere other than the current folder |

## Good to know

- **MP4** prefers H.264 video so files play in QuickTime. On YouTube that usually tops out at 1080p.
- **MP3** uses the best audio available and includes the title and cover art.
- It downloads one video at a time. Playlist and channel links aren't supported.
- If downloads start failing, YouTube has probably changed something: run `brew upgrade yt-dlp`.
- Only download videos you have the right to save. YouTube's terms restrict downloading.

## Tests

```bash
python3 -m unittest
```
