#!/usr/bin/env python3
"""
Exemplo VULNERÁVEL de Broken Access Control
ATENÇÃO: Este código é intencionalmente inseguro para fins educacionais!
NUNCA use este código em produção!
"""

from flask import Flask, request, session, redirect, url_for
import sqlite3

app = Flask(__name__)
app.secret_key = 'chave-fraca-123'  # ❌ Chave hardcoded

# Banco de dados em memória para demonstração
def init_db():
    conn = sqlite3.connect('users.db')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT,
            email TEXT,
            role TEXT,
            balance REAL
        )
    ''')
    
    # Dados de exemplo
    conn.execute("INSERT OR REPLACE INTO users VALUES (1, 'admin', 'admin@site.com', 'admin', 10000.0)")
    conn.execute("INSERT OR REPLACE INTO users VALUES (2, 'user1', 'user1@site.com', 'user', 100.0)")
    conn.execute("INSERT OR REPLACE INTO users VALUES (3, 'user2', 'user2@site.com', 'user', 50.0)")
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def index():
    return '''
        <h1>Sistema Vulnerável - Broken Access Control</h1>
        <p>Login como: <a href="/login?user_id=2">user1</a></p>
        <p><a href="/perfil?id=2">Ver Perfil (user1)</a></p>
        <p><a href="/admin">Painel Admin</a></p>
    '''

@app.route('/login')
def login():
    # ❌ VULNERÁVEL: Aceita user_id da URL
    user_id = request.args.get('user_id', 2)
    session['user_id'] = user_id
    return redirect('/perfil?id=' + str(user_id))

@app.route('/perfil')
def perfil():
    # ❌ VULNERÁVEL: Usa ID da URL, não da sessão
    user_id = request.args.get('id')
    
    conn = sqlite3.connect('users.db')
    user = conn.execute('SELECT * FROM users WHERE id = ?', (user_id,)).fetchone()
    conn.close()
    
    if user:
        return f'''
            <h1>Perfil do Usuário</h1>
            <p>ID: {user[0]}</p>
            <p>Username: {user[1]}</p>
            <p>Email: {user[2]}</p>
            <p>Role: {user[3]}</p>
            <p>Balance: R$ {user[4]}</p>
            <hr>
            <p>Tente acessar: <a href="/perfil?id=1">perfil?id=1</a> (admin)</p>
            <p>Tente acessar: <a href="/perfil?id=3">perfil?id=3</a> (outro usuário)</p>
        '''
    return 'Usuário não encontrado'

@app.route('/admin')
def admin():
    # ❌ VULNERÁVEL: Sem verificação de role
    return '''
        <h1>Painel Administrativo</h1>
        <p>Você não deveria estar aqui sem ser admin!</p>
        <p><a href="/admin/delete?user_id=2">Deletar User1</a></p>
    '''

@app.route('/admin/delete')
def delete_user():
    # ❌ VULNERÁVEL: Sem verificação de permissão
    user_id = request.args.get('user_id')
    
    conn = sqlite3.connect('users.db')
    conn.execute('DELETE FROM users WHERE id = ?', (user_id,))
    conn.commit()
    conn.close()
    
    return f'Usuário {user_id} deletado!'

@app.route('/transferir', methods=['POST'])
def transferir():
    # ❌ VULNERÁVEL: Aceita from_user do cliente
    from_user = request.form.get('from_user')  # Cliente controla!
    to_user = request.form.get('to_user')
    amount = float(request.form.get('amount'))
    
    conn = sqlite3.connect('users.db')
    conn.execute('UPDATE users SET balance = balance - ? WHERE id = ?', (amount, from_user))
    conn.execute('UPDATE users SET balance = balance + ? WHERE id = ?', (amount, to_user))
    conn.commit()
    conn.close()
    
    return f'Transferência realizada: R$ {amount} de {from_user} para {to_user}'

if __name__ == '__main__':
    print("\n" + "="*60)
    print("APLICAÇÃO VULNERÁVEL - APENAS PARA ESTUDO")
    print("="*60)
    print("\nVulnerabilidades presentes:")
    print("1. IDOR - /perfil?id=X permite ver qualquer perfil")
    print("2. Missing Access Control - /admin sem verificação")
    print("3. Parameter Tampering - Cliente controla IDs em transferências")
    print("\nTeste os exploits:")
    print("- Acesse /perfil?id=1 para ver dados do admin")
    print("- Acesse /admin sem ser admin")
    print("- POST /transferir com from_user de outra pessoa")
    print("\nAplicação rodando em: http://127.0.0.1:5000")
    print("="*60 + "\n")
    
    app.run(debug=True, port=5000)

