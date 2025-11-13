# A01:2021 - Broken Access Control (Controle de Acesso Quebrado)

## 📋 Índice
- [O que é?](#o-que-é)
- [Por que é perigoso?](#por-que-é-perigoso)
- [Tipos de Vulnerabilidades](#tipos-de-vulnerabilidades)
- [Exemplos Práticos](#exemplos-práticos)
- [Como Explorar](#como-explorar)
- [Como Prevenir](#como-prevenir)
- [Laboratório Prático](#laboratório-prático)

## O que é?

**Broken Access Control** ocorre quando uma aplicação não valida adequadamente se um usuário tem permissão para acessar determinados recursos, executar ações ou visualizar dados.

### Conceito Simples

Imagine uma escola onde todos os alunos têm a mesma chave. Um aluno pode entrar na sala dos professores, ver as provas e alterar notas - simplesmente porque não há nenhum controle impedindo. Isso é controle de acesso quebrado!

### Em Aplicações Web

Acontece quando:
- Usuários comuns podem acessar funções de administrador
- Um usuário pode ver/editar dados de outro usuário
- Manipulação de URLs permite acesso não autorizado
- Falta de verificação de permissões no lado do servidor

## Por que é perigoso?

**Impactos Possíveis:**
- 🔴 Acesso a dados confidenciais de outros usuários
- 🔴 Modificação ou exclusão de dados críticos
- 🔴 Elevação de privilégios (usuário comum vira admin)
- 🔴 Execução de funções administrativas
- 🔴 Vazamento de informações sensíveis
- 🔴 Comprometimento total do sistema

## Tipos de Vulnerabilidades

### 1. Insecure Direct Object Reference (IDOR)

Acesso direto a objetos através de parâmetros manipuláveis.

**Exemplo Vulnerável:**
```
https://site.com/perfil?id=123
https://site.com/documento?doc_id=456
```

**Problema:** Mudando o ID, você acessa dados de outros usuários!

### 2. URL Tampering (Adulteração de URL)

Manipulação de URLs para acessar recursos restritos.

**Exemplo:**
```
https://site.com/user/dashboard
https://site.com/admin/dashboard  ← Apenas mudando a URL!
```

### 3. Missing Function Level Access Control

Funções administrativas sem verificação de permissões.

**Exemplo:**
```
POST /api/user/delete
POST /api/admin/deleteUser  ← Sem verificação!
```

### 4. Elevation of Privilege

Escalada de privilégios através de manipulação de parâmetros.

**Exemplo:**
```json
{
  "username": "joao",
  "email": "joao@email.com",
  "role": "admin"  ← Usuário define próprio papel!
}
```

### 5. Path Traversal

Acesso a arquivos fora do diretório permitido.

**Exemplo:**
```
https://site.com/download?file=../../etc/passwd
```

## Exemplos Práticos

### Exemplo 1: IDOR Simples

**Cenário:** Sistema de e-commerce com visualização de pedidos

**URL Vulnerável:**
```
GET /pedido?id=1234
```

**Exploit:**
```bash
# Ver seu próprio pedido
curl https://loja.com/pedido?id=1234

# Ver pedido de outra pessoa (VULNERÁVEL!)
curl https://loja.com/pedido?id=1235
curl https://loja.com/pedido?id=1236
```

**Código Vulnerável (Python/Flask):**
```python
@app.route('/pedido')
def ver_pedido():
    pedido_id = request.args.get('id')
    # VULNERÁVEL: Não verifica se o pedido pertence ao usuário logado
    pedido = database.get_pedido(pedido_id)
    return render_template('pedido.html', pedido=pedido)
```

**Código Seguro:**
```python
@app.route('/pedido')
@login_required
def ver_pedido():
    pedido_id = request.args.get('id')
    user_id = session['user_id']
    
    # SEGURO: Verifica se o pedido pertence ao usuário
    pedido = database.get_pedido(pedido_id)
    if pedido.user_id != user_id:
        return "Acesso negado", 403
    
    return render_template('pedido.html', pedido=pedido)
```

### Exemplo 2: Manipulação de Parâmetros

**Cenário:** Atualização de perfil de usuário

**Requisição Normal:**
```http
POST /api/atualizar-perfil HTTP/1.1
Content-Type: application/json

{
  "user_id": 123,
  "nome": "João Silva",
  "email": "joao@email.com"
}
```

**Exploit - Alterando ID:**
```http
POST /api/atualizar-perfil HTTP/1.1
Content-Type: application/json

{
  "user_id": 456,  ← ID de outro usuário!
  "nome": "Hacker",
  "email": "hacker@evil.com"
}
```

**Código Vulnerável (Node.js/Express):**
```javascript
app.post('/api/atualizar-perfil', (req, res) => {
    // VULNERÁVEL: Confia no user_id enviado pelo cliente
    const { user_id, nome, email } = req.body;
    
    db.updateUser(user_id, { nome, email });
    res.json({ success: true });
});
```

**Código Seguro:**
```javascript
app.post('/api/atualizar-perfil', authenticate, (req, res) => {
    // SEGURO: Usa o ID da sessão autenticada
    const user_id = req.session.userId;
    const { nome, email } = req.body;
    
    db.updateUser(user_id, { nome, email });
    res.json({ success: true });
});
```

### Exemplo 3: Função Admin Desprotegida

**Código Vulnerável (PHP):**
```php
<?php
// admin.php - VULNERÁVEL!
// Qualquer um pode acessar esta página

if ($_SERVER['REQUEST_METHOD'] == 'POST') {
    $user_id = $_POST['user_id'];
    deleteUser($user_id);
    echo "Usuário deletado!";
}
?>
```

**Código Seguro:**
```php
<?php
// admin.php - SEGURO
session_start();

// Verifica se está logado E é admin
if (!isset($_SESSION['user_id']) || $_SESSION['role'] != 'admin') {
    http_response_code(403);
    die("Acesso negado");
}

if ($_SERVER['REQUEST_METHOD'] == 'POST') {
    $user_id = $_POST['user_id'];
    deleteUser($user_id);
    echo "Usuário deletado!";
}
?>
```

## Como Explorar

### 🛠️ Ferramentas

1. **Burp Suite** - Interceptar e modificar requisições
2. **OWASP ZAP** - Scanner automático
3. **Postman** - Testar APIs
4. **Browser Developer Tools** - Modificar requisições

### 📝 Metodologia de Teste

#### Passo 1: Identificar Pontos de Acesso

Procure por:
- URLs com IDs numéricos (`?id=123`)
- Parâmetros em requisições POST
- Cookies com informações de autorização
- Headers customizados
- Endpoints de API

#### Passo 2: Mapear Recursos Protegidos

Liste todos os recursos que deveriam ter controle de acesso:
- Páginas administrativas
- Perfis de usuários
- Documentos/arquivos
- Funções privilegiadas

#### Passo 3: Testar Manipulação

```bash
# Teste 1: Mudança de ID
Original: /usuario?id=123
Teste:    /usuario?id=124

# Teste 2: Acesso direto
Teste: /admin/painel

# Teste 3: Mudança de parâmetro
Original: {"user": "joao", "role": "user"}
Teste:    {"user": "joao", "role": "admin"}

# Teste 4: Path Traversal
Teste: /download?file=../../../etc/passwd
```

#### Passo 4: Documentar Vulnerabilidades

Para cada vulnerabilidade encontrada, documente:
- URL/endpoint vulnerável
- Parâmetro manipulado
- Valor original vs. valor explorado
- Impacto (o que foi acessado indevidamente)
- Evidências (screenshots, logs)

### Exemplo Prático com Burp Suite

```
1. Configure o proxy do navegador para o Burp Suite (127.0.0.1:8080)
2. Acesse a aplicação e faça uma requisição legítima
3. No Burp, vá para Proxy > HTTP History
4. Encontre a requisição relevante
5. Clique com botão direito > Send to Repeater
6. No Repeater, modifique os parâmetros
7. Clique em Send e observe a resposta
8. Se conseguir acesso não autorizado = VULNERÁVEL!
```

## Como Prevenir

### ✅ Melhores Práticas

#### 1. Negar por Padrão (Deny by Default)

```python
# PRINCÍPIO: Tudo é negado, exceto o que é explicitamente permitido

def verificar_acesso(usuario, recurso, acao):
    # Lista explícita de permissões
    permissoes = obter_permissoes(usuario)
    
    if (recurso, acao) not in permissoes:
        return False  # Negado por padrão
    return True
```

#### 2. Validar no Servidor

```javascript
// NUNCA confie em dados do cliente
// SEMPRE valide no servidor

app.post('/api/atualizar', authenticate, (req, res) => {
    // ✅ BOM: Usa dados da sessão do servidor
    const userId = req.session.userId;
    
    // ❌ RUIM: Confia no cliente
    // const userId = req.body.userId;
    
    updateUser(userId, req.body);
});
```

#### 3. Usar Referências Indiretas

```python
# Em vez de IDs diretos, use tokens/hashes

# VULNERÁVEL
/documento?id=123

# MAIS SEGURO
/documento?token=a3f5k9m2n4p8q1r7
```

#### 4. Implementar RBAC (Role-Based Access Control)

```python
# Sistema de controle baseado em papéis

PERMISSIONS = {
    'user': ['read_own_data', 'update_own_profile'],
    'moderator': ['read_own_data', 'update_own_profile', 'moderate_content'],
    'admin': ['*']  # Todas as permissões
}

def require_permission(permission):
    def decorator(func):
        def wrapper(*args, **kwargs):
            user_role = get_current_user_role()
            user_permissions = PERMISSIONS.get(user_role, [])
            
            if permission not in user_permissions and '*' not in user_permissions:
                return "Acesso negado", 403
            
            return func(*args, **kwargs)
        return wrapper
    return decorator

@app.route('/admin/users')
@require_permission('manage_users')
def listar_usuarios():
    # Só executa se o usuário tiver permissão
    return get_all_users()
```

#### 5. Log e Monitoramento

```python
import logging

def acessar_recurso(user_id, resource_id):
    # Log todas as tentativas de acesso
    logging.info(f"Usuário {user_id} tentando acessar recurso {resource_id}")
    
    if not verificar_permissao(user_id, resource_id):
        # Log especial para tentativas não autorizadas
        logging.warning(f"ALERTA: Acesso negado - Usuário {user_id} tentou acessar recurso {resource_id} sem permissão")
        return False
    
    return True
```

### Checklist de Segurança

- [ ] Toda rota/endpoint verifica autenticação?
- [ ] Toda ação verifica autorização?
- [ ] IDs são validados no servidor?
- [ ] Funções admin têm proteção extra?
- [ ] Usuários podem acessar apenas seus próprios dados?
- [ ] Existe rate limiting para prevenir enumeração?
- [ ] Logs registram tentativas de acesso não autorizado?
- [ ] Testes automatizados cobrem controle de acesso?

## Laboratório Prático

### 🧪 Exercício 1: Explorando IDOR

**Ambiente:** Use DVWA (Damn Vulnerable Web Application)

1. Instale o DVWA
2. Configure nível de segurança: Low
3. Vá para "File Inclusion"
4. Tente acessar diferentes arquivos modificando parâmetros

### 🧪 Exercício 2: Criando App Vulnerável

Crie uma aplicação simples com a vulnerabilidade e depois corrija:

```python
# app_vulneravel.py
from flask import Flask, request, session
import sqlite3

app = Flask(__name__)
app.secret_key = 'chave-secreta'

@app.route('/perfil')
def perfil():
    # VULNERÁVEL: Não verifica se o perfil pertence ao usuário
    user_id = request.args.get('id')
    conn = sqlite3.connect('users.db')
    user = conn.execute('SELECT * FROM users WHERE id = ?', (user_id,)).fetchone()
    return f"Perfil de: {user[1]} - Email: {user[2]}"

if __name__ == '__main__':
    app.run(debug=True)
```

**Tarefa:** Corrija este código implementando verificação de acesso adequada!

### 🧪 Exercício 3: Bug Bounty Simulado

Analise esta API e encontre todas as vulnerabilidades de controle de acesso:

```javascript
// API Vulnerável

// 1. Ver pedido
GET /api/order?id=123

// 2. Atualizar perfil
POST /api/profile
{"user_id": 456, "email": "novo@email.com"}

// 3. Upload de arquivo
POST /api/upload
{"filename": "../../etc/passwd"}

// 4. Painel admin
GET /admin/dashboard
(sem verificação de role)

// 5. Deletar usuário
DELETE /api/user?id=789
(sem verificação de permissão)
```

**Desafio:** Documente cada vulnerabilidade encontrada como se fosse um relatório de bug bounty!

## 📚 Recursos Adicionais

- [OWASP Top 10 - A01](https://owasp.org/Top10/A01_2021-Broken_Access_Control/)
- [PortSwigger - Access Control](https://portswigger.net/web-security/access-control)
- [CWE-284: Improper Access Control](https://cwe.mitre.org/data/definitions/284.html)

## 🎯 Resumo

**Lembre-se:**
- Sempre valide permissões no lado do servidor
- Nunca confie em dados enviados pelo cliente
- Use sessões seguras para identificar usuários
- Implemente controle de acesso baseado em papéis
- Registre e monitore tentativas de acesso não autorizado

---

**Próximo:** [A02 - Cryptographic Failures](../02-cryptographic-failures/README.md)

