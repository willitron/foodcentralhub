from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.controllers.kitchen_controller import CocinaController

kitchen_bp = Blueprint('kitchen', __name__)

@kitchen_bp.route('/')
def index():
    ordenes = CocinaController.get_ordenes_pendientes()
    estadisticas = CocinaController.get_estadisticas()
    
    return render_template('kitchen/index.html', ordenes=ordenes, estadisticas=estadisticas)

@kitchen_bp.route('/<int:id_comanda>/preparar', methods=['POST'])
def preparar(id_comanda):
    try:
        CocinaController.marcar_en_preparacion(id_comanda)
        flash('Orden marcada en preparación', 'success')
    except Exception as e:
        flash(f'Error: {str(e)}', 'danger')
    return redirect(url_for('kitchen.index'))

@kitchen_bp.route('/<int:id_comanda>/listo', methods=['POST'])
def listo(id_comanda):
    try:
        CocinaController.marcar_listo(id_comanda)
        flash('Orden marcada como lista', 'success')
    except Exception as e:
        flash(f'Error: {str(e)}', 'danger')
    return redirect(url_for('kitchen.index'))