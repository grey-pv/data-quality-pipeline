from flask import Flask, jsonify
from dotenv import load_dotenv
from extensions import db
from routes import bp
import os

load_dotenv()

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
app.json.sort_keys = False

db.init_app(app)
app.register_blueprint(bp)


@app.route('/')
def index():
    return 'Hello World'


if __name__ == '__main__':
    with app.app_context():
        from models import Run, QualityMetric
        db.create_all()
    app.run(debug=True)
