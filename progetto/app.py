from flask import Flask, render_template 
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


if __name__== "__main__":
    app.run(debug=True)



