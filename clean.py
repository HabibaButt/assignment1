"""
Assignment 1: Data Cleaning Pipeline
Following class best practices with modular functions
"""

import pandas as pd
import sys


def load_data(file_path):
    """Load CSV file."""
    return pd.read_csv(file_path)


def merge_datasets(df_contact, df_other):
    """Merge two datasets on respondent ID."""
    df_merged = pd.merge(
        df_contact,
        df_other,
        left_on='respondent_id',
        right_on='id',
        how='inner'
    )
    return df_merged.drop(columns=['id'])


def clean_dataset(df):
    """Apply all cleaning steps."""
    # Drop missing values
    df_cleaned = df.dropna()

    # Remove insurance-related jobs (case-insensitive)
    mask = df_cleaned['job'].str.contains('insurance', case=False, na=False)
    return df_cleaned[~mask]


def main():
    """Main execution function."""
    # Check command line arguments
    if len(sys.argv) != 4:
        print("Usage: python clean.py <input1> <input2> <output>")
        print("Example: python clean.py respondent_contact.csv respondent_other.csv cleaned.csv")
        sys.exit(1)

    input1, input2, output = sys.argv[1], sys.argv[2], sys.argv[3]

    # =============================================================================
    # TASK 2: DATA CLEANING SCRIPT
    # =============================================================================
    print("=" * 60)
    print("TASK 2: Data Cleaning Script")
    print("=" * 60)

    print(f"Input file 1: {input1}")
    print(f"Input file 2: {input2}")
    print(f"Output file: {output}")

    # Load data
    df_contact = load_data(input1)
    df_other = load_data(input2)

    print(f"\nLoaded data shapes:")
    print(f"  respondent_contact.csv: {df_contact.shape}")
    print(f"  respondent_other.csv: {df_other.shape}")

    # Merge datasets
    df_merged = merge_datasets(df_contact, df_other)
    print(f"\nAfter merge: {df_merged.shape}")

    # Clean data
    df_cleaned = clean_dataset(df_merged)
    print(f"After cleaning: {df_cleaned.shape}")

    # Save output
    df_cleaned.to_csv(output, index=False)
    print(f"\nSaved cleaned data to: {output}")

    # =============================================================================
    # TASK 3: OUTPUT INFORMATION
    # =============================================================================
    print("\n" + "=" * 60)
    print("TASK 3: Output Information")
    print("=" * 60)

    print(f"Output file: {output}")
    print(f"Shape: {df_cleaned.shape[0]} rows, {df_cleaned.shape[1]} columns")

    # =============================================================================
    # TASK 4: VALIDATION
    # =============================================================================
    print("\n" + "=" * 60)
    print("TASK 4: Execution Complete")
    print("=" * 60)

    expected_rows, expected_cols = 172, 7
    actual_rows, actual_cols = df_cleaned.shape

    if actual_rows == expected_rows and actual_cols == expected_cols:
        print(f"✓ SUCCESS: Output has correct dimensions")
        print(f"  Expected: ({expected_rows}, {expected_cols})")
        print(f"  Actual: ({actual_rows}, {actual_cols})")
    else:
        print(f"✗ ERROR: Output dimensions are incorrect")
        print(f"  Expected: ({expected_rows}, {expected_cols})")
        print(f"  Actual: ({actual_rows}, {actual_cols})")


if __name__ == "__main__":
    main()