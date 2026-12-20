# 03 — Configuração do Laboratório (VirtualBox)

Este guia resume a configuração segura e isolada recomendada para executar os testes deste projeto sem expor sua máquina ou terceiros.

## 1. Pré-requisitos
- **Oracle VirtualBox** instalado na máquina hospedeira.
- Imagem ou VM do **Kali Linux**.
- Imagem da VM **Metasploitable 2** (ambiente intencionalmente vulnerável que inclui FTP, Samba e DVWA).

## 2. Configurando a Rede Host-Only
1. No VirtualBox, abra **Arquivo → Ferramentas → Gerenciador de Redes**.
2. Na aba **Redes Exclusivas de Hospedeiro (Host-Only)**, confirme a existência de uma rede (ex.: `vboxnet0` no Linux ou `VirtualBox Host-Only Ethernet Adapter` no Windows) com faixa como `192.168.56.1/24` e servidor DHCP ativo.
3. Nas configurações de **Rede** de **ambas** as VMs (Kali Linux e Metasploitable 2):
   - Defina o **Adaptador 1** como **Placa em modo exclusivo de hospedeiro (Host-Only)**.
   - Selecione a mesma rede criada no passo anterior.
4. Evite deixar o Metasploitable 2 em modo **Bridge** ou exposto à Internet, pois ele possui vulnerabilidades críticas conhecidas.

## 3. Descobrindo os IPs e Validando Conectividade
No **Metasploitable 2** (login padrão: `msfadmin` / `msfadmin`):
```bash
ifconfig
```

No **Kali Linux**:
```bash
ip a
ping -c 4 <IP_DO_METASPLOITABLE>
nmap -sV -p 21,80,139,445 <IP_DO_METASPLOITABLE>
```

Se as portas `21/tcp` (FTP), `80/tcp` (HTTP/DVWA), `139/tcp` e `445/tcp` (SMB) aparecerem como `open`, o laboratório está pronto para os testes documentados no `README.md`.
