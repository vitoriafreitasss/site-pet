from flask import Flask, request, jsonify, render_template
from main import criar_novo_usuario_e_pet

app =  Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/api/create", methods=["POST"])
def api_create():
    try:
        usuario = request.form.get("usuario")
        pet = request.form.get("pet")
        porte = request.form.get("porte")
        email = request.form.get("email")
        senha = request.form.get("senha")

        if not usuario:
            return jsonify({'success': False, 'error': 'Campo usuário obrigatório'}), 400
        
        resultado = criar_novo_usuario_e_pet(nome_usuario=usuario, nome_pet=pet, email=email, senha_hash=senha, porte=porte)

        return jsonify({'sucess': True, 'result': resultado}), 201
    except Exception as e:
        return jsonify({'sucess': False, 'error': str(e)}), 500