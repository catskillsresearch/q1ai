import json, requests
from config import config
from LLM import LLM

class Claude(LLM):

    def __init__(self, system_role):
        super().__init__(system_role)
        self.model = config.CLAUDE_MODEL
       
    def message(self):
        content = self.messages[-1]['content']
        url = "https://www.metaculus.com/proxy/anthropic/v1/messages"
        msg = self.system_role + '\n\n' + content
        headers =  {"Authorization": f"Token {config.METACULUS_TOKEN}",
                    "anthropic-version": "2023-06-01",
                    "content-type": "application/json"}
        self.data = {"model": self.model,
                "max_tokens": 1024,
                "messages": [{"role": "user", "content": msg}]}
        response = requests.post(url, headers=headers, data = json.dumps(self.data))
        # Check the response status code
        if response.status_code != 200:
            print("Request failed with status code", response.status_code)
            print(response.text)
        result = response.json()['content'][0]['text']
        return result

if __name__=="__main__":
    claude = Claude('Please help me.')
    print(claude.chat('Hello world'))