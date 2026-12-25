#!/usr/bin/env python3
# Campus Library Scenario: Containerized Status Microservice

from flask import Flask

app = Flask(__name__)

@app.route("/")
def library_status():
    return "Campus Library Microservice: Online and Ready!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int("5000"), debug=True)