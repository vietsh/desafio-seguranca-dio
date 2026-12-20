# 04 — Estratégias de Mitigação e Defesa

O principal valor de simular ataques em laboratório é aprender a **detectá-los e bloqueá-los** em ambientes reais. Abaixo estão as recomendações práticas divididas por camada.

## 1. Políticas de Credenciais e Autenticação
- **Autenticação Multifator (MFA):** principal barreira contra força bruta, *password spraying* e *credential stuffing*, mesmo se a senha for descoberta.
- **Senhas fortes e únicas:** priorizar comprimento (*passphrases* com 12–16+ caracteres) em vez de apenas trocas frequentes e previsíveis.
- **Eliminação de credenciais padrão:** alterar ou desativar contas como `admin`, `root`, `guest` e `msfadmin` antes de colocar qualquer serviço em produção.

## 2. Hardening de Serviços

### FTP (porta 21)
- Substituir FTP por **SFTP** (via SSH com autenticação por chave pública) ou **FTPS** (TLS).
- Desativar login anônimo (`anonymous_enable=NO`).

### Aplicações Web (DVWA / HTTP)
- Utilizar **HTTPS** em todas as páginas de autenticação.
- Aplicar **rate limiting** e *lockout* progressivo (atraso exponencial após falhas consecutivas).
- Implementar **tokens anti-CSRF** e, quando adequado, desafios CAPTCHA após múltiplas falhas.
- Retornar mensagens genéricas de erro (evitar informar se apenas o usuário ou apenas a senha está incorreta).

### SMB (portas 139/445)
- Nunca expor portas SMB diretamente à Internet; restringir via firewall e VPN.
- Desabilitar protocolos legados (**SMBv1**).
- Habilitar **SMB Signing** e restringir enumeração anônima.

## 3. Detecção e Resposta
- **Fail2ban:** monitora logs de autenticação (SSH, FTP, web) e bloqueia automaticamente IPs com falhas repetidas.
- **Centralização de Logs e SIEM:** correlacionar eventos de múltiplas contas para detectar *password spraying* (poucas tentativas por usuário, porém muitas contas distintas a partir do mesmo IP).
- **Auditorias periódicas:** revisar permissões, serviços ativos e contas inativas com o princípio do menor privilégio.
