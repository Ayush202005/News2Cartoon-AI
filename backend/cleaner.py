import re


def clean_text(text):

    text = re.sub(
        r'\[.*?\]',
        '',
        text
    )

    text = re.sub(
        r'\(.*?\)',
        '',
        text
    )

    text = re.sub(
        r'\s+',
        ' ',
        text
    )

    text = re.sub(
        r'(.)\1{4,}',
        '',
        text
    )

    return text.strip()


def load_transcript():

    with open(

        "../data/transcripts/output.txt",

        "r",

        encoding="utf-8"

    ) as file:

        return file.read()


def save_cleaned(text):

    with open(

        "../data/transcripts/cleaned.txt",

        "w",

        encoding="utf-8"

    ) as file:

        file.write(text)


if __name__ == "__main__":

    transcript = load_transcript()

    cleaned = clean_text(
        transcript
    )

    save_cleaned(
        cleaned
    )

    print(
        cleaned[:1000]
    )