import csv
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path


def parse_dt(value: str):
    if not value:
        return None
    return datetime.fromisoformat(value)


def analisar_tickets(caminho_csv: str = "dados/tickets.csv") -> dict:
    linhas = []
    with Path(caminho_csv).open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            linhas.append(row)

    categorias = Counter(r["categoria"] for r in linhas)
    recorrencia_cliente = Counter(
        (r["cliente_hash"], r["categoria"]) for r in linhas
    )

    mttr_por_categoria = defaultdict(list)
    violacoes_sla = []

    for r in linhas:
        criado = parse_dt(r["criado_em"])
        resolvido = parse_dt(r["resolvido_em"])
        sla_horas = float(r["sla_horas"])

        if criado and resolvido:
            horas = (resolvido - criado).total_seconds() / 3600
            mttr_por_categoria[r["categoria"]].append(horas)
            if horas > sla_horas:
                violacoes_sla.append((r["ticket_id"], round(horas, 2), sla_horas))

    mttr_medio = {
        cat: round(sum(vals) / len(vals), 2)
        for cat, vals in mttr_por_categoria.items()
    }

    return {
        "total_tickets": len(linhas),
        "por_categoria": dict(categorias),
        "recorrencia_cliente_categoria": {
            f"{cli} | {cat}": qtd
            for (cli, cat), qtd in recorrencia_cliente.items()
            if qtd >= 2
        },
        "mttr_medio_horas": mttr_medio,
        "violacoes_sla": violacoes_sla,
    }


if __name__ == "__main__":
    resultado = analisar_tickets()
    print("=== Resumo de Qualidade e Recorrência ===")
    print(f"Total de tickets: {resultado['total_tickets']}")
    print("Por categoria:", resultado["por_categoria"])
    print("Recorrências (>=2):", resultado["recorrencia_cliente_categoria"])
    print("MTTR médio (h):", resultado["mttr_medio_horas"])
    print("Violações de SLA (id, horas, sla):", resultado["violacoes_sla"])
