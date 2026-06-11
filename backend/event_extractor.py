import json
import spacy
from nltk.sentiment import SentimentIntensityAnalyzer
import nltk


nltk.download("vader_lexicon")

nlp = spacy.load(
    "en_core_web_sm"
)


def load_summary():

    with open(

        "../data/transcripts/summary.txt",

        "r",

        encoding="utf-8"

    ) as file:

        return file.read()


def extract_entities(text):

    doc = nlp(text)

    people = []
    orgs = []
    places = []

    for ent in doc.ents:

        if ent.label_ == "PERSON":

            people.append(
                ent.text
            )

        elif ent.label_ == "ORG":

            orgs.append(
                ent.text
            )

        elif ent.label_ in [

            "GPE",

            "LOC"

        ]:

            places.append(
                ent.text
            )

    return {

        "people":
        list(set(people)),

        "organizations":
        list(set(orgs)),

        "places":
        list(set(places))
    }


def sentiment(text):

    sia = SentimentIntensityAnalyzer()

    score = sia.polarity_scores(
        text
    )

    compound = score[
        "compound"
    ]

    if compound > 0.2:

        return "positive"

    elif compound < -0.2:

        return "negative"

    else:

        return "neutral"


def category(text):

    text = text.lower()

    if any(

        word in text

        for word in [

            "election",

            "minister",

            "government",

            "parliament"

        ]

    ):

        return "politics"

    elif any(

        word in text

        for word in [

            "china",

            "war",

            "border",

            "international"

        ]

    ):

        return "international"

    elif any(

        word in text

        for word in [

            "stock",

            "economy",

            "market"

        ]

    ):

        return "economy"

    return "general"


def save_event(data):

    with open(

        "../data/transcripts/event.json",

        "w",

        encoding="utf-8"

    ) as file:

        json.dump(

            data,

            file,

            indent=4

        )


if __name__ == "__main__":

    text = load_summary()

    entities = extract_entities(
        text
    )

    event = {

        **entities,

        "sentiment":
        sentiment(text),

        "category":
        category(text)
    }

    save_event(
        event
    )

    print(

        json.dumps(

            event,

            indent=4

        )

    )