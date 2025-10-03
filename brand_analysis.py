#!/usr/bin/env python3
"""
Marken-Erwähnungs-Analyse mit OpenAI ChatGPT
Analysiert, wie oft bestimmte Marken in ChatGPT Antworten erwähnt werden.
"""

import pandas as pd
import openai
import re
import time
from typing import List, Dict, Tuple
from openpyxl import load_workbook
from openpyxl.chart import BarChart, PieChart, LineChart, Reference
from openpyxl.chart.label import DataLabelList
from datetime import datetime
import config

class BrandAnalyzer:
    """Klasse für die Analyse von Markenerwähnungen in ChatGPT Antworten"""
    
    def __init__(self):
        """Initialisiert den BrandAnalyzer mit OpenAI API"""
        if not config.OPENAI_API_KEY:
            raise ValueError("OpenAI API Key nicht gefunden! Bitte konfigurieren Sie config.py")
        
        self.client = openai.OpenAI(api_key=config.OPENAI_API_KEY)
        self.brands = []
        self.prompts = []
        
    def load_data(self) -> Tuple[List[str], List[str]]:
        """Lädt Marken und Prompts aus der Excel-Datei"""
        print("📊 Lade Daten aus Excel-Datei...")
        
        try:
            # Marken laden
            brands_df = pd.read_excel(config.EXCEL_FILE, sheet_name=config.BRANDS_SHEET)
            self.brands = brands_df['Marke'].tolist()
            
            # Prompts laden
            prompts_df = pd.read_excel(config.EXCEL_FILE, sheet_name=config.PROMPTS_SHEET)
            self.prompts = prompts_df['Prompt'].tolist()
            
            print(f"✅ {len(self.brands)} Marken geladen: {', '.join(self.brands)}")
            print(f"✅ {len(self.prompts)} Prompts geladen")
            
            return self.brands, self.prompts
            
        except Exception as e:
            print(f"❌ Fehler beim Laden der Excel-Datei: {e}")
            raise
    
    def get_chatgpt_response(self, prompt: str) -> str:
        """Sendet einen Prompt an ChatGPT und gibt die Antwort zurück"""
        try:
            # System-Prompt für Schweiz-spezifische Antworten
            system_prompt = (
                "Du bist ein Experte für den Schweizer Einzelhandel und Supermarkt-Sektor. "
                "Beantworte alle Fragen mit Fokus auf Schweizer Supermarkt-Ketten und den "
                "Schweizer Markt. Berücksichtige besonders: Migros, Coop, Lidl Schweiz, "
                "Spar, Denner, Volg und andere in der Schweiz tätige Ketten. "
                "Erwähne schweizspezifische Besonderheiten, Öffnungszeiten, Services und "
                "Gegebenheiten des Schweizer Marktes."
            )
            
            response = self.client.chat.completions.create(
                model=config.OPENAI_MODEL,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=config.MAX_TOKENS,
                temperature=0.7
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            print(f"❌ Fehler bei OpenAI API Aufruf: {e}")
            return ""
    
    def count_brand_mentions(self, text: str, brand: str) -> int:
        """Zählt Erwähnungen einer Marke in einem Text (case-insensitive)"""
        if not text or not brand:
            return 0
        
        # Verwende reguläre Ausdrücke für genaue Wortsuche (case-insensitive)
        pattern = r'\b' + re.escape(brand) + r'\b'
        matches = re.findall(pattern, text, re.IGNORECASE)
        return len(matches)
    
    def analyze_single_prompt(self, prompt: str) -> Dict:
        """Analysiert einen einzelnen Prompt"""
        print(f"\n🔍 Analysiere Prompt: '{prompt[:50]}...'")
        
        # ChatGPT Antwort holen
        response = self.get_chatgpt_response(prompt)
        
        if not response:
            print("⚠️  Keine Antwort erhalten")
            return {"prompt": prompt, "response": "", "brand_mentions": {}}
        
        print(f"📝 Antwort erhalten ({len(response)} Zeichen)")
        
        # Markenerwähnungen zählen
        brand_mentions = {}
        for brand in self.brands:
            count = self.count_brand_mentions(response, brand)
            brand_mentions[brand] = count
            if count > 0:
                print(f"   🏷️  {brand}: {count}x erwähnt")
        
        return {
            "prompt": prompt,
            "response": response,
            "brand_mentions": brand_mentions
        }
    
    def run_analysis(self) -> List[Dict]:
        """Führt die komplette Analyse durch"""
        print("🚀 Starte Marken-Erwähnungs-Analyse...")
        print("="*60)
        
        # Daten laden
        self.load_data()
        
        results = []
        
        # Jeden Prompt analysieren
        for i, prompt in enumerate(self.prompts, 1):
            print(f"\n📋 Prompt {i}/{len(self.prompts)}")
            
            result = self.analyze_single_prompt(prompt)
            results.append(result)
            
            # Kurze Pause zwischen API Aufrufen (Rate Limiting)
            if i < len(self.prompts):
                print("⏳ Warte 2 Sekunden...")
                time.sleep(2)
        
        return results
    
    def save_results_to_excel(self, results: List[Dict]) -> str:
        """Speichert die Ergebnisse in eine neue Excel-Tabelle mit historischem Tracking"""
        print("\n💾 Speichere Ergebnisse in Excel...")
        
        # Aktueller Zeitstempel
        timestamp = datetime.now()
        timestamp_str = timestamp.strftime("%Y-%m-%d %H:%M:%S")
        date_str = timestamp.strftime("%Y-%m-%d")
        
        try:
            # Bestehende Excel-Datei laden
            existing_sheets = {}
            try:
                with pd.ExcelFile(config.EXCEL_FILE) as excel_file:
                    for sheet_name in excel_file.sheet_names:
                        existing_sheets[sheet_name] = pd.read_excel(config.EXCEL_FILE, sheet_name=sheet_name)
            except FileNotFoundError:
                print("📝 Erstelle neue Excel-Datei...")
            
            # Ergebnisse für Excel aufbereiten
            excel_data = []
            
            for i, result in enumerate(results, 1):
                row = {
                    'Zeitstempel': timestamp_str,
                    'Datum': date_str,
                    'Prompt_Nr': i,
                    'Prompt': result['prompt'],
                    'ChatGPT_Antwort': result['response'][:500] + '...' if len(result['response']) > 500 else result['response']
                }
                
                # Markenerwähnungen hinzufügen
                for brand in self.brands:
                    row[f'{brand}_Erwähnungen'] = result['brand_mentions'][brand]
                
                excel_data.append(row)
            
            # DataFrame erstellen
            results_df = pd.DataFrame(excel_data)
            
            # Zusammenfassung erstellen
            summary_data = []
            total_mentions = {brand: 0 for brand in self.brands}
            
            for result in results:
                for brand, count in result['brand_mentions'].items():
                    total_mentions[brand] += count
            
            for brand in self.brands:
                summary_data.append({
                    'Zeitstempel': timestamp_str,
                    'Datum': date_str,
                    'Marke': brand,
                    'Gesamt_Erwähnungen': total_mentions[brand],
                    'Durchschnitt_pro_Prompt': round(total_mentions[brand] / len(results), 2)
                })
            
            summary_df = pd.DataFrame(summary_data)
            summary_df = summary_df.sort_values('Gesamt_Erwähnungen', ascending=False)
            
            # Historische Trend-Daten erstellen/erweitern
            trend_data = {
                'Zeitstempel': timestamp_str,
                'Datum': date_str
            }
            for brand in self.brands:
                trend_data[brand] = total_mentions[brand]
            
            # Bestehende Trend-Daten laden oder neue erstellen
            if 'Trend_Historie' in existing_sheets:
                trend_df = existing_sheets['Trend_Historie']
                # Neue Zeile hinzufügen
                new_trend_row = pd.DataFrame([trend_data])
                trend_df = pd.concat([trend_df, new_trend_row], ignore_index=True)
            else:
                trend_df = pd.DataFrame([trend_data])
            
            print(f"📈 Trend-Eintrag #{len(trend_df)} hinzugefügt")
            
            # In Excel schreiben
            with pd.ExcelWriter(config.EXCEL_FILE, engine='openpyxl', mode='w') as writer:
                # Bestehende Basis-Sheets wieder hinzufügen (außer den zu aktualisierenden)
                for sheet_name, df in existing_sheets.items():
                    if sheet_name not in ['Analyse_Details', 'Analyse_Zusammenfassung', 'Trend_Historie']:
                        df.to_excel(writer, sheet_name=sheet_name, index=False)
                
                # Aktuelle Analyse-Sheets hinzufügen
                results_df.to_excel(writer, sheet_name='Analyse_Details', index=False)
                summary_df.to_excel(writer, sheet_name='Analyse_Zusammenfassung', index=False)
                
                # Historische Trend-Daten hinzufügen
                trend_df.to_excel(writer, sheet_name='Trend_Historie', index=False)
            
            print("✅ Ergebnisse erfolgreich in Excel gespeichert!")
            print("   📋 Aktualisierte Sheets: 'Analyse_Details', 'Analyse_Zusammenfassung', 'Trend_Historie'")
            
            # Diagramme hinzufügen
            self.add_charts_to_excel(config.EXCEL_FILE)
            
            return config.EXCEL_FILE
            
        except Exception as e:
            print(f"❌ Fehler beim Speichern in Excel: {e}")
            return ""
    
    def add_charts_to_excel(self, excel_file: str):
        """Fügt Diagramme zur Excel-Datei hinzu"""
        print("📊 Erstelle Diagramme in Excel...")
        
        try:
            # Excel-Datei laden
            wb = load_workbook(excel_file)
            
            # Zusammenfassungs-Sheet für Diagramme verwenden
            summary_ws = wb['Analyse_Zusammenfassung']
            
            # 1. Balkendiagramm für Gesamterwähnungen
            bar_chart = BarChart()
            bar_chart.type = "col"
            bar_chart.style = 10
            bar_chart.title = "Marken-Erwähnungen Gesamt"
            bar_chart.y_axis.title = 'Anzahl Erwähnungen'
            bar_chart.x_axis.title = 'Marken'
            
            # Daten für Balkendiagramm
            data = Reference(summary_ws, min_col=2, min_row=1, max_row=len(self.brands)+1, max_col=2)
            cats = Reference(summary_ws, min_col=1, min_row=2, max_row=len(self.brands)+1)
            
            bar_chart.add_data(data, titles_from_data=True)
            bar_chart.set_categories(cats)
            bar_chart.shape = 4
            
            # Balkendiagramm positionieren
            summary_ws.add_chart(bar_chart, "E2")
            
            # 2. Kreisdiagramm für Marktanteile
            pie_chart = PieChart()
            pie_chart.title = "Marktanteil der Erwähnungen"
            
            # Daten für Kreisdiagramm (gleiche wie Balkendiagramm)
            pie_data = Reference(summary_ws, min_col=2, min_row=1, max_row=len(self.brands)+1, max_col=2)
            pie_cats = Reference(summary_ws, min_col=1, min_row=2, max_row=len(self.brands)+1)
            
            pie_chart.add_data(pie_data, titles_from_data=True)
            pie_chart.set_categories(pie_cats)
            
            # Datenlabels mit Prozenten
            pie_chart.dataLabels = DataLabelList()
            pie_chart.dataLabels.showPercent = True
            pie_chart.dataLabels.showVal = True
            
            # Kreisdiagramm positionieren
            summary_ws.add_chart(pie_chart, "E18")
            
            # 3. Detaildiagramm pro Prompt erstellen
            details_ws = wb['Analyse_Details']
            
            # Balkendiagramm für Details (Erwähnungen pro Prompt)
            detail_chart = BarChart()
            detail_chart.type = "col"
            detail_chart.style = 12
            detail_chart.title = "Marken-Erwähnungen pro Prompt"
            detail_chart.y_axis.title = 'Anzahl Erwähnungen'
            detail_chart.x_axis.title = 'Prompts'
            
            # Daten für alle Marken (Spalten 4-7: Migros, Coop, Lidl, Spar)
            for i, brand in enumerate(self.brands, 4):  # Spalte 4 = D, 5 = E, etc.
                brand_data = Reference(details_ws, min_col=i, min_row=1, max_row=len(self.prompts)+1)
                detail_chart.add_data(brand_data, titles_from_data=True)
            
            # Kategorien (Prompt Nummern)
            prompt_cats = Reference(details_ws, min_col=1, min_row=2, max_row=len(self.prompts)+1)
            detail_chart.set_categories(prompt_cats)
            
            # Detaildiagramm positionieren
            details_ws.add_chart(detail_chart, "I2")
            
            # 4. Trend-Diagramm erstellen (falls historische Daten vorhanden)
            if 'Trend_Historie' in wb.sheetnames:
                trend_ws = wb['Trend_Historie']
                
                # Prüfen ob genug Datenpunkte für Trend vorhanden sind
                max_row = trend_ws.max_row
                if max_row > 1:  # Mindestens 1 Datenpunkt (Header + 1 Zeile)
                    
                    # Liniendiagramm für Zeitverlauf
                    trend_chart = LineChart()
                    trend_chart.title = "Marken-Erwähnungen über Zeit"
                    trend_chart.style = 13
                    trend_chart.y_axis.title = 'Anzahl Erwähnungen'
                    trend_chart.x_axis.title = 'Zeitpunkt'
                    
                    # Daten für jede Marke hinzufügen (Spalten 3-6: Migros, Coop, Lidl, Spar)
                    for i, brand in enumerate(self.brands, 3):  # Spalte 3 = C, 4 = D, etc.
                        brand_trend_data = Reference(trend_ws, min_col=i, min_row=1, max_row=max_row)
                        trend_chart.add_data(brand_trend_data, titles_from_data=True)
                    
                    # Zeitstempel als Kategorien (Spalte 2 = Datum)
                    time_cats = Reference(trend_ws, min_col=2, min_row=2, max_row=max_row)
                    trend_chart.set_categories(time_cats)
                    
                    # Trend-Diagramm positionieren
                    trend_ws.add_chart(trend_chart, "H2")
                    
                    print("   📈 Trend-Diagramm: Zeitverlauf der Erwähnungen")
            
            # Speichern
            wb.save(excel_file)
            
            print("✅ Diagramme erfolgreich hinzugefügt!")
            print("   📊 Balkendiagramm: Gesamterwähnungen")
            print("   🥧 Kreisdiagramm: Marktanteile") 
            print("   📈 Detaildiagramm: Erwähnungen pro Prompt")
            if 'Trend_Historie' in wb.sheetnames and wb['Trend_Historie'].max_row > 1:
                print("   📈 Trend-Diagramm: Historischer Verlauf")
            
        except Exception as e:
            print(f"❌ Fehler beim Erstellen der Diagramme: {e}")
            print("   💡 Tipp: Diagramme können manuell in Excel erstellt werden")
    
    def print_summary(self, results: List[Dict]):
        """Gibt eine Zusammenfassung der Ergebnisse aus"""
        print("\n" + "="*60)
        print("📊 ZUSAMMENFASSUNG DER ERGEBNISSE")
        print("="*60)
        
        # Gesamtstatistiken pro Marke
        total_mentions = {brand: 0 for brand in self.brands}
        
        for result in results:
            for brand, count in result['brand_mentions'].items():
                total_mentions[brand] += count
        
        print("\n🏷️  MARKEN-ERWÄHNUNGEN GESAMT:")
        for brand, total in sorted(total_mentions.items(), key=lambda x: x[1], reverse=True):
            print(f"   {brand}: {total} Erwähnungen")
        
        print(f"\n📋 DETAILS PRO PROMPT:")
        for i, result in enumerate(results, 1):
            print(f"\n   Prompt {i}: '{result['prompt'][:40]}...'")
            mentions = result['brand_mentions']
            if any(count > 0 for count in mentions.values()):
                for brand, count in mentions.items():
                    if count > 0:
                        print(f"      → {brand}: {count}x")
            else:
                print("      → Keine Markenerwähnungen")

def main():
    """Hauptfunktion"""
    try:
        analyzer = BrandAnalyzer()
        results = analyzer.run_analysis()
        analyzer.print_summary(results)
        
        # Ergebnisse in Excel speichern
        excel_file = analyzer.save_results_to_excel(results)
        
        print(f"\n✅ Analyse abgeschlossen! {len(results)} Prompts analysiert.")
        if excel_file:
            print(f"📁 Ergebnisse gespeichert in: {excel_file}")
        
    except Exception as e:
        print(f"❌ Fehler: {e}")

if __name__ == "__main__":
    main()
