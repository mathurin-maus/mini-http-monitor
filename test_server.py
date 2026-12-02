from flask import Flask
import time

app = Flask(__name__)

@app.get("/ok")
def ok():
    return "OK", 200

@app.get("/unavailable")
def unavailable():
    return "Unavailable", 503


@app.get("/slow")
def slow():
    time.sleep(5)
    return "Slow", 200