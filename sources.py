import json


def main(body: str) -> dict:
    sources = [f"{row['title']}: {row['url']}" for row in json.loads(body)["results"]]
    return {"sources": "\n".join(sources)}
