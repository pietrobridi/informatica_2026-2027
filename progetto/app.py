from flask import Flask, request , render_template

app=Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/wordle")
def wordle ():
    return render_template("wordle.html")

@app.route("/regole")
def regole ():
    return render_template("regole.html")

@app.route("/saluta")
def saluta():
    nome = request.form["nome"]
    return render_template("nickname.html", nome=nome)


if __name__== "__main__":
    app.run(debug=True)



