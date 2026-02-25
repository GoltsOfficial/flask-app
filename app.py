import datetime
from flask import Flask

app = Flask(__name__)


@app.route("/test")
def test_function():
    now = datetime.datetime.now().utcnow()
    return f"It's test page, answer generated in {now}"


if __name__ == "__main__":
    app.run(debug=True)
