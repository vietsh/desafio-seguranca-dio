# 02 — Comparativo de Ferramentas no Kali Linux

Além do **Medusa** (foco principal deste laboratório), a trilha do desafio apresenta outras ferramentas clássicas de auditoria de autenticação. Conhecer o caso de uso ideal de cada uma ajuda a escolher a ferramenta certa para cada cenário autorizado.

| Ferramenta | Tipo de Uso | Protocolos / Foco Principal | Destaque |
| :--- | :--- | :--- | :--- |
| **Medusa** | Online | FTP, HTTP (`web-form`), SMB, SSH, Telnet, etc. | Arquitetura modular e execução paralela por threads |
| **Hydra** | Online | Mais de 50 protocolos (SSH, FTP, HTTP, RDP, SMB) | Muito versátil e amplamente documentada |
| **Ncrack** | Online | RDP, SSH, HTTP(S), SMB, POP3, VNC | Foco em velocidade e estabilidade para redes |
| **John the Ripper** | Offline | Quebra de hashes (arquivos locais, shadow, ZIP, etc.) | Otimizado para CPU/GPU e regras de mutação |
| **WPScan** | Online (Web) | Exclusivo para **WordPress** | Enumera usuários, plugins e temas vulneráveis |
| **Patator** | Online | Multi-protocolo (HTTP, SSH, FTP, SMB, SNMP) | Altamente configurável via módulos em Python |

> **Online vs. Offline:** ferramentas **online** (como Medusa, Hydra e Ncrack) enviam tentativas diretamente pela rede ao serviço alvo, ficando sujeitas a bloqueios, logs e *rate limiting*. Ferramentas **offline** (como John the Ripper) operam sobre hashes já obtidos localmente, sem gerar tráfego de autenticação contra o servidor.
