import re
import sys
import pandas as pd


def parse_html_file(input_file, output_file="people.csv"):
    """Parse HTML file and extract PersonID, Name, Region data to CSV"""
    
    pattern = r'<strong><a href="individual_record\.php\?PersonID=(\d+)">([^<]+)</a></strong>\s*\(([^)]+)\)'
    
    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    matches = re.findall(pattern, content)
    df = pd.DataFrame(matches, columns=['PersonID', 'Name', 'Region'])
    df.to_csv(output_file, index=False)
    
    print(f"Extracted {len(df)} records to {output_file}")


if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Usage: python parse_people.py <input_file>")
        sys.exit(1)
    
    input_file = sys.argv[1]
    parse_html_file(input_file)