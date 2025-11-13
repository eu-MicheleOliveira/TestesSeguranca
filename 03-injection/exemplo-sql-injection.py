#!/usr/bin/env python3
"""
Demonstração de SQL Injection - Vulnerável vs Seguro
ATENÇÃO: Código vulnerável apenas para fins educacionais!
"""

from flask import Flask, request, render_template_string
import sqlite3

app = Flask(__name__)

# Inicializar banco de dados
def init_db():
    conn = sqlite3.connect('products.db')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY,
            name TEXT,
            price REAL,
            description TEXT
        )
    ''')
    
    conn.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT,
            password TEXT,
            email TEXT
        )
    ''')
    
    # Dados de exemplo
    products = [
        (1, 'Laptop', 3000.00, 'Notebook de alta performance'),
        (2, 'Mouse', 50.00, 'Mouse sem fio'),
        (3, 'Teclado', 150.00, 'Teclado mecânico'),
    ]
    
    users = [
        (1, 'admin', 'admin123', 'admin@site.com'),
        (2, 'user1', 'senha123', 'user1@site.com'),
    ]
    
    conn.executemany('INSERT OR REPLACE INTO products VALUES (?, ?, ?, ?)', products)
    conn.executemany('INSERT OR REPLACE INTO users VALUES (?, ?, ?, ?)', users)
    conn.commit()
    conn.close()

init_db()

# Template HTML
TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>{{ title }}</title>
    <style>
        body { font-family: Arial; margin: 40px; }
        .vulnerable { background: #ffcccc; padding: 20px; margin: 20px 0; }
        .secure { background: #ccffcc; padding: 20px; margin: 20px 0; }
        .warning { background: #ffffcc; padding: 10px; margin: 10px 0; }
        table { border-collapse: collapse; width: 100%; }
        th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
        th { background-color: #4CAF50; color: white; }
        input[type=text] { padding: 5px; margin: 5px; width: 300px; }
        button { padding: 5px 15px; }
        pre { background: #f4f4f4; padding: 10px; overflow-x: auto; }
    </style>
</head>
<body>
    <h1>{{ title }}</h1>
    {{ content | safe }}
</body>
</html>
'''

@app.route('/')
def index():
    content = '''
    <h2>Demonstração de SQL Injection</h2>
    
    <div class="warning">
        <strong>⚠️ ATENÇÃO:</strong> Esta aplicação contém vulnerabilidades intencionais para fins educacionais.
        Use APENAS em ambiente local de testes!
    </div>
    
    <h3>Exemplos Disponíveis:</h3>
    <ul>
        <li><a href="/vulnerable/search">1. Busca Vulnerável (String-based SQLi)</a></li>
        <li><a href="/vulnerable/login">2. Login Vulnerável (Authentication Bypass)</a></li>
        <li><a href="/vulnerable/product">3. Produto por ID (Union-based SQLi)</a></li>
        <li><a href="/secure/search">4. Busca SEGURA (Correção)</a></li>
        <li><a href="/secure/login">5. Login SEGURO (Correção)</a></li>
    </ul>
    
    <h3>Payloads para Testar:</h3>
    <pre>
# Busca:
test' OR '1'='1
' UNION SELECT id, username, password, email FROM users--

# Login:
admin'--
' OR '1'='1'--
admin' OR '1'='1

# Produto:
1' UNION SELECT id, username, password, email FROM users--
    </pre>
    '''
    return render_template_string(TEMPLATE, title='SQL Injection Lab', content=content)

# ============= EXEMPLOS VULNERÁVEIS =============

@app.route('/vulnerable/search')
def vulnerable_search():
    query = request.args.get('q', '')
    
    content = '''
    <div class="vulnerable">
        <h2>❌ Busca VULNERÁVEL</h2>
        <form method="GET">
            <input type="text" name="q" placeholder="Digite o nome do produto" value="{}">
            <button type="submit">Buscar</button>
        </form>
    </div>
    
    <div class="warning">
        <strong>Vulnerabilidade:</strong> Concatenação de strings na query SQL
    </div>
    '''.format(query)
    
    if query:
        try:
            conn = sqlite3.connect('products.db')
            # ❌ VULNERÁVEL: Concatenação direta
            sql = f"SELECT * FROM products WHERE name LIKE '%{query}%'"
            content += f'<p><strong>Query executada:</strong></p><pre>{sql}</pre>'
            
            cursor = conn.execute(sql)
            results = cursor.fetchall()
            conn.close()
            
            if results:
                content += '<table><tr><th>ID</th><th>Nome</th><th>Preço</th><th>Descrição</th></tr>'
                for row in results:
                    content += f'<tr><td>{row[0]}</td><td>{row[1]}</td><td>R$ {row[2]}</td><td>{row[3]}</td></tr>'
                content += '</table>'
            else:
                content += '<p>Nenhum resultado encontrado.</p>'
                
        except Exception as e:
            content += f'<p style="color: red;"><strong>Erro SQL:</strong> {str(e)}</p>'
            content += '<p>⚠️ Mensagem de erro exposta - outra vulnerabilidade!</p>'
    
    content += '''
    <h3>Teste estes payloads:</h3>
    <ul>
        <li><a href="/vulnerable/search?q=Laptop">Laptop</a> (normal)</li>
        <li><a href="/vulnerable/search?q=test' OR '1'='1">test' OR '1'='1</a> (bypass)</li>
        <li><a href="/vulnerable/search?q=' UNION SELECT id, username, password, email FROM users--">' UNION SELECT...</a> (union-based)</li>
    </ul>
    <p><a href="/">← Voltar</a></p>
    '''
    
    return render_template_string(TEMPLATE, title='Busca Vulnerável', content=content)

@app.route('/vulnerable/login', methods=['GET', 'POST'])
def vulnerable_login():
    content = '''
    <div class="vulnerable">
        <h2>❌ Login VULNERÁVEL</h2>
        <form method="POST">
            <input type="text" name="username" placeholder="Username"><br>
            <input type="password" name="password" placeholder="Password"><br>
            <button type="submit">Login</button>
        </form>
    </div>
    '''
    
    if request.method == 'POST':
        username = request.form.get('username', '')
        password = request.form.get('password', '')
        
        try:
            conn = sqlite3.connect('products.db')
            # ❌ VULNERÁVEL: Concatenação direta
            sql = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
            content += f'<p><strong>Query executada:</strong></p><pre>{sql}</pre>'
            
            cursor = conn.execute(sql)
            user = cursor.fetchone()
            conn.close()
            
            if user:
                content += f'<p style="color: green;">✅ Login bem-sucedido! Bem-vindo, {user[1]}!</p>'
                content += f'<p>Email: {user[3]}</p>'
            else:
                content += '<p style="color: red;">❌ Credenciais inválidas</p>'
                
        except Exception as e:
            content += f'<p style="color: red;"><strong>Erro SQL:</strong> {str(e)}</p>'
    
    content += '''
    <h3>Teste estes payloads no username:</h3>
    <ul>
        <li><code>admin'--</code></li>
        <li><code>' OR '1'='1'--</code></li>
        <li><code>admin' OR '1'='1</code></li>
    </ul>
    <p>Senha pode ser qualquer coisa quando usar payload de bypass!</p>
    <p><a href="/">← Voltar</a></p>
    '''
    
    return render_template_string(TEMPLATE, title='Login Vulnerável', content=content)

@app.route('/vulnerable/product')
def vulnerable_product():
    product_id = request.args.get('id', '1')
    
    content = '''
    <div class="vulnerable">
        <h2>❌ Produto por ID VULNERÁVEL</h2>
        <form method="GET">
            ID do Produto: <input type="text" name="id" value="{}">
            <button type="submit">Buscar</button>
        </form>
    </div>
    '''.format(product_id)
    
    if product_id:
        try:
            conn = sqlite3.connect('products.db')
            # ❌ VULNERÁVEL
            sql = f"SELECT * FROM products WHERE id = {product_id}"
            content += f'<p><strong>Query executada:</strong></p><pre>{sql}</pre>'
            
            cursor = conn.execute(sql)
            results = cursor.fetchall()
            conn.close()
            
            if results:
                content += '<table><tr><th>Coluna 1</th><th>Coluna 2</th><th>Coluna 3</th><th>Coluna 4</th></tr>'
                for row in results:
                    content += f'<tr><td>{row[0]}</td><td>{row[1]}</td><td>{row[2]}</td><td>{row[3]}</td></tr>'
                content += '</table>'
            else:
                content += '<p>Produto não encontrado.</p>'
                
        except Exception as e:
            content += f'<p style="color: red;"><strong>Erro SQL:</strong> {str(e)}</p>'
    
    content += '''
    <h3>Teste estes payloads:</h3>
    <ul>
        <li><a href="/vulnerable/product?id=1">1</a> (normal)</li>
        <li><a href="/vulnerable/product?id=1 OR 1=1">1 OR 1=1</a> (todos os produtos)</li>
        <li><a href="/vulnerable/product?id=1 UNION SELECT id, username, password, email FROM users--">UNION SELECT</a> (extrair usuários)</li>
    </ul>
    <p><a href="/">← Voltar</a></p>
    '''
    
    return render_template_string(TEMPLATE, title='Produto Vulnerável', content=content)

# ============= EXEMPLOS SEGUROS =============

@app.route('/secure/search')
def secure_search():
    query = request.args.get('q', '')
    
    content = '''
    <div class="secure">
        <h2>✅ Busca SEGURA</h2>
        <form method="GET">
            <input type="text" name="q" placeholder="Digite o nome do produto" value="{}">
            <button type="submit">Buscar</button>
        </form>
    </div>
    
    <div class="warning">
        <strong>Correção:</strong> Uso de prepared statements (parametrização)
    </div>
    '''.format(query)
    
    if query:
        try:
            conn = sqlite3.connect('products.db')
            # ✅ SEGURO: Parametrização
            sql = "SELECT * FROM products WHERE name LIKE ?"
            content += f'<p><strong>Query (parametrizada):</strong></p><pre>{sql}</pre>'
            content += f'<p><strong>Parâmetro:</strong> %{query}%</p>'
            
            cursor = conn.execute(sql, (f'%{query}%',))
            results = cursor.fetchall()
            conn.close()
            
            if results:
                content += '<table><tr><th>ID</th><th>Nome</th><th>Preço</th><th>Descrição</th></tr>'
                for row in results:
                    content += f'<tr><td>{row[0]}</td><td>{row[1]}</td><td>R$ {row[2]}</td><td>{row[3]}</td></tr>'
                content += '</table>'
            else:
                content += '<p>Nenhum resultado encontrado.</p>'
                
        except Exception as e:
            # ✅ SEGURO: Mensagem genérica
            content += '<p style="color: red;">Erro ao processar busca. Tente novamente.</p>'
            # Log interno (não exposto ao usuário)
            print(f"[ERROR] {str(e)}")
    
    content += '''
    <h3>Teste os mesmos payloads:</h3>
    <ul>
        <li><a href="/secure/search?q=Laptop">Laptop</a> (normal)</li>
        <li><a href="/secure/search?q=test' OR '1'='1">test' OR '1'='1</a> (não funciona!)</li>
    </ul>
    <p>✅ Os payloads maliciosos são tratados como strings literais!</p>
    <p><a href="/">← Voltar</a></p>
    '''
    
    return render_template_string(TEMPLATE, title='Busca Segura', content=content)

@app.route('/secure/login', methods=['GET', 'POST'])
def secure_login():
    content = '''
    <div class="secure">
        <h2>✅ Login SEGURO</h2>
        <form method="POST">
            <input type="text" name="username" placeholder="Username"><br>
            <input type="password" name="password" placeholder="Password"><br>
            <button type="submit">Login</button>
        </form>
    </div>
    '''
    
    if request.method == 'POST':
        username = request.form.get('username', '')
        password = request.form.get('password', '')
        
        try:
            conn = sqlite3.connect('products.db')
            # ✅ SEGURO: Parametrização
            sql = "SELECT * FROM users WHERE username=? AND password=?"
            content += f'<p><strong>Query (parametrizada):</strong></p><pre>{sql}</pre>'
            
            cursor = conn.execute(sql, (username, password))
            user = cursor.fetchone()
            conn.close()
            
            if user:
                content += f'<p style="color: green;">✅ Login bem-sucedido! Bem-vindo, {user[1]}!</p>'
            else:
                # ✅ Mensagem genérica
                content += '<p style="color: red;">❌ Credenciais inválidas</p>'
                
        except Exception as e:
            # ✅ Mensagem genérica
            content += '<p style="color: red;">Erro ao processar login. Tente novamente.</p>'
            print(f"[ERROR] {str(e)}")
    
    content += '''
    <h3>Teste os mesmos payloads:</h3>
    <ul>
        <li>Username: <code>admin'--</code></li>
        <li>Username: <code>' OR '1'='1'--</code></li>
    </ul>
    <p>✅ Todos os payloads de SQL Injection falham!</p>
    <p>Credenciais válidas: admin/admin123 ou user1/senha123</p>
    <p><a href="/">← Voltar</a></p>
    '''
    
    return render_template_string(TEMPLATE, title='Login Seguro', content=content)

if __name__ == '__main__':
    print("\n" + "="*70)
    print("LABORATÓRIO DE SQL INJECTION")
    print("="*70)
    print("\nEste laboratório demonstra:")
    print("❌ Exemplos VULNERÁVEIS de SQL Injection")
    print("✅ Exemplos SEGUROS com prepared statements")
    print("\nAcesse: http://127.0.0.1:5002")
    print("\n⚠️  Use APENAS em ambiente local de testes!")
    print("="*70 + "\n")
    
    app.run(debug=True, port=5002)

