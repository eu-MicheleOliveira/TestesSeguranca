# A02:2021 - Cryptographic Failures (Falhas Criptográficas)

## 📋 Índice
- [O que é?](#o-que-é)
- [Por que é perigoso?](#por-que-é-perigoso)
- [Tipos de Vulnerabilidades](#tipos-de-vulnerabilidades)
- [Exemplos Práticos](#exemplos-práticos)
- [Como Explorar](#como-explorar)
- [Como Prevenir](#como-prevenir)
- [Laboratório Prático](#laboratório-prático)

## O que é?

**Cryptographic Failures** (anteriormente conhecida como "Sensitive Data Exposure") ocorre quando dados sensíveis não são adequadamente protegidos através de criptografia ou são protegidos com algoritmos fracos/obsoletos.

### Conceito Simples

É como enviar um cartão postal com sua senha do banco pelo correio - qualquer um que interceptar pode ler! Em vez disso, você deveria colocar em um envelope lacrado (criptografado).

### Dados Sensíveis que Precisam Proteção

- 🔐 Senhas
- 💳 Números de cartão de crédito
- 🆔 Documentos (CPF, RG, CNH)
- 🏥 Dados de saúde
- 💰 Informações financeiras
- 🔑 Tokens de autenticação
- 📧 Informações pessoais (emails, telefones)

## Por que é perigoso?

**Impactos Possíveis:**
- 🔴 Roubo de credenciais
- 🔴 Fraude financeira
- 🔴 Roubo de identidade
- 🔴 Exposição de dados médicos
- 🔴 Violação de privacidade
- 🔴 Multas por não conformidade (LGPD, GDPR)
- 🔴 Perda de confiança dos clientes

## Tipos de Vulnerabilidades

### 1. Dados em Texto Claro (Plaintext)

Armazenamento de dados sensíveis sem qualquer proteção.

**Exemplo:**
```sql
-- VULNERÁVEL: Senha em texto claro
INSERT INTO users (username, password) 
VALUES ('joao', 'senha123');
```

### 2. Criptografia Fraca

Uso de algoritmos obsoletos ou facilmente quebráveis.

**Algoritmos FRACOS (Não use!):**
- MD5
- SHA-1
- DES
- RC4
- ECB mode

### 3. Transmissão Insegura

Envio de dados sensíveis sem criptografia (HTTP em vez de HTTPS).

```
HTTP (VULNERÁVEL):
http://site.com/login
↓ Dados em texto claro ↓
Qualquer um na rede pode interceptar!

HTTPS (SEGURO):
https://site.com/login
↓ Dados criptografados ↓
Protegido contra interceptação
```

### 4. Má Gestão de Chaves

Armazenamento inadequado de chaves criptográficas.

**Erros Comuns:**
```python
# ❌ PÉSSIMO: Chave hardcoded no código
SECRET_KEY = "minha-chave-super-secreta-123"

# ❌ RUIM: Chave no repositório Git
api_key = "sk_live_abc123xyz789"

# ❌ RUIM: Chave em arquivo de configuração versionado
config.json: {"encryption_key": "abc123"}
```

### 5. Salting e Hashing Inadequado

Não usar salt ou usar o mesmo salt para todas as senhas.

```python
# ❌ VULNERÁVEL: Sem salt
hash = md5(password)

# ❌ VULNERÁVEL: Salt fixo para todos
hash = sha256(password + "salt_fixo")

# ✅ CORRETO: Salt único por senha
salt = generate_random_salt()
hash = bcrypt(password + salt)
```

## Exemplos Práticos

### Exemplo 1: Senhas em Texto Claro

**Código VULNERÁVEL (Python):**
```python
import sqlite3

def registrar_usuario(username, password):
    conn = sqlite3.connect('users.db')
    # VULNERÁVEL: Armazena senha em texto claro
    conn.execute(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        (username, password)
    )
    conn.commit()

def login(username, password):
    conn = sqlite3.connect('users.db')
    user = conn.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, password)
    ).fetchone()
    return user is not None
```

**Código SEGURO (com bcrypt):**
```python
import sqlite3
import bcrypt

def registrar_usuario(username, password):
    conn = sqlite3.connect('users.db')
    
    # ✅ SEGURO: Hash com bcrypt (inclui salt automático)
    password_hash = bcrypt.hashpw(
        password.encode('utf-8'),
        bcrypt.gensalt()
    )
    
    conn.execute(
        "INSERT INTO users (username, password_hash) VALUES (?, ?)",
        (username, password_hash)
    )
    conn.commit()

def login(username, password):
    conn = sqlite3.connect('users.db')
    user = conn.execute(
        "SELECT password_hash FROM users WHERE username=?",
        (username,)
    ).fetchone()
    
    if user is None:
        return False
    
    # ✅ SEGURO: Verifica hash
    return bcrypt.checkpw(
        password.encode('utf-8'),
        user[0]
    )
```

### Exemplo 2: Criptografia Fraca

**Código VULNERÁVEL (MD5):**
```python
import hashlib

def hash_password(password):
    # ❌ VULNERÁVEL: MD5 é facilmente quebrado
    return hashlib.md5(password.encode()).hexdigest()

# Exemplo de ataque:
# MD5("senha123") = 482c811da5d5b4bc6d497ffa98491e38
# Procure em banco de rainbow tables e encontra a senha original!
```

**Código SEGURO (Argon2):**
```python
from argon2 import PasswordHasher

def hash_password(password):
    # ✅ SEGURO: Argon2 é o padrão atual (2023)
    ph = PasswordHasher()
    return ph.hash(password)

def verify_password(hash, password):
    ph = PasswordHasher()
    try:
        ph.verify(hash, password)
        return True
    except:
        return False

# Argon2 é resistente a:
# - Ataques de força bruta
# - Rainbow tables
# - Ataques com GPU/ASIC
```

### Exemplo 3: Transmissão Insegura

**Código VULNERÁVEL (HTTP):**
```javascript
// ❌ VULNERÁVEL: Envia senha por HTTP (não criptografado)
function login() {
    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;
    
    fetch('http://api.exemplo.com/login', {
        method: 'POST',
        body: JSON.stringify({ username, password })
    });
}
```

**Código SEGURO (HTTPS):**
```javascript
// ✅ SEGURO: Usa HTTPS
function login() {
    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;
    
    // Note o HTTPS
    fetch('https://api.exemplo.com/login', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ username, password })
    });
}
```

**Configuração de HTTPS (Node.js/Express):**
```javascript
const https = require('https');
const fs = require('fs');
const express = require('express');

const app = express();

// Certificado SSL/TLS
const options = {
    key: fs.readFileSync('privkey.pem'),
    cert: fs.readFileSync('cert.pem')
};

// Servidor HTTPS
https.createServer(options, app).listen(443);

// Redirecionar HTTP para HTTPS
app.use((req, res, next) => {
    if (!req.secure) {
        return res.redirect('https://' + req.headers.host + req.url);
    }
    next();
});
```

### Exemplo 4: Armazenamento de Chaves

**VULNERÁVEL:**
```python
# ❌ Chave hardcoded
encryption_key = "abc123xyz789"

def encrypt_data(data):
    return AES.encrypt(data, encryption_key)
```

**SEGURO:**
```python
import os
from cryptography.fernet import Fernet

# ✅ Chave em variável de ambiente
ENCRYPTION_KEY = os.environ.get('ENCRYPTION_KEY')

if not ENCRYPTION_KEY:
    raise ValueError("ENCRYPTION_KEY não configurada!")

def encrypt_data(data):
    f = Fernet(ENCRYPTION_KEY)
    return f.encrypt(data.encode())

def decrypt_data(encrypted_data):
    f = Fernet(ENCRYPTION_KEY)
    return f.decrypt(encrypted_data).decode()

# No sistema operacional:
# export ENCRYPTION_KEY="sua-chave-gerada-aleatoriamente"
```

### Exemplo 5: Criptografia de Dados Sensíveis

**Criptografando Dados no Banco:**
```python
from cryptography.fernet import Fernet
import os

class SecureDatabase:
    def __init__(self):
        # Chave de criptografia (deve estar em variável de ambiente)
        self.key = os.environ['DB_ENCRYPTION_KEY'].encode()
        self.cipher = Fernet(self.key)
    
    def salvar_cartao_credito(self, user_id, numero_cartao):
        # ✅ Criptografa antes de salvar
        numero_criptografado = self.cipher.encrypt(
            numero_cartao.encode()
        )
        
        db.execute(
            "INSERT INTO cartoes (user_id, numero_criptografado) VALUES (?, ?)",
            (user_id, numero_criptografado)
        )
    
    def obter_cartao_credito(self, user_id):
        resultado = db.execute(
            "SELECT numero_criptografado FROM cartoes WHERE user_id=?",
            (user_id,)
        ).fetchone()
        
        # ✅ Descriptografa ao recuperar
        numero_criptografado = resultado[0]
        return self.cipher.decrypt(numero_criptografado).decode()
```

## Como Explorar

### 🔍 Identificando Vulnerabilidades

#### 1. Análise de Tráfego de Rede

**Ferramenta: Wireshark**

```bash
# Capturar tráfego HTTP
wireshark -i eth0 -f "tcp port 80"

# Filtrar por HTTP
http

# Procurar por:
# - POST requests com senhas
# - Dados sensíveis em URLs (GET)
# - Cookies sem flag Secure
```

#### 2. Testando Algoritmos de Hash

**Identificando MD5/SHA1:**
```python
# Hash MD5 tem sempre 32 caracteres hexadecimais
# Hash SHA1 tem sempre 40 caracteres hexadecimais

exemplo_md5 = "5f4dcc3b5aa765d61d8327deb882cf99"  # 32 chars
exemplo_sha1 = "5baa61e4c9b93f3f0682250b6cf8331b7ee68fd8"  # 40 chars

# Testar em rainbow tables:
# https://crackstation.net/
# https://md5decrypt.net/
```

#### 3. Inspecionando Armazenamento Local

**No navegador:**
```javascript
// Ver localStorage
console.log(localStorage);

// Ver sessionStorage
console.log(sessionStorage);

// Ver cookies
console.log(document.cookie);

// ❌ VULNERÁVEL se encontrar:
// - Senhas em texto claro
// - Tokens sem expiração
// - Dados sensíveis descriptografados
```

#### 4. Análise de Código Fonte

**Procure por:**
```bash
# Chaves hardcoded
grep -r "api_key\s*=\s*['\"]" .
grep -r "secret_key\s*=\s*['\"]" .
grep -r "password\s*=\s*['\"]" .

# Algoritmos fracos
grep -r "md5(" .
grep -r "sha1(" .
grep -r "DES" .

# Conexões HTTP
grep -r "http://" .
```

### 🛠️ Ferramentas de Teste

1. **SSLLabs** - Testar configuração SSL/TLS
   ```
   https://www.ssllabs.com/ssltest/
   ```

2. **testssl.sh** - Scanner de vulnerabilidades TLS/SSL
   ```bash
   ./testssl.sh https://site-alvo.com
   ```

3. **Burp Suite** - Interceptar tráfego HTTPS
   ```
   1. Configure proxy no navegador
   2. Instale certificado do Burp
   3. Intercepte requisições HTTPS
   4. Analise dados transmitidos
   ```

## Como Prevenir

### ✅ Melhores Práticas

#### 1. Use Algoritmos Modernos

**Para Hash de Senhas:**
```python
# ✅ RECOMENDADO (em ordem de preferência):
# 1. Argon2 (vencedor da PHC 2015)
from argon2 import PasswordHasher
ph = PasswordHasher()
hash = ph.hash(password)

# 2. bcrypt
import bcrypt
hash = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

# 3. scrypt
import hashlib
hash = hashlib.scrypt(
    password.encode(),
    salt=salt,
    n=16384,
    r=8,
    p=1
)
```

**Para Criptografia Simétrica:**
```python
# ✅ RECOMENDADO:
from cryptography.fernet import Fernet
# ou
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
# Use AES-256-GCM
```

#### 2. Sempre Use HTTPS

**Forçar HTTPS (Python/Flask):**
```python
from flask import Flask, redirect, request
from flask_talisman import Talisman

app = Flask(__name__)

# ✅ Força HTTPS em todas as requisições
Talisman(app, force_https=True)

@app.before_request
def before_request():
    if not request.is_secure:
        url = request.url.replace('http://', 'https://', 1)
        return redirect(url, code=301)
```

**Configuração NGINX:**
```nginx
server {
    listen 80;
    server_name exemplo.com;
    
    # Redirecionar HTTP para HTTPS
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name exemplo.com;
    
    # Certificados SSL
    ssl_certificate /path/to/cert.pem;
    ssl_certificate_key /path/to/privkey.pem;
    
    # Usar apenas TLS 1.2 e 1.3
    ssl_protocols TLSv1.2 TLSv1.3;
    
    # Cifras seguras
    ssl_ciphers HIGH:!aNULL:!MD5;
    ssl_prefer_server_ciphers on;
    
    # HSTS
    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
}
```

#### 3. Proteja Dados em Repouso

```python
# Exemplo completo de proteção de dados

import os
from cryptography.fernet import Fernet
from argon2 import PasswordHasher

class SecureUserManager:
    def __init__(self):
        # Chave de criptografia de variável de ambiente
        self.encryption_key = os.environ['ENCRYPTION_KEY'].encode()
        self.cipher = Fernet(self.encryption_key)
        self.ph = PasswordHasher()
    
    def criar_usuario(self, username, password, cpf):
        # Hash da senha
        password_hash = self.ph.hash(password)
        
        # Criptografa dados sensíveis (CPF)
        cpf_criptografado = self.cipher.encrypt(cpf.encode())
        
        # Salva no banco
        db.execute(
            """INSERT INTO users 
               (username, password_hash, cpf_encrypted) 
               VALUES (?, ?, ?)""",
            (username, password_hash, cpf_criptografado)
        )
    
    def verificar_login(self, username, password):
        user = db.execute(
            "SELECT password_hash FROM users WHERE username=?",
            (username,)
        ).fetchone()
        
        try:
            self.ph.verify(user[0], password)
            return True
        except:
            return False
    
    def obter_cpf(self, user_id):
        user = db.execute(
            "SELECT cpf_encrypted FROM users WHERE id=?",
            (user_id,)
        ).fetchone()
        
        return self.cipher.decrypt(user[0]).decode()
```

#### 4. Gestão Segura de Chaves

**Estrutura Recomendada:**
```
projeto/
├── .env                    # Chaves (NUNCA commitar)
├── .env.example           # Template sem valores
├── .gitignore             # Inclui .env
└── app/
    └── config.py          # Carrega de variáveis de ambiente
```

**.env:**
```bash
# Nunca commitar este arquivo!
ENCRYPTION_KEY=yZD8vXKH5mP2nR9sT3wU6aB1cE4fG7hJ0kL
DATABASE_KEY=aB1cD2eF3gH4iJ5kL6mN7oP8qR9sT0uV
SECRET_KEY=xY9zA8bC7dE6fG5hI4jK3lM2nO1pQ0rS
```

**.env.example:**
```bash
# Template - valores devem ser gerados e configurados
ENCRYPTION_KEY=your_encryption_key_here
DATABASE_KEY=your_database_key_here
SECRET_KEY=your_secret_key_here
```

**config.py:**
```python
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    ENCRYPTION_KEY = os.environ.get('ENCRYPTION_KEY')
    DATABASE_KEY = os.environ.get('DATABASE_KEY')
    SECRET_KEY = os.environ.get('SECRET_KEY')
    
    @staticmethod
    def validate():
        """Valida se todas as chaves estão configuradas"""
        required = ['ENCRYPTION_KEY', 'DATABASE_KEY', 'SECRET_KEY']
        for key in required:
            if not os.environ.get(key):
                raise ValueError(f"Variável de ambiente {key} não configurada!")
```

**.gitignore:**
```
.env
*.key
*.pem
secrets/
```

#### 5. Headers de Segurança

```python
from flask import Flask

app = Flask(__name__)

@app.after_request
def set_security_headers(response):
    # Força HTTPS
    response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
    
    # Previne clickjacking
    response.headers['X-Frame-Options'] = 'DENY'
    
    # Previne MIME sniffing
    response.headers['X-Content-Type-Options'] = 'nosniff'
    
    # XSS Protection
    response.headers['X-XSS-Protection'] = '1; mode=block'
    
    # Content Security Policy
    response.headers['Content-Security-Policy'] = "default-src 'self'"
    
    return response
```

### Checklist de Segurança Criptográfica

- [ ] Senhas são hasheadas com Argon2/bcrypt/scrypt?
- [ ] Dados sensíveis são criptografados no banco?
- [ ] Toda comunicação usa HTTPS?
- [ ] Chaves não estão hardcoded no código?
- [ ] Chaves não estão no repositório Git?
- [ ] Certificados SSL/TLS estão atualizados?
- [ ] Usa apenas TLS 1.2 ou superior?
- [ ] Headers de segurança configurados?
- [ ] Cookies têm flags Secure e HttpOnly?
- [ ] Não usa MD5, SHA1, DES ou algoritmos fracos?

## Laboratório Prático

### 🧪 Exercício 1: Quebrando MD5

```python
# Desafio: Quebre estas senhas MD5

hashes = {
    'admin': '5f4dcc3b5aa765d61d8327deb882cf99',
    'user1': 'e10adc3949ba59abbe56e057f20f883e',
    'user2': '25d55ad283aa400af464c76d713c07ad'
}

# Use:
# 1. https://crackstation.net/
# 2. hashcat
# 3. john the ripper

# Depois implemente versão segura com bcrypt!
```

### 🧪 Exercício 2: Implementar Sistema Seguro

Crie um sistema de cadastro/login seguro:

```python
# Requisitos:
# 1. Hash de senha com bcrypt
# 2. Criptografia de CPF com Fernet
# 3. Validação de força de senha
# 4. Rate limiting em login
# 5. Armazenamento seguro de chaves

# Exemplo de estrutura:
class SecureAuthSystem:
    def register(self, username, password, cpf):
        pass  # Implementar
    
    def login(self, username, password):
        pass  # Implementar
    
    def get_user_cpf(self, user_id):
        pass  # Implementar
```

### 🧪 Exercício 3: Auditoria de Segurança

Analise este código e liste todas as vulnerabilidades:

```python
import hashlib

SECRET_KEY = "minha-chave-123"  # Vulnerabilidade 1?

def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()  # Vulnerabilidade 2?

def save_credit_card(user_id, number):
    db.execute(
        "INSERT INTO cards VALUES (?, ?)",
        (user_id, number)  # Vulnerabilidade 3?
    )

def send_data():
    requests.post(
        'http://api.com/data',  # Vulnerabilidade 4?
        json={'secret': 'valor'}
    )
```

## 📚 Recursos Adicionais

- [OWASP Cryptographic Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html)
- [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
- [Let's Encrypt](https://letsencrypt.org/) - Certificados SSL/TLS gratuitos
- [Cryptography Python Library](https://cryptography.io/)

## 🎯 Resumo

**Lembre-se:**
- NUNCA armazene senhas em texto claro
- Use Argon2, bcrypt ou scrypt para hash de senhas
- Sempre use HTTPS
- Criptografe dados sensíveis em repouso
- Gerencie chaves com variáveis de ambiente
- Evite algoritmos fracos (MD5, SHA1, DES)
- Implemente headers de segurança

---

**Anterior:** [A01 - Broken Access Control](../01-broken-access-control/README.md) | **Próximo:** [A03 - Injection](../03-injection/README.md)

