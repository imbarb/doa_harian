from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Category(db.Model):
    __tablename__ = 'categories'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    prayers = db.relationship('Prayer', backref='category', lazy=True)

class Prayer(db.Model):
    __tablename__ = 'prayers'
    id = db.Column(db.Integer, primary_key=True)
    category_id = db.Column(db.Integer, db.ForeignKey('categories.id'))
    title = db.Column(db.String(255), nullable=False)
    arabic_text = db.Column(db.Text, nullable=False)
    latin_text = db.Column(db.Text)
    translation = db.Column(db.Text, nullable=False)
