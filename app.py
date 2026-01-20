import utils.http_session
import utils.transport
import utils.session
from models.report import Report
from models.request import Request
from models.milk_batch import MilkBatch
from models.donation import Donation
from models.donor import Donor
from models.user import User
from flask import Flask
from models import db
import os

app = Flask(__name__)

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + \
    os.path.join(BASE_DIR, 'milkbank.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)


with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)
