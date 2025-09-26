from . import db

class Joke(db.Model):
    __tablename__ = "jokes"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    type = db.Column(db.String(50), nullable=False)
    unix_time = db.Column(db.Integer, nullable=False)
    modified = db.Column(db.Boolean, default=False)
    score = db.Column(db.Integer, default=0)
    category = db.Column(db.String(100), nullable=True)

    comments = db.relationship("Comment", backref="joke", lazy=True)
    image = db.relationship("ImageJoke", uselist=False, backref="joke", lazy=True)


class Comment(db.Model):
    __tablename__ = "comments"

    id = db.Column(db.Integer, primary_key=True)
    joke_id = db.Column(db.Integer, db.ForeignKey("jokes.id"), nullable=False)
    content = db.Column(db.Text, nullable=False)
    unix_time = db.Column(db.Integer, nullable=False)
    score = db.Column(db.Integer, default=0)
    modified = db.Column(db.Boolean, default=False)


class ImageJoke(db.Model):
    __tablename__ = "image_jokes"

    id = db.Column(db.Integer, primary_key=True)
    joke_id = db.Column(db.Integer, db.ForeignKey("jokes.id"), nullable=False, unique=True)
    img_url = db.Column(db.String(500), nullable=False)