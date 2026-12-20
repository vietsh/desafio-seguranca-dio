#!/usr/bin/env bash
# Valida conectividade básica e portas do laboratório (uso exclusivo em rede isolada)
# Uso: ./scripts/verificar_lab.sh <IP_DO_ALVO>

set -euo pipefail

if [[ $# -ne 1 ]]; then
  echo "Uso: $0 <IP_DO_ALVO>"
  echo "Exemplo: $0 192.168.56.102"
  exit 1
fi

ALVO="$1"
echo "[*] Testando conectividade ICMP com ${ALVO}..."
ping -c 3 "$ALVO"

echo ""
echo "[*] Verificando serviços do laboratório (FTP 21, HTTP 80, SMB 139/445)..."
if command -v nmap >/dev/null 2>&1; then
  nmap -Pn -sV -p 21,80,139,445 "$ALVO"
else
  echo "[!] Nmap não encontrado. Instale com: sudo apt install nmap"
  exit 1
fi
