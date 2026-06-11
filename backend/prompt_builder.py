import os


def load_cartoon_prompt():

    with open(

        "../data/transcripts/cartoon_prompt.txt",

        "r",

        encoding="utf-8"

    ) as file:

        return file.read()


def build_image_prompt(text):

    prompt = f"""

Create an editorial political cartoon.

Style:

- newspaper editorial cartoon
- black and white ink style
- exaggerated expressions
- satirical tone
- simple background

Cartoon Content:

{text}

Requirements:

- visible speech bubble
- symbolic elements allowed
- focus on humor and commentary
- single panel cartoon

"""

    return prompt


def save_prompt(prompt):

    with open(

        "../data/transcripts/image_prompt.txt",

        "w",

        encoding="utf-8"

    ) as file:

        file.write(prompt)

    print(
        "Image Prompt Saved"
    )


if __name__ == "__main__":

    text = load_cartoon_prompt()

    image_prompt = build_image_prompt(
        text
    )

    save_prompt(
        image_prompt
    )

    print(

        "\nIMAGE PROMPT:\n"

    )

    print(
        image_prompt
    )