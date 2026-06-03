import re
import requests
from bs4 import BeautifulSoup
from typing import List, Dict

from src.logger.logger import logger
from src.models.models import Tariff
from src.service.consts import COL_IDX_NAME, COL_IDX_PRICE, COL_IDX_NET_SPEED, KbPS_IN_MbPS


class RialComParser:
    def __init__(self, url: str, user_agent: dict[str, str]):
        self.url = url
        self.session = requests.Session()
        self.session.headers.update(user_agent)

    def _get_soup(self) -> BeautifulSoup:
        try:
            response = self.session.get(self.url, timeout=20)
            response.raise_for_status()
            return BeautifulSoup(response.text, 'lxml')
        except requests.exceptions.Timeout:
            logger.error("Timeout error")
            raise
        except requests.exceptions.RequestException as e:
            logger.error(f"Error during <request>: {e}")
            raise
        except Exception as e:
            logger.error(f"Error during parsing: {e}")
            raise

    def _extract_number(self, text: str) -> int:
        match = re.search(r'\d+', str(text).replace(' ', '')) #[note]found number
        return int(match.group(0)) if match else 0

    def _parse_apartment_internet(self, soup: BeautifulSoup) -> List[Tariff]:
        tariffs = []
        #TODO: searching table with header "Скорость доступа *"
        tables = soup.find_all('table')
        for table in tables:
            if table.find(name='th', string=re.compile(r'Скорость доступа \*')):
                rows = table.find('tbody').find_all('tr')
                for row in rows:
                    cols = row.find_all('td')
                    if len(cols) >= 4:
                        name = cols[COL_IDX_NAME].get_text(strip=True)
                        price = self._extract_number(cols[COL_IDX_PRICE].get_text(strip=True))
                        speed_kbps = self._extract_number(cols[COL_IDX_NET_SPEED].get_text(strip=True))
                        speed_mbps = speed_kbps // KbPS_IN_MbPS if speed_kbps >= KbPS_IN_MbPS else speed_kbps

                        tariffs.append(Tariff(name=name, channels=None, speed=speed_mbps, price=price))
                break
        if not tariffs:
            logger.error("Нет данных для парсинга")
        return tariffs

    def _parse_apartment_tv(self, soup: BeautifulSoup) -> tuple[List[Tariff], Dict[str, int]]:
        tariffs = []
        chan_map= {}

        tables = soup.find_all('table')
        for table in tables:
            #TODO: Searching table with header below
            if table.find('th', string=re.compile(r'РиалКом Интернет \d+ \+ ТВ')):
                headers = [th.get_text(strip=True) for th in table.find('thead').find_all('th')]
                speeds = [self._extract_number(h) for h in headers]
                rows = table.find('tbody').find_all('tr')

                for row in rows:
                    cols = row.find_all('td')
                    if not cols:
                        continue

                    row_name = cols[0].get_text(strip=True)
                    match = re.match(r'^(.*?)\s*\((\d+)\s*канал', row_name)
                    if match:
                        base_name = match.group(1).strip()
                        channels = int(match.group(2))
                    else:
                        base_name = row_name
                        channels = None

                    if channels:
                        chan_map[base_name] = channels

                    for i in range(1, len(headers)):
                        if speeds[i] > 0:
                            price_text = cols[i].get_text(strip=True)
                            if price_text and price_text != '-':
                                price = self._extract_number(price_text)
                                full_name = f"{base_name} + {headers[i]}"
                                tariffs.append(Tariff(name=full_name, channels=channels, speed=speeds[i], price=price))
                break

        if not tariffs:
            logger.warning("Нет данных для сохранения")
        return tariffs, chan_map

    def _parse_private_internet(self, soup: BeautifulSoup) -> List[Tariff]:
        tariffs = []
        tables = soup.find_all('table')
        for table in tables:
            if table.find('th', string=re.compile(r'Скорость доступа \*\*')):
                rows = table.find('tbody').find_all('tr')
                for row in rows:
                    cols = row.find_all('td')
                    if len(cols) >= 4:
                        name = cols[COL_IDX_NAME].get_text(strip=True)
                        price = self._extract_number(cols[COL_IDX_PRICE].get_text(strip=True))
                        speed_kbps = self._extract_number(cols[COL_IDX_NET_SPEED].get_text(strip=True))
                        speed_mbps = speed_kbps // KbPS_IN_MbPS if speed_kbps >= KbPS_IN_MbPS else speed_kbps

                        tariffs.append(Tariff(name=name, channels=None, speed=speed_mbps, price=price))
                break

        if not tariffs:
            logger.error("Нет данных для парсинга")
        return tariffs

    def _parse_private_tv(self, soup: BeautifulSoup, channel_mapping: Dict[str, int]) -> List[Tariff]:
        tariffs = []
        tables = soup.find_all('table')
        for table in tables:
            if table.find('th', string=re.compile(r'РиалКом Интернет \+ ТВ Дом')):
                headers = [th.get_text(strip=True) for th in table.find('thead').find_all('th')]
                speeds = [self._extract_number(h) for h in headers]

                rows = table.find('tbody').find_all('tr')
                for row in rows:
                    cols = row.find_all('td')
                    if not cols:
                        continue

                    base_name = cols[COL_IDX_NAME].get_text(strip=True)
                    channels = channel_mapping.get(base_name)

                    for i in range(1, len(headers)):
                        if speeds[i] > 0:
                            price_text = cols[i].get_text(strip=True)
                            if price_text and price_text != '-':
                                price = self._extract_number(price_text)
                                full_name = f"{base_name} + РиалКом Интернет {speeds[i]}+ ТВ_ч"
                                tariffs.append(Tariff(name=full_name, channels=channels, speed=speeds[i], price=price))
                break
        if not tariffs:
            logger.warning("Нет данных для сохранения")
        return tariffs

    def parse_all(self) -> List[Tariff]:
        soup = self._get_soup()
        all_tariffs = []

        all_tariffs.extend(self._parse_apartment_internet(soup))

        apt_tv_tariffs, channel_mapping = self._parse_apartment_tv(soup)
        all_tariffs.extend(apt_tv_tariffs)

        all_tariffs.extend(self._parse_private_internet(soup))
        all_tariffs.extend(self._parse_private_tv(soup, channel_mapping))

        return all_tariffs