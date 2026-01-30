from app import db
from app.models import Producto, Categoria
from sqlalchemy import or_

class ProductoController:
    
    @staticmethod
    def get_all(page=1, per_page=10, search=None, categoria_id=None):
        query = Producto.query
        
        if search:
            query = query.filter(
                or_(
                    Producto.nombre.ilike(f'%{search}%'),
                    Producto.descripcion.ilike(f'%{search}%')
                )
            )
        
        if categoria_id:
            query = query.filter_by(id_categoria=categoria_id)
        
        return query.order_by(Producto.nombre).paginate(page=page, per_page=per_page, error_out=False)
    
    @staticmethod
    def get_by_id(id_producto):
        return Producto.query.get_or_404(id_producto)
    
    @staticmethod
    def create(data):
        producto = Producto(
            nombre=data['nombre'],
            descripcion=data.get('descripcion', ''),
            precio=data['precio'],
            id_categoria=data['id_categoria'],
            stock_disponible=data.get('stock_disponible', 0),
            activo=data.get('activo', True)
        )
        db.session.add(producto)
        db.session.commit()
        return producto
    
    @staticmethod
    def update(id_producto, data):
        producto = Producto.query.get_or_404(id_producto)
        producto.nombre = data['nombre']
        producto.descripcion = data.get('descripcion', '')
        producto.precio = data['precio']
        producto.id_categoria = data['id_categoria']
        producto.stock_disponible = data.get('stock_disponible', 0)
        producto.activo = data.get('activo', True)
        db.session.commit()
        return producto
    
    @staticmethod
    def delete(id_producto):
        producto = Producto.query.get_or_404(id_producto)
        db.session.delete(producto)
        db.session.commit()
        return True
    
    @staticmethod
    def toggle_activo(id_producto):
        producto = Producto.query.get_or_404(id_producto)
        producto.activo = not producto.activo
        db.session.commit()
        return producto

class CategoriaController:
    
    @staticmethod
    def get_all():
        return Categoria.query.order_by(Categoria.nombre).all()
    
    @staticmethod
    def get_by_id(id_categoria):
        return Categoria.query.get_or_404(id_categoria)
    
    @staticmethod
    def create(data):
        categoria = Categoria(nombre=data['nombre'])
        db.session.add(categoria)
        db.session.commit()
        return categoria
    
    @staticmethod
    def update(id_categoria, data):
        categoria = Categoria.query.get_or_404(id_categoria)
        categoria.nombre = data['nombre']
        db.session.commit()
        return categoria
    
    @staticmethod
    def delete(id_categoria):
        categoria = Categoria.query.get_or_404(id_categoria)
        db.session.delete(categoria)
        db.session.commit()
        return True