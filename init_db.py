from app import create_app, db
from app.models import Joke, Comment, ImageJoke

app = create_app()

with app.app_context():
    db.drop_all()
    db.create_all()
    print("✅ Database created: site.db")