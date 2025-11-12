from transformers import pipeline
import csv
summarizer = pipeline ("summarization", model="facebook/bart-large-cnn")
summaries = []
line_count = 0
try:
    with open("news.csv", mode= 'r', encoding='utf-8') as csv_file:
        csv_reader = csv.DictReader(csv_file)
        for row in csv_reader:
            line_count += 1
            article_text = (
                f"title: {row['title']}. "
                f"author: {row['author']}. "
                f"date: {row['date']}"
                f"description: {row['description']}"
            )
            summary = summarizer(article_text, max_length= 30, min_length= 5, do_sample= False, truncation= True)
            summaries.append({
                "original_title": row['title'],
                "summary": summary[0]['summary_text']
            })
    print("--- Summarization Complete ---")
    for item in summaries:
        print(f"\nOriginal Title: {item['original_title']}")
        print(f"Summary: {item['summary']}")
except Exception :
    print("An error occurred")


