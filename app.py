from flask import Flask, render_template, request, redirect, url_for 
from models import db, Cliente,Carro,Venda 

app=Flask (__name__)

#configuração do bando de dados 
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

#criar o banco de dados caso ele n exista 
with app.app_context():
    db.create_all()

#PAGINA INICIAL 

@app.route('/')
def index():
    return render_template('index.html')

#CLIENTES
#listar clientes
@app.route('/clientes')
def clientes(): 

    lista_clientes=Cliente.query.all()

    return render_template(
        'clientes.html', 
        clientes=lista_clientes
    )

#CADASTRAR CLIENTE 
@app.route('/clientes/novo', methods=['GET', 'POST'])
def cadastrar_cliente():

    if request.method == 'POST':
        novo_cliente=Cliente(
            nome=request.form['nome'],
            cpf=request.form['cpf'], 
            endereco=request.form['endereco'],
            telefone=request.form['telefone'], 
        )

        db.session.add(novo_cliente)
        db.session.commit()

        return redirect(url_for('clientes'))

    return render_template('cadastrar_cliente.html')

#CARROS 
#listar carros 
@app.route('/carros')
def carros():

    lista_carros = Carro.query.all()

    return render_template(
        'carros.html',
        carros=lista_carros
    )

#CADASTRAR CARROS

@app.route('/carros/novo', methods=['GET', 'POST'])
def cadastrar_carro():

    if request.method == 'POST':
        novo_carro=Carro(
            marca=request.form['marca'],
            modelo=request.form['modelo'], 
            ano=int(request.form['ano']),
            cor=request.form['cor'],
            preco=float(request.form['preco']) 
        )

        db.session.add(novo_carro)
        db.session.commit()

        return redirect(url_for('carros'))
        
    return render_template('cadastrar_carro.html')

#VENDAS
@app.route('/vendas')
def vendas():

    lista_vendas=Venda.query.all()

    return render_template(
        'vendas.html',
        vendas=lista_vendas
    )

#CADASTRAR VENDA

@app.route('/vendas/nova', methods=['GET', 'POST'])
def cadastrar_venda():

    if request.method == 'POST':
        carro= Carro.query.get(request.form['carro'])

        venda=Venda(
            cliente_id=request.form['cliente'],
            carro_id=request.form['carro'], 
            pagamento=request.form['pagamento']
        )

        carro.vendido=True

        db.session.add(venda)
        db.session.commit()

        return redirect(url_for('vendas'))

    clientes=Cliente.query.all()

    carros= Carro.query.filter_by(vendido=False).all()
        
    return render_template(
        'cadastrar_venda.html',
        clientes=clientes,
        carros=carros
    )

#EXECUTAR O PROGRAMA 
if __name__=='__main__':
    app.run(host= "0.0.0.0", port= 5000, debug=True)
        


