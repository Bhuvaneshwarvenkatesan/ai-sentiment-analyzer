from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <h1>AI Sentiment Analyzer</h1>

    <form method="POST" action="/analyze">
        <textarea name="review" rows="5" cols="50"></textarea>
        <br><br>
        <button type="submit">Analyze</button>
    </form>
    '''

@app.route('/analyze', methods=['POST'])
def analyze():

    text = request.form['review'].lower()

    positive_words = [
        "good",
        "great",
        "excellent",
        "amazing",
        "happy",
        "love"
    ]

    negative_words = [
        "bad",
        "poor",
        "terrible",
        "worst",
        "hate",
        "sad"
    ]

    positive_score = sum(word in text for word in positive_words)
    negative_score = sum(word in text for word in negative_words)

    if positive_score > negative_score:
        sentiment = "Positive"
    elif negative_score > positive_score:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    return f"<h2>Sentiment: {sentiment}</h2><br><a href='/'>Try Again</a>"

if __name__ == "__main__":
    app.run(debug=True)