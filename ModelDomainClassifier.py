from Agent import Agent
from config import config
import os

class ModelDomainClassifier(Agent):
    def __init__(self, llm):
        self.root = f'{config.project}/models'
        os.makedirs(self.root, exist_ok=True)
        
        self.system_role = f"""
A question about an event is formatted as |id|question|criteria|background|fineprint|.
You will report the model domain of the question, one of

Aerospace technology
Rate over time
Weather prediction
State executive action
Corporate action
Stock price
Rate change
Market cap
Election outcome
Entertainment
Geopolitics
Sports performance
Military conflict
Civil unrest
Dated product announcement
Market price
Macroeconomics
Epidemic
Disease
Drug discovery
Medical device
Crime
Leadership change
AI performance
Astronomy
Astrophysics
Other

The report should consist of the model domain as listed above ONLY, with no additional text or delimiters.
"""
        super().__init__(self.system_role, llm)

    def classify(self, ifp):
        fn = f'{self.root}/{ifp.id}.txt'
        if os.path.exists(fn):
            with open(fn, 'r') as f:
                self.R = f.read()
                print(f"[{ifp.id}] {self.R.upper()}: {ifp.title}")
        else:
            prompt = f"|{ifp.id}|{ifp.title}|{ifp.resolution_criteria}|{ifp.background}|{ifp.fine_print}|"
            self.R = self.chat(prompt)

            with open(fn, 'w') as f:
                f.write(self.R)
        ifp.model_domain = self.R
        return self.R
