import os
from typing import List
import pandas as pd

from src.logger.logger import logger
from src.models.models import Tariff


class ExcelExporter:
    def __init__(self, filename: str = "rialcom_tariffs"):
        try:
            os.mkdir("../../export")
        except FileExistsError:
            logger.info("Export directory already exists")
        except Exception as e:
            logger.error(f"Error during <mkdir>: {e}")

        timestamp = pd.Timestamp.now().strftime("%Y%m%d_%H%M%S")
        self.filename = filename + timestamp + ".xlsx"

    def export(self, tariffs: List[Tariff]):
        if not tariffs:
            logger.error("Нет данных для сохранения")
            return

        try:
            data = [tariff.to_dictionary() for tariff in tariffs]
            df = pd.DataFrame(data)
            df.to_excel(self.filename, index=False, engine='openpyxl')
            logger.info(f"Успешно сохранено {len(tariffs)} тарифов в файл {self.filename}")
        except PermissionError:
            logger.error(f"Невозможно сохранить файл {self.filename}. Попробуйте закрыть файл")
        except pd.errors.EmptyDataError:
            logger.error(f"Невозможно сохранить файл {self.filename}. Таблица пуста")
        except Exception as e:
            logger.error(f"Неизвестная ошибка: {e}")