import os
from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from werkzeug.utils import secure_filename

app = Flask(__name__)

# Configuración de Base de Datos y Carpeta de Fotos
nombre_db = "tienda_rosas.db"
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{nombre_db}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = 'static/uploads/'
app.config['SECRET_KEY'] = 'tabita24'
db = SQLAlchemy(app)

# Modelo de Producto
class Producto(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    precio = db.Column(db.Float, nullable=False)
    descripcion = db.Column(db.String(200))
    imagen = db.Column(db.String(100)) # Nombre del archivo

# Crear la base de datos al iniciar
with app.app_context():
    db.create_all()

# --- RUTAS DE USUARIO ---
@app.route('/')
def home():
    productos = Producto.query.all()
    return render_template('index.html', productos=productos, telefono="593987654321")

# --- RUTAS DE ADMINISTRADOR ---
@app.route('/admin')
def admin():
    productos = Producto.query.all()
    return render_template('admin.html', productos=productos)

@app.route('/admin/agregar', methods=['POST'])
def agregar():
    nombre = request.form['nombre']
    precio = request.form['precio']
    descripcion = request.form['descripcion']
    archivo = request.files['imagen']
    
    if archivo:
        filename = secure_filename(archivo.filename)
        archivo.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
        
        nuevo_p = Producto(nombre=nombre, precio=precio, descripcion=descripcion, imagen=filename)
        db.session.add(nuevo_p)
        db.session.commit()
    
    return redirect(url_for('admin'))

@app.route('/admin/eliminar/<int:id>')
def eliminar(id):
    p = Producto.query.get(id)
    db.session.delete(p)
    db.session.commit()
    return redirect(url_for('admin'))

if __name__ == '__main__':
    app.run(debug=True)