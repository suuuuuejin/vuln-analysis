from flask import Flask
from routes.auth import auth_bp
from routes.users import users_bp
from routes.admin import admin_bp
from routes.files import files_bp
from routes.search import search_bp
from routes.billing import billing_bp

app = Flask(__name__)
app.config['DEBUG'] = True
app.config['SECRET_KEY'] = 'dev-secret-hardcoded'

app.register_blueprint(auth_bp, url_prefix='/auth')
app.register_blueprint(users_bp, url_prefix='/users')
app.register_blueprint(admin_bp, url_prefix='/admin')
app.register_blueprint(files_bp, url_prefix='/files')
app.register_blueprint(search_bp, url_prefix='/search')
app.register_blueprint(billing_bp, url_prefix='/billing')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
