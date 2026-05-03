from flask import Flask, render_template, request
from model import predict_category

app = Flask(__name__)

def generate_summary(text, category):
    return f"This news belongs to {category}. It discusses: {text[:60]}..."

@app.route('/', methods=['GET', 'POST'])
def index():
    category = ""
    summary = ""

    if request.method == 'POST':
        news = request.form['news']
        category = predict_category(news)
        summary = generate_summary(news, category)

    return render_template("index.html", category=category, summary=summary)

if __name__ == "__main__":
    app.run(debug=True)