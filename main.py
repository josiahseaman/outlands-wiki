import re
import csv
import os
from pathlib import Path


def parse_html_files(data_dir="data", output_file="db.csv"):
    """Parse HTML files and extract PersonID, Name, Region data to CSV"""
    
    pattern = r'<strong><a href="individual_record\.php\?PersonID=(\d+)">([^<]+)</a></strong>\s*\(([^)]+)\)'
    
    records = []
    
    data_path = Path(data_dir)
    if not data_path.exists():
        print(f"Data directory '{data_dir}' not found")
        return
    
    for html_file in data_path.glob("order_of_precedence.html.html"):
        print(f"Processing {html_file}")
        
        with open(html_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        matches = re.findall(pattern, content)
        
        for person_id, name, region in matches:
            records.append({
                'PersonID': person_id,
                'Name': name,
                'Region': region
            })
    
    # records.sort(key=lambda x: int(x['PersonID']))
    
    with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['PersonID', 'Name', 'Region']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        for record in records:
            writer.writerow(record)
    
    print(f"Extracted {len(records)} records to {output_file}")


if __name__ == '__main__':
    parse_html_files()
