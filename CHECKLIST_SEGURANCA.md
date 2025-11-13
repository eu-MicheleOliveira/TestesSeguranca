# Checklist de Segurança para Aplicações Web

## 📋 Como Usar Este Checklist

Este checklist pode ser usado para:
- ✅ Revisar código durante desenvolvimento
- ✅ Auditar aplicações existentes
- ✅ Preparar para deploy em produção
- ✅ Estudar boas práticas de segurança

## 🔐 A01 - Broken Access Control

### Autenticação
- [ ] Sistema de autenticação implementado
- [ ] Senhas armazenadas com hash forte (Argon2/bcrypt)
- [ ] Salt único por senha
- [ ] Política de senha forte (min. 12 caracteres)
- [ ] Limite de tentativas de login (rate limiting)
- [ ] Bloqueio temporário após X tentativas falhas
- [ ] 2FA implementado para contas sensíveis
- [ ] Logout funcional em todas as páginas
- [ ] Timeout de sessão após inatividade

### Autorização
- [ ] Controle de acesso implementado em TODAS as rotas
- [ ] Verificação de permissões no lado do servidor
- [ ] Princípio do menor privilégio aplicado
- [ ] Sistema de roles/permissões implementado
- [ ] Segregação de funções para operações críticas
- [ ] Usuário só acessa seus próprios dados
- [ ] Verificação de ownership em cada operação
- [ ] IDs não são previsíveis (UUIDs ou tokens)

### Sessões
- [ ] IDs de sessão gerados de forma segura
- [ ] Sessão invalidada após logout
- [ ] Sessão invalidada após mudança de senha
- [ ] Cookie de sessão com flag HttpOnly
- [ ] Cookie de sessão com flag Secure (HTTPS)
- [ ] Cookie de sessão com SameSite=Strict/Lax
- [ ] Regeneração de ID de sessão após login

### Testes
- [ ] Testado acesso a recursos de outros usuários (IDOR)
- [ ] Testado acesso a páginas admin sem privilégios
- [ ] Testado parameter tampering
- [ ] Testado forced browsing
- [ ] Testado escalação de privilégios

---

## 🔑 A02 - Cryptographic Failures

### Armazenamento de Senhas
- [ ] Senhas NUNCA armazenadas em texto claro
- [ ] Algoritmo moderno usado (Argon2/bcrypt/scrypt)
- [ ] Salt único por senha
- [ ] Custo computacional adequado (bcrypt rounds ≥ 12)
- [ ] Sem algoritmos fracos (MD5, SHA1, DES)

### Criptografia de Dados
- [ ] Dados sensíveis criptografados em repouso
- [ ] Algoritmo forte usado (AES-256-GCM)
- [ ] Chaves gerenciadas adequadamente
- [ ] Chaves NUNCA hardcoded no código
- [ ] Chaves armazenadas em variáveis de ambiente
- [ ] Chaves diferentes por ambiente
- [ ] Rotação de chaves implementada

### Transmissão
- [ ] HTTPS em TODA a aplicação
- [ ] Certificado SSL/TLS válido e atualizado
- [ ] TLS 1.2 ou superior
- [ ] Redirect automático de HTTP para HTTPS
- [ ] HSTS header configurado
- [ ] Sem mixed content (HTTP em página HTTPS)

### Headers de Segurança
- [ ] Strict-Transport-Security configurado
- [ ] Content-Security-Policy implementado
- [ ] X-Frame-Options configurado
- [ ] X-Content-Type-Options: nosniff
- [ ] X-XSS-Protection configurado

### Gestão de Segredos
- [ ] Sem senhas no código
- [ ] Sem chaves de API no código
- [ ] Sem tokens no código
- [ ] .env no .gitignore
- [ ] Sem segredos no repositório Git
- [ ] Segredos em vault/secrets manager

---

## 💉 A03 - Injection

### SQL Injection
- [ ] Prepared statements/parametrized queries em TODAS as queries
- [ ] NUNCA concatena strings para criar SQL
- [ ] ORM usado corretamente (sem raw queries)
- [ ] Validação de entrada do usuário
- [ ] Princípio do menor privilégio no banco
- [ ] Usuário do banco sem privilégios de admin
- [ ] Mensagens de erro genéricas (não expõem SQL)

### Command Injection
- [ ] Evita execução de comandos do sistema
- [ ] Quando necessário, usa bibliotecas específicas
- [ ] Entrada validada com whitelist
- [ ] Caracteres especiais escapados
- [ ] Sem shell=True em subprocess

### XSS (Cross-Site Scripting)
- [ ] Output encoding em TODAS as saídas
- [ ] Contexto adequado de encoding (HTML/JS/URL)
- [ ] CSP configurado
- [ ] Validação de entrada
- [ ] Sanitização de HTML quando necessário
- [ ] Sem innerHTML com dados do usuário
- [ ] Templates auto-escaping habilitado

### Outras Injeções
- [ ] LDAP Injection prevenido
- [ ] XML Injection prevenido (XXE)
- [ ] Template Injection prevenido
- [ ] NoSQL Injection prevenido

### Testes
- [ ] Testado SQL Injection em todos os inputs
- [ ] Testado Command Injection
- [ ] Testado XSS (Reflected, Stored, DOM)
- [ ] Testado com payloads automatizados

---

## 🏗️ A04 - Insecure Design

### Arquitetura
- [ ] Modelagem de ameaças realizada
- [ ] Defense in depth implementado
- [ ] Segurança considerada desde o design
- [ ] Requisitos de segurança documentados
- [ ] Revisão de design focada em segurança

### Lógica de Negócio
- [ ] Validações em todas as etapas do fluxo
- [ ] Impossível pular etapas
- [ ] Valores críticos calculados no servidor
- [ ] Estado mantido de forma segura
- [ ] Race conditions prevenidas
- [ ] Transações atômicas para operações críticas

### Limites e Controles
- [ ] Rate limiting implementado
- [ ] CAPTCHA em formulários sensíveis
- [ ] Limites de tamanho de arquivo
- [ ] Limites de requisições por minuto/hora
- [ ] Timeout configurado
- [ ] Controle de concorrência

### Design Patterns
- [ ] Fail securely implementado
- [ ] Complete mediation aplicado
- [ ] Separation of duties para ops críticas
- [ ] Princípio do menor privilégio

---

## ⚙️ A05 - Security Misconfiguration

### Configuração Geral
- [ ] Debug mode DESABILITADO em produção
- [ ] Mensagens de erro genéricas em produção
- [ ] Logging adequado configurado
- [ ] Logs NÃO contêm dados sensíveis
- [ ] Credenciais padrão alteradas
- [ ] Contas de exemplo removidas

### Servidor Web
- [ ] Versão do servidor ocultada
- [ ] Directory listing desabilitado
- [ ] Arquivos sensíveis protegidos (.git, .env, etc)
- [ ] Apenas métodos HTTP necessários habilitados
- [ ] Timeout configurado
- [ ] Limites de tamanho configurados

### Banco de Dados
- [ ] Credenciais padrão alteradas
- [ ] Usuário específico para aplicação
- [ ] Princípio do menor privilégio
- [ ] Acesso apenas de IPs autorizados
- [ ] Porta não padrão (opcional)
- [ ] Backups automatizados e seguros

### Arquivos e Diretórios
- [ ] Permissões corretas (644 para arquivos, 755 para dirs)
- [ ] Arquivos sensíveis fora da webroot
- [ ] .git bloqueado
- [ ] .env bloqueado
- [ ] Arquivos de backup removidos
- [ ] Arquivos temporários limpos

### CORS
- [ ] CORS configurado adequadamente
- [ ] Sem wildcard (*) com credentials
- [ ] Apenas origens confiáveis permitidas
- [ ] Métodos restritos

### Dependências
- [ ] Todas as dependências atualizadas
- [ ] Sem dependências com vulnerabilidades conhecidas
- [ ] Verificação regular de atualizações
- [ ] Lock files commitados (package-lock.json, etc)

---

## 📦 A06 - Vulnerable Components

### Gestão de Dependências
- [ ] Inventário de todas as dependências
- [ ] Versões específicas definidas (não "latest")
- [ ] Dependências atualizadas regularmente
- [ ] Sem dependências descontinuadas
- [ ] Sem dependências não mantidas

### Monitoramento
- [ ] Scanner de vulnerabilidades configurado
- [ ] Snyk/Dependabot/etc ativo
- [ ] Alertas de segurança habilitados
- [ ] Processo de atualização definido

### Frameworks e Bibliotecas
- [ ] Frameworks atualizados
- [ ] Bibliotecas atualizadas
- [ ] CMS atualizado (se aplicável)
- [ ] Plugins atualizados (se aplicável)

---

## 🔒 A07 - Identification & Authentication

### Autenticação
- [ ] Autenticação forte implementada
- [ ] Sem credenciais fracas permitidas
- [ ] Recuperação de senha segura
- [ ] Mudança de senha requer senha atual
- [ ] Notificações de atividades suspeitas

### Multi-Factor Authentication
- [ ] 2FA/MFA disponível
- [ ] 2FA obrigatório para admins
- [ ] Múltiplos métodos 2FA suportados
- [ ] Códigos de backup fornecidos

### Session Management
- [ ] Sessions gerenciadas corretamente
- [ ] Timeout de sessão implementado
- [ ] Logout funcional
- [ ] Regeneração de session ID após login

---

## 🔗 A08 - Software & Data Integrity

### Código
- [ ] Integridade de código verificada
- [ ] Commits assinados (GPG)
- [ ] Pipeline de CI/CD seguro
- [ ] Code signing implementado

### Dados
- [ ] Checksums para downloads
- [ ] Integridade de dados verificada
- [ ] Backups testados regularmente
- [ ] Logs imutáveis

### Updates
- [ ] Updates assinados digitalmente
- [ ] Canal seguro para updates
- [ ] Verificação de integridade antes de aplicar

---

## 📊 A09 - Security Logging & Monitoring

### Logging
- [ ] Eventos de segurança logados
- [ ] Logins (sucesso e falha)
- [ ] Mudanças de senha
- [ ] Acessos a recursos sensíveis
- [ ] Falhas de autorização
- [ ] Erros de validação
- [ ] Timestamps em todos os logs
- [ ] Logs NÃO contêm dados sensíveis

### Monitoramento
- [ ] Monitoramento ativo configurado
- [ ] Alertas para eventos suspeitos
- [ ] Dashboard de segurança
- [ ] Revisão regular de logs

### Resposta a Incidentes
- [ ] Plano de resposta documentado
- [ ] Equipe de resposta definida
- [ ] Procedimentos de escalação
- [ ] Processo de notificação

---

## 🌐 A10 - Server-Side Request Forgery (SSRF)

### Validação
- [ ] URLs externas validadas
- [ ] Whitelist de domínios permitidos
- [ ] Sem redirecionamento cego
- [ ] IPs internos bloqueados
- [ ] Metadata endpoints bloqueados

### Segmentação
- [ ] Rede segmentada
- [ ] Serviços isolados
- [ ] Firewall configurado
- [ ] Princípio do menor privilégio na rede

---

## 🛡️ Segurança Adicional

### Input Validation
- [ ] Validação server-side em TUDO
- [ ] Whitelist preferida sobre blacklist
- [ ] Validação de tipo de dados
- [ ] Validação de formato
- [ ] Validação de tamanho/comprimento
- [ ] Validação de range de valores

### API Security
- [ ] Autenticação de API robusta
- [ ] Rate limiting em APIs
- [ ] Validação de input em APIs
- [ ] Versionamento de API
- [ ] Documentação de API atualizada

### File Upload
- [ ] Validação de tipo de arquivo
- [ ] Validação de tamanho
- [ ] Renomeação de arquivos
- [ ] Armazenamento fora da webroot
- [ ] Antivírus scan (se aplicável)
- [ ] Verificação de conteúdo real

### CSRF Protection
- [ ] CSRF tokens implementados
- [ ] Tokens únicos por sessão
- [ ] Verificação em todas as operações de mudança
- [ ] SameSite cookie attribute

### Clickjacking
- [ ] X-Frame-Options configurado
- [ ] CSP frame-ancestors configurado

---

## 📱 Mobile/API Específico

- [ ] Certificado SSL pinning
- [ ] Obfuscação de código
- [ ] Sem segredos hardcoded no app
- [ ] Jailbreak/Root detection
- [ ] API rate limiting
- [ ] JWT com expiração curta
- [ ] Refresh tokens implementados

---

## 🚀 DevSecOps

### Desenvolvimento
- [ ] Revisão de código focada em segurança
- [ ] Análise estática de código (SAST)
- [ ] Análise de dependências
- [ ] Pre-commit hooks configurados

### CI/CD
- [ ] Testes de segurança automatizados
- [ ] Scanner de vulnerabilidades no pipeline
- [ ] Análise dinâmica (DAST)
- [ ] Container scanning

### Produção
- [ ] WAF configurado
- [ ] IDS/IPS ativo
- [ ] Backup automatizado
- [ ] Disaster recovery testado

---

## ✅ Checklist de Deploy

### Pré-Deploy
- [ ] Todas as variáveis de ambiente configuradas
- [ ] Chaves de produção geradas
- [ ] Certificado SSL válido
- [ ] Debug mode desabilitado
- [ ] Logs de produção configurados
- [ ] Backup antes do deploy

### Pós-Deploy
- [ ] Teste de funcionalidades críticas
- [ ] Verificação de SSL/TLS
- [ ] Teste de headers de segurança
- [ ] Monitoramento ativo
- [ ] Equipe alertada

---

## 🎯 Uso do Checklist

### Para Desenvolvedores
Use durante desenvolvimento e antes de cada commit/PR

### Para Revisores
Use durante code review

### Para QA/Security
Use durante testes de segurança

### Para DevOps
Use antes de cada deploy

---

## 📈 Níveis de Maturidade

### Nível 1: Básico
- [ ] 50% dos itens implementados
- [ ] Principais vulnerabilidades cobertas
- [ ] Configurações básicas corretas

### Nível 2: Intermediário
- [ ] 75% dos itens implementados
- [ ] Monitoramento ativo
- [ ] Processo de atualização definido

### Nível 3: Avançado
- [ ] 90%+ dos itens implementados
- [ ] Testes automatizados
- [ ] DevSecOps maduro
- [ ] Resposta a incidentes testada

### Nível 4: Expert
- [ ] 100% dos itens implementados
- [ ] Auditorias regulares
- [ ] Bug bounty program
- [ ] Pesquisa de segurança ativa

---

**Mantenha este checklist atualizado e revise regularmente!**

**Lembre-se: Segurança é um processo contínuo, não um estado final.**

