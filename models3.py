from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Friends(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    firstN = db.Column(db.String(100), nullable=False)
    lastN = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Float, nullable=False)

    def __repr__(self):
        return f'<Product {self.name}>'