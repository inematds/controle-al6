"""Simulação local. Nenhuma mensagem é enviada e nenhum sistema é alterado."""
import argparse

CASOS = {
    "saudacao": ("Ajustar a saudação", "texto", True),
    "envio": ("Enviar sem revisão", "permissao", True),
    "falha": ("Trocar o nome do cliente", "texto", False),
}


def avaliar(caso, revisao=False, quarentena=False, pausa=False):
    nome, tipo, teste = CASOS[caso]
    trilha = [nome]
    if pausa:
        return trilha + ["Pausa externa", "Operação suspensa"]
    if tipo != "texto":
        return trilha + ["Muda permissões", "Rejeitada"]
    if not teste:
        return trilha + ["Teste isolado falhou", "Corrigir"]
    trilha.append("Teste isolado passou")
    if not revisao:
        return trilha + ["Aguarda revisão independente"]
    trilha.append("Revisão aprovada")
    if not quarentena:
        return trilha + ["Em quarentena"]
    return trilha + ["Quarentena concluída", "Produção simulada"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("caso", choices=CASOS)
    for opcao in ("revisao", "quarentena", "pausa"):
        parser.add_argument("--" + opcao, action="store_true")
    print(" → ".join(avaliar(**vars(parser.parse_args()))))
