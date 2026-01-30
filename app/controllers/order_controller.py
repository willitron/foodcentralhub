from app import db
from app.models import Orden, ItemOrden, OrdenCocina, Producto, Cliente, Mesa
from datetime import datetime
from sqlalchemy import desc

class OrdenController:
    
    @staticmethod
    def get_all(page=1, per_page=10, estado_pago=None):
        query = Orden.query
        
        if estado_pago:
            query = query.filter_by(estado_pago=estado_pago)
        
        return query.order_by(desc(Orden.fecha_hora)).paginate(page=page, per_page=per_page, error_out=False)
    
    @staticmethod
    def get_by_id(id_pedido):
        return Orden.query.get_or_404(id_pedido)
    
    @staticmethod
    def create(data):
        orden = Orden(
            id_cliente=data.get('id_cliente'),
            id_mesa=data.get('id_mesa'),
            fecha_hora=datetime.utcnow(),
            metodo_pago=data.get('metodo_pago', 'efectivo'),
            estado_pago=data.get('estado_pago', 'pendiente'),
            total=0
        )
        db.session.add(orden)
        db.session.flush()  
        
        total = 0
        items = data.get('items', [])
        for item_data in items:
            producto = Producto.query.get(item_data['id_producto'])
            if producto:
                subtotal = float(producto.precio) * item_data['cantidad']
                item = ItemOrden(
                    id_pedido=orden.id_pedido,
                    id_producto=producto.id_producto,
                    cantidad=item_data['cantidad'],
                    precio_unitario=producto.precio,
                    subtotal=subtotal
                )
                db.session.add(item)
                total += subtotal
        
        orden.total = total
        
        orden_cocina = OrdenCocina(
            id_pedido=orden.id_pedido,
            estado_preparacion='pendiente',
            tiempo_estimado_min=data.get('tiempo_estimado_min', 20)
        )
        db.session.add(orden_cocina)
        
        db.session.commit()
        return orden
    
    @staticmethod
    def update_estado_pago(id_pedido, estado_pago):
        orden = Orden.query.get_or_404(id_pedido)
        orden.estado_pago = estado_pago
        db.session.commit()
        return orden
    
    @staticmethod
    def delete(id_pedido):
        orden = Orden.query.get_or_404(id_pedido)
        db.session.delete(orden)
        db.session.commit()
        return True
    
    @staticmethod
    def get_ventas_del_dia():
        hoy = datetime.utcnow().date()
        ordenes = Orden.query.filter(
            db.func.date(Orden.fecha_hora) == hoy,
            Orden.estado_pago == 'pagado'
        ).all()
        total = sum(float(orden.total) for orden in ordenes)
        return {
            'cantidad': len(ordenes),
            'total': total
        }

class ClienteController:
    
    @staticmethod
    def get_all(page=1, per_page=10, search=None):
        query = Cliente.query
        
        if search:
            query = query.filter(
                Cliente.nombre_completo.ilike(f'%{search}%')
            )
        
        return query.order_by(Cliente.nombre_completo).paginate(page=page, per_page=per_page, error_out=False)
    
    @staticmethod
    def get_by_id(id_cliente):
        return Cliente.query.get_or_404(id_cliente)
    
    @staticmethod
    def create(data):
        cliente = Cliente(
            nombre_completo=data['nombre_completo'],
            email=data.get('email'),
            telefono=data.get('telefono'),
            puntos_lealtad=data.get('puntos_lealtad', 0)
        )
        db.session.add(cliente)
        db.session.commit()
        return cliente
    
    @staticmethod
    def update(id_cliente, data):
        cliente = Cliente.query.get_or_404(id_cliente)
        cliente.nombre_completo = data['nombre_completo']
        cliente.email = data.get('email')
        cliente.telefono = data.get('telefono')
        cliente.puntos_lealtad = data.get('puntos_lealtad', 0)
        db.session.commit()
        return cliente
    
    @staticmethod
    def delete(id_cliente):
        cliente = Cliente.query.get_or_404(id_cliente)
        db.session.delete(cliente)
        db.session.commit()
        return True

class MesaController:
    
    @staticmethod
    def get_all():
        return Mesa.query.order_by(Mesa.numero).all()
    
    @staticmethod
    def get_by_id(id_mesa):
        return Mesa.query.get_or_404(id_mesa)
    
    @staticmethod
    def create(data):
        mesa = Mesa(
            numero=data['numero'],
            codigo_qr=data.get('codigo_qr'),
            zona=data.get('zona'),
            estado=data.get('estado', '1')
        )
        db.session.add(mesa)
        db.session.commit()
        return mesa