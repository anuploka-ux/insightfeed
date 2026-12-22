import csv

posts = []

with open("data/sample_posts.csv", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        try:
            row["likes"] = int(row["likes"])
        except ValueError:
            print(f"Skipping broken row: {row}")
            continue
        posts.append(row)
        print(posts)
        print(row)

average = sum(post["likes"] for post in posts) / len(posts)
print(f"Good rows: {len(posts)}")
print(f"Average likes: {average}")

for post in posts:
    if post["likes"] > average:
        print(post["post_id"], post["user"], post["likes"])