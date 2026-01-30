from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from app.controllers.order_controller import OrdenController, ClienteController, MesaController
from app.controllers.product_controller import ProductoController

order_bp = Blueprint('orders', __name__)

@order_bp.route('/')
def index():
    page = request.args.get('page', 1, type=int)
    estado_pago = request.args.get('estado_pago')
    
    ordenes = OrdenController.get_all(page=page, estado_pago=estado_pago)
    
    return render_template('orders/index.html', ordenes=ordenes, estado_pago=estado_pago)

@order_bp.route('/new', methods=['GET', 'POST'])
def new():
    if request.method == 'POST':
        try:
            # Recoger items del formulario
            items = []
            producto_ids = request.form.getlist('producto_id[]')
            cantidades = request.form.getlist('cantidad[]')
            
            for producto_id, cantidad in zip(producto_ids, cantidades):
                if producto_id and cantidad:
                    items.append({
                        'id_producto': int(producto_id),
                        'cantidad': int(cantidad)
                    })
            
            data = {
                'id_cliente': int(request.form['id_cliente']) if request.form.get('id_cliente') else None,
                'id_mesa': int(request.form['id_mesa']) if request.form.get('id_mesa') else None,
                'metodo_pago': request.form.get('metodo_pago', 'efectivo'),
                'estado_pago': request.form.get('estado_pago', 'pendiente'),
                'items': items
            }
            
            orden = OrdenController.create(data)
            flash(f'Orden #{orden.id_pedido} creada exitosamente', 'success')
            return redirect(url_for('orders.view', id_pedido=orden.id_pedido))
        except Exception as e:
            flash(f'Error al crear orden: {str(e)}', 'danger')
    
    clientes = ClienteController.get_all(per_page=1000).items
    mesas = MesaController.get_all()
    productos = ProductoController.get_all(per_page=1000).items
    
    return render_template('orders/form.html', 
                         clientes=clientes, 
                         mesas=mesas, 
                         productos=productos)

@order_bp.route('/<int:id_pedido>')
def view(id_pedido):
    orden = OrdenController.get_by_id(id_pedido)
    return render_template('orders/view.html', orden=orden)

@order_bp.route('/<int:id_pedido>/update-estado', methods=['POST'])
def update_estado(id_pedido):
    try:
        estado_pago = request.form['estado_pago']
        OrdenController.update_estado_pago(id_pedido, estado_pago)
        flash('Estado actualizado exitosamente', 'success')
    except Exception as e:
        flash(f'Error al actualizar estado: {str(e)}', 'danger')
    return redirect(url_for('orders.view', id_pedido=id_pedido))

@order_bp.route('/<int:id_pedido>/delete', methods=['POST'])
def delete(id_pedido):
    try:
        OrdenController.delete(id_pedido)
        flash('Orden eliminada exitosamente', 'success')
        return redirect(url_for('orders.index'))
    except Exception as e:
        flash(f'Error al eliminar orden: {str(e)}', 'danger')
        return redirect(url_for('orders.view', id_pedido=id_pedido))