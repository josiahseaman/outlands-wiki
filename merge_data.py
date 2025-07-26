import pandas as pd

def merge_people_groups():
    groups_df = pd.read_csv('outputs/groups.csv')
    people_df = pd.read_csv('outputs/people.csv')
    
    merged_df = people_df.merge(
        groups_df[['GroupID', 'Name']], 
        left_on='Region', 
        right_on='Name', 
        how='left'
    )
    
    merged_df = merged_df.drop('Name_y', axis=1)
    merged_df = merged_df.rename(columns={'Name_x': 'Name'})
    
    merged_df = merged_df[['PersonID', 'Name', 'Region', 'GroupID']]
    
    merged_df.to_csv('people.csv', index=False)
    
    print(f"Processed {len(merged_df)} people records")
    print(f"Records with GroupID: {merged_df['GroupID'].notna().sum()}")
    print(f"Records without GroupID: {merged_df['GroupID'].isna().sum()}")
    
    if merged_df['GroupID'].isna().sum() > 0:
        print("\nRegions without matching groups:")
        unmatched = merged_df[merged_df['GroupID'].isna()]['Region'].unique()
        for region in unmatched:
            print(f"  - {region}")

if __name__ == "__main__":
    merge_people_groups()