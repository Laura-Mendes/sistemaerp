from flask import Flask
from routes.models import db
import os

# Importação dos blueprints, organiza o sistema em partes
from routes.auth import auth_bp
from routes.dashboard import dashboard_bp
from routes.fornecedores import fornecedores_bp
from routes.clientes import clientes_bp
from routes.produtos import produtos_bp
from routes.usuarios import usuarios_bp
from routes.pedidos import pedidos_bp

# Inicializa o banco, conectando a aplicação Flask ao MySQL
from database.db_connection import init_db

# Aplicação Flask é criada
app = Flask(__name__)
init_db(app)
app.secret_key = "sua_chave_secreta_1234"

# Configuram a conexão com o banco de dados MySQL usando a biblioteca SQLAlchemy
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:Senai%40118@localhost/informatica'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Configuração de upload
app.config['UPLOAD_FOLDER'] = 'static/uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Inicializa o SQLAlchemy com a aplicação
db.init_app(app)

# Registros do módulo Blueprint (bp)
app.register_blueprint(auth_bp)
app.register_blueprint(dashboard_bp)
app.register_blueprint(fornecedores_bp)
app.register_blueprint(clientes_bp)
app.register_blueprint(produtos_bp)
app.register_blueprint(usuarios_bp)
app.register_blueprint(pedidos_bp)

if __name__ == '__main__':
    app.run(debug=True, port=5010)

# debug=True permite ver mensagens de erro e atualizações automáticas.