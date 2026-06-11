from dotenv import load_dotenv
import requests
import os
from PIL import Image
from io import BytesIO

# LOAD ENV VARIABLES

load_dotenv()
HF_TOKEN = os.getenv("HF_TOKEN")
if not HF_TOKEN:
    raise ValueError("HF_TOKEN not found in .env")

# PATHS

PROMPT_FILE = "../data/transcripts/image_prompt.txt"

OUTPUT_IMAGE = "../data/transcripts/cartoon.png"


# MODEL URL

MODEL_URL = (
    "https://router.huggingface.co/hf-inference/models/"
    "black-forest-labs/FLUX.1-schnell"
)

# LOAD PROMPT

def load_prompt():

    if not os.path.exists(PROMPT_FILE):

        print("Prompt file not found")

        return None

    with open(

        PROMPT_FILE,

        "r",

        encoding="utf-8"

    ) as file:

        prompt = file.read()

    prompt = prompt.replace(

        "\n",

        ". "

    )

    prompt = prompt.strip()

    prompt = prompt[:500]

    return prompt


# -------------------------
# GENERATE IMAGE
# -------------------------

def generate_image(prompt):

    headers = {

        "Authorization": f"Bearer {HF_TOKEN}"

    }

    enhanced_prompt = (

        prompt +

        ", editorial cartoon, black and white caricature, "

        "newspaper comic style, exaggerated expressions, "

        "single panel satire"

    )

    payload = {

        "inputs": enhanced_prompt

    }

    print("\nGenerating Image...\n")

    try:

        response = requests.post(

            MODEL_URL,

            headers=headers,

            json=payload,

            timeout=600

        )

        print(

            "STATUS:",

            response.status_code

        )

        if response.status_code != 200:

            print("\nRAW RESPONSE:\n")

            print(response.text)

            return None

        image = Image.open(

            BytesIO(

                response.content

            )

        )

        return image

    except Exception as e:

        print(

            "\nERROR:\n",

            e

        )

        return None


# -------------------------
# SAVE IMAGE
# -------------------------

from datetime import datetime


def save_image(image):

    timestamp = datetime.now().strftime(

        "%Y%m%d_%H%M%S"

    )

    filename = (

        f"../data/transcripts/cartoon_{timestamp}.png"

    )

    image.save(

        filename

    )

    print(

        "\nImage Saved Successfully:\n"

    )

    print(

        filename

    )


# -------------------------
# MAIN
# -------------------------

if __name__ == "__main__":

    prompt = load_prompt()

    if not prompt:

        exit()

    print("\nPROMPT:\n")

    print(prompt)

    image = generate_image(

        prompt

    )

    if image:

        save_image(

            image

        )

    else:

        print(

            "\nGeneration failed"

        )