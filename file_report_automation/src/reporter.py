from pathlib import Path


def generate_report(data: dict, output_path: Path) -> None:
    report = f"""
RELATÓRIO FINAL

Total de registros lidos: {data['total_lidos']}
Registros válidos: {data['validos']}
Registros inválidos: {data['invalidos']}

Total de vendas: R$ {data['total_vendas']:.2f}
Ticket médio: R$ {data['ticket_medio']:.2f}
"""

    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as file:
        file.write(report.strip())
