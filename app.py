from flask import Flask
from flask_sqlalchemy import SQLAlchemy
app = Flask(__name__)
app.config['SECRET_KEY'] = "WCCG2026"
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///nairobi.db'
db = SQLAlchemy(app)
class User(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    username=db.Column(db.String(120),nullable=False, unique=True)
    email=db.Column(db.String(140),nullable=False, unique=True)
    password=db.Column(db.String(346),nullable=False)
    role=db.Column(db.String(476),nullable=False, default='viewer')
                       
@app.route('/')
def index():
    return "NAIROBI RESEARCH $ POLICY SYSTEM"

with app.app_context():
    db.create_all()

if __name__ == '__main__':
   app.run(debug=True)
