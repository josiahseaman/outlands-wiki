import re
import sys
import csv


def clean_award_name(award_name, kingdoms):
    """Remove duplicate kingdom names from award strings"""
    # Remove trailing parentheses with kingdom names
    award_name = re.sub(r'\s*--\s*\([^)]+\)$', '', award_name)
    
    # Remove duplicate kingdom references like "Ansteorra, Ansteorra"
    for kingdom in kingdoms:
        kingdom_escaped = re.escape(kingdom)
        # Pattern for "Kingdom -- Kingdom" or "Kingdom, Kingdom"
        duplicate_pattern = rf'{kingdom_escaped}[,\s]*--\s*{kingdom_escaped}'
        award_name = re.sub(duplicate_pattern, kingdom, award_name)
    
    return award_name.strip()


def parse_html_file(input_file, output_file="awards.csv"):
    """Parse HTML file and extract PersonID, Award, Date data to CSV"""
    
    # Load kingdoms for duplicate removal
    kingdoms = []
    try:
        with open('outputs/kingdoms.csv', 'r', encoding='utf-8') as f:
            kingdoms = [line.strip() for line in f.readlines()]
    except FileNotFoundError:
        print("Warning: kingdoms.csv not found, duplicate removal may be limited")
    
    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Remove backslashes next to single quotes as per instructions
    content = content.replace("\\'", "'")
    
    # Pattern to extract PersonID from href links at start of each record
    person_pattern = r'<a href="(\d+)">[^<]+</a>'
    
    # Pattern to extract award table rows
    award_pattern = r'<tr><td>([^<]+)</td><td align="right">(\d{4}-\d{2}-\d{2})</td></tr>'
    
    data = []
    
    # Split content by <hr/> tags to separate individual records
    records = content.split('<hr/>')
    
    for record in records:
        # Skip records that start with <hr/><strong><a (these are headers/separators)
        if record.strip().startswith('<strong><a'):
            continue
            
        # Extract PersonID from the record
        person_match = re.search(person_pattern, record)
        if not person_match:
            continue
            
        person_id = person_match.group(1)
        
        # Extract all awards from this person's record
        award_matches = re.findall(award_pattern, record)
        
        for award_match in award_matches:
            award_name, date = award_match
            # Clean up the award name
            cleaned_award = clean_award_name(award_name, kingdoms)
            data.append([int(person_id), cleaned_award, date])
    
    # Sort by PersonID
    data.sort(key=lambda x: x[0])
    
    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['PersonID', 'Award', 'Date'])
        writer.writerows(data)
    
    print(f"Extracted {len(data)} award records to {output_file}")


if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Usage: python awards.py <input_file>")
        sys.exit(1)
    
    input_file = sys.argv[1]
    parse_html_file(input_file)