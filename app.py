from flask import Flask, request, jsonify
from textblob import TextBlob

app = Flask(__name__)

@app.route('/')
def home():
    return "<h3>Hello! My AI is ready. Call /analyze to use it.</h3>"

@app.route('/analyze', methods=['GET'])
def analyze():
    text = request.args.get('text', '')
    if not text:
        return jsonify({'error': 'No text provided'}), 400

    blob = TextBlob(text)
    sentiment = blob.sentiment.polarity

    if sentiment > 0:
        result = "Positive 😊"
    elif sentiment < 0:
        result = "Negative 😠"
    else:
        result = "Neutral 😐"

    return jsonify({
        'text': text,
        'score': sentiment,
        'result': result
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80)
