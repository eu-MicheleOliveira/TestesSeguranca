# A04:2021 - Insecure Design (Design Inseguro)

## 📋 Índice
- [O que é?](#o-que-é)
- [Por que é perigoso?](#por-que-é-perigoso)
- [Exemplos de Design Inseguro](#exemplos-de-design-inseguro)
- [Padrões de Design Seguro](#padrões-de-design-seguro)
- [Como Identificar](#como-identificar)
- [Como Prevenir](#como-prevenir)
- [Laboratório Prático](#laboratório-prático)

## O que é?

**Insecure Design** refere-se a falhas de segurança que estão na própria arquitetura e design da aplicação, não apenas em erros de implementação. São problemas fundamentais que não podem ser corrigidos simplesmente corrigindo código.

### Conceito Simples

É como construir uma casa sem trancas nas portas desde o projeto. Não importa quão bem você construa - se o design não inclui segurança desde o início, você terá problemas.

### Diferença Importante

**Insecure Design** ≠ **Insecure Implementation**

- **Design Inseguro**: Falta de controle de taxa de requisições no projeto
- **Implementação Insegura**: Controle de taxa existe mas foi programado errado

## Por que é perigoso?

**Impactos Possíveis:**
- 🔴 Falhas de lógica de negócio
- 🔴 Contornar controles de segurança
- 🔴 Fraudes financeiras
- 🔴 Abuso de funcionalidades
- 🔴 Difícil ou impossível de corrigir depois
- 🔴 Vulnerabilidades sistêmicas

## Exemplos de Design Inseguro

### 1. Falta de Rate Limiting

**Cenário Vulnerável:**
```python
# Sistema de recuperação de senha SEM rate limiting

@app.route('/reset-password', methods=['POST'])
def reset_password():
    email = request.form['email']
    
    # Envia email de reset
    send_reset_email(email)
    return "Email enviado!"

# PROBLEMA: Atacante pode:
# 1. Enumerar emails válidos (spam check)
# 2. Enviar milhares de emails (DoS)
# 3. Fazer força bruta no token de reset
```

**Design Seguro:**
```python
from flask_limiter import Limiter

limiter = Limiter(app, key_func=lambda: request.remote_addr)

@app.route('/reset-password', methods=['POST'])
@limiter.limit("3 per hour")  # Máximo 3 tentativas por hora
def reset_password():
    email = request.form['email']
    
    # Sempre retorna mesma mensagem (não revela se email existe)
    send_reset_email_if_exists(email)
    return "Se o email existir, você receberá instruções"

# MELHORIAS:
# 1. Rate limiting
# 2. Resposta genérica (não enumera usuários)
# 3. Tokens de reset com expiração curta
```

### 2. Fluxo de Negócio Vulnerável

**Cenário Vulnerável - Loja Online:**
```python
# Fluxo sem validação adequada

# Passo 1: Adicionar ao carrinho
POST /api/cart/add
{"product_id": 123, "quantity": 1, "price": 100.00}

# Passo 2: Confirmar compra
POST /api/checkout
{"cart_id": 456}

# PROBLEMA: Cliente controla o preço!
# Atacante pode enviar:
POST /api/cart/add
{"product_id": 123, "quantity": 1, "price": 0.01}  ← Preço falso!
```

**Design Seguro:**
```python
@app.route('/api/cart/add', methods=['POST'])
def add_to_cart():
    product_id = request.json['product_id']
    quantity = request.json['quantity']
    # price NÃO vem do cliente!
    
    # ✅ SEGURO: Busca preço do banco de dados
    product = db.get_product(product_id)
    real_price = product.price
    
    cart_item = {
        'product_id': product_id,
        'quantity': quantity,
        'price': real_price,  # Preço do servidor
        'timestamp': datetime.now()
    }
    
    db.add_to_cart(user_id, cart_item)
    return jsonify(cart_item)

@app.route('/api/checkout', methods=['POST'])
def checkout():
    cart = db.get_cart(user_id)
    
    # ✅ SEGURO: Recalcula tudo no servidor
    total = 0
    for item in cart:
        # Verifica preço atual (pode ter mudado)
        current_price = db.get_product(item.product_id).price
        total += current_price * item.quantity
    
    # Processa pagamento com valor calculado no servidor
    process_payment(user_id, total)
```

### 3. Recuperação de Conta Fraca

**Design Vulnerável:**
```python
# Perguntas de segurança fracas

SECURITY_QUESTIONS = [
    "Qual o nome da sua mãe?",      # Informação pública
    "Qual sua cor favorita?",        # Fácil de adivinhar
    "Qual sua cidade natal?"         # Pesquisável
]

def reset_password():
    answer = input("Qual o nome da sua mãe? ")
    # Resposta pode estar nas redes sociais!
```

**Design Seguro:**
```python
import secrets
from datetime import datetime, timedelta

def reset_password_request(email):
    # 1. Gerar token criptograficamente seguro
    token = secrets.token_urlsafe(32)
    
    # 2. Armazenar com expiração curta
    expiration = datetime.now() + timedelta(hours=1)
    db.save_reset_token(email, token, expiration)
    
    # 3. Enviar por canal seguro
    send_email(email, f"Reset link: https://site.com/reset/{token}")
    
    # 4. Token de uso único
    # 5. Notificar sobre a tentativa de reset
    
def reset_password_confirm(token, new_password):
    # Validar token
    reset_data = db.get_reset_token(token)
    
    if not reset_data:
        return "Token inválido"
    
    if datetime.now() > reset_data.expiration:
        return "Token expirado"
    
    if reset_data.used:
        return "Token já utilizado"
    
    # Atualizar senha
    update_password(reset_data.user_id, new_password)
    
    # Invalidar token
    db.mark_token_as_used(token)
    
    # Notificar usuário
    send_email(reset_data.email, "Sua senha foi alterada")
```

### 4. Falta de Segregação de Ambientes

**Design Vulnerável:**
```python
# Mesma aplicação para teste e produção

if os.environ.get('ENV') == 'development':
    DEBUG = True
    DATABASE = 'mysql://root:@localhost/app'
else:
    DEBUG = False
    DATABASE = 'mysql://root:password@localhost/app'

# PROBLEMAS:
# - Debug em produção se variável não definida
# - Senhas fracas
# - Mesma estrutura de rede
```

**Design Seguro:**
```
Ambientes Separados:

Development (Local)
├── Dados fictícios
├── Debug habilitado
└── Sem dados reais

Staging (Teste)
├── Cópia de produção
├── Dados anonimizados
└── Isolado da rede de produção

Production (Produção)
├── Dados reais
├── Debug desabilitado
├── Logs completos
├── Monitoramento
└── Rede segregada
```

### 5. Ausência de Controles de Integridade

**Design Vulnerável - Sistema de Transferência:**
```python
# Sem verificações de lógica de negócio

def transfer_money(from_account, to_account, amount):
    # ❌ Sem verificar saldo
    # ❌ Sem verificar limites
    # ❌ Sem verificar status da conta
    
    db.execute(
        "UPDATE accounts SET balance = balance - ? WHERE id = ?",
        (amount, from_account)
    )
    db.execute(
        "UPDATE accounts SET balance = balance + ? WHERE id = ?",
        (amount, to_account)
    )
```

**Design Seguro:**
```python
from decimal import Decimal

class TransferService:
    def transfer_money(self, from_account_id, to_account_id, amount):
        amount = Decimal(str(amount))
        
        # 1. Validações de negócio
        from_account = self.get_account(from_account_id)
        to_account = self.get_account(to_account_id)
        
        # Verificar se contas existem
        if not from_account or not to_account:
            raise ValueError("Conta inválida")
        
        # Verificar se contas estão ativas
        if from_account.status != 'active' or to_account.status != 'active':
            raise ValueError("Conta não está ativa")
        
        # Verificar saldo
        if from_account.balance < amount:
            raise ValueError("Saldo insuficiente")
        
        # Verificar valor mínimo/máximo
        if amount < Decimal('0.01'):
            raise ValueError("Valor muito baixo")
        if amount > Decimal('10000.00'):
            raise ValueError("Valor excede limite")
        
        # Verificar limite diário
        daily_total = self.get_daily_transfer_total(from_account_id)
        if daily_total + amount > Decimal('50000.00'):
            raise ValueError("Limite diário excedido")
        
        # 2. Executar transferência (transação atômica)
        try:
            db.begin_transaction()
            
            # Debitar
            db.execute(
                "UPDATE accounts SET balance = balance - ? WHERE id = ? AND balance >= ?",
                (amount, from_account_id, amount)
            )
            
            if db.affected_rows != 1:
                raise Exception("Falha ao debitar")
            
            # Creditar
            db.execute(
                "UPDATE accounts SET balance = balance + ? WHERE id = ?",
                (amount, to_account_id)
            )
            
            # Registrar auditoria
            db.execute(
                """INSERT INTO transfer_log 
                   (from_account, to_account, amount, timestamp) 
                   VALUES (?, ?, ?, ?)""",
                (from_account_id, to_account_id, amount, datetime.now())
            )
            
            db.commit()
            
            # 3. Notificações
            self.notify_transfer(from_account, to_account, amount)
            
        except Exception as e:
            db.rollback()
            raise e
```

## Padrões de Design Seguro

### 1. Defense in Depth (Defesa em Profundidade)

Múltiplas camadas de segurança:

```python
# Camada 1: Firewall/WAF
# Camada 2: Rate Limiting
# Camada 3: Autenticação
# Camada 4: Autorização
# Camada 5: Validação de entrada
# Camada 6: Criptografia
# Camada 7: Auditoria

@app.route('/api/delete-user/<int:user_id>', methods=['DELETE'])
@rate_limit('10/minute')           # Camada 2
@require_authentication            # Camada 3
@require_role('admin')             # Camada 4
def delete_user(user_id):
    # Camada 5: Validação
    if user_id <= 0:
        return "ID inválido", 400
    
    # Camada 6: Verificação adicional
    current_user = get_current_user()
    if current_user.id == user_id:
        return "Não pode deletar a si mesmo", 403
    
    # Executar ação
    db.delete_user(user_id)
    
    # Camada 7: Auditoria
    log_action(current_user.id, f"Deleted user {user_id}")
    
    return "Usuário deletado", 200
```

### 2. Fail Securely (Falhar de Forma Segura)

```python
def check_permission(user, resource):
    try:
        permissions = get_user_permissions(user)
        return resource in permissions
    except Exception as e:
        # ✅ SEGURO: Em caso de erro, negar acesso
        log_error(f"Erro ao verificar permissão: {e}")
        return False  # Falha segura = negar
    
    # ❌ INSEGURO seria retornar True em erro
```

### 3. Principle of Least Privilege

```python
# Usuário só tem acesso ao mínimo necessário

class UserRole:
    VIEWER = {
        'read': True,
        'write': False,
        'delete': False,
        'admin': False
    }
    
    EDITOR = {
        'read': True,
        'write': True,
        'delete': False,
        'admin': False
    }
    
    ADMIN = {
        'read': True,
        'write': True,
        'delete': True,
        'admin': True
    }

def create_user(username, role='VIEWER'):
    # ✅ Usuário começa com mínimo de privilégios
    # Escalação de privilégios requer aprovação
    pass
```

### 4. Complete Mediation

```python
# Verificar TODAS as requisições, não apenas a primeira

@app.before_request
def check_authentication():
    # ✅ Verifica autenticação em TODA requisição
    if not session.get('user_id'):
        if request.endpoint not in ['login', 'static']:
            return redirect('/login')

# ❌ INSEGURO: Verificar apenas no login
```

### 5. Separation of Duties

```python
# Operações críticas requerem múltiplas pessoas

class CriticalOperation:
    def initiate_transfer(self, amount):
        if amount > 100000:
            # Requer aprovação de 2 pessoas
            approval_request = create_approval_request(
                operation='transfer',
                amount=amount,
                required_approvals=2
            )
            return approval_request.id
        else:
            # Pode executar diretamente
            execute_transfer(amount)
```

## Como Identificar

### Perguntas para Avaliar Design

1. **Modelagem de Ameaças**
   - Quais são os ativos críticos?
   - Quem são os atacantes potenciais?
   - Quais são os vetores de ataque?
   - Que dano pode ser causado?

2. **Análise de Fluxos**
   - Usuário pode pular etapas?
   - Valores críticos vêm do cliente?
   - Há validações em cada passo?
   - Estado é mantido de forma segura?

3. **Limites e Controles**
   - Existe rate limiting?
   - Há limites de tamanho/quantidade?
   - Existe timeout?
   - Há controle de concorrência?

### Ferramentas de Modelagem de Ameaças

1. **STRIDE** (Microsoft)
   - **S**poofing (Falsificação)
   - **T**ampering (Adulteração)
   - **R**epudiation (Repúdio)
   - **I**nformation Disclosure (Divulgação)
   - **D**enial of Service (Negação de Serviço)
   - **E**levation of Privilege (Elevação de Privilégio)

2. **PASTA** (Process for Attack Simulation and Threat Analysis)

3. **OWASP Threat Dragon**

## Como Prevenir

### ✅ Desenvolvimento Seguro desde o Início

#### 1. Security Requirements

```markdown
# Exemplo de Requisitos de Segurança

## Autenticação
- [ ] Senha deve ter mínimo 12 caracteres
- [ ] 2FA obrigatório para admin
- [ ] Bloqueio após 5 tentativas falhas
- [ ] Logout automático após 30 min inatividade

## Autorização
- [ ] Princípio do menor privilégio
- [ ] Verificação em cada requisição
- [ ] Segregação de funções para operações críticas

## Validação
- [ ] Validação server-side de todos os inputs
- [ ] Whitelist, não blacklist
- [ ] Limites de tamanho e taxa

## Auditoria
- [ ] Log de todas as ações sensíveis
- [ ] Logs imutáveis
- [ ] Retenção por mínimo 1 ano
```

#### 2. Secure Design Patterns

```python
# Exemplo: Padrão de Voucher Único

class VoucherSystem:
    def generate_voucher(self, value, recipient):
        """Gera voucher único e não-reutilizável"""
        voucher = {
            'code': secrets.token_urlsafe(32),
            'value': value,
            'recipient': recipient,
            'created_at': datetime.now(),
            'expires_at': datetime.now() + timedelta(days=30),
            'used': False,
            'used_at': None,
            'used_by': None
        }
        db.save_voucher(voucher)
        return voucher['code']
    
    def redeem_voucher(self, code, user_id):
        """Resgata voucher com proteção contra race condition"""
        
        # Transação atômica
        with db.transaction():
            # Lock para leitura
            voucher = db.get_voucher_for_update(code)
            
            if not voucher:
                raise ValueError("Voucher inválido")
            
            if voucher.used:
                raise ValueError("Voucher já utilizado")
            
            if datetime.now() > voucher.expires_at:
                raise ValueError("Voucher expirado")
            
            if voucher.recipient and voucher.recipient != user_id:
                raise ValueError("Voucher não pertence a este usuário")
            
            # Marcar como usado
            db.execute(
                """UPDATE vouchers 
                   SET used=1, used_at=?, used_by=? 
                   WHERE code=? AND used=0""",
                (datetime.now(), user_id, code)
            )
            
            if db.affected_rows != 1:
                raise Exception("Falha ao resgatar voucher")
            
            # Creditar valor
            credit_account(user_id, voucher.value)
            
            return voucher.value
```

#### 3. Threat Modeling na Prática

```python
# Exercício: Modelar ameaças para sistema de votação

class VotingSystem:
    """
    STRIDE Analysis:
    
    S - Spoofing: Alguém pode votar como outro usuário?
       Mitigação: Autenticação forte + 2FA
    
    T - Tampering: Alguém pode alterar votos após submissão?
       Mitigação: Assinatura digital + blockchain
    
    R - Repudiation: Usuário pode negar que votou?
       Mitigação: Log auditável (mas mantendo anonimato do voto)
    
    I - Information Disclosure: Votos podem ser associados a usuários?
       Mitigação: Separação entre autenticação e voto
    
    D - Denial of Service: Sistema pode ser sobrecarregado?
       Mitigação: Rate limiting + CAPTCHA
    
    E - Elevation of Privilege: Usuário comum pode ver todos os votos?
       Mitigação: Controle de acesso rigoroso
    """
    
    def cast_vote(self, user_id, candidate_id):
        # Implementação segura baseada na análise STRIDE
        pass
```

### Checklist de Design Seguro

- [ ] Modelagem de ameaças foi realizada?
- [ ] Requisitos de segurança estão documentados?
- [ ] Princípio do menor privilégio é aplicado?
- [ ] Defense in depth está implementado?
- [ ] Sistema falha de forma segura?
- [ ] Há segregação de ambientes?
- [ ] Existe rate limiting adequado?
- [ ] Operações críticas têm validações extras?
- [ ] Há auditoria completa?
- [ ] Code review inclui análise de segurança?

## Laboratório Prático

### 🧪 Exercício 1: Identificar Falhas de Design

Analise este sistema e identifique problemas de design:

```python
# Sistema de Cupons de Desconto

class CouponSystem:
    def apply_coupon(self, cart_total, coupon_code):
        # Busca cupom
        coupon = db.get_coupon(coupon_code)
        
        if coupon:
            discount = cart_total * (coupon.discount_percent / 100)
            return cart_total - discount
        
        return cart_total

# PROBLEMAS:
# 1. Sem verificar se cupom já foi usado
# 2. Sem verificar expiração
# 3. Sem limitar número de usos
# 4. Sem verificar valor mínimo
# 5. Sem rate limiting (pode testar vários códigos)
# 6. Sem auditoria
```

**Tarefa:** Redesenhe este sistema de forma segura!

### 🧪 Exercício 2: Modelagem de Ameaças

Use STRIDE para analisar um sistema de transferência bancária:

```
1. Liste todos os componentes
2. Identifique pontos de entrada de dados
3. Para cada componente, aplique STRIDE
4. Documente ameaças encontradas
5. Proponha mitigações
```

### 🧪 Exercício 3: Implementar Sistema Seguro

Crie um sistema de redefinição de senha com design seguro:

```python
# Requisitos:
# - Token único e aleatório
# - Expiração de 1 hora
# - Uso único
# - Rate limiting (3 tentativas/hora)
# - Notificação ao usuário
# - Log de todas as tentativas
# - Resposta genérica (não revela se email existe)

class SecurePasswordReset:
    def request_reset(self, email):
        # Implementar
        pass
    
    def confirm_reset(self, token, new_password):
        # Implementar
        pass
```

## 📚 Recursos Adicionais

- [OWASP Secure Design Principles](https://owasp.org/www-project-proactive-controls/)
- [Microsoft SDL](https://www.microsoft.com/en-us/securityengineering/sdl)
- [OWASP Threat Dragon](https://owasp.org/www-project-threat-dragon/)
- [Threat Modeling Manifesto](https://www.threatmodelingmanifesto.org/)

## 🎯 Resumo

**Lembre-se:**
- Segurança deve ser pensada desde o design
- Use modelagem de ameaças (STRIDE)
- Implemente defense in depth
- Falhe de forma segura
- Aplique princípio do menor privilégio
- Valide em cada etapa do fluxo
- Documente requisitos de segurança
- Faça revisão de design focada em segurança

---

**Anterior:** [A03 - Injection](../03-injection/README.md) | **Próximo:** [A05 - Security Misconfiguration](../05-security-misconfiguration/README.md)

