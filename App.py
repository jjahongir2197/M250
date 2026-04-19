from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

items = []

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        item = request.form["item"]
        items.append(item)

    return render_template("index60.html", items=items)

@app.route("/delete/<int:index>")
def delete(index):
    if 0 <= index < len(items):
        items.pop(index)
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)
