from flask import Flask, render_template

app = Flask(__name__)

# Простые данные о персонажах
characters = {
    "light": {
        "name": "Лайт Ягами",
        "role": "Главный герой, гениальный школьник, получивший Тетрадь смерти.",
    },
    "l": {
        "name": "L (Эл)",
        "role": "Таинственный детектив, пытающийся раскрыть личность Киры.",
    },
    "misa": {
        "name": "Миса Аманэ",
        "role": "Популярная модель и вторая обладательница Тетради смерти.",
    },
}

@app.route("/")
def index():
    return render_template("index.html", characters=characters)

@app.route("/character/<code>")
def character_page(code):
    character = characters.get(code)
    if not character:
        return "Персонаж не найден", 404
    return render_template("character.html", character=character)

if __name__ == "__main__":
    app.run(debug=True)
