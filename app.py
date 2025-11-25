from flask import Flask, render_template, request, session, jsonify
import random

app = Flask(__name__)
app.secret_key = "secret123"

word_bank = {
    "cat": "A common household pet that says meow",
    "dog": "A loyal animal often called man's best friend",
    "sun": "The star at the center of our solar system",
    "tree": "A tall plant with branches and leaves",
    "book": "A collection of pages you can read",
    "fish": "An animal that lives underwater",
    "star": "A glowing ball of gas seen in the night sky",
    "ball": "Round object used to play many sports",
    "rain": "Water falling from the sky",
    "cake": "A sweet dessert, often eaten at birthdays",
    "banana": "A long yellow fruit",
    "flower": "A colorful part of a plant that blooms",
    "rocket": "A vehicle that travels into space",
    "jungle": "A dense forest with wild animals",
    "castle": "A large building often seen in fairy tales",
    "planet": "A large object that orbits a star",
    "desert": "A dry, sandy region",
    "puzzle": "A game where you arrange pieces to solve",
    "guitar": "A musical instrument with strings",
    "dragon": "A mythical fire-breathing creature",
    "adventure": "An exciting journey or experience",
    "crocodile": "A large reptile found in rivers",
    "elephant": "The largest land animal",
    "telescope": "A tool used to look at distant stars",
    "butterfly": "A colorful flying insect",
    "chocolate": "A sweet treat made from cocoa",
    "discovery": "Finding something new",
    "lightning": "A bright flash during storms",
    "triangle": "A shape with 3 sides",
    "treasure": "Valuable items often hidden in stories"
}

@app.route("/")
def home():
    word, hint = random.choice(list(word_bank.items()))
    session["word"] = word
    session["hint"] = hint
    session["guessedWord"] = ["_"] * len(word)
    session["attempts"] = 10
    session["guessed_letters"] = []

    return render_template("index.html", hint=hint, guessedWord=session["guessedWord"])


@app.route("/guess", methods=["POST"])
def guess():
    guess = request.form["letter"].lower()
    word = session["word"]
    hint = session["hint"]
    guessedWord = session["guessedWord"]
    attempts = session["attempts"]
    guessed_letters = session["guessed_letters"]

    if not guess.isalpha() or len(guess) != 1:
        return jsonify({
            "message": "Enter only one alphabet!",
            "guessedWord": guessedWord,
            "attempts": attempts,
            "done": False
        })

    if guess in guessed_letters:
        return jsonify({
            "message": "Already guessed!",
            "guessedWord": guessedWord,
            "attempts": attempts,
            "done": False
        })

    guessed_letters.append(guess)

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                guessedWord[i] = guess
        message = "Correct!"
    else:
        attempts -= 1
        session["attempts"] = attempts
        message = f"Wrong! Attempts left: {attempts}"

    session["guessedWord"] = guessedWord

    if "_" not in guessedWord:
        return jsonify({
            "message": f"🎉 You guessed it! The word was: {word}",
            "guessedWord": guessedWord,
            "attempts": attempts,
            "done": True
        })

    if attempts == 0:
        return jsonify({
            "message": f"😢 Out of attempts! The word was: {word}",
            "guessedWord": guessedWord,
            "attempts": attempts,
            "done": True
        })

    return jsonify({
        "message": message,
        "guessedWord": guessedWord,
        "attempts": attempts,
        "done": False
    })

@app.route("/restart", methods=["POST"])
def restart():
    word, hint = random.choice(list(word_bank.items()))
    session["word"] = word
    session["hint"] = hint
    session["guessedWord"] = ["_"] * len(word)
    session["attempts"] = 10
    session["guessed_letters"] = []
    return jsonify({
        "message": "New game started!",
        "guessedWord": session["guessedWord"],
        "attempts": session["attempts"],
        "hint": hint,
        "done": False
    })


if __name__ == "__main__":
    app.run(debug=True)
