# 01 — Principais Tipos de Ataques de Autenticação

Durante a trilha do desafio, diferentes técnicas de quebra ou teste de credenciais são comparadas. Entender a diferença entre elas ajuda tanto na auditoria quanto na criação de regras de detecção.

## 1. Força Bruta Tradicional (*Brute Force*)
Testa todas as combinações possíveis de caracteres dentro de um conjunto definido (letras, números e símbolos) até encontrar a senha correta. É matematicamente garantida em tese, porém inviável em tempo hábil contra senhas longas e complexas.

## 2. Ataque de Dicionário (*Dictionary Attack*)
Em vez de testar combinações aleatórias, utiliza listas de palavras (*wordlists*) com senhas comuns, vazadas, nomes próprios e variações previsíveis (ex.: `senha123`, `admin2026`). É muito mais rápido e eficiente contra senhas criadas por hábitos humanos.

## 3. Password Spraying
Testa **uma única senha (ou poucas senhas muito comuns)** contra uma **grande lista de usuários**. Seu objetivo é contornar políticas de bloqueio de conta (*account lockout*) que disparam após poucas tentativas falhas para o mesmo usuário.

## 4. Credential Stuffing
Reutiliza pares exatos de `usuário:senha` obtidos em vazamentos anteriores de outros serviços, explorando o hábito de usuários reutilizarem a mesma senha em múltiplas plataformas.

## Comparação Rápida

| Técnica | Volume por usuário | Principal fraqueza explorada | Defesa mais eficaz |
| :--- | :--- | :--- | :--- |
| Força Bruta | Muito alto | Senhas curtas e sem complexidade | Comprimento mínimo + *rate limiting* |
| Dicionário | Alto | Senhas previsíveis ou padrão | Bloqueio de senhas comuns + MFA |
| Password Spraying | Muito baixo | Senhas padrão em massa / sem MFA | MFA + detecção por IP/correlação |
| Credential Stuffing | Baixo | Reutilização de senhas entre sites | MFA + verificação de vazamentos |
