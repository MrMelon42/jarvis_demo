import re


def clean_response(text):

    # Remove known Vision model artifacts
    unwanted = [
        "<OCR/>",
        "<image>",
        "</image>",
        "ር",
        "ለን"
    ]

    for item in unwanted:
        text = text.replace(item, "")


    # Remove repeated punctuation
    text = re.sub(r"\.{3,}", ".", text)

    # Remove OCR artifacts
    for item in [
        "<OCR/>",
        "ር",
        "ለን"
    ]:
        text = text.replace(item, "")

    # Remove fake conversation continuation
    text = re.split(
        r"\n(User:|Assistant:)",
        text
    )[0]


    # Remove repeated spaces
    text = " ".join(text.split())

    stops = [
        "User:",
        "Assistant:",
        "JARVIS:",
        "JARVIS JARVIS"
    ]

    for stop in stops:
        if stop in text:
            text = text.split(stop)[0]

    # remove model pretending to be system
    bad_starts=[
        "The user is",
        "User:",
        "Assistant:",
    ]

    for x in bad_starts:
        if text.startswith(x):
            text=text.replace(x,"",1)


    return text.strip()