from flask import Flask, jsonify
import requests

app = Flask(__name__)

GITHUB_API = "https://api.github.com/users/{}/gists"

@app.route("/<username>", methods=["GET"])
def get_user_gists(username):
    response = requests.get(GITHUB_API.format(username))

    if response.status_code != 200:
        return jsonify({"error": "User not found"}), 404

    gists = response.json()

    result = []
    for gist in gists:
        result.append({
            "id": gist["id"],
            "url": gist["html_url"],
            "description": gist["description"]
        })

    return jsonify(result), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
