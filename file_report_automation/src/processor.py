from src.exceptions import DataProcessingError


def process_data(rows: list[dict]) -> dict:
    try:
        valid_rows = [
            row for row in rows
            if row.get("valor") and row["valor"].replace(".", "", 1).isdigit()
        ]

        total_vendas = sum(float(row["valor"]) for row in valid_rows)
        quantidade = len(valid_rows)
        ticket_medio = total_vendas / quantidade if quantidade else 0

        return {
            "total_lidos": len(rows),
            "validos": quantidade,
            "invalidos": len(rows) - quantidade,
            "total_vendas": total_vendas,
            "ticket_medio": ticket_medio
        }

    except Exception as e:
        raise DataProcessingError(f"Erro no processamento: {e}")
