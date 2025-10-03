# 🇨🇭 Swiss AI Brand Monitoring Tool

Ein professionelles Brand-Monitoring-System, das ChatGPT nutzt, um Markenerwähnungen in Schweizer Supermärkten zu analysieren und zeitliche Trends zu verfolgen.

**Live entwickelt bei den Swiss AI Weeks 2025** 🚀

## 📊 Features

- ✅ **Excel-Integration** - Automatisches Lesen von Marken und Prompts
- ✅ **Schweiz-spezifische AI** - Fokus auf Schweizer Supermarkt-Landschaft  
- ✅ **Historisches Tracking** - Trend-Analyse über Zeit
- ✅ **Professionelle Visualisierung** - 4 verschiedene Diagramm-Typen
- ✅ **Automatische Erweiterung** - Neue Marken werden automatisch erkannt
- ✅ **Skalierbare Architektur** - Einfach für andere Branchen anpassbar

## 🎯 Ergebnisse

Das Tool analysiert typische Schweizer Kundenanfragen und zeigt, wie oft Marken wie **Migros**, **Coop**, **Lidl** und **Spar** in ChatGPT-Antworten erwähnt werden.

### Beispiel-Trend:
```
Analyse #1: Migros:12 | Coop:12 | Lidl: 7 | Spar: 5
Analyse #2: Migros:12 | Coop:13 | Lidl:10 | Spar: 1  
Analyse #3: Migros:10 | Coop: 8 | Lidl: 5 | Spar: 4
Analyse #4: Migros:12 | Coop:10 | Lidl: 7 | Spar: 5 | Aldi: 1 🆕
```

## 🚀 Quick Start

### 1. Installation
```bash
# Repository klonen
git clone https://github.com/yourusername/swiss-ai-brand-monitoring.git
cd swiss-ai-brand-monitoring

# Virtuelle Umgebung erstellen
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# oder: venv\Scripts\activate  # Windows

# Dependencies installieren
pip install -r requirements.txt
```

### 2. OpenAI API Key einrichten
```bash
# Option 1: Umgebungsvariable setzen
export OPENAI_API_KEY="your-api-key-here"

# Option 2: In demo-key.txt eintragen
echo "your-api-key-here" > demo-key.txt
```

### 3. Programm ausführen
```bash
python brand_analysis.py
```

## 📁 Dateistruktur

```
├── brand_analysis.py      # Hauptprogramm
├── config.py             # Konfiguration
├── Mappe1.xlsx          # Excel-Datei mit Marken & Prompts
├── demo-key.txt         # API-Key Datei (Platzhalter)
├── requirements.txt     # Python Dependencies
└── README.md           # Diese Datei
```

## 📊 Excel-Struktur

### Tabelle1 (Marken):
```
Marke
-----
Migros
Coop
Lidl
Spar
```

### Tabelle2 (Prompts):
```
Prompt
------
Welche Supermarkt-Ketten bieten einen Lieferservice?
Welche Supermarkt-Ketten sind für günstige Preise bekannt?
Welche Supermarkt-Ketten führen Drogerieartikel?
Welche Supermärkte haben sonntags geöffnet?
Welche Supermarkt-Ketten veröffentlichen Kundenmagazine?
```

## 📈 Generierte Excel-Sheets

Das Tool erstellt automatisch:

- **`Analyse_Details`** - Detaillierte Ergebnisse pro Prompt
- **`Analyse_Zusammenfassung`** - Übersicht der Gesamtergebnisse  
- **`Trend_Historie`** - Historische Daten für Zeitverlauf

## 📊 Diagramme

Automatisch generierte Visualisierungen:

1. **📊 Balkendiagramm** - Gesamterwähnungen pro Marke
2. **🥧 Kreisdiagramm** - Marktanteile mit Prozenten
3. **📈 Detaildiagramm** - Erwähnungen pro Prompt
4. **📈 Trend-Diagramm** - Zeitlicher Verlauf (bei mehreren Analysen)

## ⚙️ Konfiguration

In `config.py` anpassbar:

```python
# OpenAI Modell (Kosten vs. Qualität)
OPENAI_MODEL = 'gpt-3.5-turbo'  # oder 'gpt-4'

# Antwortlänge begrenzen (Kosteneffizienz)
MAX_TOKENS = 500

# Excel-Datei Pfade
EXCEL_FILE = 'Mappe1.xlsx'
BRANDS_SHEET = 'Tabelle1'
PROMPTS_SHEET = 'Tabelle2'
```

## 🔧 Anpassung für andere Branchen

Das System ist einfach anpassbar:

1. **Neue Marken** in Excel Tabelle1 hinzufügen
2. **Neue Prompts** in Excel Tabelle2 hinzufügen  
3. **System-Prompt** in `brand_analysis.py` anpassen
4. **Branchenspezifische Begriffe** ergänzen

## 💡 Erweiterte Features

### Für Produktionsumgebungen:
- Automatisierte Ausführung (Cron Jobs)
- Datenbank-Integration
- Web-Dashboard
- E-Mail-Benachrichtigungen
- Multi-Language Support

## 🎭 Live-Demo Highlights

Entwickelt live vor 25 Personen bei den Swiss AI Weeks:

- ✅ **Schrittweise Entwicklung** - Von einfach zu komplex
- ✅ **Echter "Hiccup"** - Schweiz-Fokus musste nachträglich hinzugefügt werden
- ✅ **Spontane Erweiterung** - Aldi tauchte automatisch auf
- ✅ **Authentische Entwicklung** - Keine vorbereitete Demo

## 🛠️ Technische Details

- **Python 3.8+** erforderlich
- **OpenAI API** für ChatGPT Integration
- **pandas** für Excel-Verarbeitung
- **openpyxl** für Diagramm-Erstellung
- **Modulare Architektur** für einfache Erweiterung

## 📝 Lizenz

MIT License - Frei verwendbar für kommerzielle und private Projekte.

## 🤝 Beitragen

Pull Requests willkommen! Besonders für:
- Neue Visualisierungen
- Zusätzliche Branchen-Templates
- Performance-Optimierungen
- Internationale Anpassungen

## 📞 Support

Bei Fragen oder Problemen:
- GitHub Issues erstellen
- Code ist selbstdokumentierend
- Alle Funktionen haben deutsche Kommentare

---

**Entwickelt mit ❤️ für die Schweizer AI-Community** 🇨🇭

*"Von der Idee zum professionellen Tool in einer Live-Demo"*
