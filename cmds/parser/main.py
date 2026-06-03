from src.config.settings import Settings
from src.logger.logger import logger
from src.service.exporter.exporter import ExcelExporter
from src.service.parser.parser import RialComParser


def main():
    logger.info("Starting parse...")
    try:
        settings = Settings.load()
        url = settings.parser.url
        user_agent = settings.parser.headers
    except Exception as e:
        logger.error(f"Error loading settings: {e}")
        return

    try:
        parser = RialComParser(url, user_agent=user_agent)
        tariffs = parser.parse_all()
        if not tariffs:
            logger.warn("No tariffs found.")
            return

        exporter = ExcelExporter(filename=settings.excel.output_xlsx)
        exporter.export(tariffs)

        logger.info(f"Successfully exported {len(tariffs)} tariffs.")
    except Exception as e:
        logger.error(f"Error during parsing: {e}")
        return

if __name__ == "__main__":
    main()

#TODO:
#   C: destroy magic numbers
#   D: Separate parser
#   E: Unit-Tests