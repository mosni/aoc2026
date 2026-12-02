from os import path
from typing import List
import requests

SESSION_FILE = "session.txt"


def get_input(day, *, year=2026, small=False):
    if small:
        file_name = f"inputs/{day:02}.small.txt"
    else:
        file_name = f"inputs/{day:02}.txt"

    if path.exists(file_name) or small:
        file = open(file_name, "r")
        data = file.read()
        file.close()
    else:
        file = open(SESSION_FILE, "r")
        session = file.read()
        file.close()
        cookies = {"session": session}

        url = f"https://adventofcode.com/{year}/day/{day}/input"

        data = requests.get(url, cookies=cookies, headers={"User-Agent": "Nimos"}).text

        file = open(file_name, "w")
        file.write(data)
        file.close()

    return data


class AocData:
    _data = None
    _data_small = None
    _use_small = False

    def __init__(self, day, small=False) -> None:
        self._day = day
        self._use_small = small

    def _get_data_small(self):
        if not self._data_small:
            self._data_small = get_input(self._day, small=True)
        return self._data_small

    def _get_data(self):
        if self._use_small:
            return self._get_data_small()

        if not self._data:
            self._data = get_input(self._day)
        return self._data

    def get_raw(self, small=False) -> str:
        if small:
            return self._get_data_small()
        else:
            return self._get_data()

    def lines(self, small: bool = False) -> List[str]:
        return [x for x in self.get_raw(small=small).split("\n") if x]

    def matrix(self, cast: callable = None, split_at: str = " ", small: bool = False):
        lines = self.lines(small=small)

        res = []
        for line in lines:
            if split_at:
                line = [el for el in line.split(split_at) if el]
            else:
                line = [el for el in list(line) if el]
            if cast:
                line = [cast(el) for el in line]
            res.append(line)

        return res

    def text(self, *, small: bool = False, strip_whitespace: bool = False) -> str:
        text = self.get_raw(small=small)
        if strip_whitespace:
            text = text.strip()
        return text