#!/usr/bin/env python3
"""
Script to generate complete config_overview.csv with all 174 locales
"""

import json
import csv
import os
from pathlib import Path

def extract_data_from_json(file_path):
    """Extract data from a JSON file"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        return {
            'locale': data['locale'],
            'language': data['language'],
            'country': data['country'],
            'country_code': data['country_code'],
            'language_code': data['language_code'],
            'script_code': data['script_code'],
            'rtl': data['rtl'],
            'text_direction': data['text_direction'],
            'content_group': data['content_group'],
            'is_group_primary': data['is_group_primary'],
            'linguistic_family': data['linguistic_family'],
            'language_family': data['language_family'],
            'continent': data['continent'],
            'continent_region': data['continent_region'],
            'timezone': data['timezone'],
            'currency': data['currency'],
            'date_format': data['date_format'],
            'time_format': data['time_format'],
            'decimal_separator': data['decimal_separator'],
            'thousands_separator': data['thousands_separator'],
            'keyboard_layout': data['keyboard_layout'],
            'slug_rule': data['slug_rule'],
            'region': data['geo_location']['region'],
            'sub_region': data['geo_location']['sub_region'],
            'iso_code': data['geo_location']['iso_code'],
            'latitude': data['geo_location']['coordinates']['latitude'],
            'longitude': data['geo_location']['coordinates']['longitude']
        }
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return None

def generate_csv():
    """Generate the complete CSV file"""
    dist_dir = Path("data/config/dist")
    csv_path = Path("data/config/guides/config_overview.csv")
    
    # Get all JSON files
    json_files = sorted(list(dist_dir.glob("*.json")))
    
    print(f"Found {len(json_files)} JSON files")
    
    # Define column order (same as template.json structure)
    columns = [
        'locale', 'language', 'country', 'country_code', 'language_code',
        'script_code', 'rtl', 'text_direction', 'content_group', 'is_group_primary',
        'linguistic_family', 'language_family', 'continent', 'continent_region',
        'timezone', 'currency', 'date_format', 'time_format', 'decimal_separator',
        'thousands_separator', 'keyboard_layout', 'slug_rule', 'region',
        'sub_region', 'iso_code', 'latitude', 'longitude'
    ]
    
    # Extract data from all files
    all_data = []
    for file_path in json_files:
        data = extract_data_from_json(file_path)
        if data:
            all_data.append(data)
    
    print(f"Extracted data from {len(all_data)} files")
    
    # Write CSV file
    with open(csv_path, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=columns)
        writer.writeheader()
        
        for data in all_data:
            # Convert boolean values to strings for CSV
            row = {}
            for key, value in data.items():
                if isinstance(value, bool):
                    row[key] = str(value).lower()
                else:
                    row[key] = str(value) if value is not None else ''
            writer.writerow(row)
    
    print(f"Generated CSV with {len(all_data)} locales")
    print(f"CSV saved to: {csv_path}")

if __name__ == "__main__":
    generate_csv()
