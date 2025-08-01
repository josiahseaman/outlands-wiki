import pandas as pd


def standardize_peerage(peerage_text):
    """Standardize peerage names by taking first word and mapping to simplified tags"""
    peerage_map = {
        'Duke': 'Royalty',
        'Duchess': 'Royalty', 
        'Count': 'Royalty',
        'Countess': 'Royalty',
        'KSCA': 'Knight',
        'Pelican': 'Pelican',  # strips out excess e.g. ' -- Outlands'
        'Laurel': 'Laurel',
        'Mark': 'Mark',
        'Defense': 'Defense'
    }
    
    first_word = peerage_text.split()[0] if peerage_text else ''
    return peerage_map.get(first_word, first_word)


def merge_data():
    """Merge arms_index.csv, people.csv, and peerages.csv on PersonID"""
    
    arms_df = pd.read_csv('outputs/arms_index.csv')
    people_df = pd.read_csv('outputs/people.csv')
    peerages_df = pd.read_csv('outputs/peerages.csv')
    
    arms_df['DeviceImageURL'] = arms_df['DeviceImageURL'].str.strip(' "')
    
    # Standardize peerages and group by PersonID with deduplication
    peerages_df['StandardizedAward'] = peerages_df['Award'].apply(standardize_peerage)
    peerages_grouped = peerages_df.groupby('PersonID')['StandardizedAward'].apply(lambda x: ';'.join(list(dict.fromkeys(x)))).reset_index()
    peerages_grouped.columns = ['PersonID', 'Peerages']
    
    # First merge people with arms
    merged_df = people_df.merge(
        arms_df[['PersonID', 'DeviceImageURL']], 
        on='PersonID', 
        how='left'
    )
    
    # Then merge with peerages
    merged_df = merged_df.merge(
        peerages_grouped,
        on='PersonID',
        how='left'
    )
    
    # Fill empty peerages with empty string
    merged_df['Peerages'] = merged_df['Peerages'].fillna('')
    
    merged_df.to_csv('outputs/all_people.csv', index=False, quoting=2)
    
    print(f"Merged {len(merged_df)} people records with arms and peerages data to outputs/all_people.csv")
    print(f"People with arms: {merged_df['DeviceImageURL'].notna().sum()}")
    print(f"People without arms: {merged_df['DeviceImageURL'].isna().sum()}")
    print(f"People with peerages: {(merged_df['Peerages'] != '').sum()}")
    print(f"People without peerages: {(merged_df['Peerages'] == '').sum()}")


if __name__ == '__main__':
    merge_data()