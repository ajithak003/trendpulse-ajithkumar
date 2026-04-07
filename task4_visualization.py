import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px


"""This function will load the analyzed CSV file and print the number of stories loaded."""
def load_data(file_path):
    df = pd.read_csv(file_path)
    print(f"Loaded {len(df)} stories from {file_path}.")
    return df

"""This function will create a bar chart of the top 10 stories by score.
this function takes help from AI"""
def ensure_output_dir(path="outputs"):
    os.makedirs(path, exist_ok=True)
    print(f"Output directory ready: {path}")

"""This function will create a bar chart of the top 10 stories by score.
this function takes help from AI for the taking top 10 stories and creating a horizontal bar chart.
and making 50 character limit for the title and saving the chart as a PNG file."""
def plot_top10_stories_by_score(df):
    top10 = df.nlargest(10, "score").copy()
    top10["short_title"] = top10["title"].apply(
        lambda t: t if len(t) <= 50 else t[:47] + "..."
    )
    top10 = top10.sort_values("score", ascending=True)

    plt.figure(figsize=(12, 7))
    plt.barh(top10["short_title"], top10["score"])

    plt.title("Top 10 Stories by Score")
    plt.xlabel("Score")
    plt.ylabel("Story Title")

    plt.tight_layout()
    plt.savefig("outputs/chart1_top_stories.png")
    plt.show()
    print("Saved chart: outputs/chart1_top_stories.png")


"""This function will create a bar chart showing the count of stories in each category."""
def plot_category_counts(df):
    plt.figure(figsize=(10, 6))
    category_counts = df["category"].value_counts()
    sns.barplot(x=category_counts.index, y=category_counts.values)

    plt.title("Stories Per Category")
    plt.xlabel("Category")
    plt.ylabel("Number of Stories")

    plt.tight_layout()
    plt.savefig("outputs/chart2_categories.png")
    plt.show()
    print("Saved chart: outputs/chart2_categories.png")


"""This function will create a scatter plot showing the relationship between score and number of comments, colored by category."""
def plot_score_vs_comments(df):
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=df, x="score", y="num_comments", hue="category")

    plt.title("Comments vs Score")
    plt.xlabel("Score")
    plt.ylabel("Number of Comments")

    # Add legend
    plt.legend(title="Category", loc="best")

    plt.tight_layout()
    plt.savefig("outputs/chart3_scatter.png")
    plt.show()
    print("Saved chart: outputs/chart3_scatter.png")


"""This function will create a dashboard with multiple charts in a single figure."""
def create_dashboard(df):
    fig, axes = plt.subplots(2, 2, figsize=(16, 10))
    ax1, ax2 = axes[0]
    ax3, ax4 = axes[1]

    # Chart 1: Top 10 stories by score (horizontal bar)
    top10 = df.nlargest(10, "score").copy()
    top10["short_title"] = top10["title"].apply(
        lambda t: t if len(t) <= 50 else t[:47] + "..."
    )
    top10 = top10.sort_values("score", ascending=True)
    ax1.barh(top10["short_title"], top10["score"])
    ax1.set_title("Top 10 Stories by Score")
    ax1.set_xlabel("Score")
    ax1.set_ylabel("Story Title")

    # Chart 2: Category counts
    category_counts = df["category"].value_counts()
    sns.barplot(x=category_counts.index, y=category_counts.values, ax=ax2)
    ax2.set_title("Stories Per Category")
    ax2.set_xlabel("Category")
    ax2.set_ylabel("Number of Stories")
    ax2.tick_params(axis="x", rotation=20)

    # Chart 3: Score vs comments scatter
    sns.scatterplot(data=df, x="score", y="num_comments", hue="category", ax=ax3)
    ax3.set_title("Comments vs Score")
    ax3.set_xlabel("Score")
    ax3.set_ylabel("Number of Comments")
    ax3.legend(title="Category", loc="best")

    # Empty 4th subplot
    ax4.axis("off")

    fig.suptitle("TrendPulse Dashboard", fontsize=16)
    plt.tight_layout(rect=[0, 0, 1, 0.96])
    plt.savefig("outputs/dashboard.png")
    plt.show()
    print("Saved dashboard: outputs/dashboard.png")

def main():
    df = load_data("data/trends_analysed.csv")
    ensure_output_dir("outputs")

    plot_top10_stories_by_score(df)
    plot_category_counts(df)
    plot_score_vs_comments(df)
    create_dashboard(df)

if __name__ == "__main__":
    main()
