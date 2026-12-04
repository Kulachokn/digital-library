from datetime import date

from app import app
from data_models import db, Author, Book

RESET_DATABASE = True

with app.app_context():
    if RESET_DATABASE:
        db.session.execute(db.delete(Book))
        db.session.execute(db.delete(Author))
        print("Old data removed.")

    calvino = Author(
        name="Italo Calvino",
        birth_date=date(1923, 10, 15),
        date_of_death=date(1985, 9, 19),
    )
    lispector = Author(
        name="Clarice Lispector",
        birth_date=date(1920, 12, 10),
        date_of_death=date(1977, 12, 9),
    )
    le_guin = Author(
        name="Ursula K. Le Guin",
        birth_date=date(1929, 10, 21),
        date_of_death=date(2018, 1, 22),
    )
    lem = Author(
        name="Stanislaw Lem",
        birth_date=date(1921, 9, 12),
        date_of_death=date(2006, 3, 27),
    )

    db.session.add_all([calvino, lispector, le_guin, lem])
    db.session.flush()

    books = [
        Book(isbn="9780156453806", title="Invisible Cities",
             publication_year=1972, author_id=calvino.id),
        Book(isbn="9780811219495", title="The Hour of the Star",
             publication_year=1977, author_id=lispector.id),
        Book(isbn="9780441478125", title="The Left Hand of Darkness",
             publication_year=1969, author_id=le_guin.id),
        Book(isbn="9780156027601", title="Solaris",
             publication_year=1961, author_id=lem.id),
    ]

    db.session.add_all(books)
    db.session.commit()
    print("Test data added!")
