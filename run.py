from flask import Flask, render_template, request, redirect, url_for
from app import db
from app.models import Comment, ImageJoke, Joke
import time
from datetime import datetime

app = Flask(__name__, static_folder="app/static")
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///site.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db.init_app(app)

@app.route("/")
def index():
    jokes = Joke.query.all()
    for joke in jokes:
        joke.readable_time = datetime.fromtimestamp(joke.unix_time).strftime("%Y-%m-%d %H:%M")
    return render_template("index.html", jokes=jokes)

@app.route("/jokes/new", methods=["GET", "POST"])
def create_joke():
    if request.method == "POST":
        title = request.form["title"]
        content = request.form["content"]
        type_ = request.form.get("type", "text")
        category = request.form.get("category")
        img_url = request.form.get("img_url")
        joke = Joke(
            title=title,
            content=content,
            type=type_,
            unix_time=int(time.time()),
            score=0,
            category=category
        )
        db.session.add(joke)
        db.session.commit()

        if img_url:
            image_joke = ImageJoke(joke_id=joke.id, img_url=img_url)
            db.session.add(image_joke)
            db.session.commit()
    return redirect(url_for("index"))


@app.route("/jokes/<int:joke_id>")
def show_joke(joke_id):
    joke = Joke.query.get_or_404(joke_id)
    joke.readable_time = datetime.fromtimestamp(joke.unix_time).strftime("%Y-%m-%d %H:%M")
    
    comments = Comment.query.filter_by(joke_id=joke.id).order_by(Comment.unix_time.desc()).all()
    for c in comments:
        c.readable_time = datetime.fromtimestamp(c.unix_time).strftime("%Y-%m-%d %H:%M")
    
    return render_template("show_joke.html", joke=joke, comments=comments)

@app.route("/jokes/<int:joke_id>/edit", methods=["POST"])
def edit_joke(joke_id):
    joke = Joke.query.get_or_404(joke_id)
    joke.title = request.form["title"]
    joke.content = request.form["content"]
    joke.modified = True
    db.session.commit()
    return redirect(request.referrer or url_for("index"))

@app.route("/jokes/<int:joke_id>/delete", methods=["POST"])
def delete_joke(joke_id):
    joke = Joke.query.get_or_404(joke_id)
    db.session.delete(joke)
    db.session.commit()
    return redirect(url_for("index"))

@app.route("/comments/new/<int:joke_id>", methods=["POST"])
def create_comment(joke_id):
    content = request.form["content"]
    comment = Comment(
        joke_id=joke_id,
        content=content,
        unix_time=int(time.time()),
        score=0,
        modified=False
    )
    db.session.add(comment)
    db.session.commit()
    return redirect(url_for("show_joke", joke_id=joke_id))

@app.route("/comments/<int:comment_id>/edit", methods=["POST"])
def edit_comment(comment_id):
    comment = Comment.query.get_or_404(comment_id)
    comment.content = request.form["content"]
    comment.modified = True
    db.session.commit()
    return redirect(url_for("show_joke", joke_id=comment.joke_id))

@app.route("/comments/<int:comment_id>/delete", methods=["POST"])
def delete_comment(comment_id):
    comment = Comment.query.get_or_404(comment_id)
    joke_id = comment.joke_id
    db.session.delete(comment)
    db.session.commit()
    return redirect(url_for("show_joke", joke_id=joke_id))

@app.route("/jokes/<int:joke_id>/upvote", methods=["POST"])
def upvote_joke(joke_id):
    joke = Joke.query.get_or_404(joke_id)
    joke.score += 1
    db.session.commit()
    return {"score": joke.score}

@app.route("/jokes/<int:joke_id>/downvote", methods=["POST"])
def downvote_joke(joke_id):
    joke = Joke.query.get_or_404(joke_id)
    joke.score -= 1
    db.session.commit()
    return {"score": joke.score}

@app.route("/comments/<int:comment_id>/upvote", methods=["POST"])
def upvote_comment(comment_id):
    comment = Comment.query.get_or_404(comment_id)
    comment.score += 1
    db.session.commit()
    return {"score": comment.score}


@app.route("/comments/<int:comment_id>/downvote", methods=["POST"])
def downvote_comment(comment_id):
    comment = Comment.query.get_or_404(comment_id)
    comment.score -= 1
    db.session.commit()
    return {"score": comment.score}




if __name__ == "__main__":
    app.run(debug=True)
