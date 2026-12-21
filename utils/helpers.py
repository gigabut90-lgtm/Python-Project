from rich.console import Console
from rich.table import Table


def print_table(title, headings, rows):
    table = Table(title=title)
    for heading in headings:
        table.add_column(heading)
    for row in rows:
        table.add_row(*row)
    Console().print(table)