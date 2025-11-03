from flask import Blueprint, session, redirect, url_for, render_template, request
from app.models.product import Producto

cart_bp = Blueprint('carrito', __name__)

@cart_bp.route('/carrito')
def ver_carrito():
    #Displays products added to the cart.
    carrito = session.get('carrito', {})
    productos_en_carrito = []
    total = 0

    for id_producto, cantidad in carrito.items():
        producto = Producto.query.get(id_producto)
        if producto:
            subtotal = producto.precio * cantidad
            total += subtotal
            productos_en_carrito.append({
                "producto": producto,
                "cantidad": cantidad,
                "subtotal": subtotal
            })

    return render_template('cart.html', productos=productos_en_carrito, total=total)


@cart_bp.route('/agregar/<int:id_producto>')
def agregar_producto(id_producto):
    #anhadir productos al carrito.
    carrito = session.get('carrito', {})
    carrito[str(id_producto)] = carrito.get(str(id_producto), 0) + 1
    session['carrito'] = carrito
    session.modified = True
    return redirect(url_for('productos.listar_productos'))


@cart_bp.route('/eliminar/<int:id_producto>')
def eliminar_producto(id_producto):
    #Remueve articulos del carrito.
    carrito = session.get('carrito', {})
    if str(id_producto) in carrito:
        del carrito[str(id_producto)]
        session['carrito'] = carrito
        session.modified = True
    return redirect(url_for('carrito.ver_carrito'))


@cart_bp.route('/checkout', methods=['GET', 'POST'])
def realizar_pago():
    #Simular checkout.
    carrito = session.get('carrito', {})
    if request.method == 'POST':
        session.pop('carrito', None)
        return render_template('checkout.html', exito=True)

    return render_template('checkout.html', carrito=carrito)
