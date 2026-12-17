from flask import Flask, jsonify
from app.database import db

def create_app(test_config=None): 
    app = Flask(__name__) 
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tasks.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    if test_config is not None: 
        app.config.update(test_config) 

    db.init_app(app)


    @app.errorhandler(404)
    def not_found(e): 
        return jsonify({"message": "Recurso nao encontrado."}), 404

    with app.app_context(): 
        from app import models 
        db.create_all()

        from app.routes import bp as routes_bp 
        app.register_blueprint(routes_bp)

    return app 

