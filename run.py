from app import create_app

# Punto de entrada principal de la aplicación Flask
app = create_app()

if __name__ == '__main__':
    # Ejecutar el servidor en modo desarrollo
    app.run(debug=True)
