from flask import Blueprint, render_template
from app.controllers.order_controller import OrdenController
from app.controllers.product_controller import ProductoController
from app.controllers.kitchen_controller import CocinaController
from app.models import Producto, Orden, Cliente

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    # Estadísticas para el dashboard
    ventas_hoy = OrdenController.get_ventas_del_dia()
    productos_activos = Producto.query.filter_by(activo=True).count()
    total_clientes = Cliente.query.count()
    ordenes_pendientes = Orden.query.filter_by(estado_pago='pendiente').count()
    
    stats_cocina = CocinaController.get_estadisticas()
    
    # Últimas órdenes
    ultimas_ordenes = Orden.query.order_by(Orden.fecha_hora.desc()).limit(5).all()
    
    return render_template('index.html',
                         ventas_hoy=ventas_hoy,
                         productos_activos=productos_activos,
                         total_clientes=total_clientes,
                         ordenes_pendientes=ordenes_pendientes,
                         stats_cocina=stats_cocina,
                         ultimas_ordenes=ultimas_ordenes)