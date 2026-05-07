import json
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.exceptions import OutputParserException

def process_posts(raw_file_path, processed_file_path="data/processed_post.json"):
    enriched_posts = []
    with open(raw_file_path, encoding='utf-8') as file:
        posts=json.load(file)
        for post in posts:
            metadata= extract_metadata(post['text'])
            post_with_metadat= post | metadata
            enriched_posts.append(post_with_metadat)
            # post={'text': 'abc', 'engagement': 345}
            # metadata={'line_count': 10,'language': 'English','tags': ['Mental Health', 'Motivation']}
    for epost in enriched_posts:
        print(epost)

def extract_metadata(post):
    return {
        'line_count': 10,
        'language': 'English',
        'tags': ['Mental Health', 'Motivation']
    }

if __name__ == '__main__':
    process_posts("data/raw_posts.json", "data/processed_posts.json")
