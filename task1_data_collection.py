import datetime as dt
import json
import os
import time

import requests


TOP_STORY_ID_URL = "https://hacker-news.firebaseio.com/v0/topstories.json"
ITEM_URL_TEMPLATE = "https://hacker-news.firebaseio.com/v0/item/{story_id}.json"
PER_CATEGORY_LIMIT = 25

CATEGORY_KEYWORDS = {
    "worldnews": [
        "war",
        "government",
        "country",
        "president",
        "election",
        "climate",
        "attack",
        "global",
    ],
    "sports": [
        "nfl",
        "nba",
        "fifa",
        "sport",
        "game",
        "team",
        "player",
        "league",
        "championship",
    ],
    "science": [
        "research",
        "study",
        "space",
        "physics",
        "biology",
        "discovery",
        "nasa",
        "genome",
    ],
    "entertainment": [
        "movie",
        "film",
        "music",
        "netflix",
        "book",
        "show",
        "award",
        "streaming",
    ],
    "technology": [
        "ai",
        "software",
        "tech",
        "code",
        "computer",
        "data",
        "cloud",
        "api",
        "gpu",
        "llm",
    ],
}

"""fetch top story IDs, then fetch each story's details, categorize them based on title keywords, and save categorized stories to a JSON file.
Here getting help from AI for exception handling and retry logic to make the data collection more robust."""
def get_story_ids_for_feed(feed_name, feed_url):
    try:
        response = requests.get(feed_url, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as exc:
        print(f"Failed to fetch '{feed_name}' story IDs: {exc}")
        return []

"""fetch story details by ID with retry logic and exception handling to ensure 
robustness against transient network issues or API errors."""
def get_top_story_ids():
    try:
        response = requests.get(TOP_STORY_ID_URL, timeout=10)
        response.raise_for_status()
        story_ids = response.json()
        print(f"Fetched {len(story_ids)} top story IDs.")
        return story_ids
    except requests.RequestException as exc:
        print(f"Failed to fetch top story IDs: {exc}")
        return []
    except ValueError as exc:
        print(f"Failed to parse top story IDs response: {exc}")
        return []

"""fetch story details by ID with retry logic and exception handling to ensure 
robustness against transient network issues or API errors."""
def get_story_data(story_id):
    url = ITEM_URL_TEMPLATE.format(story_id=story_id)
    for attempt in range(2):
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            print(f"Fetched data for story {story_id}, response {response.status_code}.")
            return response.json()
        except requests.RequestException as exc:
            if attempt == 1:
                print(f"Failed to fetch story {story_id}: {exc}")
                return None
            time.sleep(1)

"""Helper functions for loading data and creating visualizations"""
def find_category(title):
    if not title:
        return None

    title_lower = title.lower()
    for category, keywords in CATEGORY_KEYWORDS.items():
        if any(keyword in title_lower for keyword in keywords):
            return category
    return None

"""load the collected stories from the JSON file, convert them into a DataFrame, and print the number of stories loaded."""
def collect_categorized_stories(top_story_ids):
    stories_by_category = {category: [] for category in CATEGORY_KEYWORDS}
    story_records_by_id = {}
    used_story_ids = set()
    collected_at = dt.datetime.now().isoformat(timespec="seconds")

    for story_id in top_story_ids:
        story_data = get_story_data(story_id)
        if not story_data:
            continue

        if story_data.get("type") != "story":
            continue

        title = story_data.get("title", "")
        if not title:
            continue

        story_records_by_id[story_id] = {
            "post_id": story_data.get("id"),
            "title": title,
            "score": story_data.get("score", 0),
            "num_comments": story_data.get("descendants", 0),
            "author": story_data.get("by", ""),
            "collected_at": collected_at,
        }

    # First pass: strict keyword-based category assignment.
    for story_id in top_story_ids:
        record = story_records_by_id.get(story_id)
        if not record:
            continue

        assigned_category = find_category(record["title"])
        if not assigned_category:
            continue

        if len(stories_by_category[assigned_category]) >= PER_CATEGORY_LIMIT:
            continue

        if story_id in used_story_ids:
            continue

        stories_by_category[assigned_category].append(
            {
                **record,
                "category": assigned_category,
            }
        )
        used_story_ids.add(story_id)

    # Second pass: backfill with remaining stories so every category reaches the limit.
    remaining_story_ids = [
        story_id for story_id in top_story_ids if story_id in story_records_by_id and story_id not in used_story_ids
    ]
    remaining_story_ids.sort(
        key=lambda story_id: story_records_by_id[story_id]["score"],
        reverse=True,
    )

    for category in CATEGORY_KEYWORDS:
        needed = PER_CATEGORY_LIMIT - len(stories_by_category[category])
        if needed <= 0:
            continue

        for story_id in list(remaining_story_ids):
            if needed <= 0:
                break

            record = story_records_by_id.get(story_id)
            if not record:
                continue

            stories_by_category[category].append(
                {
                    **record,
                    "category": category,
                }
            )
            used_story_ids.add(story_id)
            remaining_story_ids.remove(story_id)
            needed -= 1

        print(f"Collected {len(stories_by_category[category])} stories for '{category}'.")

    all_records = []
    for category in CATEGORY_KEYWORDS:
        all_records.extend(stories_by_category[category])
    return all_records

"""save categorized stories to a JSON file in the 'data' directory with a timestamped filename."""
def save_to_json(records):
    os.makedirs("data", exist_ok=True)
    date_str = dt.datetime.now().strftime("%Y%m%d")
    output_path = f"data/trends_{date_str}.json"

    with open(output_path, "w", encoding="utf-8") as jsonfile:
        json.dump(records, jsonfile, indent=2, ensure_ascii=False)

    print(f"Collected {len(records)} stories. Saved to {output_path}")


def main():
    top_story_ids = get_top_story_ids()
    if not top_story_ids:
        print("No top stories fetched. Exiting.")
        return

    records = collect_categorized_stories(top_story_ids)
    save_to_json(records)


if __name__ == "__main__":
    main()
