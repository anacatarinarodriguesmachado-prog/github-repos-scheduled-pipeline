from pathlib import Path

from src.extract import extract_github_repositories
from src.transform import transform_repositories
from src.load import save_to_csv


BASE_DIR = Path(__file__).resolve().parent.parent  # descobre automaticamente a pasta principal do projeto
OUTPUT_PATH = BASE_DIR / "data" / "github_python_repos.csv"  # operador / com Path serve para juntar partes do caminho


def run_pipeline():
    repositories = extract_github_repositories()
    df = transform_repositories(repositories)
    save_to_csv(df, OUTPUT_PATH)

    print("Pipeline executado com sucesso.")