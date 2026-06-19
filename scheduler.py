import time
import logging
from pathlib import Path

import schedule

from src.pipeline import run_pipeline


BASE_DIR = Path(__file__).resolve().parent
LOG_PATH = BASE_DIR / "logs" / "pipeline.log" # define o caminho para o arquivo de log dentro da pasta logs

LOG_PATH.parent.mkdir(parents=True, exist_ok=True) # garante que a pasta logs exista, criando-a se necessário. 
                                                   # parents=True permite criar pastas pai, e exist_ok=True evita erros se a pasta já existir.

logging.basicConfig(
    filename=LOG_PATH,
    level=logging.INFO, # define o nível de log para INFO, o que significa que mensagens de INFO e superiores (WARNING, ERROR, CRITICAL) serão registadas.
    format="%(asctime)s - %(levelname)s - %(message)s" # define o formato das mensagens de log, incluindo a data e hora, o nível de log e a mensagem em si.
)


def scheduled_job():
    try:
        logging.info("Pipeline started.")
        run_pipeline()
        logging.info("Pipeline finished successfully.")
    except Exception as error:
        logging.error(f"Pipeline failed: {error}")

schedule.every().day.at("09:00").do(scheduled_job) # agenda a função scheduled_job para ser executada todos os dias às 09:00.

print("Scheduler iniciado. O pipeline vai correr todos os dias às 09:00.")

while True:
    schedule.run_pending() # verifica se há alguma tarefa agendada para ser executada e a executa.
    time.sleep(60) # faz o programa dormir por 60 segundos antes de verificar novamente, evitando que ele consuma muitos recursos do sistema.