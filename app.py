import os
from flask import Flask, render_template, request, redirect, url_for 
from models import db, Cliente,Carro,Venda 
from sqlalchemy import func
from datetime import date, datetime

app=Flask (__name__)

#configuração do bando de dados 
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

#criar o banco de dados caso ele n exista 
with app.app_context():
    db.create_all()

#TRANSFORMAR EM VALORES R$
@app.template_filter('real')
def formato_real(valor):

    return f'R$ {valor:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')

#PAGINA INICIAL 

@app.route('/')
def index():

    total_clientes = Cliente.query.count()

    total_carros = Carro.query.count()

    total_vendas = Venda.query.count()

    carros_disponiveis = Carro.query.filter_by(vendido=False).count()

    ultimas_vendas = Venda.query.order_by(
        Venda.data.desc()
    ).limit(5).all()

    return render_template(
        'index.html',
        total_clientes=total_clientes,
        total_carros=total_carros,
        total_vendas=total_vendas,
        carros_disponiveis=carros_disponiveis,
        ultimas_vendas=ultimas_vendas
    )

#CLIENTES
#listar clientes
# CLIENTES

@app.route('/clientes')
def clientes():

    pesquisa = request.args.get('pesquisa', '')
    pagina = request.args.get('page', 1, type=int)
    ordenar = request.args.get('ordenar', 'id')
    ordem = request.args.get('ordem', 'asc')

    consulta = Cliente.query

    if pesquisa:
        consulta = consulta.filter(
            Cliente.nome.ilike(f'%{pesquisa}%')
        )

    campos = {
        'id': Cliente.id,
        'nome': Cliente.nome,
        'cpf': Cliente.cpf,
        'telefone': Cliente.telefone
    }

    coluna = campos.get(ordenar, Cliente.id)

    if ordem == 'desc':
        consulta = consulta.order_by(coluna.desc())
    else:
        consulta = consulta.order_by(coluna.asc())

    clientes = consulta.paginate(
        page=pagina,
        per_page=10
    )

    return render_template(
        'clientes.html',
        clientes=clientes,
        pesquisa=pesquisa,
        ordenar=ordenar,
        ordem=ordem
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

# EDITAR CLIENTE
@app.route('/clientes/editar/<int:id>', methods=['GET', 'POST'])
def editar_cliente(id):

    cliente = Cliente.query.get_or_404(id)

    if request.method == 'POST':

        cliente.nome = request.form['nome']
        cliente.cpf = request.form['cpf']
        cliente.endereco = request.form['endereco']
        cliente.telefone = request.form['telefone']

        db.session.commit()

        return redirect(url_for('clientes'))

    return render_template(
        'editar_cliente.html',
        cliente=cliente
    )

# EXCLUIR CLIENTE
@app.route('/clientes/excluir/<int:id>')
def excluir_cliente(id):

    cliente = Cliente.query.get_or_404(id)

    db.session.delete(cliente)
    db.session.commit()

    return redirect(url_for('clientes'))

#CARROS 
#listar carros 
# CARROS

@app.route('/carros')
def carros():

    pesquisa = request.args.get('pesquisa', '')
    pagina = request.args.get('page', 1, type=int)
    ordenar = request.args.get('ordenar', 'id')
    ordem = request.args.get('ordem', 'asc')

    consulta = Carro.query

    if pesquisa:
        consulta = consulta.filter(
            db.or_(
                Carro.marca.ilike(f'%{pesquisa}%'),
                Carro.modelo.ilike(f'%{pesquisa}%')
            )
        )

    campos = {
        'id': Carro.id,
        'marca': Carro.marca,
        'modelo': Carro.modelo,
        'ano': Carro.ano,
        'preco': Carro.preco
    }

    coluna = campos.get(ordenar, Carro.id)

    if ordem == 'desc':
        consulta = consulta.order_by(coluna.desc())
    else:
        consulta = consulta.order_by(coluna.asc())

    carros = consulta.paginate(
        page=pagina,
        per_page=10
    )

    return render_template(
        'carros.html',
        carros=carros,
        pesquisa=pesquisa,
        ordenar=ordenar,
        ordem=ordem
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

#EDITAR CARROS
@app.route('/carros/editar/<int:id>', methods=['GET', 'POST'])
def editar_carro(id):

    carro = Carro.query.get_or_404(id)

    if request.method == 'POST':

        carro.marca = request.form['marca']
        carro.modelo = request.form['modelo']
        carro.ano = request.form['ano']
        carro.preco = request.form['preco']

        db.session.commit()

        return redirect(url_for('carros'))

    return render_template(
        'editar_carro.html',
        carro=carro
    )

#EXCLUIR CARRO 
@app.route('/carros/excluir/<int:id>')
def excluir_carro(id):

    carro = Carro.query.get_or_404(id)

    db.session.delete(carro)

    db.session.commit()

    return redirect(url_for('carros'))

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

#EXCLUIR VENDA
@app.route('/vendas/excluir/<int:id>')
def excluir_venda(id):

    venda = Venda.query.get_or_404(id)

    carro = Carro.query.get(venda.carro_id)
    carro.vendido = False

    db.session.delete(venda)
    db.session.commit()

    return redirect(url_for('vendas'))


#RELATÓRIOS
@app.route('/relatorios')
def relatorios():

    hoje = date.today()

    inicio_mes = hoje.replace(day=1)

    # Relatório diário
    vendas_dia = Venda.query.filter(
        func.date(Venda.data) == hoje
    ).all()

    total_dia = (
        db.session.query(func.sum(Carro.preco))
        .join(Venda, Venda.carro_id == Carro.id)
        .filter(func.date(Venda.data) == hoje)
        .scalar()
    ) or 0

    quantidade_dia = len(vendas_dia)

    # Relatório mensal
    vendas_mes = Venda.query.filter(
        Venda.data >= inicio_mes
    ).all()

    total_mes = (
        db.session.query(func.sum(Carro.preco))
        .join(Venda, Venda.carro_id == Carro.id)
        .filter(Venda.data >= inicio_mes)
        .scalar()
    ) or 0

    quantidade_mes = len(vendas_mes)

    return render_template(
        "relatorios.html",
        vendas_dia=vendas_dia,
        vendas_mes=vendas_mes,
        total_dia=total_dia,
        total_mes=total_mes,
        quantidade_dia=quantidade_dia,
        quantidade_mes=quantidade_mes
    )

#EXECUTAR O PROGRAMA 
if __name__=='__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
        

        


