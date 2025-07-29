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
        # Pattern for "Kingdom, Kingdom" and "Kingdom -- Kingdom"
        duplicate_pattern1 = rf'{kingdom_escaped},\s*{kingdom_escaped}'
        duplicate_pattern2 = rf'{kingdom_escaped}\s*--\s*{kingdom_escaped}'
        award_name = re.sub(duplicate_pattern1, kingdom, award_name)
        award_name = re.sub(duplicate_pattern2, kingdom, award_name)
    
    # Remove square brackets and strip whitespace
    award_name = re.sub(r'\[\]', '', award_name)
    
    return award_name.strip()


def parse_html_file(input_file, output_file="outputs/awards.csv"):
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
        # Skip empty records
        if not record.strip():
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

    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['PersonID', 'Award', 'Date'])
        writer.writerows(data)
    
    print(f"Extracted {len(data)} award records to {output_file}")


def filter_peerages(input_file="outputs/awards.csv", output_file="outputs/peerages.csv"):
    """Filter awards CSV to only include SCA peerages and output to separate file"""
    
    # Load peerage patterns from peerages.txt
    peerage_patterns = []
    try:
        with open('inputs/peerages.txt', 'r', encoding='utf-8') as f:
            peerage_patterns = [line.strip().lower() for line in f.readlines() if line.strip()]
    except FileNotFoundError:
        print("Error: peerages.txt not found")
        return
    
    # Read awards CSV and filter for peerages
    peerage_data = []
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            header = next(reader)  # Skip header
            
            for row in reader:
                if len(row) >= 3:
                    person_id, award, date = row[0], row[1], row[2]
                    award_lower = award.lower()
                    
                    # Check if award matches any peerage pattern
                    for pattern in peerage_patterns:
                        # Use word boundaries for more precise matching
                        if pattern == "count" or pattern == "countess":
                            # Match only when Count/Countess appears as whole word
                            import re
                            if re.search(r'\b' + re.escape(pattern.lower()) + r'\b', award_lower):
                                peerage_data.append([person_id, award, date])
                                break
                        elif pattern in award_lower:
                            peerage_data.append([person_id, award, date])
                            break
    
    except FileNotFoundError:
        print(f"Error: {input_file} not found")
        return
    
    # Write filtered data to output file
    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['PersonID', 'Award', 'Date'])
        writer.writerows(peerage_data)
    
    print(f"Filtered {len(peerage_data)} peerage records to {output_file}")
    return peerage_data


if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Usage: python awards.py <input_file>")
        sys.exit(1)
    
    input_file = sys.argv[1]
    # parse_html_file(input_file)
    filter_peerages()