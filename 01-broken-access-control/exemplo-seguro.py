#!/usr/bin/env python3
"""
Exemplo SEGURO - Broken Access Control Corrigido
Este código demonstra as correções das vulnerabilidades
"""

from flask import Flask, request, session, redirect, url_for, abort
from functools import wraps
import sqlite3
import os
import secrets

app = Flask(__name__)
# ✅ SEGURO: Chave de variável de ambiente
app.secret_key = os.environ.get('SECRET_KEY', secrets.token_hex(32))

# Banco de dados em memória para demonstração
def init_db():
    conn = sqlite3.connect('users_secure.db')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT UNIQUE,
            password_hash TEXT,
            email TEXT,
            role TEXT,
            balance REAL
        )
    ''')
    
    # Dados de exemplo (senhas hasheadas com bcrypt na vida real)
    conn.execute("INSERT OR REPLACE INTO users VALUES (1, 'admin', 'hash_admin', 'admin@site.com', 'admin', 10000.0)")
    conn.execute("INSERT OR REPLACE INTO users VALUES (2, 'user1', 'hash_user1', 'user1@site.com', 'user', 100.0)")
    conn.execute("INSERT OR REPLACE INTO users VALUES (3, 'user2', 'hash_user2', 'user2@site.com', 'user', 50.0)")
    conn.commit()
    conn.close()

init_db()

# ✅ SEGURO: Decorator para verificar autenticação
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect('/login_page')
        return f(*args, **kwargs)
    return decorated_function

# ✅ SEGURO: Decorator para verificar role
def role_required(role):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if 'user_id' not in session:
                abort(401)  # Unauthorized
            
            # Buscar role do usuário na sessão
            conn = sqlite3.connect('users_secure.db')
            user = conn.execute('SELECT role FROM users WHERE id = ?', 
                              (session['user_id'],)).fetchone()
            conn.close()
            
            if not user or user[0] != role:
                abort(403)  # Forbidden
            
            return f(*args, **kwargs)
        return decorated_function
    return decorator

@app.route('/')
def index():
    return '''
        <h1>Sistema SEGURO - Access Control Corrigido</h1>
        <p><a href="/login_page">Login</a></p>
        <p><a href="/perfil">Ver Meu Perfil</a></p>
        <p><a href="/admin">Painel Admin</a></p>
    '''

@app.route('/login_page')
def login_page():
    return '''
        <h2>Simulação de Login</h2>
        <p><a href="/login?username=user1">Login como user1</a></p>
        <p><a href="/login?username=admin">Login como admin</a></p>
    '''

@app.route('/login')
def login():
    # ✅ SEGURO: Autentica via username, não aceita ID direto
    username = request.args.get('username')
    
    if not username:
        return 'Username requerido', 400
    
    conn = sqlite3.connect('users_secure.db')
    user = conn.execute('SELECT id, username, role FROM users WHERE username = ?', 
                       (username,)).fetchone()
    conn.close()
    
    if user:
        # ✅ SEGURO: Armazena dados na sessão do servidor
        session['user_id'] = user[0]
        session['username'] = user[1]
        session['role'] = user[2]
        return redirect('/perfil')
    
    return 'Usuário não encontrado', 404

@app.route('/perfil')
@login_required  # ✅ Verifica autenticação
def perfil():
    # ✅ SEGURO: Usa ID da sessão, NÃO da URL
    user_id = session['user_id']
    
    conn = sqlite3.connect('users_secure.db')
    user = conn.execute('SELECT * FROM users WHERE id = ?', (user_id,)).fetchone()
    conn.close()
    
    if user:
        return f'''
            <h1>Meu Perfil (Seguro)</h1>
            <p>ID: {user[0]}</p>
            <p>Username: {user[1]}</p>
            <p>Email: {user[3]}</p>
            <p>Role: {user[4]}</p>
            <p>Balance: R$ {user[5]}</p>
            <hr>
            <p>✅ Você só pode ver SEU próprio perfil</p>
            <p>✅ Não é possível ver perfis de outros usuários mudando a URL</p>
            <p><a href="/logout">Logout</a></p>
        '''
    return 'Erro ao carregar perfil', 500

@app.route('/perfil/<int:user_id>')
@login_required
def ver_perfil_usuario(user_id):
    """
    ✅ SEGURO: Se precisar ver perfis de outros usuários,
    verifica permissões adequadamente
    """
    current_user_id = session['user_id']
    
    # ✅ Verifica se é o próprio usuário ou admin
    if current_user_id != user_id and session.get('role') != 'admin':
        abort(403)  # Forbidden
    
    conn = sqlite3.connect('users_secure.db')
    user = conn.execute('SELECT * FROM users WHERE id = ?', (user_id,)).fetchone()
    conn.close()
    
    if user:
        return f'''
            <h1>Perfil do Usuário</h1>
            <p>Username: {user[1]}</p>
            <p>Email: {user[3]}</p>
            <p>✅ Acesso autorizado</p>
        '''
    return 'Usuário não encontrado', 404

@app.route('/admin')
@login_required  # ✅ Verifica autenticação
@role_required('admin')  # ✅ Verifica role
def admin():
    return '''
        <h1>Painel Administrativo (Seguro)</h1>
        <p>✅ Apenas administradores podem acessar esta página</p>
        <p>✅ Verificação feita no servidor, não no cliente</p>
        <form action="/admin/delete" method="POST">
            <input type="number" name="user_id" placeholder="ID do usuário">
            <button type="submit">Deletar</button>
        </form>
    '''

@app.route('/admin/delete', methods=['POST'])
@login_required
@role_required('admin')  # ✅ Verifica permissão
def delete_user():
    user_id = request.form.get('user_id')
    
    # ✅ Validações adicionais
    if not user_id:
        return 'ID requerido', 400
    
    # ✅ Não pode deletar a si mesmo
    if int(user_id) == session['user_id']:
        return 'Não pode deletar seu próprio usuário', 400
    
    conn = sqlite3.connect('users_secure.db')
    cursor = conn.execute('DELETE FROM users WHERE id = ?', (user_id,))
    
    if cursor.rowcount == 0:
        conn.close()
        return 'Usuário não encontrado', 404
    
    conn.commit()
    conn.close()
    
    # ✅ Log de auditoria (em produção, implementar logging adequado)
    print(f"[AUDIT] Admin {session['username']} deletou usuário {user_id}")
    
    return f'Usuário {user_id} deletado com sucesso'

@app.route('/transferir', methods=['POST'])
@login_required
def transferir():
    # ✅ SEGURO: from_user vem da sessão, NÃO do cliente
    from_user = session['user_id']
    to_user = request.form.get('to_user')
    amount = request.form.get('amount')
    
    # ✅ Validações
    if not to_user or not amount:
        return 'Dados incompletos', 400
    
    try:
        amount = float(amount)
    except ValueError:
        return 'Valor inválido', 400
    
    if amount <= 0:
        return 'Valor deve ser positivo', 400
    
    # ✅ Verifica saldo
    conn = sqlite3.connect('users_secure.db')
    current_balance = conn.execute(
        'SELECT balance FROM users WHERE id = ?', 
        (from_user,)
    ).fetchone()
    
    if not current_balance or current_balance[0] < amount:
        conn.close()
        return 'Saldo insuficiente', 400
    
    # ✅ Transação atômica
    try:
        conn.execute('BEGIN TRANSACTION')
        conn.execute(
            'UPDATE users SET balance = balance - ? WHERE id = ?',
            (amount, from_user)
        )
        conn.execute(
            'UPDATE users SET balance = balance + ? WHERE id = ?',
            (amount, to_user)
        )
        conn.commit()
        
        # ✅ Log de auditoria
        print(f"[AUDIT] Transferência: R$ {amount} de usuário {from_user} para {to_user}")
        
        return f'Transferência realizada com sucesso: R$ {amount}'
    
    except Exception as e:
        conn.rollback()
        return f'Erro na transferência: {str(e)}', 500
    finally:
        conn.close()

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

# ✅ SEGURO: Handler de erros genéricos
@app.errorhandler(403)
def forbidden(e):
    return 'Acesso negado - Permissão insuficiente', 403

@app.errorhandler(401)
def unauthorized(e):
    return 'Não autorizado - Faça login primeiro', 401

if __name__ == '__main__':
    print("\n" + "="*60)
    print("APLICAÇÃO SEGURA - EXEMPLO DE BOAS PRÁTICAS")
    print("="*60)
    print("\nCorreções implementadas:")
    print("✅ 1. Usa dados da sessão, não de parâmetros")
    print("✅ 2. Verificação de autenticação em todas as rotas")
    print("✅ 3. Verificação de role para funções admin")
    print("✅ 4. Validações de entrada")
    print("✅ 5. Logs de auditoria")
    print("✅ 6. Transações atômicas")
    print("✅ 7. Mensagens de erro genéricas")
    print("\nTeste as proteções:")
    print("- Tente acessar /admin sem ser admin")
    print("- Tente acessar /perfil sem login")
    print("- Tente fazer transferência de conta de outro usuário")
    print("\nAplicação rodando em: http://127.0.0.1:5001")
    print("="*60 + "\n")
    
    # ✅ SEGURO: Debug desabilitado em produção
    app.run(debug=False, port=5001)

