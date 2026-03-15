# 🚀 TechPath - Sistema de Recomendação de Cursos

## ✅ PROBLEMA RESOLVIDO: UnicodeDecodeError

O erro estava nos arquivos `style.css` e `database_schema_postgresql.sql` que tinham **encoding corrompido**.

### Arquivos Corrigidos:
- ✅ `app_postgresql.py` - Código Python com UTF-8
- ✅ `style.css` - CSS com caracteres especiais corrigidos
- ✅ `database_schema_postgresql.sql` - SQL com UTF-8 correto

---

## 📁 Estrutura do Projeto

```
techpath/
├── app_postgresql.py                  ← Aplicação Flask
├── database_schema_postgresql.sql     ← Schema do banco
├── requirements_postgresql.txt        ← Dependências Python
├── CONFIGURACAO_POSTGRESQL.txt        ← Guia de instalação
├── static/
│   └── style.css                      ← Estilos (CORRIGIDO)
└── templates/
    ├── base.html
    ├── index.html
    ├── cadastro.html
    ├── login.html
    ├── credenciais.html
    ├── questionario.html
    ├── resultado.html
    └── cursos.html
```

---

## 🔧 Instalação Rápida

### 1. Instalar PostgreSQL

**Windows:**
- Baixe: https://www.postgresql.org/download/windows/
- Execute o instalador
- Anote a senha do usuário `postgres`

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install postgresql postgresql-contrib
```

**macOS:**
```bash
brew install postgresql
brew services start postgresql
```

### 2. Criar Banco de Dados

Abra o terminal PostgreSQL:

```bash
# Windows: Use pgAdmin ou:
psql -U postgres

# Linux/Mac:
sudo -u postgres psql
```

Execute os comandos:

```sql
CREATE DATABASE tech_courses;
CREATE USER techpath_user WITH PASSWORD 'sua_senha_aqui';
GRANT ALL PRIVILEGES ON DATABASE tech_courses TO techpath_user;
\c tech_courses
\i caminho/para/database_schema_postgresql.sql
```

### 3. Configurar Aplicação

**Instalar dependências:**
```bash
pip install -r requirements_postgresql.txt
```

**Editar `app_postgresql.py` (linhas 13-19):**
```python
DB_CONFIG = {
    'host': 'localhost',
    'database': 'tech_courses',
    'user': 'techpath_user',        # Seu usuário
    'password': 'sua_senha_aqui',   # Sua senha
    'port': 5432
}
```

### 4. Executar

```bash
python app_postgresql.py
```

Acesse: http://localhost:5000

---

## 🎯 Estrutura de Pastas IMPORTANTE

Certifique-se que seus arquivos estão organizados assim:

```
seu_projeto/
├── app_postgresql.py          ← Na raiz
├── database_schema_postgresql.sql
├── requirements_postgresql.txt
├── static/                    ← CRIAR esta pasta
│   └── style.css             ← CSS aqui dentro
└── templates/                 ← CRIAR esta pasta
    ├── base.html
    ├── index.html
    ├── cadastro.html
    └── ... (outros HTMLs)
```

**IMPORTANTE:** 
- A pasta `static` DEVE estar no mesmo nível do `app_postgresql.py`
- A pasta `templates` DEVE estar no mesmo nível do `app_postgresql.py`

---

## ⚙️ Primeira Execução

Na **primeira vez** que rodar, descomente esta linha no `app_postgresql.py`:

```python
if __name__ == '__main__':
    init_db()  # ← DESCOMENTE esta linha
    app.run(debug=True)
```

Execute uma vez para criar as tabelas, depois **comente novamente**:

```python
if __name__ == '__main__':
    # init_db()  # ← Comentar após primeira execução
    app.run(debug=True)
```

---

## 🐛 Solução de Problemas

### Erro: "No module named 'psycopg2'"
```bash
pip install psycopg2-binary
```

### Erro: "connection refused"
PostgreSQL não está rodando. Inicie o serviço:
```bash
# Linux
sudo systemctl start postgresql

# Windows
# Abra "Serviços" e inicie "postgresql-x64-XX"

# Mac
brew services start postgresql
```

### Erro: "password authentication failed"
Senha incorreta no `DB_CONFIG`. Verifique a senha do usuário.

### Erro: "database does not exist"
Crie o banco:
```sql
CREATE DATABASE tech_courses;
```

### Erro: UnicodeDecodeError
Use os arquivos corrigidos que forneci! Todos estão com UTF-8.

---

## 📝 Comandos Úteis PostgreSQL

```sql
-- Listar bancos
\l

-- Conectar ao banco
\c tech_courses

-- Listar tabelas
\dt

-- Ver dados de uma tabela
SELECT * FROM usuarios;
SELECT * FROM cursos;

-- Contar registros
SELECT COUNT(*) FROM cursos;

-- Sair
\q
```

---

## 🔐 Segurança

**NUNCA** commite senhas no código!

Use variáveis de ambiente:

```python
import os
from dotenv import load_dotenv

load_dotenv()

DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'database': os.getenv('DB_NAME', 'tech_courses'),
    'user': os.getenv('DB_USER'),
    'password': os.getenv('DB_PASSWORD'),
    'port': int(os.getenv('DB_PORT', 5432))
}
```

Crie arquivo `.env`:
```
DB_HOST=localhost
DB_NAME=tech_courses
DB_USER=techpath_user
DB_PASSWORD=sua_senha_aqui
DB_PORT=5432
```

Adicione ao `.gitignore`:
```
.env
__pycache__/
*.pyc
```

---

## ✨ Funcionalidades

- ✅ Cadastro de usuários com validação de idade (mínimo 15 anos)
- ✅ Geração automática de usuário e senha
- ✅ Questionário de recomendação personalizado
- ✅ Sistema de recomendação de cursos por nível e área
- ✅ Catálogo completo de cursos (software e hardware)
- ✅ Interface moderna e responsiva

---

## 📚 Cursos Disponíveis

### Software
- **Básico:** Introdução à Programação, Lógica, Web Básico
- **Intermediário:** Python, Full Stack, Java, Banco de Dados
- **Avançado:** IA/ML, DevOps, Segurança, Microsserviços

### Hardware
- **Básico:** Montagem de PCs, Eletrônica
- **Intermediário:** Redes, Servidores Linux, Manutenção
- **Avançado:** IoT, Data Centers, Certificações CCNA/CCNP

---

## 🆘 Suporte

Se ainda tiver problemas:

1. Verifique se **todos** os arquivos estão com UTF-8
2. Confirme que a estrutura de pastas está correta
3. Teste a conexão com PostgreSQL manualmente
4. Verifique logs de erro completos

---

## 📄 Licença

Este projeto foi desenvolvido para fins educacionais.

---

## ✅ Checklist Final

- [ ] PostgreSQL instalado e rodando
- [ ] Banco `tech_courses` criado
- [ ] Tabelas criadas (executou o SQL)
- [ ] Dependências instaladas (`pip install -r requirements_postgresql.txt`)
- [ ] Arquivo `style.css` na pasta `static/`
- [ ] Arquivos HTML na pasta `templates/`
- [ ] `DB_CONFIG` configurado corretamente
- [ ] Aplicação rodando sem erros!

---

🎉 **Pronto! Seu sistema está funcionando!**
