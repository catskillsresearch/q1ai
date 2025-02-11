from IFP import IFP
from QuestionRelator import QuestionRelator
from ModelDomainClassifier import ModelDomainClassifier
from RateAnalyzer import RateAnalyzer
from Superforecaster import Superforecaster
from Critic import Critic
from MetacGPT import MetacGPT
from Claude import Claude
from perplexity_news import perplexity_news

# Starting from https://colab.research.google.com/drive/1_Il5h2Ed4zFa6Z3bROVCE68LZcSi4wHX?usp=sharing

class Forecaster:
    
    def __init__(self, ids):
        self.max_tries = 10
        self.gpt = MetacGPT
        self.qr = QuestionRelator(MetacGPT)
        self.mdc = ModelDomainClassifier(MetacGPT)
        self.ifps = {x: IFP(x) for x in ids}
        
    def fit(self):

        finished = True
        for ifp in self.ifps.values():
            try:
                ifp.forecast
            except:
                finished = False
                break
        if finished:
            return
            
        print('MODEL DOMAIN')
        for ifp in self.ifps.values():
            self.mdc.classify(ifp)

        print('CORRELATOR')
        try:
            self.rho
        except:
            self.rho = self.qr.relate(self.ifps)
            
        print('NEWS')
        try:
            self.news
        except:
            self.news = {event: None for event in self.rho}
        for event, group in self.rho.items():
            ifp = [x for x in group][0]
            if self.news[event] is None:
                self.news[event] = perplexity_news(group, ifp.published_at) 
                #print("NEWS", self.news[event][0:100])

        print('RATES')
        try:
            self.rates
        except:
            self.rates = {event: None for event in self.rho}
        for event, group in self.rho.items():
            ifp = [x for x in group][0]
            if self.rates[event] is None:
                self.ra = RateAnalyzer(MetacGPT, ifp.published_at)
                self.rates[event] = self.ra.assess(group, self.news[event])
                print('RATES', event, self.rates)
            
        for event, group in self.rho.items():
            print('FORECASTING', event)
            self.sf = Superforecaster(self.gpt)
            self.sf.forecast(event, self.news[event], self.rates[event], group)
            critic = Critic(MetacGPT)
            for ifp in group:
                if ifp.critic_concurs:
                    continue
                print("REFINING", ifp.id, ifp.title, "as of", ifp.published_at)
                for i in range(self.max_tries):
                    print("Pass", i, "of", self.max_tries, "on", ifp.id)
                    if 'concur' in ifp.feedback:
                        ifp.critic_concurs = True
                        break
                    critic.feedback(ifp)
                    if 'concur' in ifp.feedback:
                        ifp.critic_concurs = True
                        break
                    self.sf.reassess(ifp)

    def report(self, shares = None):
        for ifp in self.ifps.values():
            print(ifp.id, ifp.title)
            print(ifp.question_details['question']['type'].upper())
            try:
                ifp.answer
            except:
                ifp.answer = 'Yes'

            print("Event: ", ifp.event)
            print("\nRelated rates: ")
            print(ifp.rates)
            print("\nForecast:", ifp.answer, 'with confidence', ifp.forecast, '%')
            if shares:
                print("\nShares:", shares * ifp.forecast/100)
            try:
                print("\nRationale:", ifp.rationale, '\n')
            except:
                print("\nRationale: None")
            try:
                print("Reasons to be right:", ifp.right, '\n')
            except:
                print("Reasons to be right: None")
            try:
                print("Reasons to be wrong:", ifp.wrong, '\n')
            except:
                print("Reasons to be wrong: None")

    def upload(self):
        for ifp in self.ifps.values():
            ifp.upload()

if __name__=="__main__":
    test_day = '01AUG24'
    ifps = {id: IFP(id) for id in history[test_day]}