import os
from flask import Flask, send_from_directory
from flask_cors import CORS
from extensions import login_manager

# Path to the frontend folder (one level up from /backend/)
FRONTEND_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'frontend')

def create_app():
    app = Flask(__name__, static_folder=FRONTEND_DIR, static_url_path='')
    from config import Config
    app.config.from_object(Config)

    CORS(app, supports_credentials=True)
    login_manager.init_app(app)

    from routes.auth import auth_bp
    from routes.user import user_bp
    from routes.admin import admin_bp
    from routes.payment import payment_bp

    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(user_bp, url_prefix='/api/user')
    app.register_blueprint(admin_bp, url_prefix='/api/admin')
    app.register_blueprint(payment_bp, url_prefix='/api/payment')

    # Serve frontend files at the root URL
    @app.route('/', defaults={'path': ''})
    @app.route('/<path:path>')
    def serve_frontend(path):
        target = os.path.join(FRONTEND_DIR, path)
        if os.path.isfile(target):
            return send_from_directory(FRONTEND_DIR, path)
        # Default: serve the login page
        return send_from_directory(FRONTEND_DIR, 'index.html')

    from utils.scheduler import start_scheduler
    start_scheduler(app)

    return app

if __name__ == '__main__':
    app = create_app()
    print("\n" + "="*55)
    print("  SmartPark server is running!")
    print("  Open your browser and go to:")
    print("  http://localhost:5001")
    print("="*55 + "\n")
    app.run(debug=True, port=5001)
