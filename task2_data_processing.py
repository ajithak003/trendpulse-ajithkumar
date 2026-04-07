import pandas as pd

"""This funtion will load the JSON file and print the number of stories loaded."""
def load_and_process_data(file_path):
    # Load the data
    df = pd.read_json(file_path)
    print(f"Loaded {len(df)} stories from {file_path}.")
    return df

"""This function will clean the data by 
removing duplicates, 
handling missing values, 
converting data types, 
and filtering out low-quality stories."""
def clean_data(df):
    # 1. Duplicates — remove any rows with the same post_id
    df = df.drop_duplicates(subset="post_id")
    print(f"After removing duplicates: {len(df)} stories.")

    # 2. Missing values — drop rows where post_id, title, or score is missing
    df = df.dropna(subset=["post_id", "title", "score"])
    print(f"After removing nulls: {len(df)} stories.")

    # 3. Data types — make sure score and num_comments are integers
    df["score"] = df["score"].astype(int)
    df["num_comments"] = df["num_comments"].astype(int)

    # 4. Low quality — remove stories where score is less than 5
    df = df[df["score"] >= 5]
    print(f"After removing low score: {len(df)} stories.")

    # 5. Whitespace — strip extra spaces from the title column
    df["title"] = df["title"].str.strip()
   
    return df

"""This function will save the cleaned DataFrame to a CSV file in the 'data' directory."""
def save_to_csv(df, file_path):
    df.to_csv(file_path, index=False)
    print(f"Saved {len(df)} rows to {file_path}")

"""This function will group the stories by category and print the count of stories in each category."""
def group_by_category(df):
    category_counts = df["category"].value_counts()
    print("Stories per category:")
    print(category_counts)


def main():
    # 1 — Load the JSON File 
    df = load_and_process_data("data/trends_20260403.json")

    # 2 — Clean the Data 
    df = clean_data(df)

    # 3 — Save as CSV
    save_to_csv(df, "data/trends_clean.csv")

    # 4 — Group by Category
    group_by_category(df)


if __name__ == "__main__":
    main()
