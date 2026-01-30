from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import Config

db = SQLAlchemy()

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)

    from app.views.main_views import main_bp
    from app.views.product_views import product_bp
    from app.views.order_views import order_bp
    from app.views.customer_views import customer_bp
    from app.views.kitchen_views import kitchen_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(product_bp, url_prefix='/products')
    app.register_blueprint(order_bp, url_prefix='/orders')
    app.register_blueprint(customer_bp, url_prefix='/customers')
    app.register_blueprint(kitchen_bp, url_prefix='/kitchen')

    from app.models import Categoria, Producto, Cliente, Mesa

    @app.cli.command("init-db")
    def init_db():
        db.drop_all()
        db.create_all()

        categorias = [
            Categoria(nombre='Entradas'),
            Categoria(nombre='Platos Principales'),
            Categoria(nombre='Bebidas'),
            Categoria(nombre='Postres'),
            Categoria(nombre='Ensaladas')
        ]
        db.session.add_all(categorias)
        db.session.commit()

        productos = [
            Producto(nombre='Sopa de Mani', descripcion='Deliciosa sopa típica boliviana', precio=25.00, id_categoria=1, stock_disponible=50, activo=True),
            Producto(nombre='Empanadas de Queso', descripcion='3 unidades', precio=15.00, id_categoria=1, stock_disponible=100, activo=True),
            Producto(nombre='Silpancho', descripcion='Con arroz, papas y ensalada', precio=35.00, id_categoria=2, stock_disponible=30, activo=True),
        ]
        db.session.add_all(productos)

        clientes = [
            Cliente(nombre_completo='Juan Pérez', email='juan@email.com', telefono='70123456', puntos_lealtad=50),
            Cliente(nombre_completo='María García', email='maria@email.com', telefono='71234567', puntos_lealtad=120),
        ]
        db.session.add_all(clientes)

        mesas = [
            Mesa(numero='1', zona='Terraza', estado='1'),
            Mesa(numero='2', zona='Interior', estado='1'),
        ]
        db.session.add_all(mesas)

        db.session.commit()
        print('Base de datos creada con datos de prueba')

    return app
