import subprocess
import sys
import os


# -------------------------
# DELETE TEMP FILES
# -------------------------

files_to_delete = [

    "../data/transcripts/output.txt",

    "../data/transcripts/summary.txt",

    "../data/transcripts/event.json",

    "../data/transcripts/image_prompt.txt",

    "../data/audio/news_audio.en.vtt",

    "../data/audio/news_audio.webm"

]


print("\nCleaning previous files...\n")

for file in files_to_delete:

    if os.path.exists(file):

        try:

            os.remove(file)

            print(

                f"Deleted: {file}"

            )

        except Exception as e:

            print(

                f"Could not delete {file}:",

                e

            )


# -------------------------
# RUN PIPELINE STEP
# -------------------------

def run_step(step_name, file_name):

    print("\n" + "="*50)

    print(

        f"RUNNING: {step_name}"

    )

    print("="*50)

    result = subprocess.run(

        [sys.executable, file_name],

        capture_output=False,

        text=True

    )

    if result.returncode != 0:

        print(

            f"\nFAILED AT: {step_name}"

        )

        exit()


# -------------------------
# PIPELINE
# -------------------------

steps = [

    ("TRANSCRIPTION", "transcript.py"),

    ("CLEANING", "cleaner.py"),

    ("SUMMARY", "summarizer.py"),

    ("EVENT EXTRACTION", "event_extractor.py"),

    ("SATIRE PROMPT", "satire_generator.py"),

    ("IMAGE GENERATION", "cartoon_generator.py")

]


for step_name, file_name in steps:

    run_step(

        step_name,

        file_name

    )


print(

    "\nPIPELINE COMPLETED SUCCESSFULLY"

)

print(

    "\nSaved output images remain inside:"

)

print(

    "../data/transcripts/"

)