#!/usr/bin/env python3
"""Valida as skills do repositório. Sem dependências externas.

Uso: python3 scripts/validar_skills.py
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PASTA_SKILLS = RAIZ / "skills"
NOME_VALIDO = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SECOES_OBRIGATORIAS = ["## Processo", "## Formato da resposta", "## Limites"]


def ler_cabecalho(texto):
    """Devolve o cabeçalho YAML simples (chave: valor) e o corpo."""
    if not texto.startswith("---\n"):
        return None, texto
    fim = texto.find("\n---", 4)
    if fim == -1:
        return None, texto
    campos = {}
    for linha in texto[4:fim].splitlines():
        if ":" in linha:
            chave, valor = linha.split(":", 1)
            campos[chave.strip()] = valor.strip()
    return campos, texto[fim + 4:]


def validar(pasta, readme):
    erros = []
    arquivo = pasta / "SKILL.md"
    if not arquivo.is_file():
        return [f"{pasta.name}: falta o arquivo SKILL.md"]

    campos, corpo = ler_cabecalho(arquivo.read_text(encoding="utf-8"))
    if campos is None:
        return [f"{pasta.name}: o SKILL.md deve começar com o cabeçalho entre linhas '---'"]

    nome = campos.get("name", "")
    descricao = campos.get("description", "")
    if not NOME_VALIDO.match(pasta.name):
        erros.append(f"{pasta.name}: nome da pasta deve ter só letras minúsculas, números e hífens")
    if nome != pasta.name:
        erros.append(f"{pasta.name}: o campo 'name' ('{nome}') deve ser igual ao nome da pasta")
    if len(nome) > 64:
        erros.append(f"{pasta.name}: 'name' deve ter até 64 caracteres")
    if len(descricao) < 40:
        erros.append(f"{pasta.name}: 'description' muito curta; diga o que a skill faz e quando usar")
    if len(descricao) > 1024:
        erros.append(f"{pasta.name}: 'description' deve ter até 1024 caracteres")
    for secao in SECOES_OBRIGATORIAS:
        if secao not in corpo:
            erros.append(f"{pasta.name}: falta a seção '{secao}'")
    if "## Exemplo" not in corpo:
        erros.append(f"{pasta.name}: inclua pelo menos uma seção '## Exemplo'")
    if f"skills/{pasta.name}/" not in readme:
        erros.append(f"{pasta.name}: adicione a skill à tabela do README.md")
    return erros


def main():
    readme = (RAIZ / "README.md").read_text(encoding="utf-8")
    pastas = sorted(p for p in PASTA_SKILLS.iterdir() if p.is_dir())
    erros = [erro for pasta in pastas for erro in validar(pasta, readme)]
    if erros:
        print("Problemas encontrados:")
        for erro in erros:
            print(f"  - {erro}")
        return 1
    print(f"OK: {len(pastas)} skills válidas.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
