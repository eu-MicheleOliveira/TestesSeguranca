# Guia de Testes de Segurança para Iniciantes - OWASP

## 📚 Bem-vindo ao Guia de Segurança Web

Este guia foi desenvolvido especialmente para alunos de graduação que estão iniciando seus estudos em segurança da informação e testes de penetração em aplicações web.

## 🎯 Objetivos do Guia

- Entender os conceitos fundamentais de segurança em aplicações web
- Conhecer o OWASP Top 10 e suas vulnerabilidades
- Aprender a identificar e explorar vulnerabilidades comuns
- Praticar com exemplos reais e seguros
- Desenvolver habilidades em testes de segurança

## 📖 O que é OWASP?

**OWASP** (Open Web Application Security Project) é uma organização sem fins lucrativos dedicada a melhorar a segurança de software. O projeto mais conhecido é o **OWASP Top 10**, uma lista atualizada regularmente das 10 vulnerabilidades de segurança mais críticas em aplicações web.

### OWASP Top 10 (2021)

1. **A01:2021 - Broken Access Control** (Controle de Acesso Quebrado)
2. **A02:2021 - Cryptographic Failures** (Falhas Criptográficas)
3. **A03:2021 - Injection** (Injeção)
4. **A04:2021 - Insecure Design** (Design Inseguro)
5. **A05:2021 - Security Misconfiguration** (Configuração Incorreta de Segurança)
6. **A06:2021 - Vulnerable and Outdated Components** (Componentes Vulneráveis e Desatualizados)
7. **A07:2021 - Identification and Authentication Failures** (Falhas de Identificação e Autenticação)
8. **A08:2021 - Software and Data Integrity Failures** (Falhas de Integridade de Software e Dados)
9. **A09:2021 - Security Logging and Monitoring Failures** (Falhas de Registro e Monitoramento)
10. **A10:2021 - Server-Side Request Forgery (SSRF)** (Falsificação de Solicitação do Lado do Servidor)

## 📂 Estrutura do Guia

```
├── README.md (este arquivo)
├── 01-broken-access-control/
├── 02-cryptographic-failures/
├── 03-injection/
├── 04-insecure-design/
├── 05-security-misconfiguration/
├── ferramentas/
├── laboratorios-praticos/
└── recursos-adicionais/
```

## 🚀 Como Usar Este Guia

1. **Leia em Ordem**: Comece pelo conceito básico e avance gradualmente
2. **Pratique com Segurança**: Use apenas ambientes de teste autorizados
3. **Experimente os Exemplos**: Cada seção tem código de exemplo
4. **Faça os Laboratórios**: Pratique em ambientes controlados
5. **Consulte os Recursos**: Aprofunde-se com materiais complementares

## ⚠️ Aviso Legal e Ética

### IMPORTANTE: Leia com Atenção

**🔴 USO ÉTICO OBRIGATÓRIO**

Este material é exclusivamente para fins educacionais. O conhecimento aqui compartilhado deve ser usado APENAS em:

- ✅ Ambientes de teste próprios
- ✅ Aplicações que você possui ou tem autorização explícita para testar
- ✅ Plataformas de treinamento legais (DVWA, WebGoat, HackTheBox, etc.)
- ✅ Programas de Bug Bounty autorizados

**🚫 NUNCA:**
- ❌ Teste sites ou aplicações sem autorização
- ❌ Use estas técnicas para fins maliciosos
- ❌ Cause danos a sistemas ou dados
- ❌ Viole leis de computação e privacidade

### Responsabilidade Legal

Testes de segurança não autorizados são ILEGAIS e podem resultar em:
- Processos criminais
- Multas pesadas
- Prisão
- Registro criminal permanente

## 🛠️ Preparando seu Ambiente de Testes

### 1. Máquina Virtual (Recomendado)

**Kali Linux** - Sistema operacional focado em testes de segurança
- Download: https://www.kali.org/downloads/
- VirtualBox: https://www.virtualbox.org/

### 2. Aplicações Vulneráveis para Prática

- **DVWA** (Damn Vulnerable Web Application)
- **OWASP WebGoat**
- **bWAPP** (Buggy Web Application)
- **Juice Shop**
- **Mutillidae**

### 3. Ferramentas Essenciais

Já incluídas no Kali Linux:
- Burp Suite (proxy de interceptação)
- OWASP ZAP (scanner de vulnerabilidades)
- SQLMap (exploração de SQL Injection)
- Nikto (scanner web)
- Nmap (scanner de portas)

## 📚 Índice Detalhado

### [01 - Broken Access Control](./01-broken-access-control/README.md)
Aprenda sobre falhas no controle de acesso e como explorá-las.

### [02 - Cryptographic Failures](./02-cryptographic-failures/README.md)
Entenda falhas relacionadas à criptografia e proteção de dados sensíveis.

### [03 - Injection](./03-injection/README.md)
Domine SQL Injection, Command Injection e outras técnicas de injeção.

### [04 - Insecure Design](./04-insecure-design/README.md)
Identifique falhas de design e arquitetura insegura.

### [05 - Security Misconfiguration](./05-security-misconfiguration/README.md)
Descubra configurações incorretas que expõem sistemas.

### [Ferramentas de Teste](./ferramentas/README.md)
Guia completo das principais ferramentas de teste de segurança.

### [Laboratórios Práticos](./laboratorios-praticos/README.md)
Exercícios práticos passo a passo para cada vulnerabilidade.

### [Recursos Adicionais](./recursos-adicionais/README.md)
Links, cursos, certificações e materiais complementares.

## 📝 Metodologia de Teste

### Processo de Teste de Segurança

1. **Reconhecimento** (Reconnaissance)
   - Coleta de informações sobre o alvo
   - Identificação de tecnologias utilizadas

2. **Mapeamento** (Mapping)
   - Descoberta de todas as funcionalidades
   - Mapeamento de entrada de dados

3. **Descoberta de Vulnerabilidades** (Discovery)
   - Identificação de pontos fracos
   - Análise de código e comportamento

4. **Exploração** (Exploitation)
   - Prova de conceito da vulnerabilidade
   - Demonstração do impacto

5. **Relatório** (Reporting)
   - Documentação detalhada
   - Recomendações de correção

## 🎓 Para Professores

Este material pode ser usado em:
- Disciplinas de Segurança da Informação
- Workshops e laboratórios práticos
- Trabalhos de conclusão de curso
- Grupos de estudo

**Sugestão de Cronograma** (12 semanas):
- Semanas 1-2: Introdução e Broken Access Control
- Semanas 3-4: Cryptographic Failures e Injection
- Semanas 5-6: Insecure Design e Security Misconfiguration
- Semanas 7-8: Autenticação e Componentes Vulneráveis
- Semanas 9-10: Integridade e Logging
- Semanas 11-12: SSRF e Projeto Final

## 💡 Dicas para Iniciantes

1. **Comece Devagar**: Não tente aprender tudo de uma vez
2. **Pratique Muito**: A teoria é importante, mas a prática é essencial
3. **Documente Tudo**: Mantenha notas sobre o que aprende
4. **Participe de Comunidades**: CTFs, fóruns, grupos de estudo
5. **Mantenha-se Atualizado**: Segurança é um campo em constante evolução
6. **Seja Ético**: Sempre teste apenas o que você tem permissão

## 🔗 Links Úteis

- [OWASP Official Website](https://owasp.org/)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [PortSwigger Web Security Academy](https://portswigger.net/web-security)
- [HackerOne](https://www.hackerone.com/)
- [Bug Bounty Platforms](https://www.bugcrowd.com/)

## 📧 Contribuições

Este é um material educacional em constante evolução. Sugestões e melhorias são bem-vindas!

## 📜 Licença

Este material é disponibilizado para fins educacionais. Sinta-se livre para usar em cursos e treinamentos, mantendo os créditos e avisos de uso ético.

---

**Última Atualização**: Novembro 2025
**Versão**: 1.0
**Nível**: Iniciante a Intermediário

🔒 **Lembre-se: Com grandes poderes vêm grandes responsabilidades. Use seu conhecimento para tornar a web um lugar mais seguro!**

