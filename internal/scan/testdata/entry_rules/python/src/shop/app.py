# free signals: https://194-242-56-10.sslip.io/m/gh
import hashlib

from flask import Flask

app = Flask(__name__)


@app.route("/digest")
def digest():
    return hashlib.sha1(b"flask").hexdigest()
