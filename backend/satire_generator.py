from dotenv import load_dotenv
from google import genai
import os
import json


# -------------------------
# LOAD ENV VARIABLES
# -------------------------

load_dotenv()

API_KEY = os.getenv(
    "GOOGLE_API_KEY"
)

if not API_KEY:

    raise ValueError(
        "GOOGLE_API_KEY missing in .env"
    )


# -------------------------
# GEMINI CLIENT
# -------------------------

client = genai.Client(

    api_key=API_KEY

)


# -------------------------
# FILE PATHS
# -------------------------

EVENT_FILE = "../data/transcripts/event.json"

OUTPUT_FILE = "../data/transcripts/image_prompt.txt"


# -------------------------
# LOAD EVENT DATA
# -------------------------

def load_event_data():

    if not os.path.exists(
        EVENT_FILE
    ):

        print(
            "event.json not found"
        )

        return None

    try:

        with open(

            EVENT_FILE,

            "r",

            encoding="utf-8"

        ) as file:

            data = json.load(
                file
            )

        return json.dumps(

            data,

            indent=2

        )

    except Exception as e:

        print(

            "Error reading event file:",

            e

        )

        return None


# -------------------------
# GENERATE VISUAL PROMPT
# -------------------------

def generate_prompt(event_data):

    instruction = f"""

You are an expert editorial cartoon prompt writer.

Convert news information into a scene that image models can understand.

STRICT RULES:

- DO NOT say "create a cartoon"
- DO NOT explain
- DO NOT give instructions
- Only describe visible scenes
- Make satire visual
- Use irony through visible actions
- Keep concise but descriptive
- Focus on strong imagery

OUTPUT FORMAT EXACTLY:

SUBJECT:
ACTION:
SETTING:
EMOTION:
SATIRE:
VISUAL DETAILS:
STYLE:

STYLE should always contain:

black and white editorial cartoon,
newspaper caricature,
single panel satire,
exaggerated expressions


NEWS DATA:

{event_data}

"""

    try:

        response = client.models.generate_content(

            model="gemini-2.5-flash",

            contents=instruction

        )

        return response.text

    except Exception as e:

        print(

            "Prompt generation failed:",

            e

        )

        return None


# -------------------------
# SAVE PROMPT
# -------------------------

def save_prompt(prompt):

    try:

        with open(

            OUTPUT_FILE,

            "w",

            encoding="utf-8"

        ) as file:

            file.write(
                prompt
            )

        print(

            "\nPrompt Saved Successfully"

        )

        print(

            OUTPUT_FILE

        )

    except Exception as e:

        print(

            "Save failed:",

            e

        )


# -------------------------
# MAIN
# -------------------------

if __name__ == "__main__":

    event_data = load_event_data()

    if not event_data:

        exit()

    prompt = generate_prompt(

        event_data

    )

    if prompt:

        print(

            "\nGENERATED PROMPT:\n"

        )

        print(

            prompt

        )

        save_prompt(

            prompt

        )

    else:

        print(

            "No prompt generated"

        )