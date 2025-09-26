from flask import Flask, render_template, request, redirect, url_for
from app import db
from app.models import Comment, ImageJoke, Joke
import time
from datetime import datetime
import os

app = Flask(__name__, static_folder="app/static")
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///site.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif", "webp"}
db.init_app(app)

@app.route("/")
def index():
    jokes = Joke.query.all()
    for joke in jokes:
        joke.readable_time = datetime.fromtimestamp(joke.unix_time).strftime("%Y-%m-%d %H:%M")
    return render_template("index.html", jokes=jokes)


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route("/jokes/new", methods=["GET", "POST"])
def create_joke():
    if request.method == "POST":
        title = request.form["title"]
        content = request.form["content"]
        joke_type = request.form.get("type", "text")
        category = request.form.get("category")

        joke = Joke(
            title=title,
            content=content,
            type=joke_type,
            unix_time=int(time.time()),
            score=0,
            category=category
        )
        db.session.add(joke)
        db.session.commit() 
    
    return redirect(url_for("index"))

@app.route("/jokes/newImageJoke", methods=["POST"])
def create_image_joke():
    title = request.form["title"]
    category = request.form.get("category")
    img_file = request.files.get("img_url")

    if not img_file or not img_file.filename or not allowed_file(img_file.filename):
        return redirect(url_for("index"))

    joke = Joke(
        title=title,
        content="", 
        type="image",
        unix_time=int(time.time()),
        score=0,
        category=category
    )

    db.session.add(joke)
    db.session.commit()

    import os, uuid
    
    file_extension = img_file.filename.rsplit(".", 1)[1].lower()
    filename = str(uuid.uuid4()) + "." + file_extension
    upload_dir = os.path.join("app", "static", "uploads")
    os.makedirs(upload_dir, exist_ok=True)
    filepath = os.path.join(upload_dir, filename)
    
    try:
        img_file.save(filepath)
    except Exception as e:
        db.session.delete(joke)
        db.session.commit()
        return redirect(url_for("index"))

    image_joke = ImageJoke(
        joke_id=joke.id,
        img_url=filename
    )
    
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
    Comment.query.filter_by(joke_id=joke.id).delete()
    if joke.image:
        img_path = os.path.join(app.root_path, "app", "static", "uploads", joke.image.img_url)
        os.remove(img_path)
        db.session.delete(joke.image)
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
