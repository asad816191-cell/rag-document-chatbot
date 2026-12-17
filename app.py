from flask import Flask, request, jsonify, render_template
from rag import ask

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/ask", methods=["POST"])
def ask_route():
    question = request.json.get("question", "")
    answer, sources = ask(question)
    return jsonify({"answer": answer, "sources": sources})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)