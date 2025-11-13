# Guia Rápido de Início

## 🚀 Como Começar

### Passo 1: Verifique os Pré-requisitos

```bash
# Python 3.6 ou superior
python3 --version

# Pip (gerenciador de pacotes Python)
pip3 --version
```

### Passo 2: Instale Dependências (Opcional para Exemplos)

Os exemplos práticos em Python requerem Flask:

```bash
# Instalar Flask
pip3 install flask

# Para os exemplos de criptografia
pip3 install bcrypt argon2-cffi cryptography
```

### Passo 3: Explore o Conteúdo

```
📚 Estrutura do Guia:

├── README.md                          ← Comece por aqui!
├── GUIA_RAPIDO.md                     ← Este arquivo
│
├── 01-broken-access-control/          ← Vulnerabilidade #1
│   ├── README.md                      ← Teoria completa
│   ├── exemplo-vulneravel.py          ← Código com vulnerabilidade
│   └── exemplo-seguro.py              ← Código corrigido
│
├── 02-cryptographic-failures/         ← Vulnerabilidade #2
│   └── README.md                      ← Falhas criptográficas
│
├── 03-injection/                      ← Vulnerabilidade #3
│   ├── README.md                      ← SQL Injection e outros
│   └── exemplo-sql-injection.py       ← Lab prático
│
├── 04-insecure-design/                ← Vulnerabilidade #4
│   └── README.md                      ← Problemas de design
│
├── 05-security-misconfiguration/      ← Vulnerabilidade #5
│   └── README.md                      ← Configurações incorretas
│
├── ferramentas/                       ← Ferramentas de teste
│   └── README.md                      ← Guia completo
│
├── laboratorios-praticos/             ← Exercícios práticos
│   └── README.md                      ← Labs passo a passo
│
└── recursos-adicionais/               ← Links e materiais
    └── README.md                      ← Cursos, livros, certificações
```

## 🎯 Roteiro de Estudo Recomendado

### Semana 1: Fundamentos
- [ ] Ler [README.md](README.md) principal
- [ ] Entender o que é OWASP
- [ ] Configurar ambiente de testes

### Semana 2: Broken Access Control
- [ ] Estudar [01-broken-access-control/README.md](01-broken-access-control/README.md)
- [ ] Executar exemplo vulnerável
- [ ] Executar exemplo seguro
- [ ] Comparar as diferenças

### Semana 3: Cryptographic Failures
- [ ] Estudar [02-cryptographic-failures/README.md](02-cryptographic-failures/README.md)
- [ ] Praticar quebra de hashes
- [ ] Implementar criptografia segura

### Semana 4: Injection
- [ ] Estudar [03-injection/README.md](03-injection/README.md)
- [ ] Executar lab de SQL Injection
- [ ] Praticar com DVWA

### Semana 5: Design e Configuração
- [ ] Estudar [04-insecure-design/README.md](04-insecure-design/README.md)
- [ ] Estudar [05-security-misconfiguration/README.md](05-security-misconfiguration/README.md)

### Semana 6: Ferramentas
- [ ] Estudar [ferramentas/README.md](ferramentas/README.md)
- [ ] Instalar ferramentas essenciais
- [ ] Configurar ambiente completo

### Semana 7-8: Laboratórios
- [ ] Completar [laboratorios-praticos/README.md](laboratorios-praticos/README.md)
- [ ] Fazer todos os exercícios
- [ ] Documentar descobertas

### Semana 9-12: Prática Contínua
- [ ] Plataformas de treinamento (TryHackMe, HTB)
- [ ] CTFs
- [ ] Bug Bounty (quando estiver pronto)

## 🧪 Executando os Exemplos Práticos

### Exemplo 1: Broken Access Control

```bash
# Terminal 1 - Executar versão VULNERÁVEL
cd "01-broken-access-control"
python3 exemplo-vulneravel.py

# Acessar: http://127.0.0.1:5000
# Testar: /perfil?id=1 (ver admin!)
# Testar: /admin (acessar sem ser admin!)
```

```bash
# Terminal 2 - Executar versão SEGURA
python3 exemplo-seguro.py

# Acessar: http://127.0.0.1:5001
# Testar os mesmos exploits - não funcionam!
```

**Compare as diferenças no código!**

### Exemplo 2: SQL Injection

```bash
# Executar lab de SQL Injection
cd "03-injection"
python3 exemplo-sql-injection.py

# Acessar: http://127.0.0.1:5002
# Seguir instruções na página
```

**Payloads para testar:**
```sql
-- Login bypass
admin'--
' OR '1'='1

-- Union-based SQLi
1' UNION SELECT id, username, password, email FROM users--
```

## 🛠️ Configurando Ambiente Completo

### Opção 1: Docker (Recomendado)

```bash
# DVWA (Damn Vulnerable Web Application)
docker pull vulnerables/web-dvwa
docker run -d -p 80:80 vulnerables/web-dvwa

# Juice Shop
docker pull bkimminich/juice-shop
docker run -d -p 3000:3000 bkimminich/juice-shop

# WebGoat
docker pull webgoat/goatandwolf
docker run -p 8080:8080 webgoat/goatandwolf
```

### Opção 2: Kali Linux

```bash
# 1. Baixar Kali Linux
https://www.kali.org/get-kali/

# 2. Instalar em VirtualBox/VMware

# 3. Atualizar sistema
sudo apt update && sudo apt upgrade -y

# 4. Ferramentas já vêm instaladas:
# - Burp Suite
# - OWASP ZAP
# - SQLMap
# - Nmap
# - Nikto
```

## 📚 Material por Nível

### 🟢 Iniciante (Você está aqui!)

**Foque em:**
1. OWASP Top 10 (este guia)
2. DVWA (nível Low → Medium)
3. PortSwigger Academy (seções básicas)
4. TryHackMe (Complete Beginner Path)

**Meta:** Entender as vulnerabilidades comuns

### 🟡 Intermediário (3-6 meses de estudo)

**Próximos passos:**
1. DVWA (nível High → Impossible)
2. Juice Shop (completar desafios)
3. HackTheBox (máquinas Easy)
4. Bug Bounty (programas públicos)

**Meta:** Explorar vulnerabilidades reais

### 🔴 Avançado (1+ ano de experiência)

**Aprofundamento:**
1. HackTheBox (Medium → Hard)
2. OSCP / OSWE
3. Bug Bounty profissional
4. Pesquisa de 0-days

**Meta:** Encontrar vulnerabilidades novas

## ⚠️ AVISO LEGAL (LEIA COM ATENÇÃO!)

### ✅ PERMITIDO:
- Estudar este material
- Praticar em máquinas locais próprias
- Usar DVWA, Juice Shop, WebGoat
- Participar de CTFs
- Usar plataformas autorizadas (HTB, TryHackMe)
- Bug bounty em programas autorizados

### ❌ PROIBIDO:
- Testar sites reais sem autorização
- Atacar sistemas de terceiros
- Usar conhecimento para fins maliciosos
- Violar leis de computação

### 🚨 Consequências Legais

Testes não autorizados podem resultar em:
- Processos criminais
- Multas pesadas
- Prisão
- Registro criminal permanente

**No Brasil:** Lei 12.737/2012 (Lei Carolina Dieckmann)

## 💡 Dicas para Iniciantes

### 1. **Seja Paciente**
Segurança é complexa. Não tente aprender tudo de uma vez.

### 2. **Pratique Muito**
Teoria é importante, mas prática é essencial. Faça os labs!

### 3. **Documente Tudo**
Mantenha notas, screenshots, comandos. Crie seu próprio "caderno de pentesting".

### 4. **Leia Write-ups**
Quando travar em um desafio, leia soluções de outros.

### 5. **Participe de Comunidades**
- Reddit: r/netsec, r/AskNetsec
- Discord: TryHackMe, HackTheBox
- Twitter: Siga profissionais da área

### 6. **Estabeleça Metas**
- Semana 1: Completar seção X
- Mês 1: Resolver 10 desafios
- Mês 6: Primeira certificação

### 7. **Seja Ético**
Sempre. Em todas as situações.

## 🎓 Certificações Recomendadas

### Para Começar
1. **CompTIA Security+** (~$370)
   - Fundamental de segurança
   - Reconhecida no mercado

2. **eJPT** (~$200)
   - Prática de pentesting
   - Excelente custo-benefício

### Intermediário
3. **CEH** (~$1,200)
   - Muito conhecida
   - Boa para currículo

### Avançado
4. **OSCP** (~$1,500)
   - Padrão ouro da indústria
   - Exame prático de 24h
   - "Try Harder!"

## 📞 Precisa de Ajuda?

### Recursos Gratuitos
- **OWASP Community**: https://owasp.org/slack/
- **Reddit**: r/AskNetsec
- **Discord**: Junte-se aos servidores das plataformas

### Conteúdo em Português
- Grupos no Telegram: "Bug Bounty Brasil"
- Comunidade Mind Security
- Canal do YouTube: Guia Anônima

## 🗺️ Roadmap Completo

```
Mês 1-2: Fundamentos
├── OWASP Top 10
├── DVWA (Low)
└── PortSwigger Academy (Básico)

Mês 3-4: Prática
├── TryHackMe (Beginner Path)
├── Juice Shop
└── Primeiros CTFs

Mês 5-6: Ferramentas
├── Burp Suite avançado
├── SQLMap
├── Metasploit
└── Scripting

Mês 7-9: Plataformas
├── HackTheBox (Easy boxes)
├── PentesterLab
└── Bug Bounty (observação)

Mês 10-12: Especialização
├── Foco em área específica
├── Bug Bounty ativo
├── Preparação para certificação
└── Contribuição com comunidade

Ano 2+: Profissionalização
├── Certificações
├── Bug Bounty profissional
├── Pesquisa avançada
└── Mentoria
```

## 🏁 Primeiros Passos AGORA

1. **Leia o README.md principal** (30 min)
2. **Escolha uma vulnerabilidade** (comece por Broken Access Control)
3. **Execute o exemplo vulnerável** (15 min)
4. **Execute o exemplo seguro** (15 min)
5. **Compare as diferenças** (30 min)
6. **Faça um exercício do laboratório** (1-2 horas)

**Total: ~3 horas para começar!**

## 🎯 Meta da Primeira Semana

- [ ] Entender os 5 primeiros do OWASP Top 10
- [ ] Executar 3 exemplos práticos
- [ ] Instalar pelo menos uma aplicação vulnerável
- [ ] Configurar Burp Suite
- [ ] Fazer 1 laboratório completo

---

**Boa sorte na sua jornada em segurança da informação! 🚀**

**"A segurança não é um produto, mas um processo." - Bruce Schneier**

---

**Dúvidas?** Revise o [README.md](README.md) principal ou consulte os [recursos adicionais](recursos-adicionais/README.md).

