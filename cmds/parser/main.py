from src.config.settings import Settings
from src.service.exporter.exporter import ExcelExporter
from src.service.parser.parser import RialComParser


def main():
    settings = Settings.load()
    url = settings.parser.url
    user_agent = settings.parser.headers
    print(f"Начинаем парсинг сайта: {url}")

    parser = RialComParser(url, user_agent=user_agent)
    tariffs = parser.parse_all()

    exporter = ExcelExporter(filename=settings.excel.output_xlsx)
    exporter.export(tariffs)

if __name__ == "__main__":
    main()