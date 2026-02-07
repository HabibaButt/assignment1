import pandas as pd
import sys


def load_data(file_path):
    return pd.read_csv(file_path)


def merge_datasets(df_contact, df_other):
    df_merged = pd.merge(
        df_contact,
        df_other,
        left_on='respondent_id',
        right_on='id',
        how='inner'
    )
    return df_merged.drop(columns=['id'])


def clean_dataset(df):
    df_cleaned = df.dropna()
    mask = df_cleaned['job'].str.contains('insurance', case=False, na=False)
    return df_cleaned[~mask]


def main():
    if len(sys.argv) != 4:
        print("Usage: python clean.py <input1> <input2> <output>")
        sys.exit(1)

    input1, input2, output = sys.argv[1], sys.argv[2], sys.argv[3]

    df_contact = load_data(input1)
    df_other = load_data(input2)
    df_merged = merge_datasets(df_contact, df_other)
    df_cleaned = clean_dataset(df_merged)
    df_cleaned.to_csv(output, index=False)


if __name__ == "__main__":
    main()