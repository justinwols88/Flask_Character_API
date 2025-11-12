# app.py
from flask import Flask, jsonify, render_template

app = Flask(__name__)

# @app.route('/')
# def home():
#   return "Welcome to the Character API"

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/character')
def character():
    return jsonify({
        "name": "Zara",
        "power": "Fireballs",
        "health": 100
    })

@app.route('/hero')
def hero():
    return jsonify({
        "name": "Nova",
        "power": "Healing Light",
        "quote": "Hope is never lost."
    })

@app.route('/villain')
def villain():
    return jsonify({
        "name": "Obsidian",
        "power": "Shadow Clones",
        "quote": "Chaos is my playground."
    })

@app.route('/villain/taunt')
def villain_taunt():
    return "Obsidian says: 'You dare challenge me?'"

@app.route('/hero/attack')
def hero_attack():
    return "Nova launches a healing beam!"

if __name__ == '__main__':
    app.run(debug=True)