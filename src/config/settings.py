import yaml
from pathlib import Path
from pydantic import BaseModel, HttpUrl

class ParserConfig(BaseModel):
    url: HttpUrl
    headers: dict[str, str]

class ExcelConfig(BaseModel):
    output_xlsx: str

class Settings(BaseModel):
    parser: ParserConfig
    excel: ExcelConfig

    @classmethod
    def load(cls, config_path: str = "../../config/local.yaml") -> "Settings":
        root_dir = Path(__file__).resolve().parent
        path = root_dir / config_path

        if not path.exists():
            raise FileNotFoundError(f"Конфигурационный файл не найден: {path}")

        with open(path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)

        return cls(**data)