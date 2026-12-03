from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from data_models import db, Author, Book
from datetime import date

app = Flask(__name__)

import os

basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{os.path.join(basedir, 'data/library.sqlite')}"
db.init_app(app)


@app.route("/add_author", methods=["GET", "POST"])
def add_author():
    message = None

    if request.method == "POST":
        name = request.form["name"]
        birth_date = date.fromisoformat(request.form["birth_date"])

        death_text = request.form["date_of_death"]
        date_of_death = None
        if death_text:
            date_of_death = date.fromisoformat(death_text)

        author = Author(
            name=name,
            birth_date=birth_date,
            date_of_death=date_of_death,
        )
        db.session.add(author)
        db.session.commit()
        message = f"Author '{author.name}' was added successfully!"

    return render_template("add_author.html", message=message)

# with app.app_context():
#   db.create_all()


if __name__ == "__main__":
    app.run(debug=True)