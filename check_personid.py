import pandas as pd


def clean_arms_data():
    """Clean arms_index.csv by removing PersonID2 column and fixing formatting"""
    
    # Read the CSV file with error handling for malformed lines
    df = pd.read_csv('outputs/arms_index.csv', on_bad_lines='warn')
    
    # Strip whitespace from column names
    df.columns = df.columns.str.strip()
    
    # Drop the PersonID2 column
    df = df.drop('PersonID2', axis=1)
    
    # Save the modified dataframe back to the same file with proper quoting
    df.to_csv('outputs/arms_index.csv', index=False, quoting=1, quotechar='"')
    
    print("PersonID2 column dropped and file saved successfully")


if __name__ == "__main__":
    clean_arms_data()
