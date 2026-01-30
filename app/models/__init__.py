from app import db
from datetime import datetime
from enum import Enum as PyEnum

class EstadoEnum(PyEnum):
    PENDIENTE = 'pendiente'
    EN_PREPARACION = 'en_preparacion'
    LISTO = 'listo'
    ENTREGADO = 'entregado'
    CANCELADO = 'cancelado'

class MetodoPagoEnum(PyEnum):
    EFECTIVO = 'efectivo'
    TARJETA = 'tarjeta'
    TRANSFERENCIA = 'transferencia'
    QR = 'qr'

class EstadoPagoEnum(PyEnum):
    PENDIENTE = 'pendiente'
    PAGADO = 'pagado'
    CANCELADO = 'cancelado'

class EstadoPreparacionEnum(PyEnum):
    PENDIENTE = 'pendiente'
    EN_PREPARACION = 'en_preparacion'
    LISTO = 'listo'

class Categoria(db.Model):
    __tablename__ = 'categories'
    
    id_categoria = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50), nullable=False)
    
    # Relaciones
    productos = db.relationship('Producto', backref='categoria', lazy=True)
    
    def __repr__(self):
        return f'<Categoria {self.nombre}>'

class Producto(db.Model):
    __tablename__ = 'products'
    
    id_producto = db.Column(db.Integer, primary_key=True)
    id_categoria = db.Column(db.Integer, db.ForeignKey('categories.id_categoria'), nullable=False)
    nombre = db.Column(db.String(100), nullable=False)
    descripcion = db.Column(db.Text)
    precio = db.Column(db.Numeric(10, 2), nullable=False)
    stock_disponible = db.Column(db.Integer, default=0)
    activo = db.Column(db.Boolean, default=True)
    
    # Relaciones
    items_orden = db.relationship('ItemOrden', backref='producto', lazy=True)
    
    def __repr__(self):
        return f'<Producto {self.nombre}>'

class Cliente(db.Model):
    __tablename__ = 'customers'
    
    id_cliente = db.Column(db.Integer, primary_key=True)
    nombre_completo = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(100))
    telefono = db.Column(db.String(20))
    puntos_lealtad = db.Column(db.Integer, default=0)
    
    # Relaciones
    ordenes = db.relationship('Orden', backref='cliente', lazy=True)
    
    def __repr__(self):
        return f'<Cliente {self.nombre_completo}>'

class Mesa(db.Model):
    __tablename__ = 'tables'
    
    id_mesa = db.Column(db.Integer, primary_key=True)
    numero = db.Column(db.String(50), nullable=False)
    codigo_qr = db.Column(db.String(50))
    zona = db.Column(db.String(50))
    estado = db.Column(db.String(1), nullable=False, default='1')
    
    # Relaciones
    ordenes = db.relationship('Orden', backref='mesa', lazy=True)
    
    def __repr__(self):
        return f'<Mesa {self.numero}>'

class Orden(db.Model):
    __tablename__ = 'orders'
    
    id_pedido = db.Column(db.Integer, primary_key=True)
    id_cliente = db.Column(db.Integer, db.ForeignKey('customers.id_cliente'))
    id_mesa = db.Column(db.Integer, db.ForeignKey('tables.id_mesa'))
    fecha_hora = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    total = db.Column(db.Numeric(10, 2), default=0)
    metodo_pago = db.Column(db.String(20))
    estado_pago = db.Column(db.String(20))
    
    # Relaciones
    items = db.relationship('ItemOrden', backref='orden', lazy=True, cascade='all, delete-orphan')
    ordenes_cocina = db.relationship('OrdenCocina', backref='orden', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Orden {self.id_pedido}>'

class ItemOrden(db.Model):
    __tablename__ = 'order_items'
    
    id_detalle = db.Column(db.Integer, primary_key=True)
    id_pedido = db.Column(db.Integer, db.ForeignKey('orders.id_pedido'), nullable=False)
    id_producto = db.Column(db.Integer, db.ForeignKey('products.id_producto'), nullable=False)
    cantidad = db.Column(db.Integer, nullable=False)
    precio_unitario = db.Column(db.Numeric(10, 2), nullable=False)
    subtotal = db.Column(db.Numeric(10, 2), nullable=False)
    
    def __repr__(self):
        return f'<ItemOrden {self.id_detalle}>'

class OrdenCocina(db.Model):
    __tablename__ = 'kitchen_orders'
    
    id_comanda = db.Column(db.Integer, primary_key=True)
    id_pedido = db.Column(db.Integer, db.ForeignKey('orders.id_pedido'), nullable=False)
    estado_preparacion = db.Column(db.String(20), default='pendiente')
    tiempo_estimado_min = db.Column(db.Integer)
    
    def __repr__(self):
        return f'<OrdenCocina {self.id_comanda}>'