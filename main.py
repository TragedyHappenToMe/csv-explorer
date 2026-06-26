import pandas as pd
from rich.console import Console
from rich.table import Table
import argparse

def main():
    parser = argparse.ArgumentParser() # Membaca argumen dari terminal
    parser.add_argument("file") # Membaca argumen setelah [python main.py]
    args = parser.parse_args() # Menyimpan "file"
    
    data = pd.read_csv(args.file)
    show_info(data)
    show_missing(data)
    show_stats(data)

def show_info(data):
    table = Table(title="Informasi Dataset")
    
    table.add_column("Info")
    table.add_column("Value")
    
    table.add_row("Row", str(data.shape[0]))
    table.add_row("Column", str(data.shape[1]))
    
    console = Console()
    console.print(table)
    
    table_types = Table(title="Tipe Kolom")
    table_types.add_column("Nama Kolom")
    table_types.add_column("Jenis")
    
    for kolom, jenis in data.dtypes.items():
        table_types.add_row(str(kolom), str(jenis))
    
    console.print(table_types)

def show_missing(data):
    table = Table(title="Missing Value")
    
    table.add_column("Nama Kolom")
    table.add_column("Jumlah")
    table.add_column("Persen")
        
    missing = data.isnull().sum()
    persen = data.isnull().sum() / len(data) * 100
        
    for kolom, jumlah, p in zip(missing.index, missing.values, persen.values):
        table.add_row(str(kolom), str(jumlah), f"{p:.1f}%")
    
    console = Console()
    console.print(table)
    
def show_stats(data):
    table = Table(title="Statistik Deskriptif")
    
    table.add_column("Stats")
    table.add_column("Usia")
    table.add_column("Gaji")
    
    for jenis, row in data.describe().iterrows():
        table.add_row(str(jenis), *[f"{v:.2f}" for v in row.values])
    
    console = Console()
    console.print(table)
    
if __name__ == "__main__":
    main()