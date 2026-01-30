from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.controllers.product_controller import ProductoController, CategoriaController

product_bp = Blueprint('products', __name__)

@product_bp.route('/')
def index():
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', '')
    categoria_id = request.args.get('categoria_id', type=int)
    
    productos = ProductoController.get_all(page=page, search=search, categoria_id=categoria_id)
    categorias = CategoriaController.get_all()
    
    return render_template('products/index.html', 
                         productos=productos, 
                         categorias=categorias,
                         search=search,
                         categoria_id=categoria_id)

@product_bp.route('/new', methods=['GET', 'POST'])
def new():
    if request.method == 'POST':
        try:
            data = {
                'nombre': request.form['nombre'],
                'descripcion': request.form.get('descripcion', ''),
                'precio': float(request.form['precio']),
                'id_categoria': int(request.form['id_categoria']),
                'stock_disponible': int(request.form.get('stock_disponible', 0)),
                'activo': 'activo' in request.form
            }
            ProductoController.create(data)
            flash('Producto creado exitosamente', 'success')
            return redirect(url_for('products.index'))
        except Exception as e:
            flash(f'Error al crear producto: {str(e)}', 'danger')
    
    categorias = CategoriaController.get_all()
    return render_template('products/form.html', categorias=categorias, producto=None)

@product_bp.route('/<int:id_producto>/edit', methods=['GET', 'POST'])
def edit(id_producto):
    producto = ProductoController.get_by_id(id_producto)
    
    if request.method == 'POST':
        try:
            data = {
                'nombre': request.form['nombre'],
                'descripcion': request.form.get('descripcion', ''),
                'precio': float(request.form['precio']),
                'id_categoria': int(request.form['id_categoria']),
                'stock_disponible': int(request.form.get('stock_disponible', 0)),
                'activo': 'activo' in request.form
            }
            ProductoController.update(id_producto, data)
            flash('Producto actualizado exitosamente', 'success')
            return redirect(url_for('products.index'))
        except Exception as e:
            flash(f'Error al actualizar producto: {str(e)}', 'danger')
    
    categorias = CategoriaController.get_all()
    return render_template('products/form.html', categorias=categorias, producto=producto)

@product_bp.route('/<int:id_producto>/delete', methods=['POST'])
def delete(id_producto):
    try:
        ProductoController.delete(id_producto)
        flash('Producto eliminado exitosamente', 'success')
    except Exception as e:
        flash(f'Error al eliminar producto: {str(e)}', 'danger')
    return redirect(url_for('products.index'))

@product_bp.route('/<int:id_producto>/toggle', methods=['POST'])
def toggle(id_producto):
    try:
        producto = ProductoController.toggle_activo(id_producto)
        estado = 'activado' if producto.activo else 'desactivado'
        flash(f'Producto {estado} exitosamente', 'success')
    except Exception as e:
        flash(f'Error: {str(e)}', 'danger')
    return redirect(url_for('products.index'))

# Rutas para categorías
@product_bp.route('/categories')
def categories():
    categorias = CategoriaController.get_all()
    return render_template('products/categories.html', categorias=categorias)

@product_bp.route('/categories/new', methods=['GET', 'POST'])
def new_category():
    if request.method == 'POST':
        try:
            data = {'nombre': request.form['nombre']}
            CategoriaController.create(data)
            flash('Categoría creada exitosamente', 'success')
            return redirect(url_for('products.categories'))
        except Exception as e:
            flash(f'Error al crear categoría: {str(e)}', 'danger')
    
    return render_template('products/category_form.html', categoria=None)