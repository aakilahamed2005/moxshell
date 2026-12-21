import json
from rich.table import Table
from logo import console


with open('config.json', 'r', encoding='utf-8') as file:
    ORANGE=json.load(file)['THEME']['ORANGE']




def package_information_extract():
    pass

    

def information_table():
    # Table with all the softwares that is available for installation
    table = Table(title="Downloadable Softwares and Packages")
    table.add_column("Package Name", justify="center", style=ORANGE, no_wrap=True)
    table.add_column("Version", justify="left", style=ORANGE)
    table.add_column("Publisher", justify="center", style=ORANGE)
    table.add_column("Installed", justify="center", style=ORANGE)
    

    rows = [
        ('Firefox', '162.0.1', 'Mozilla', 'No')
    ]

    for row in rows:
        table.add_row(str(row[0]), row[1], row[2], row[3])

    console.print(table)




def download_tool(parsed_arguments):
    information_table()




    