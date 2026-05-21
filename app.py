from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

ration_items = []

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/add_item", methods=["POST"])
def add_item():
    data = request.json
    item = data.get("item")

    if item:
        ration_items.append(item)

    return jsonify({
        "success": True,
        "items": ration_items
    })


if __name__ == "__main__":
    app.run(debug=True)
