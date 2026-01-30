from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.controllers.order_controller import ClienteController

customer_bp = Blueprint('customers', __name__)

@customer_bp.route('/')
def index():
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', '')
    
    clientes = ClienteController.get_all(page=page, search=search)
    
    return render_template('customers/index.html', clientes=clientes, search=search)

@customer_bp.route('/new', methods=['GET', 'POST'])
def new():
    if request.method == 'POST':
        try:
            data = {
                'nombre_completo': request.form['nombre_completo'],
                'email': request.form.get('email'),
                'telefono': request.form.get('telefono'),
                'puntos_lealtad': int(request.form.get('puntos_lealtad', 0))
            }
            ClienteController.create(data)
            flash('Cliente creado exitosamente', 'success')
            return redirect(url_for('customers.index'))
        except Exception as e:
            flash(f'Error al crear cliente: {str(e)}', 'danger')
    
    return render_template('customers/form.html', cliente=None)

@customer_bp.route('/<int:id_cliente>/edit', methods=['GET', 'POST'])
def edit(id_cliente):
    cliente = ClienteController.get_by_id(id_cliente)
    
    if request.method == 'POST':
        try:
            data = {
                'nombre_completo': request.form['nombre_completo'],
                'email': request.form.get('email'),
                'telefono': request.form.get('telefono'),
                'puntos_lealtad': int(request.form.get('puntos_lealtad', 0))
            }
            ClienteController.update(id_cliente, data)
            flash('Cliente actualizado exitosamente', 'success')
            return redirect(url_for('customers.index'))
        except Exception as e:
            flash(f'Error al actualizar cliente: {str(e)}', 'danger')
    
    return render_template('customers/form.html', cliente=cliente)

@customer_bp.route('/<int:id_cliente>/delete', methods=['POST'])
def delete(id_cliente):
    try:
        ClienteController.delete(id_cliente)
        flash('Cliente eliminado exitosamente', 'success')
    except Exception as e:
        flash(f'Error al eliminar cliente: {str(e)}', 'danger')
    return redirect(url_for('customers.index'))

@customer_bp.route('/<int:id_cliente>')
def view(id_cliente):
    cliente = ClienteController.get_by_id(id_cliente)
    return render_template('customers/view.html', cliente=cliente)