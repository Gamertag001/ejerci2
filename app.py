from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def inicio():
	return render_template('inicio.html')

@app.route('/resultados', methods=["POST"])
def resultado():
    examen1 = float(request.form["examen1"])
    examen2 = float(request.form["examen2"])
    examen3 = float(request.form["examen3"])

    nota_final = (examen1 * 0.30) + (examen2 * 0.30) + (examen3 * 0.40)

    if nota_final >= 4.0:
        mensaje = f'la buena sosito aprobaste {nota_final}'
    else:
        mensaje = f'yaper tu nota fue de {nota_final}'

    return render_template('resultados.html', mensaje=mensaje)

if __name__ =='__main__':
	app.run(debug=True)