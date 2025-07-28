import pandas as pd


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