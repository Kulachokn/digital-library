from flask import Flask, render_template, request
from data_models import db, Author, Book
from datetime import date

app = Flask(__name__)

import os

basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{os.path.join(basedir, 'data/library.sqlite')}"
db.init_app(app)


@app.route("/")
def home():
    search = request.args.get("search", "")
    sort = request.args.get("sort", "title")

    query = db.select(Book)

    if search:
        query = query.where(Book.title.icontains(search))

    if sort == "author":
        query = query.join(Author).order_by(Author.name, Book.title)
    else:
        query = query.order_by(Book.title)

    books = db.session.execute(query).scalars().all()

    return render_template("home.html", books=books)


@app.route("/add_author", methods=["GET", "POST"])
def add_author():
    message = None

    try:
        if request.method == "POST":
            name = request.form["name"]
            birth_date = date.fromisoformat(request.form["birthdate"])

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
    except ValueError:
        message = "Invalid date. Please check the day and month."

    return render_template("add_author.html", message=message)


@app.route("/add_book", methods=["GET", "POST"])
def add_book():
    message = None

    if request.method == "POST":
        book = Book(
            isbn=request.form["isbn"],
            title=request.form["title"],
            publication_year=int(request.form["publication_year"]),
            author_id=int(request.form["author_id"]),
        )
        db.session.add(book)
        db.session.commit()
        message = f"Book '{book.title}' was added successfully!"

    authors = db.session.execute(
        db.select(Author).order_by(Author.name)
    ).scalars().all()

    return render_template("add_book.html", authors=authors, message=message)


# with app.app_context():
#   db.create_all()


if __name__ == "__main__":
    #     app.run(debug=True)
    app.run(debug=True, port=5001)
