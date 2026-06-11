from transformers import AutoTokenizer
from transformers import AutoModelForSeq2SeqLM
import re
import torch


# -------------------------
# LOAD CLEANED TRANSCRIPT
# -------------------------

def load_text():

    with open(
        "../data/transcripts/cleaned.txt",
        "r",
        encoding="utf-8"
    ) as file:

        return file.read()


# -------------------------
# SPLIT LARGE TEXT
# -------------------------

def chunk_text(text):

    chunk_size = 300

    chunks = []

    for i in range(
        0,
        len(text),
        chunk_size
    ):

        chunks.append(
            text[i:i + chunk_size]
        )

    return chunks


# -------------------------
# LOAD MODEL
# -------------------------

def load_model():

    print(
        "Loading Summarization Model..."
    )

    tokenizer = AutoTokenizer.from_pretrained(
        "google/flan-t5-base"
    )

    model = AutoModelForSeq2SeqLM.from_pretrained(
        "google/flan-t5-base"
    )

    return tokenizer, model


# -------------------------
# SUMMARIZE
# -------------------------

def summarize_text(text):

    tokenizer, model = load_model()

    chunks = chunk_text(
        text
    )

    final_summary = ""

    for index, chunk in enumerate(chunks):

        print(
            f"Processing Chunk {index+1}/{len(chunks)}"
        )

        prompt = (

            "Summarize this news article briefly:\n"

            + chunk

        )

        inputs = tokenizer(

            prompt,

            return_tensors="pt",

            truncation=True,

            max_length=512

        )

        with torch.no_grad():

            outputs = model.generate(

                **inputs,

                max_new_tokens=80,

                num_beams=4,

                early_stopping=True

            )

        summary = tokenizer.decode(

            outputs[0],

            skip_special_tokens=True

        )

        final_summary += (

            summary + " "

        )

    return final_summary.strip()


# -------------------------
# KEYWORDS
# -------------------------

def extract_keywords(text):

    words = re.findall(

        r"\b[A-Z][a-z]+\b",

        text

    )

    unique = list(
        set(words)
    )

    return unique[:20]


# -------------------------
# SAVE SUMMARY
# -------------------------

def save_summary(summary):

    with open(

        "../data/transcripts/summary.txt",

        "w",

        encoding="utf-8"

    ) as file:

        file.write(
            summary
        )

    print(
        "Summary Saved Successfully"
    )


# -------------------------
# MAIN
# -------------------------

if __name__ == "__main__":

    text = load_text()

    summary = summarize_text(
        text
    )

    save_summary(
        summary
    )

    print("\nSUMMARY:\n")

    print(
        summary
    )

    print("\nKEYWORDS:\n")

    print(

        extract_keywords(
            text
        )

    )