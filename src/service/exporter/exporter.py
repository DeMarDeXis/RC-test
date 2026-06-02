from typing import List
import pandas as pd

from src.models.models import Tariff


class ExcelExporter:
    def __init__(self, filename: str = "rialcom_tariffs"):
        timestamp = pd.Timestamp.now().strftime("%Y%m%d_%H%M%S")
        self.filename = filename + timestamp + ".xlsx"

    def export(self, tariffs: List[Tariff]):
        if not tariffs:
            print("Нет данных для экспорта.")
            return

        data = [tariff.to_dictionary() for tariff in tariffs]
        df = pd.DataFrame(data)

        df.to_excel(self.filename, index=False, engine='openpyxl')
        print(f"Успешно сохранено {len(tariffs)} тарифов в файл {self.filename}")