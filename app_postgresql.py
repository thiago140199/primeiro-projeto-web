from flask import Flask, render_template, request, redirect, url_for, session, flash
import psycopg2
from psycopg2.extras import RealDictCursor
import hashlib
import secrets
import string
from datetime import datetime
from functools import wraps

app = Flask(__name__)
app.secret_key = 'sua_chave_secreta_aqui_mude_em_producao'

# Configuração do banco de dados PostgreSQL
DB_CONFIG = {
    'host': 'localhost',
    'database': 'postgres',
    'user': 'postgres',
    'password': '123456',
    'port': 5433
}

def get_db_connection():
    """Cria conexão com o banco de dados PostgreSQL"""
    conn = psycopg2.connect(**DB_CONFIG)
    # REMOVIDO: conn.autocommit = True - vamos controlar os commits manualmente
    return conn

def init_db():
    """Inicializa o banco de dados"""
    try:
        with open('database_schema_postgresql.sql', 'r', encoding="utf-8") as f:
            sql_script = f.read()
        
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute(sql_script)
        conn.commit()
        cur.close()
        conn.close()
        print("Banco de dados inicializado com sucesso!")
    except Exception as e:
        print(f"Erro ao inicializar banco de dados: {e}")

def gerar_usuario(nome):
    """Gera nome de usuário baseado no nome completo"""
    # Remove espaços e caracteres especiais, pega primeiro e último nome
    partes = nome.strip().split()
    if len(partes) >= 2:
        usuario_base = f"{partes[0].lower()}.{partes[-1].lower()}"
    else:
        usuario_base = partes[0].lower()
    
    # Remove acentos e caracteres especiais
    usuario_base = usuario_base.replace('ã', 'a').replace('á', 'a').replace('â', 'a')
    usuario_base = usuario_base.replace('é', 'e').replace('ê', 'e')
    usuario_base = usuario_base.replace('í', 'i').replace('ó', 'o').replace('ô', 'o')
    usuario_base = usuario_base.replace('ú', 'u').replace('ç', 'c')
    
    # Adiciona números aleatórios para garantir unicidade
    numero_aleatorio = ''.join(secrets.choice(string.digits) for _ in range(3))
    return f"{usuario_base}{numero_aleatorio}"

def gerar_senha():
    """Gera senha aleatória segura"""
    caracteres = string.ascii_letters + string.digits
    return ''.join(secrets.choice(caracteres) for _ in range(10))

def hash_senha(senha):
    """Cria hash da senha"""
    return hashlib.sha256(senha.encode()).hexdigest()

def calcular_idade(data_nascimento):
    """Calcula idade a partir da data de nascimento"""
    hoje = datetime.now()
    nascimento = datetime.strptime(data_nascimento, '%Y-%m-%d')
    idade = hoje.year - nascimento.year - ((hoje.month, hoje.day) < (nascimento.month, nascimento.day))
    return idade

def recomendar_curso(area_interesse, nivel_experiencia, objetivo):
    """
    Lógica de recomendação de curso baseada nas respostas
    """
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    
    # Determina o nível do curso baseado na experiência
    nivel_map = {
        'nenhuma': 'basico',
        'basica': 'basico',
        'intermediaria': 'intermediario',
        'avancada': 'avancado'
    }
    nivel = nivel_map.get(nivel_experiencia, 'basico')
    
    # Busca curso adequado
    if area_interesse == 'ambos':
        # Se interessado em ambos, prioriza software para iniciantes
        cur.execute(
            'SELECT * FROM cursos WHERE nivel = %s AND status = %s ORDER BY RANDOM() LIMIT 1',
            (nivel, 'ativo')
        )
    else:
        cur.execute(
            'SELECT * FROM cursos WHERE area = %s AND nivel = %s AND status = %s ORDER BY RANDOM() LIMIT 1',
            (area_interesse, nivel, 'ativo')
        )
    
    curso = cur.fetchone()
    cur.close()
    conn.close()
    return curso

def login_required(f):
    """Decorator para rotas que requerem login"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'usuario_id' not in session:
            flash('Você precisa estar logado para acessar esta página.', 'erro')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# ==================== ROTAS ====================

@app.context_processor
def inject_now():
    return {'now': datetime.now()}


@app.route('/')
def index():
    """Página inicial"""
    return render_template('index.html')

@app.route('/cadastro', methods=['GET', 'POST'])
def cadastro():
    """Página de cadastro"""
    if request.method == 'POST':
        nome = request.form.get('nome')
        email = request.form.get('email')
        data_nascimento = request.form.get('data_nascimento')
        telefone = request.form.get('telefone')
        
        # Calcula idade
        idade = calcular_idade(data_nascimento)
        
        # Verifica se tem menos de 15 anos
        if idade < 15:
            return render_template('cadastro.html',
                                 mensagem_menor='Você precisa ter pelo menos 15 anos para se cadastrar. Recomendamos que você faça o curso de Informática Básica para Iniciantes.',
                                 idade=idade)
        
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        
        try:
            # Verifica se email já existe
            cur.execute('SELECT * FROM usuarios WHERE email = %s', (email,))
            usuario_existente = cur.fetchone()
            
            if usuario_existente:
                flash('Este e-mail já está cadastrado!', 'erro')
                return render_template('cadastro.html', now=datetime.now()) 
            
            # Gera usuário e senha
            usuario = gerar_usuario(nome)
            senha_gerada = gerar_senha()
            senha_hash = hash_senha(senha_gerada)
            
            # DEBUG: Imprimir informações
            print(f"\n{'='*60}")
            print(f"📝 CADASTRO DE NOVO USUÁRIO")
            print(f"{'='*60}")
            print(f"Nome: {nome}")
            print(f"Email: {email}")
            print(f"Usuário gerado: {usuario}")
            print(f"Senha gerada: {senha_gerada}")
            print(f"Hash da senha: {senha_hash}")
            print(f"{'='*60}\n")
            
            # Insere no banco
            cur.execute(
                '''INSERT INTO usuarios (nome, email, idade, telefone, usuario, senha, data_nascimento) 
                   VALUES (%s, %s, %s, %s, %s, %s, %s) 
                   RETURNING id''',
                (nome, email, idade, telefone, usuario, senha_hash, data_nascimento)
            )
            
            usuario_id = cur.fetchone()['id']
            conn.commit()  # COMMIT EXPLÍCITO
            
            print(f"✅ SUCESSO: Usuário {nome} inserido com ID {usuario_id}")
            
            # Salva na sessão para exibir credenciais
            session['credenciais'] = {
                'usuario': usuario,
                'senha': senha_gerada,
                'nome': nome,
                'usuario_id': usuario_id
            }
            
            return redirect(url_for('credenciais'))
            
        except Exception as e:
            conn.rollback()
            print(f"\n❌ ERRO AO CADASTRAR:")
            print(f"Tipo: {type(e).__name__}")
            print(f"Mensagem: {e}")
            flash(f'Erro ao cadastrar: {e}', 'erro')
            return render_template('cadastro.html', now=datetime.now())
        
        finally:
            cur.close()
            conn.close()
    
    return render_template('cadastro.html', now=datetime.now()) 

@app.route('/credenciais')
def credenciais():
    """Exibe as credenciais geradas"""
    if 'credenciais' not in session:
        return redirect(url_for('cadastro'))
    
    creds = session['credenciais']
    session.pop('credenciais', None)  # Remove após exibir
    return render_template('credenciais.html', credenciais=creds)

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Página de login"""
    if request.method == 'POST':
        usuario = request.form.get('usuario')
        senha = request.form.get('senha')
        
        # DEBUG: Informações de login
        print(f"\n{'='*60}")
        print(f"🔐 TENTATIVA DE LOGIN")
        print(f"{'='*60}")
        print(f"Usuário digitado: {usuario}")
        print(f"Senha digitada: {senha}")
        
        senha_hash = hash_senha(senha)
        print(f"Hash calculado: {senha_hash}")
        
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        
        # Primeiro verifica se o usuário existe
        cur.execute('SELECT * FROM usuarios WHERE usuario = %s', (usuario,))
        user_check = cur.fetchone()
        
        if user_check:
            print(f"✅ Usuário encontrado: {user_check['nome']}")
            print(f"Hash no banco: {user_check['senha']}")
            print(f"Hashes conferem? {senha_hash == user_check['senha']}")
        else:
            print(f"❌ Usuário '{usuario}' não encontrado no banco")
        
        # Agora faz a consulta completa
        cur.execute(
            'SELECT * FROM usuarios WHERE usuario = %s AND senha = %s',
            (usuario, senha_hash)
        )
        user = cur.fetchone()
        
        cur.close()
        conn.close()
        
        if user:
            print(f"✅ LOGIN REALIZADO COM SUCESSO!")
            print(f"{'='*60}\n")
            session['usuario_id'] = user['id']
            session['nome'] = user['nome']
            return redirect(url_for('questionario'))
        else:
            print(f"❌ FALHA NO LOGIN - Credenciais inválidas")
            print(f"{'='*60}\n")
            flash('Usuário ou senha incorretos!', 'erro')
    
    return render_template('login.html')

@app.route('/questionario', methods=['GET', 'POST'])
@login_required
def questionario():
    """Questionário de recomendação"""
    if request.method == 'POST':
        interesse_area = request.form.get('interesse_area')
        experiencia_nivel = request.form.get('experiencia_nivel')
        objetivo = request.form.get('objetivo')
        disponibilidade = request.form.get('disponibilidade')
        conhecimento_previo = request.form.get('conhecimento_previo', '')
        
        # Recomenda curso
        curso = recomendar_curso(interesse_area, experiencia_nivel, objetivo)
        
        if curso:
            # Salva respostas no banco
            conn = get_db_connection()
            cur = conn.cursor()
            cur.execute(
                '''INSERT INTO respostas_questionario 
                   (usuario_id, interesse_area, experiencia_nivel, objetivo, disponibilidade, conhecimento_previo, curso_recomendado_id)
                   VALUES (%s, %s, %s, %s, %s, %s, %s)''',
                (session['usuario_id'], interesse_area, experiencia_nivel, objetivo, disponibilidade, conhecimento_previo, curso['id'])
            )
            conn.commit()
            cur.close()
            conn.close()
            
            return render_template('resultado.html', curso=curso, nome=session['nome'])
        else:
            flash('Não foi possível encontrar um curso adequado. Entre em contato conosco.', 'erro')
            return redirect(url_for('questionario'))
    
    return render_template('questionario.html', nome=session['nome'])

@app.route('/cursos')
def listar_cursos():
    """Lista todos os cursos disponíveis"""
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute('SELECT * FROM cursos WHERE status = %s ORDER BY area, nivel', ('ativo',))
    cursos = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('cursos.html', cursos=cursos)

@app.route('/logout')
def logout():
    """Realiza logout"""
    session.clear()
    flash('Você saiu com sucesso!', 'sucesso')
    return redirect(url_for('index'))

if __name__ == '__main__':
    # Descomente a linha abaixo apenas na primeira execução para criar as tabelas
    # init_db()
    app.run(debug=True)