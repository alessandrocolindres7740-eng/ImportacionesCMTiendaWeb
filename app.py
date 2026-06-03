from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    # Base de datos completa con nombres exactos para tu carpeta /static/
    productos = [
        {
            "id": 1, 
            "nombre": "Sliders Toro Premium", 
            "precio": 350, 
            "imagen": "WhatsApp Image 2026-02-04 at 8.41.09 PM.jpeg", 
            "categoria": "sliders",
            "descripcion": "Máxima protección contra caídas con sliders de absorción de impacto y aleación ligera."
        },
        {
            "id": 2, 
            "nombre": "Defensas Variant Estructura", 
            "precio": 550, 
            "imagen": "WhatsApp Image 2026-02-04 at 8.41.41 PM.jpeg", 
            "categoria": "defensas",
            "descripcion": "Diseño perimetral robusto que protege las partes más críticas del motor y carenaje."
        },
        {
            "id": 3, 
            "nombre": "Defensas Tipo Pincel Toro", 
            "precio": 450, 
            "imagen": "WhatsApp Image 2026-02-04 at 8.42.14 PM.jpeg", 
            "categoria": "defensas",
            "descripcion": "Estilo aerodinámico y líneas agresivas que complementan la estética de tu motocicleta."
        },
        {
            "id": 4, 
            "nombre": "Defensas Metálicas Heavy Duty", 
            "precio": 620, 
            "imagen": "WhatsApp Image 2026-05-12 at 12.07.51 PM.jpeg", 
            "categoria": "defensas",
            "descripcion": "Acero reforzado de alta cédula, ideal para motoviajeros, rutas largas y terrenos mixtos."
        },
        {
            "id": 5, 
            "nombre": "Defensas Premium Fibra de Carbono", 
            "precio": 790, 
            "imagen": "WhatsApp Image 2026-05-12 at 1.16.47 PM.jpeg", 
            "categoria": "premium",
            "descripcion": "Acabado exclusivo en textura de carbono. Ultra resistencia con reducción de peso estructural."
        },
        {
            "id": 6, 
            "nombre": "Sliders Toro Neon Edition", 
            "precio": 390, 
            "imagen": "WhatsApp Image 2026-02-04 at 8.41.09 PM (1).jpeg", 
            "categoria": "sliders",
            "descripcion": "Puntas intercambiables de alta visibilidad diurna y nocturna con acabados deportivos."
        },
        {
            "id": 7, 
            "nombre": "Defensas Comando Especial", 
            "precio": 580, 
            "imagen": "WhatsApp Image 2026-02-04 at 8.41.09 PM (3).jpeg", 
            "categoria": "defensas",
            "descripcion": "Edición táctica con anclajes multi-punto reforzados y soporte para luces exploradoras."
        },
        {
            "id": 8, 
            "nombre": "Defensas Punta Manchada Custom", 
            "precio": 480, 
            "imagen": "WhatsApp Image 2026-02-04 at 8.42.14 PM (1).jpeg", 
            "categoria": "defensas",
            "descripcion": "Estilo único texturizado de fábrica. Protección extrema con un toque personalizado."
        },
        {
            "id": 9, 
            "nombre": "Defensas Estructura V2 Splash", 
            "precio": 690, 
            "imagen": "WhatsApp Image 2026-05-12 at 1.16.58 PM.jpeg", 
            "categoria": "premium",
            "descripcion": "Ingeniería de doble barra integrada. Absorción geométrica total ante impactos severos."
        }
    ]
    return render_template('index.html', productos=productos)

if __name__ == '__main__':
    app.run(debug=True)