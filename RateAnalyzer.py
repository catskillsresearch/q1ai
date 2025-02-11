from Agent import Agent
import datetime
import os
from config import config

class RateAnalyzer(Agent):
    def __init__(self, llm, today):
        self.root = f'{config.project}/rates'
        os.makedirs(self.root, exist_ok=True)
        self.today = today[0:10]
        self.system_role = f"""
A group of events are given, formatted as "GROUP" followed by a group of questions separated by carriage returns, followed by "NEWS" followed by news on the topic.
Today's date is {self.today }.
If the question is about a level that changes at some rate over time, you will report 
1. today's date, 
2. the end date of the question, 
3. the time in days D from today to end date, 
4. the daily rate of change R of the quantity,
5. today's value V of the quantity,
6. the change in value dV of the quantity = D * r,
7. the final value of the quantity F = V + dV.  Give your best estimate.
Otherwise if the question is about the date that an event will occur, you will report
1. today's date, 
2. the end (measurement) date of the question, 
3. the time in days D from today to end date, 
4. the specific date at which the event is most likely to occur, without reference to the end date of the question
5. whether the likely event date is before, or on or after the question end date

Provide only one type of answer, not both.
"""
        super().__init__(self.system_role, llm)

    def assess(self, group, news):
        ids = '_'.join(sorted([str(x.id) for x in group]))
        fn = f'{self.root}/{ids}.txt'
        if os.path.exists(fn):
            with open(fn, 'r') as f:
                self.rates = f.read()
        else:
            titles = '\n'.join([ifp.title.strip() for ifp in group])
            self.q = f'GROUP\n{titles}\nNEWS\n{news}'
            self.rates = self.chat(self.q)
            with open(fn, 'w') as f:
                f.write(self.rates)

        return self.rates

if __name__=="__main__":
    from MetaAI import MetaAI
    from IFP import IFP
    try:
        group
    except:
        group = [IFP(id) for id in [26771, 26772, 26773, 26774]]
    q = [ifp.title.strip() for ifp in group]
    ifp = group[0]
    from perplexity_news import perplexity_news
    news = perplexity_news(q, ifp.published_at) 
    today = ifp.published_at
    rates = RateAnalyzer(MetaAI, today)
    r = rates.assess(group, news)
    print(r)