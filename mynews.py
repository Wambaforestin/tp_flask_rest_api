from flask import Flask

app = Flask(__name__)

fake_news_db = [
    f"Title : fake news {i}" for i in range(10)
]

@app.get("/")
def index():
    app.logger.info("Index endpoint called")
    return {}

@app.get("/fakenews")
def get_fake_news():
    app.logger.info("Fake news endpoint called")
    return fake_news_db