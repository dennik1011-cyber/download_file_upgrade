import json
import random
from flask import Flask, render_template

app = Flask(__name__)


@app.route("/member")
def member():
    with open("templates/members.json", encoding="utf-8") as f:
        members = json.load(f)

    random_member = random.choice(members)

    return render_template("member.html", member=random_member)


if __name__ == "__main__":
    app.run(debug=True)