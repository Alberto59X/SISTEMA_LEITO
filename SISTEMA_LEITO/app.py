from flask import Flask
from routes.auth_routes import auth_routes
from routes.admission_routes import admission_routes
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)

app.register_blueprint(auth_routes)
app.register_blueprint(admission_routes)

if __name__ == "__main__":
    app.run(debug=True)
