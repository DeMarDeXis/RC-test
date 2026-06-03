# Parser 

## Architecture
- `src/config`: Типизированная загрузка настроек из `config.yaml` через Pydantic.
- `src/models`: Dataclass-модели данных.
- `src/service`: Parser (BeautifulSoup) и Export (Pandas).

## Шаги запуска
1. ```poetry install```
2. ```poetry run parse-rc```

## Packages
Находятся в requirements.txt и в pyproject.toml
```
annotated-types==0.7.0
beautifulsoup4==4.14.3
certifi==2026.5.20
charset-normalizer==3.4.7
et_xmlfile==2.0.0
idna==3.17
lxml==6.1.1
numpy==2.4.6
openpyxl==3.1.5
pandas==3.0.3
pandas-stubs==3.0.3.260530
pydantic==2.13.4
pydantic_core==2.46.4
python-dateutil==2.9.0.post0
PyYAML==6.0.3
requests==2.34.2
six==1.17.0
soupsieve==2.8.4
typing-inspection==0.4.2
typing_extensions==4.15.0
tzdata==2026.2
urllib3==2.7.0
```