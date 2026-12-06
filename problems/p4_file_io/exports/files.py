"""File helpers for the exporter.

Everything below is a placeholder so the tests can import it. PROBLEM.md says what
each one has to become.
"""

import csv
import json
from pathlib import Path

class RowError(ValueError):

    def __init__(self, line_number):
        super().__init__(f'bad row on line {line_number}')
        self.line_number = line_number



def read_sales(path):
    result = []
    with open(path, encoding='utf-8', newline='') as f:
        reader = csv.reader(f)
        next(reader)
        for line_number, row in enumerate(reader, start=2):
            if len(row) != 2:
                raise RowError(line_number)
            else:
                try:
                    amount = int(row[1])
                except ValueError:
                    raise RowError(line_number)
                result.append((row[0], amount))

    return result


def write_summary(rows, path):
    res = {}
    for region, count in rows:
        res[region] = res.get(region, 0) + count

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, 'w', encoding='utf-8') as f:
        json.dump(res, f, ensure_ascii=False)


def append_log(path, message):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, 'a', encoding='utf-8') as f:
        f.write(message+'\n')
