from flask import Flask, render_template, request, session
import random as r

app = Flask(__name__)
app.secret_key = "project1-secret"


# ---------- CHECK FUNCTION ----------

def check(guess, answer):

    if guess == answer:
        return 1, ""

    elif guess > answer:
        session["message"] = "Try a smaller number"
        return 0, session["message"]

    else:
        session["message"] = "Try a greater number"
        return 0, session["message"]


# ---------- PAGE 1 ----------

@app.route("/")
def page1():
    return render_template("page1.html")


# ---------- PAGE 1 → PAGE 2 ----------

@app.route("/submit", methods=["POST"])
def submit():

    name = request.form["name"]

    session["username"] = name
    session["attempt"] = 0

    # Generate the answer ONCE
    session["answer"] = r.randint(1, 5)

    return render_template(
        "page2.html",
        name=name,
        attempt=0
    )


# ---------- PAGE 2 ----------

@app.route("/submit2", methods=["POST"])
def submit2():

    guess = int(request.form["guess"])

    # Check against the SAME answer
    check_result, message = check(guess, session["answer"])

    if check_result == 0:

        session["attempt"] += 1
        session["message1"] = "❌ Wrong guess!! Try again"

        return render_template(
            "page2.html",
            name=session["username"],
            attempt=session["attempt"],
            message1=session["message1"],
            message = session['message']
        )

    else:

        return render_template(
            "page3.html",
            name=session["username"],
            attempt=session["attempt"]
        )


# ---------- PLAY AGAIN ----------

@app.route("/play_again")
def play_again():

    session["attempt"] = 0

    # Generate a NEW answer for the new game
    session["answer"] = r.randint(1, 5)

    return render_template(
        "page2.html",
        name=session["username"],
        attempt=0
    )


# ---------- START FLASK ----------

if __name__ == "__main__":
    app.run(debug=True)