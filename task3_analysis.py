import pandas as pd
import numpy as np


"""This function will load the cleaned CSV file,
   print basic information about the dataset,
   and return the DataFrame.
"""
def load_data_and_analyze(file_path):
    # Load the data
    df = pd.read_csv(file_path)
    print(f"Loaded {len(df)} stories from {file_path}.")

    print("First 5 rows:")
    print(df.head())

    # shape of data frame
    print(f"Data frame shape: {df.shape}")

    # average score and average number of comments
    avg_score = df["score"].mean()
    avg_comments = df["num_comments"].mean()
    print(f"Average score: {avg_score:.2f}")
    print(f"Average number of comments: {avg_comments:.2f}")

    return df
    
"""This function will perform basic analysis using NumPy to
   calculate statistics like mean, median, standard deviation, 
   and identify the most common category and the story with the
   most comments."""
def basic_analysis_with_numpy(df):

    print("--- NumPy Stats ---")
    # 1. What is the mean, median, and standard deviation of score?
    mean_score = np.mean(df["score"])
    median_score = np.median(df["score"])
    std_score = np.std(df["score"])
    print(f"Mean score: {mean_score:.2f}")
    print(f"Median score: {median_score:.2f}")
    print(f"Standard deviation of score: {std_score:.2f}")
    
    # 2. What is the highest score and lowest score?
    max_score = np.max(df["score"])
    min_score = np.min(df["score"])
    print(f"Max score: {max_score}")
    print(f"Min score: {min_score}")

    # 3. Which category has the most stories?
    category_counts = df["category"].value_counts()
    most_common_category = category_counts.idxmax()
    print(f"Most stories in: {most_common_category} ({category_counts[most_common_category]} stories)")

    # 4. Which story has the most comments? Print its title and comment count.
    most_commented_story = df.loc[df["num_comments"].idxmax()]
    print(f"Most commented story:  '{most_commented_story['title']}' with - {most_commented_story['num_comments']} comments")

"""This function will add a new column 'engagement' which is defined as 
   num_comments divided by (score + 1) to avoid division by zero."""
def add_new_column(df):
    # engagement = num_comments / (score + 1)
    df["engagement"] = df["num_comments"] / (df["score"] + 1)

    # is_popular = True if score > average score, else False
    avg_score = df["score"].mean()
    df["is_popular"] = df["score"] > avg_score

    print("Added columns: engagement, is_popular")
    print(df[["title", "score", "num_comments", "engagement", "is_popular"]].head())
    return df

"""This function will save the analyzed DataFrame to a CSV file in the 'data' directory."""
def save_to_csv(df, file_path):
    df.to_csv(file_path, index=False)
    print(f"Saved {len(df)} rows to {file_path}")

def main():
    df = load_data_and_analyze("data/trends_clean.csv")
    basic_analysis_with_numpy(df)
    df = add_new_column(df)
    save_to_csv(df, "data/trends_analysed.csv")


if __name__ == "__main__":
    main()