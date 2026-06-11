import os
import yt_dlp
import whisper


# -------------------------
# DOWNLOAD AUDIO + SUBTITLES
# -------------------------

def download_content(url):

    options = {

        'format': 'bestaudio/best',

        'outtmpl':
        '../data/audio/news_audio.%(ext)s',

        'writesubtitles': True,

        'writeautomaticsub': True,

        'subtitleslangs': ['en','hi'],

        'ignoreerrors': True,

        'quiet': False
    }

    try:

        with yt_dlp.YoutubeDL(options) as ydl:

            ydl.download([url])

        print(
            "Download Finished"
        )

    except Exception as e:

        print(
            "Subtitle download failed"
        )

        print(e)


# -------------------------
# FIND AUDIO FILE
# -------------------------

def get_audio_file():

    folder = "../data/audio"

    files = os.listdir(folder)

    for file in files:

        if file.startswith("news_audio"):

            return os.path.join(
                folder,
                file
            )

    return None


# -------------------------
# FIND SUBTITLE FILE
# -------------------------

def get_subtitle_file():

    folder = "../data/audio"

    files = os.listdir(folder)

    for file in files:

        if file.endswith(".vtt"):

            return os.path.join(
                folder,
                file
            )

    return None


# -------------------------
# READ SUBTITLE CONTENT
# -------------------------

def read_subtitle(path):

    text = ""

    with open(
        path,
        "r",
        encoding="utf-8"
    ) as file:

        lines = file.readlines()

    for line in lines:

        line = line.strip()

        if (
            "-->" not in line
            and line != ""
            and not line.startswith("WEBVTT")
            and not line.isdigit()
        ):

            text += line + " "

    return text


# -------------------------
# WHISPER TRANSCRIPTION
# -------------------------

def generate_transcript(audio_path):

    print("Loading Whisper Model...")

    model = whisper.load_model(
        "small"
    )

    print("Generating Transcript...")

    result = model.transcribe(

        audio_path,

        fp16=False,

        temperature=0,

        best_of=5
    )

    text = result["text"]

    return text


# -------------------------
# SAVE OUTPUT
# -------------------------

def save_transcript(text):

    with open(

        "../data/transcripts/output.txt",

        "w",

        encoding="utf-8"

    ) as file:

        file.write(text)

    print(
        "Transcript Saved Successfully"
    )


# -------------------------
# MAIN PROGRAM
# -------------------------

if __name__ == "__main__":

    url = input(
        "Paste YouTube URL: "
    )

    download_content(url)

    subtitle = get_subtitle_file()

    if subtitle and os.path.exists(subtitle):

        print(
            "Subtitle Found -> Using Subtitle File"
        )

        transcript = read_subtitle(
            subtitle
        )

    else:

        print(
            "No subtitles found -> Using Whisper"
        )

        audio = get_audio_file()

        transcript = generate_transcript(
            audio
        )

    save_transcript(
        transcript
    )

    print("\nPreview:\n")

    print(
        transcript[:1000]
    )