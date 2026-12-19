"""Crie um arquivo de e-mail local. Não há conexão nem envio."""
import argparse
from email.message import EmailMessage
from email.policy import SMTP
from pathlib import Path


def criar(nome, texto):
    mensagem = EmailMessage(policy=SMTP)
    mensagem["Subject"] = "Retorno sobre seu pedido"
    mensagem["X-Unsent"] = "1"
    mensagem.set_content(f"Olá, {nome}!\n\n{texto}\n")
    return mensagem.as_bytes()


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("nome")
    cli.add_argument("texto")
    cli.add_argument("arquivo", type=Path)
    args = cli.parse_args()
    try:
        with args.arquivo.open("xb") as destino:
            destino.write(criar(args.nome, args.texto))
    except FileExistsError:
        cli.error("O arquivo já existe. Escolha outro nome.")
    print(f"Salvo em {args.arquivo}. Nada foi enviado.")
