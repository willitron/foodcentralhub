from app import db
from app.models import OrdenCocina, Orden
from sqlalchemy import desc

class CocinaController:
    
    @staticmethod
    def get_ordenes_pendientes():
        return OrdenCocina.query.filter(
            OrdenCocina.estado_preparacion.in_(['pendiente', 'en_preparacion'])
        ).order_by(OrdenCocina.id_comanda).all()
    
    @staticmethod
    def get_by_id(id_comanda):
        return OrdenCocina.query.get_or_404(id_comanda)
    
    @staticmethod
    def actualizar_estado(id_comanda, nuevo_estado):
        orden_cocina = OrdenCocina.query.get_or_404(id_comanda)
        orden_cocina.estado_preparacion = nuevo_estado
        db.session.commit()
        return orden_cocina
    
    @staticmethod
    def marcar_en_preparacion(id_comanda):
        return CocinaController.actualizar_estado(id_comanda, 'en_preparacion')
    
    @staticmethod
    def marcar_listo(id_comanda):
        return CocinaController.actualizar_estado(id_comanda, 'listo')
    
    @staticmethod
    def get_estadisticas():
        pendientes = OrdenCocina.query.filter_by(estado_preparacion='pendiente').count()
        en_preparacion = OrdenCocina.query.filter_by(estado_preparacion='en_preparacion').count()
        listos = OrdenCocina.query.filter_by(estado_preparacion='listo').count()
        
        return {
            'pendientes': pendientes,
            'en_preparacion': en_preparacion,
            'listos': listos
        }