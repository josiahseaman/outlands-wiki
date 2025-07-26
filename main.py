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


def merge_data():
    """Merge arms_index.csv and people.csv on PersonID, adding DeviceImageURL to people data"""
    
    arms_df = pd.read_csv('outputs/arms_index.csv')
    people_df = pd.read_csv('outputs/people.csv')
    
    arms_df['DeviceImageURL'] = arms_df['DeviceImageURL'].str.strip(' "')
    
    merged_df = people_df.merge(
        arms_df[['PersonID', 'DeviceImageURL']], 
        on='PersonID', 
        how='left'
    )
    
    merged_df.to_csv('outputs/all_people.csv', index=False, quoting=2)
    
    print(f"Merged {len(merged_df)} people records with arms data to outputs/all_people.csv")
    print(f"People with arms: {merged_df['DeviceImageURL'].notna().sum()}")
    print(f"People without arms: {merged_df['DeviceImageURL'].isna().sum()}")


if __name__ == '__main__':
    merge_data()

    # if len(sys.argv) != 2:
    #     print("Usage: python main.py <input_file>")
    #     sys.exit(1)
    #
    # input_file = sys.argv[1]
    # parse_html_file(input_file)
