# A05:2021 - Security Misconfiguration (Configuração Incorreta de Segurança)

## 📋 Índice
- [O que é?](#o-que-é)
- [Por que é perigoso?](#por-que-é-perigoso)
- [Tipos de Misconfiguration](#tipos-de-misconfiguration)
- [Exemplos Práticos](#exemplos-práticos)
- [Como Explorar](#como-explorar)
- [Como Prevenir](#como-prevenir)
- [Laboratório Prático](#laboratório-prático)

## O que é?

**Security Misconfiguration** ocorre quando componentes de segurança são configurados incorretamente ou deixados com configurações padrão, criando vulnerabilidades que podem ser exploradas.

### Conceito Simples

É como comprar uma casa com um sistema de alarme de última geração, mas deixar a senha como "1234" ou deixar o manual de instruções na porta de entrada!

### Exemplos Comuns

- Senhas padrão não alteradas
- Mensagens de erro detalhadas em produção
- Serviços desnecessários habilitados
- Páginas de administração acessíveis publicamente
- Permissões de arquivo incorretas
- Recursos de debug ativos em produção

## Por que é perigoso?

**Impactos Possíveis:**
- 🔴 Acesso não autorizado ao sistema
- 🔴 Exposição de dados sensíveis
- 🔴 Execução remota de código
- 🔴 Comprometimento completo do servidor
- 🔴 Vazamento de informações do sistema
- 🔴 Acesso a interfaces administrativas

## Tipos de Misconfiguration

### 1. Credenciais Padrão

Senhas e usuários padrão não alterados após instalação.

**Exemplos Comuns:**
```
admin:admin
admin:password
root:root
admin:123456
administrator:administrator
```

### 2. Debug/Development Habilitado

Modo de desenvolvimento ativo em produção.

```python
# ❌ VULNERÁVEL em Produção
DEBUG = True
app.run(debug=True)

# Expõe:
# - Stack traces detalhados
# - Variáveis de ambiente
# - Código fonte
# - Console interativo (Werkzeug debugger)
```

### 3. Mensagens de Erro Detalhadas

Informações técnicas expostas aos usuários.

```
# ❌ Mensagem de erro ruim
Error: MySQL connection failed to server 192.168.1.100:3306 
using root@localhost with password 'secretpass123'

# ✅ Mensagem de erro boa
Error: Unable to connect to database. Please try again later.
```

### 4. Directory Listing Habilitado

Servidor web permite listar diretórios.

```
# ❌ VULNERÁVEL: Navegador mostra lista de arquivos
http://site.com/uploads/
→ Lista todos os arquivos do diretório

# ✅ SEGURO: Retorna 403 Forbidden
```

### 5. Backup e Arquivos Temporários

Arquivos de backup acessíveis publicamente.

```bash
# Arquivos comuns encontrados:
.env
.git/
.svn/
config.php.bak
database.sql
.DS_Store
web.config
```

### 6. CORS Mal Configurado

Cross-Origin Resource Sharing muito permissivo.

```javascript
// ❌ VULNERÁVEL: Permite qualquer origem
Access-Control-Allow-Origin: *
Access-Control-Allow-Credentials: true

// ✅ SEGURO: Específico
Access-Control-Allow-Origin: https://trusted-site.com
```

### 7. Headers de Segurança Ausentes

Falta de headers HTTP de segurança.

```
Missing Headers:
❌ Strict-Transport-Security
❌ X-Frame-Options
❌ X-Content-Type-Options
❌ Content-Security-Policy
❌ X-XSS-Protection
```

## Exemplos Práticos

### Exemplo 1: Debug Habilitado em Produção

**Flask com Debug:**
```python
# app.py
from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    # Código com bug intencional
    result = 1 / 0  # ZeroDivisionError
    return "Hello"

if __name__ == '__main__':
    # ❌ VULNERÁVEL: Debug em produção
    app.run(debug=True, host='0.0.0.0')
```

**Exploração:**
Quando ocorre um erro, o Werkzeug Debugger é exposto com:
- Stack trace completo
- Variáveis locais de cada frame
- **Console interativo** - Execute código Python!

```python
# No console do debugger, atacante pode:
import os
os.system('cat /etc/passwd')
os.system('whoami')
# RCE completo!
```

**Configuração SEGURA:**
```python
# app.py
import logging
from flask import Flask

app = Flask(__name__)

# ✅ SEGURO em Produção
if app.config['ENV'] == 'production':
    app.config['DEBUG'] = False
    app.config['TESTING'] = False
    
    # Configurar logging apropriado
    logging.basicConfig(
        filename='app.log',
        level=logging.ERROR,
        format='%(asctime)s %(levelname)s: %(message)s'
    )

@app.errorhandler(500)
def internal_error(error):
    # Não expor detalhes do erro
    logging.error(f'Server Error: {error}')
    return "Internal Server Error", 500

if __name__ == '__main__':
    app.run(debug=False, host='127.0.0.1')
```

### Exemplo 2: Arquivo .git Exposto

**Situação Vulnerável:**
```bash
# Estrutura de diretórios em produção
/var/www/html/
├── .git/           ← ❌ Exposto!
├── index.php
└── config.php
```

**Exploração:**
```bash
# Atacante pode baixar todo o repositório
git-dumper http://site-alvo.com/.git/ output/

# Ou usando wget
wget -r http://site-alvo.com/.git/

# Reconstruir repositório
cd output/
git checkout -- .

# Agora tem acesso a:
# - Todo o código fonte
# - Histórico de commits
# - Senhas em commits antigos
# - Chaves de API
# - Estrutura do projeto
```

**Prevenção (Nginx):**
```nginx
# Bloquear acesso a arquivos ocultos
location ~ /\. {
    deny all;
    access_log off;
    log_not_found off;
}

# Específico para .git
location ~ /\.git {
    deny all;
}
```

**Prevenção (Apache .htaccess):**
```apache
# Bloquear .git
<DirectoryMatch "^/.*/\.git/">
    Require all denied
</DirectoryMatch>

# Bloquear arquivos ocultos
RedirectMatch 404 /\..*$
```

### Exemplo 3: Arquivo .env Acessível

**Arquivo .env com segredos:**
```bash
# .env
DB_HOST=192.168.1.100
DB_USER=admin
DB_PASSWORD=SuperSecret123!
API_KEY=sk_live_abc123xyz789
AWS_ACCESS_KEY=AKIAIOSFODNN7EXAMPLE
AWS_SECRET_KEY=wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY
JWT_SECRET=minha-chave-super-secreta
```

**Exploração:**
```bash
# Se acessível via web
curl http://site-alvo.com/.env

# Atacante obtém:
# - Credenciais do banco
# - Chaves de API
# - Segredos de JWT
# - Acesso completo ao sistema!
```

**Proteção:**
```nginx
# Nginx - Bloquear .env
location ~ /\.env {
    deny all;
    return 404;
}
```

```apache
# Apache - .htaccess
<Files ".env">
    Require all denied
</Files>
```

**Melhor Prática:**
```bash
# Nunca colocar .env na raiz pública!
/projeto/
├── public/          ← Raiz web (public_html)
│   └── index.php
├── .env            ← ✅ Fora da raiz web
├── config/
└── src/
```

### Exemplo 4: Painel Admin Sem Proteção

**Vulnerável:**
```
http://site.com/admin/
http://site.com/administrator/
http://site.com/wp-admin/
http://site.com/phpmyadmin/

↑ Acessível para qualquer pessoa!
```

**Proteção por IP (Nginx):**
```nginx
# Restringir /admin/ por IP
location /admin/ {
    allow 192.168.1.0/24;  # Rede interna
    allow 10.0.0.5;        # IP específico
    deny all;
    
    try_files $uri $uri/ /index.php?$query_string;
}
```

**Proteção por Autenticação Básica:**
```nginx
# Nginx
location /admin/ {
    auth_basic "Área Restrita";
    auth_basic_user_file /etc/nginx/.htpasswd;
}
```

```bash
# Criar arquivo de senha
htpasswd -c /etc/nginx/.htpasswd admin
```

**Melhor: Autenticação Forte + 2FA:**
```python
from flask import Flask, session
from functools import wraps

def require_2fa(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('2fa_verified'):
            return redirect('/verify-2fa')
        return f(*args, **kwargs)
    return decorated_function

@app.route('/admin/dashboard')
@login_required
@require_2fa
def admin_dashboard():
    return render_template('admin.html')
```

### Exemplo 5: CORS Mal Configurado

**Código Vulnerável:**
```javascript
// Express.js - VULNERÁVEL
app.use((req, res, next) => {
    res.header('Access-Control-Allow-Origin', '*');
    res.header('Access-Control-Allow-Credentials', 'true');
    next();
});

// Problema: Qualquer site pode fazer requisições
// E o navegador incluirá cookies/credenciais!
```

**Exploração:**
```html
<!-- Site malicioso (evil.com) -->
<script>
// Faz requisição para API vulnerável
fetch('https://banco-vulneravel.com/api/transferir', {
    method: 'POST',
    credentials: 'include',  // Inclui cookies
    body: JSON.stringify({
        destino: 'conta-atacante',
        valor: 10000
    })
});
// Funciona porque CORS permite qualquer origem!
</script>
```

**Configuração SEGURA:**
```javascript
// Express.js - SEGURO
const cors = require('cors');

const whitelist = [
    'https://site-confiavel.com',
    'https://app.site-confiavel.com'
];

const corsOptions = {
    origin: function (origin, callback) {
        if (whitelist.indexOf(origin) !== -1 || !origin) {
            callback(null, true);
        } else {
            callback(new Error('Not allowed by CORS'));
        }
    },
    credentials: true,
    methods: ['GET', 'POST'],
    allowedHeaders: ['Content-Type', 'Authorization']
};

app.use(cors(corsOptions));
```

### Exemplo 6: Headers de Segurança Ausentes

**Teste com curl:**
```bash
curl -I https://site-vulneravel.com

# Resposta sem headers de segurança:
HTTP/1.1 200 OK
Server: Apache/2.4.41          ← ❌ Expõe versão
Content-Type: text/html
# Faltam headers de segurança!
```

**Implementação de Headers (Express):**
```javascript
const helmet = require('helmet');

app.use(helmet({
    // HSTS - Força HTTPS
    hsts: {
        maxAge: 31536000,
        includeSubDomains: true,
        preload: true
    },
    
    // Previne Clickjacking
    frameguard: {
        action: 'deny'
    },
    
    // Previne MIME sniffing
    noSniff: true,
    
    // XSS Protection
    xssFilter: true,
    
    // Content Security Policy
    contentSecurityPolicy: {
        directives: {
            defaultSrc: ["'self'"],
            scriptSrc: ["'self'", "'unsafe-inline'"],
            styleSrc: ["'self'", "'unsafe-inline'"],
            imgSrc: ["'self'", "data:", "https:"],
        }
    },
    
    // Esconde tecnologia
    hidePoweredBy: true
}));
```

**Configuração Nginx:**
```nginx
# Headers de segurança
add_header Strict-Transport-Security "max-age=31536000; includeSubDomains; preload" always;
add_header X-Frame-Options "DENY" always;
add_header X-Content-Type-Options "nosniff" always;
add_header X-XSS-Protection "1; mode=block" always;
add_header Referrer-Policy "strict-origin-when-cross-origin" always;
add_header Content-Security-Policy "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline';" always;

# Esconder versão do servidor
server_tokens off;
```

## Como Explorar

### 🔍 Reconhecimento

#### 1. Identificar Tecnologias

```bash
# Wappalyzer (extensão de navegador)
# Ou via CLI:
whatweb https://site-alvo.com

# Identificar servidor web
curl -I https://site-alvo.com | grep Server

# Verificar headers de segurança
curl -I https://site-alvo.com
```

#### 2. Buscar Arquivos Sensíveis

```bash
# Wordlist de arquivos comuns
.env
.git/
.svn/
.DS_Store
web.config
database.sql
backup.sql
config.php.bak
.htaccess
robots.txt
sitemap.xml
phpinfo.php
test.php
```

**Ferramenta: dirsearch**
```bash
# Buscar diretórios e arquivos
dirsearch -u https://site-alvo.com -e php,html,js,txt,bak

# Procurar por backups
dirsearch -u https://site-alvo.com -w /usr/share/wordlists/backup-files.txt
```

**Ferramenta: gobuster**
```bash
# Enumeração de diretórios
gobuster dir -u https://site-alvo.com -w /usr/share/wordlists/dirb/common.txt

# Procurar arquivos específicos
gobuster dir -u https://site-alvo.com -w wordlist.txt -x php,txt,bak,old
```

#### 3. Testar Credenciais Padrão

```bash
# Lista de credenciais padrão
admin:admin
admin:password
admin:123456
root:root
administrator:password
sa:sa
```

**Ferramenta: Hydra**
```bash
# Brute force em formulário de login
hydra -L users.txt -P passwords.txt site-alvo.com http-post-form \
"/login:username=^USER^&password=^PASS^:Invalid credentials"
```

#### 4. Verificar SSL/TLS

```bash
# testssl.sh - Scanner completo
./testssl.sh https://site-alvo.com

# Verificar certificado
openssl s_client -connect site-alvo.com:443 -servername site-alvo.com

# SSLLabs (online)
https://www.ssllabs.com/ssltest/analyze.html?d=site-alvo.com
```

### 🛠️ Ferramentas de Auditoria

1. **Nikto** - Scanner web
```bash
nikto -h https://site-alvo.com
```

2. **OWASP ZAP** - Proxy de interceptação e scanner

3. **Nmap** - Scanner de portas e serviços
```bash
# Scan de serviços
nmap -sV -sC site-alvo.com

# Scripts de vulnerabilidade
nmap --script vuln site-alvo.com
```

4. **WPScan** - WordPress specific
```bash
wpscan --url https://site-wordpress.com --enumerate u,p,t
```

## Como Prevenir

### ✅ Hardening Checklist

#### 1. Servidor Web

**Apache:**
```apache
# Desabilitar listing de diretórios
Options -Indexes

# Esconder versão
ServerTokens Prod
ServerSignature Off

# Limitar métodos HTTP
<LimitExcept GET POST HEAD>
    Require all denied
</LimitExcept>

# Proteção contra clickjacking
Header always append X-Frame-Options DENY

# Desabilitar TRACE
TraceEnable off
```

**Nginx:**
```nginx
# Esconder versão
server_tokens off;

# Limitar métodos
if ($request_method !~ ^(GET|HEAD|POST)$ ) {
    return 444;
}

# Timeout
client_body_timeout 10;
client_header_timeout 10;
keepalive_timeout 5 5;
send_timeout 10;

# Buffer overflow protection
client_body_buffer_size 1K;
client_header_buffer_size 1k;
client_max_body_size 1k;
large_client_header_buffers 2 1k;
```

#### 2. Banco de Dados

**MySQL:**
```sql
-- Remover usuários padrão
DROP USER 'root'@'%';

-- Criar usuário específico
CREATE USER 'app_user'@'localhost' IDENTIFIED BY 'senha_forte_aqui';
GRANT SELECT, INSERT, UPDATE ON app_db.* TO 'app_user'@'localhost';

-- Bind apenas local
bind-address = 127.0.0.1

-- Desabilitar arquivos locais
local-infile = 0
```

#### 3. Aplicação

**Configuração de Produção (Python/Flask):**
```python
# config.py
import os

class ProductionConfig:
    DEBUG = False
    TESTING = False
    
    # Segredos de variáveis de ambiente
    SECRET_KEY = os.environ.get('SECRET_KEY')
    
    # Database
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Sessão segura
    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    
    # Outras configurações
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max
    
    # Logging
    LOG_LEVEL = 'INFO'
```

#### 4. Firewall de Aplicação

**ModSecurity (WAF):**
```apache
# Instalar ModSecurity
apt-get install libapache2-mod-security2

# Ativar
a2enmod security2

# Configuração básica
SecRuleEngine On
SecRequestBodyAccess On
SecResponseBodyAccess Off

# OWASP Core Rule Set
Include /etc/modsecurity/crs/crs-setup.conf
Include /etc/modsecurity/crs/rules/*.conf
```

#### 5. Monitoramento

```python
# Logging estruturado
import logging
import json

class SecurityLogger:
    def __init__(self):
        self.logger = logging.getLogger('security')
        handler = logging.FileHandler('/var/log/app/security.log')
        self.logger.addHandler(handler)
    
    def log_login_attempt(self, username, ip, success):
        self.logger.info(json.dumps({
            'event': 'login_attempt',
            'username': username,
            'ip': ip,
            'success': success,
            'timestamp': datetime.now().isoformat()
        }))
    
    def log_suspicious_activity(self, description, ip, user=None):
        self.logger.warning(json.dumps({
            'event': 'suspicious_activity',
            'description': description,
            'ip': ip,
            'user': user,
            'timestamp': datetime.now().isoformat()
        }))
```

### Checklist Completo

- [ ] Debug mode desabilitado em produção
- [ ] Mensagens de erro genéricas
- [ ] Credenciais padrão alteradas
- [ ] Directory listing desabilitado
- [ ] Arquivos sensíveis protegidos (.env, .git)
- [ ] Headers de segurança configurados
- [ ] CORS configurado corretamente
- [ ] SSL/TLS configurado (TLS 1.2+)
- [ ] Versões de software atualizadas
- [ ] Serviços desnecessários desabilitados
- [ ] Permissões de arquivo corretas
- [ ] Firewall configurado
- [ ] Logs configurados e monitorados
- [ ] Backup automático e seguro

## Laboratório Prático

### 🧪 Exercício 1: Auditoria de Segurança

Use estas ferramentas no seu próprio site de teste:

```bash
# 1. Nikto
nikto -h http://localhost

# 2. testssl.sh
./testssl.sh https://localhost

# 3. Verificar headers
curl -I https://localhost

# 4. Procurar arquivos
gobuster dir -u https://localhost -w common.txt
```

### 🧪 Exercício 2: Hardening

Configure um servidor web do zero com todas as proteções:

1. Instalar Nginx/Apache
2. Configurar SSL/TLS
3. Adicionar headers de segurança
4. Desabilitar directory listing
5. Proteger arquivos sensíveis
6. Configurar firewall
7. Testar com scanners

### 🧪 Exercício 3: Correção de Misconfigurations

Corrija as vulnerabilidades neste ambiente:

```bash
# Arquivo vulnerável fornecido
# Identifique e corrija:
# - Debug habilitado
# - .git acessível
# - Headers ausentes
# - Credenciais padrão
# - CORS mal configurado
```

## 📚 Recursos Adicionais

- [OWASP Configuration Cheat Sheet](https://cheatsheetseries.owasp.org/)
- [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks/)
- [Mozilla Observatory](https://observatory.mozilla.org/)
- [Security Headers](https://securityheaders.com/)

## 🎯 Resumo

**Lembre-se:**
- Sempre altere credenciais padrão
- Desabilite debug em produção
- Configure headers de segurança
- Proteja arquivos sensíveis
- Mantenha software atualizado
- Use configurações específicas por ambiente
- Audite regularmente
- Monitore logs

---

**Anterior:** [A04 - Insecure Design](../04-insecure-design/README.md) | **Próximo:** [Ferramentas](../ferramentas/README.md)

