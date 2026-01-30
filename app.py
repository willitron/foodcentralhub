from app import create_app, db
from app.models import Categoria, Producto, Cliente, Mesa

app = create_app()

@app.shell_context_processor
def make_shell_context():
    return {
        'db': db,
        'Categoria': Categoria,
        'Producto': Producto,
        'Cliente': Cliente,
        'Mesa': Mesa
    }

@app.cli.command()
def init_db():
    db.create_all()
    
    if Categoria.query.first():
        print('La base de datos ya contiene datos.')
        return
    
    print('Creando datos de prueba...')
    
    categorias = [
        Categoria(nombre='Entradas'),
        Categoria(nombre='Platos Principales'),
        Categoria(nombre='Bebidas'),
        Categoria(nombre='Postres'),
        Categoria(nombre='Ensaladas')
    ]
    
    for cat in categorias:
        db.session.add(cat)
    
    db.session.commit()
    
    # Crear productos
    productos = [
        Producto(nombre='Sopa de Mani', descripcion='Deliciosa sopa típica boliviana', precio=25.00, id_categoria=1, stock_disponible=50, activo=True),
        Producto(nombre='Empanadas de Queso', descripcion='3 unidades', precio=15.00, id_categoria=1, stock_disponible=100, activo=True),
        Producto(nombre='Silpancho', descripcion='Con arroz, papas y ensalada', precio=35.00, id_categoria=2, stock_disponible=30, activo=True),
        Producto(nombre='Pique Macho', descripcion='Para 2 personas', precio=55.00, id_categoria=2, stock_disponible=20, activo=True),
        Producto(nombre='Sajta de Pollo', descripcion='Plato típico picante', precio=32.00, id_categoria=2, stock_disponible=25, activo=True),
        Producto(nombre='Coca Cola', descripcion='500ml', precio=8.00, id_categoria=3, stock_disponible=200, activo=True),
        Producto(nombre='Jugo Natural', descripcion='Variedad de frutas', precio=12.00, id_categoria=3, stock_disponible=50, activo=True),
        Producto(nombre='Api con Pastel', descripcion='Bebida caliente tradicional', precio=10.00, id_categoria=3, stock_disponible=40, activo=True),
        Producto(nombre='Helado', descripcion='3 bolas', precio=18.00, id_categoria=4, stock_disponible=50, activo=True),
        Producto(nombre='Flan', descripcion='Con caramelo', precio=15.00, id_categoria=4, stock_disponible=30, activo=True),
        Producto(nombre='Ensalada Mixta', descripcion='Lechuga, tomate, cebolla', precio=20.00, id_categoria=5, stock_disponible=40, activo=True),
    ]
    
    for prod in productos:
        db.session.add(prod)
    
    db.session.commit()
    
    clientes = [
        Cliente(nombre_completo='Juan Pérez', email='juan@email.com', telefono='70123456', puntos_lealtad=50),
        Cliente(nombre_completo='María García', email='maria@email.com', telefono='71234567', puntos_lealtad=120),
        Cliente(nombre_completo='Carlos López', email='carlos@email.com', telefono='72345678', puntos_lealtad=30),
        Cliente(nombre_completo='Ana Martínez', email='ana@email.com', telefono='73456789', puntos_lealtad=200),
    ]
    
    for cliente in clientes:
        db.session.add(cliente)
    
    db.session.commit()
    
    mesas = [
        Mesa(numero='1', zona='Terraza', estado='1'),
        Mesa(numero='2', zona='Terraza', estado='1'),
        Mesa(numero='3', zona='Interior', estado='1'),
        Mesa(numero='4', zona='Interior', estado='1'),
        Mesa(numero='5', zona='Interior', estado='1'),
        Mesa(numero='6', zona='VIP', estado='1'),
        Mesa(numero='7', zona='VIP', estado='1'),
    ]
    
    for mesa in mesas:
        db.session.add(mesa)
    
    db.session.commit()
    
    print('¡Base de datos inicializada con datos de prueba!')
    print(f'Categorías: {len(categorias)}')
    print(f'Productos: {len(productos)}')
    print(f'Clientes: {len(clientes)}')
    print(f'Mesas: {len(mesas)}')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
