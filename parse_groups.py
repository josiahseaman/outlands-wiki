import re
import sys
import csv


def parse_html_file(input_file, output_file="groups.csv"):
    """Parse HTML file and extract GroupID, Name, IsActive data to CSV"""
    
    pattern = r'<p><a href="by_group\.php\?GroupID=(\d+)">([^<]+)</a>\s*(\(inactive\))?\s*</p>'
    
    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    matches = re.findall(pattern, content)
    
    data = []
    for match in matches:
        group_id, name, inactive_marker = match
        is_active = inactive_marker == ""
        data.append([int(group_id), name, is_active])
    
    # Sort by GroupID
    data.sort(key=lambda x: x[0])
    
    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['GroupID', 'Name', 'IsActive'])
        writer.writerows(data)
    
    print(f"Extracted {len(data)} records to {output_file}")


if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Usage: python parse_groups.py <input_file>")
        sys.exit(1)
    
    input_file = sys.argv[1]
    parse_html_file(input_file)