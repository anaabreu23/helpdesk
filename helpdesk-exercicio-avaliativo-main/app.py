from flask import Flask
from database import db
from routers.routers import bp

app = Flask(__name__)
app.config['SECRET_KEY'] = 'minhachavesupersecretaqueninguemnuncavaidescobrirquale'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///help_desk.db'
app.json.ensure_ascii = False 

db.init_app(app)

with app.app_context():
    db.create_all()

app.register_blueprint(bp)

if __name__ == '__main__':
    app.run(debug=True)