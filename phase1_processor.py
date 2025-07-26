import pandas as pd
import os

def create_person_files():
    """Read first 10 people from sample_people.csv and create files from minimal_template.txt"""
    
    # Ensure output directory exists
    output_dir = 'outputs/personas'
    os.makedirs(output_dir, exist_ok=True)
    
    # Read the template
    with open('inputs/minimal_template.txt', 'r', encoding='utf-8') as f:
        template = f.read()
    
    # Read the CSV file using pandas and take first 10 people
    df = pd.read_csv('outputs/sample_people.csv')
    df = df.head(20)
    
    # Process each person
    for _, row in df.iterrows():
        name = row['Name']
        person_id = row['PersonID']
        region = row['Region']
        device_url = row['DeviceImageURL']
        
        # Handle empty/NaN DeviceImageURL
        if pd.isna(device_url) or device_url == '':
            device_content = ''
        else:
            device_filename = os.path.basename(device_url)
            device_content = f'[[File:{device_filename}|200px]]'
        
        # Replace variables in template
        content = template.replace('{NAME}', name)
        content = content.replace('{PERSON_ID}', str(person_id))
        content = content.replace('{REGION}', region)
        content = content.replace('{HERALDRY_IMAGE_URL}', device_content)
        content = content.replace('{HERALDRY_ALT_TEXT}', '')
        content = content.replace('{AWARDS}', '')
        
        # Create filename from name in output directory
        filename = os.path.join(output_dir, f"{name}.txt")
        
        # Write the file (will overwrite if exists)
        with open(filename, 'w', encoding='utf-8') as out_f:
            out_f.write(content)
        
        print(f"Created: {filename}")
    
    print(f"Processed {len(df)} people files")

if __name__ == "__main__":
    create_person_files()