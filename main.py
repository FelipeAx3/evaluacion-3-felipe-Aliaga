from flask import Flask, render_template, request

app = Flask(__name__)

# MENÚ PRINCIPAL
@app.route('/')
def home():
    return render_template('index.html')


# ======================
# EJERCICIO 1
# ======================
@app.route('/ejercicio1')
def ejercicio1():
    return render_template('ejercicio1.html')


@app.route('/resultado1', methods=['POST'])
def resultado1():

    n1 = float(request.form['n1'])
    n2 = float(request.form['n2'])
    n3 = float(request.form['n3'])
    asistencia = float(request.form['asistencia'])

    promedio = round((n1 + n2 + n3) / 3, 2)

    if promedio >= 4.0 and asistencia >= 75:
        estado = "Aprobado"
    else:
        estado = "Reprobado"

    return render_template(
'resultado1.html',
        promedio=promedio,
        estado=estado
    )

@app.route('/ejercicio2')
def ejercicio2():
    return render_template('ejercicio2.html')
@app.route('/resultado2', methods=['POST'])
def resultado2():

    n1 = request.form['n1']
    n2 = request.form['n2']
    n3 = request.form['n3']

    nombres = [n1, n2, n3]

    mas_largo = max(nombres, key=len)
    cantidad = len(mas_largo)

    return render_template(
        'resultado2.html',
        nombre=mas_largo,
        cantidad=cantidad
    )

if __name__ == '__main__':
    app.run(debug=True)
