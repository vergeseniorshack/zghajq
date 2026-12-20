# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
import hashlib


def fingerprint(data):
    return hashlib.new("sha256", data).hexdigest().encode("ascii")


if __name__ == "__main__":
    print(fingerprint(b"x"))
