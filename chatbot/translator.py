from langdetect import detect
from googletrans import Translator

translator = Translator()

def translate_to_english(text):

    language = detect(text)

    if language != "en":

        translated = translator.translate(
            text,
            dest="en"
        )

        return translated.text

    return text