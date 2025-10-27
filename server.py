from flask import Flask, jsonify
from flask_cors import CORS
from config import Config
from extensions import db, jwt

# Blueprints
from routes.index import index_bp
from routes.me import me_bp
from routes.auth import auth_bp
from routes.ai import ai_bp
from routes.home import home_bp
from routes.restaurant import restaurant_bp
from routes.logs import logs_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Init extension
    CORS(app, resources={r"/api/*": {"origins": "*"}})
    db.init_app(app)
    jwt.init_app(app)

    # Models（DB作成用）
    from models.user import User, Log
    with app.app_context():
        db.create_all()

    # Routing
    app.register_blueprint(index_bp, url_prefix="/api")
    app.register_blueprint(me_bp, url_prefix="/api")
    app.register_blueprint(auth_bp, url_prefix="/api")
    app.register_blueprint(ai_bp, url_prefix="/api")
    app.register_blueprint(home_bp, url_prefix="/api")
    app.register_blueprint(restaurant_bp, url_prefix="/api")
    app.register_blueprint(logs_bp, url_prefix="/api")

    # Health check
    @app.route("/api/health")
    def health():
        return jsonify({"status": "ok"})

    return app


if __name__ == "__main__":
    app = create_app()
    print("🌟 Flask JSON API 起動")
    app.run(host="0.0.0.0", port=5000, debug=True)