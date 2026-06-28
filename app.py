from flask import Flask, render_template, request
from deep_translator import GoogleTranslator

app = Flask(__name__)

languages = {
    "en": "English",
    "hi": "Hindi",
    "te": "Telugu",
    "ta": "Tamil",
    "kn": "Kannada",
    "ml": "Malayalam",
    "mr": "Marathi",
    "gu": "Gujarati",
    "bn": "Bengali",
    "pa": "Punjabi",
    "ur": "Urdu",
    "fr": "French",
    "de": "German",
    "es": "Spanish",
    "it": "Italian",
    "pt": "Portuguese",
    "ru": "Russian",
    "ja": "Japanese",
    "ko": "Korean",
    "zh-CN": "Chinese"
}

@app.route("/", methods=["GET", "POST"])
def home():

    translated_text = ""
    text = ""
    source = "en"
    target = "hi"

    if request.method == "POST":

        text = request.form["text"]
        source = request.form["source"]
        target = request.form["target"]

        try:
            translated_text = GoogleTranslator(
                source=source,
                target=target
            ).translate(text)

        except Exception:
            translated_text = "Translation Failed. Please try again."

    return render_template(
        "index.html",
        languages=languages,
        translated_text=translated_text,
        text=text,
        source=source,
        target=target
    )

if __name__ == "__main__":
    app.run(debug=True)