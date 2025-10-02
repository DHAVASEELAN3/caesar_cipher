from flask import Flask, render_template, request

app = Flask(__name__)

# Caesar cipher function
def caesar(text, shift, mode):
    if mode == 'decrypt':
        shift = -shift
    result = ""
    for char in text:
        if char.isalpha():
            start = ord('a') if char.islower() else ord('A')
            shifted = (ord(char) - start + shift) % 26 + start
            result += chr(shifted)
        else:
            result += char
    return result

@app.route("/", methods=["GET", "POST"])
def index():
    result = ""
    if request.method == "POST":
        text = request.form.get("message")
        shift = int(request.form.get("shift", 0))
        mode = request.form.get("mode")
        result = caesar(text, shift, mode)
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
