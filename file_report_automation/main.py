from pathlib import Path
from src.reader import read_csv
from src.processor import process_data
from src.reporter import generate_report
from src.exceptions import FileReadError, DataProcessingError


def main():
    input_file = Path("data/input/vendas.csv")
    output_file = Path("data/output/relatorio.txt")

    try:
        rows = read_csv(input_file)
        result = process_data(rows)
        generate_report(result, output_file)
        print("✅ Relatório gerado com sucesso!")

    except (FileReadError, DataProcessingError) as error:
        print(f"❌ Erro: {error}")


if __name__ == "__main__":
    main()
