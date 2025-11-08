from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# RUTA GET: Muestra el formulario
@app.route('/')
def productos():
    return render_template('Productos.html')

# RUTA POST: Recibe y procesa los datos del formulario
@app.route('/guardar', methods=['POST'])
def guardar_producto():
    if request.method == 'POST':
        # Captura los datos del formulario
        nombre = request.form.get('name')
        descripcion = request.form.get('description')
        precio = request.form.get('price')
        stock = request.form.get('stock')
        categoria = request.form.get('category')
        
        # Simulación de guardado (Imprime en la terminal)
        print("--- NUEVO PRODUCTO RECIBIDO ---")
        print(f"Nombre: {nombre}")
        print(f"Descripción: {descripcion}")
        print(f"Precio: {precio}")
        print(f"Stock: {stock}")
        print(f"Categoría: {categoria}")
        print("-------------------------------")

        # Redirige al usuario de vuelta a la página principal
        return redirect(url_for('productos'))
    
    return redirect(url_for('productos'))

if __name__ == '__main__':
    app.run(debug=True)