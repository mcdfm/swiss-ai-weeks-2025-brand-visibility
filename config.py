#!/usr/bin/env python3
"""
Konfigurationsdatei für das Marken-Analyse Programm
"""

import os

# OpenAI API Konfiguration
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')

# Wenn kein API Key in Umgebungsvariable, versuche aus demo-key.txt zu lesen
if not OPENAI_API_KEY:
    try:
        with open('demo-key.txt', 'r') as f:
            OPENAI_API_KEY = f.read().strip()
    except FileNotFoundError:
        print("WARNUNG: Kein OpenAI API Key gefunden!")
        print("Bitte setzen Sie OPENAI_API_KEY als Umgebungsvariable oder")
        print("speichern Sie den Key in der Datei 'demo-key.txt'")

# Excel Datei Konfiguration
EXCEL_FILE = 'Mappe1.xlsx'
BRANDS_SHEET = 'Tabelle1'
PROMPTS_SHEET = 'Tabelle2'

# OpenAI Modell Konfiguration
OPENAI_MODEL = 'gpt-3.5-turbo'  # Kostengünstiger als gpt-4
MAX_TOKENS = 500  # Begrenzt die Antwortlänge für Kosteneffizienz
