from flask import Blueprint, render_template
from app.models.product import Producto

product_bp = Blueprint("productos", __name__)

@product_bp.route("/productos")
def listar_productos():
    #Shows all products in the store.
    productos = Producto.query.all()
    return render_template('index.html', productos=productos)

@product_bp.route("/producto/<int:id_producto>")
def detalle_producto(id_producto):
    #Shows details of a specific product.
    producto = Producto.query.get_or_404(id_producto)
    return render_template("product_detail.html", producto=producto)