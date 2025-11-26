#!/usr/bin/env python3
"""
projeto_rpa_rickmorty.py
Projeto Final - RPA (Rick and Morty API)
Autor: Netto
"""

import requests
import sqlite3
import datetime
import argparse
from typing import Dict, Any

DB_NAME = "projeto_rpa_rickmorty.db"
TABLE_NAME = "characters"

API_BASE = "https://rickandmortyapi.com/api/character"


def create_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute(f"""
        CREATE TABLE IF NOT EXISTS {TABLE_NAME} (
            id INTEGER PRIMARY KEY,
            name TEXT,
            status TEXT,
            species TEXT,
            gender TEXT,
            origin TEXT,
            location TEXT
        )
    """)
    conn.commit()
    conn.close()


def fetch_character(char_id: int) -> Dict[str, Any]:
    resp = requests.get(f"{API_BASE}/{char_id}")
    resp.raise_for_status()
    return resp.json()


def save_character(data: Dict[str, Any]):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute(f"""
        INSERT OR REPLACE INTO {TABLE_NAME}
        (id, name, status, species, gender, origin, location)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        data["id"],
        data["name"],
        data["status"],
        data["species"],
        data["gender"],
        data["origin"]["name"],
        data["location"]["name"]
    ))
    conn.commit()
    conn.close()


def history():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute(f"SELECT * FROM {TABLE_NAME} LIMIT 20")
    rows = c.fetchall()
    for r in rows:
        print(r)
    conn.close()


def main():
    parser = argparse.ArgumentParser(description="Rick and Morty RPA Project")
    parser.add_argument("--init-db", action="store_true")
    parser.add_argument("--char", type=int, help="Fetch character by ID")
    parser.add_argument("--history", action="store_true")

    args = parser.parse_args()

    if args.init_db:
        create_db()
        print("Banco criado.")
        return

    if args.char:
        data = fetch_character(args.char)
        save_character(data)
        print(f"Personagem salvo: {data['name']}")
        return

    if args.history:
        history()
        return

    parser.print_help()


if __name__ == "__main__":
    main()
