from flask import Flask, render_template, request

num = Flask(__name__)

@num.route('/')
def inicio():
	return render_template('numero.html')

@num.route('/result', methods=["POST"])
def numeros_orde():
    number1 = float(request.form["number1"])
    number2 = float(request.form["number2"])
    number3 = float(request.form["number3"])

    numeros_orde = sorted([number1, number2, number3])

    return render_template('result.html', numeros_orde=numeros_orde)

if __name__ =='__main__':
	num.run(debug=True)