# Heraldry Scraping Instructions for Claude

## Overview
This document provides instructions for Claude to automatically scrape heraldry information from wharrow.outlandsheralds.org and populate wiki template variables.

## Input Requirements
- `people.csv` with columns: PersonID, Name, Region
- Target PersonID to process

## Process Steps

### 1. Parse people.csv

```python
import csv


def get_person_data(person_id):
    with open('outputs/people.csv', 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row['PersonID'] == str(person_id):
                return {
                    'name': row['Name'],
                    'region': row['Region'],
                    'person_id': person_id
                }
    return None
```

### 2. Scrape Individual Record Page
Target URL: `http://wharrow.outlandsheralds.org/individual_record.php?PersonID={PersonID}`

**Extract:**
- Heraldry image URL pattern: `http://wharrow.outlandsheralds.org/images/{Name}-Device-Color-*`
- Device caption text (blazon description)

### 3. Extract Device Caption
Look for the blazon text in the HTML structure:
```html
<div id="content">
<center>...</center>
        <br>
        Per chevron azure and Or, a demi-sun issuant from chief Or and a falcon volant proper        <br>
         registered in 2024-07        <br>
        <br>
 </div>
```

**Pattern:** Text starting with "Per " (or other heraldic terms like "Azure", "Gules", "Or", "Argent", etc.)
**Location:** Plain text directly below the heraldry image, before "registered in" line

### 4. Download Heraldry Image
- Find image URL starting with `http://wharrow.outlandsheralds.org/images/{Name}-Device-Color-`
- Download and save to `img/{Name}-Device.png`
- Handle name formatting (replace spaces with appropriate characters)

### 5. Populate pages.csv
Create/update `pages.csv` with columns:
- PersonID
- Name  
- Region
- DeviceImagePath (if image exists: `img/{Name}-Device.png`, else: empty)
- DeviceCaption (blazon text)
- DeviceImageURL (original wharrow URL)

## Error Handling
- Handle missing heraldry (some people may not have registered devices)
- Handle network errors gracefully
- Log failed downloads or missing data
- Skip entries where PersonID doesn't exist in people.csv

## Output Files
- `img/{Name}-Device.png` - Downloaded heraldry images
- `pages.csv` - Consolidated data for wiki page generation
- Error log for troubleshooting

## Example Usage
```python
person_id = 11866
person_data = get_person_data(person_id)
if person_data:
    scrape_heraldry(person_data)
    update_pages_csv(person_data)
```

## Notes
- Image filenames may include additional suffixes (dates, numbers)
- Some individuals may have multiple devices (badge vs. device)
- Handle special characters in names for file paths
- Respect website's robots.txt and rate limiting

# Persona Categories: Time and Location
e.g. "9th Century Frank"  
These could be scraped from https://heraldry.sca.org/loar/ but I prefer to wait and see if there's
a database of entries.

Pulling a list of examples from East Kingdom Categories would allow us to guess at language from pieces of words:
https://wiki.eastkingdom.org/wiki/Template_talk:Populace


# The Plan
**Phase 1:**
- Read in 10 people from `outputs/sample_people.csv`
- For each person, create a copy of inputs/minimal_template.txt whose filename is {NAME} and fill in variables:
  - NAME
  - PERSON_ID = PersonID
  - HERALDRY_IMAGE_URL = DeviceImageURL
  - HERALDRY_ALT_TEXT = ""
  - AWARDS = ""

**Phase 2:**
- Parse inputs/long_form_awards.html
- Filter to Peerages
- Populate Peerages in AWARDS variables, regenerate pages
- Regalis makes peerage wiki template with images from East Kingdom

# Push to Github

  1. Add the remote:
  git remote add origin https://github.com/josiahseaman/outlands-wiki.git
  2. Push to create the repo:
  git push -u origin main

  If you get authentication errors, you may need to:
  - Use gh auth login (if you have GitHub CLI)
  - Or use SSH: git remote set-url origin git@github.com:josiahseaman/outlands-wiki.git
  - Or use a personal access token in the URL