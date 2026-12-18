import pandas as pd

def clean_excel(input_file, output_file):
    df = pd.read_excel(input_file)
    # strip spaces from text columns first, so " Ali" and "Ali" match
    for col in df.columns:
        if df[col].dtype == "object" or str(df[col].dtype) == "str":
            df[col] = df[col].apply(lambda x: x.strip() if isinstance(x, str) else x)
    # remove fully empty rows, then duplicates
    df = df.dropna(how="all")
    df = df.drop_duplicates()
    df.to_excel(output_file, index=False)
    print(f"Done: {len(df)} rows saved to {output_file}")

if __name__ == "__main__":
    clean_excel("input.xlsx", "cleaned.xlsx")
