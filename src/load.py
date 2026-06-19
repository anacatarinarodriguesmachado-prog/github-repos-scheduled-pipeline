from pathlib import Path # Path serve para trabalhar com caminhos de ficheiros e pastas de
                         # forma mais segura e organizada


def save_to_csv(df, path):
    output_path = Path(path)  # transforma-se o caminho recebido num objeto Path
    output_path.parent.mkdir(parents=True, exist_ok=True) # garante que a pasta onde o CSV vai ser guardado
                                                          # existe e cria essa pasta, se necessário

    df.to_csv(output_path, index=False)