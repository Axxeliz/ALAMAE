from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

# Inicialización global de extensiones
db = SQLAlchemy()
migrate = Migrate()

def create_app():
    #Crea y configura la aplicación Flask.
    app = Flask(__name__)
    app.config.from_object("app.config.Config")

    # Inicialización de base de datos y migraciones
    db.init_app(app)
    migrate.init_app(app, db)

    # Importar y registrar las rutas
    from app.routes.main_routes import main
    from app.routes.product_routes import product_bp
    from app.routes.cart_routes import cart_bp

    app.register_blueprint(main)
    app.register_blueprint(product_bp)
    app.register_blueprint(cart_bp)

    return app
