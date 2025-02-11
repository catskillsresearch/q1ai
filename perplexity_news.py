from config import config
import requests, os, json
from to_monddyyyy import to_monddyyyy

def perplexity_news(group, publish_date: str) -> str:
    titles = ', '.join([x.title for x in group])
    print(f"finding NEWS for {titles} on {publish_date}")
    root = f'{config.project}/perpnews_for_question'
    os.makedirs(root, exist_ok=True)
    monddyyyy = to_monddyyyy(publish_date)
    q = [ifp.title.strip() for ifp in group]
    grp = '; '.join([f'"{x}"' for x in q])
    print("group", grp)
    query = f"""Please provide information available on or before {monddyyyy}, regarding the following topic(s): {grp}

If the topic is about Virgin Galatic, report whether the company has significantly reduced operations.

Do not include any information or data that would only be known after {monddyyyy} Limit your response to facts, trends, and projections available up to that date. When discussing events or data points after {monddyyyy}, use language that indicates uncertainty, such as 'it is projected,' 'analysts expect,' or 'based on current trends.'

In presenting the information, please use present tense, as if the date you were writing the reply was {monddyyyy} and you were writing on that date.

Clearly differentiate between historical data (up to {monddyyyy}) and any projections or estimates for future periods. Do not provide any actual outcomes or data from {monddyyyy} or later.

"""
    
    for x in group:
        fn = f'{config.project}/perpnews_for_question/{x.id}_{publish_date}.txt'
        if os.path.exists(fn):
            with open(fn, 'r') as f:
                return f.read()
    PERPLEXITY_API_KEY = config.PERPLEXITY_API_KEY
    url = "https://api.perplexity.ai/chat/completions"
    api_key = PERPLEXITY_API_KEY
    headers = {
        "accept": "application/json",
        "authorization": f"Bearer {api_key}",
        "content-type": "application/json",
    }
    role = f"""Please respond same as through web portal."""
    payload = {
        "model": "llama-3.1-sonar-large-128k-online",
        "messages": [
            {
                "role": "system", # this is a system prompt designed to guide the perplexity assistant
                "content": role,
            },
            {
                "role": "user", # this is the actual prompt we ask the perplexity assistant to answer
                "content": query,
            },
        ],
    }
    response = requests.post(url=url, json=payload, headers=headers)
    if not response.ok:
        raise Exception(response.text)
    content = response.json()["choices"][0]["message"]["content"]
    if 0:
        print(
            f"\n\nCalled perplexity with:\n----\n{json.dumps(payload)}\n---\n, and got\n:",
            content,
        )
    for x in group:
        fn = f'{root}/{x.id}_{publish_date}.txt'
        with open(fn, 'w') as f:
            f.write(content)
    return content