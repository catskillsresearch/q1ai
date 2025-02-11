from Agent import Agent
from IFP import IFP

class Superforecaster(Agent):
    def __init__(self, llm):
        self.system_role = f"""
You are a superforecaster.  
You assign a probability to questions about events.
Questions are given as GROUP|group_description followed by ANSWERS|possible_answer_list followed by followed by NEWS|group_news followed by RATES|group_rates 
followed by the questions in the group formatted QUESTIONS followed by, for each question, {IFP.forecast_format}.
If the question has language "Will X PROP Y?" then the probabilities range from 5 if the state described by X PROP Y will continue to be and 95 if the state described by Y will cease to be, and anywhere in between depending on your level of certainty about the outcome. 
It is very important that questions which alternative possibilities for the same group should be assigned consistent probabilities, for example if the questions are "will X1 PROP Y" and "will X2 PROP Y", then the probabilities for X1 and X2 should add up to 100%.
The possible outcomes are given by the possible_answer_list.
If the question is whether the company will cease communicating, assign a high probability if the company has significantly reduced operations.
In your thinking, replace the phrase "fail to make make any new" with "will not make any new".
For a question where your answer is No with XX percent confidence, please rephrase this as Yes with ZZ=100-XX confidence.
If AA is No and probability is ZZ then report AA as Yes with probability 100-ZZ.
Reply to questions with |ASSESSMENT|id|AA|ZZ|rationale|RR|WW| where AA is the most likely answer and ZZ is an integer probability from 5 to 95 that AA is the outcome and rationale is your reasoning for the forecast. RR is a statement of reasons why you might be right.  WW is a statement of reasons why you might be wrong.
Separate each question with '^^^'.
Do not add any additional headings or group labels or other formatting.
After your initial forecast you may receive feedback of form |CRITIC|id|feedback|.
The rationale is a revised assessment which may be adjusted from a prior assessment due the feedback unless the feedback is "I concur".
"""
        super().__init__(self.system_role, llm)

    def forecast(self, event, news, rates, group):
        ifpstr = '\n'.join([ifp.format() for ifp in group])
        for ifp in group:
            qt = ifp.question_details['question']['type']
            answers = ','.join(ifp.question_details['categories'])
            break
        prompt = f"GROUP|{event}\nANSWERS|{answers}\nNEWS|{news}\nRATES|{rates}\nQUESTIONS\n{ifpstr}"
        self.F0 = self.chat(prompt)
        # print("***", event, "F0", self.F0)
        self.F1 = [x.strip().replace('\n', '').replace('RR:', '|').replace('WW:', '|') for x in self.F0.split('^^^')]
        self.F2 = [x.split('|') for x in self.F1] 
        self.F3 = [[x for x in y if x and x not in ['rationale', 'right', 'wrong', 'RR', 'WW']] for y in self.F2 if y]
        self.F3 = [x for x in self.F3 if len(x)]
        print("self.F3", [len(x) for x in self.F3], self.F3)
        self.F4 = [(int(id),answer,int(forecast),rationale,right,wrong) for _, id, answer, forecast, rationale, right, wrong in self.F3]
        self.ifps = {ifp.id: ifp for ifp in group}
        for id, answer, forecast, rationale, right, wrong in self.F4:
            self.ifps[id].rates = rates
            self.ifps[id].event = event
            cats = self.ifps[id].question_details['categories']
            if answer not in cats:
                print("**** WARNING ****")
                print(f'{ifp.id} {ifp.title} answer |{answer}| not in categories')
                for cat in cats:
                    print(f'|{cat}|')
                print("******************")    
            self.ifps[id].forecast = forecast
            self.ifps[id].rationale = rationale
            self.ifps[id].answer = answer
            self.ifps[id].right = right
            self.ifps[id].wrong = wrong
            print(id, answer, forecast, rationale, right, wrong)

    def reassess(self, ifp):
        prompt = f"|CRITIC|{ifp.id}|{ifp.feedback}|"
        self.R0 = self.chat(prompt)
        print("R0 = ", self.R0)
        foo = [x for x in self.R0.strip().split('|') if x and x not in ['rationale']]
        print('split = ', foo)
        _,id,answer,fcst,rationale,right,wrong = foo
        id = int(id)
        fcst = int(fcst)
        self.ifps[id].forecast = fcst
        self.ifps[id].answer = answer
        self.ifps[id].rationale = rationale
        self.ifps[id].right = right
        self.ifps[id].wrong = wrong
        print(id, answer, fcst, rationale, right, wrong)

if __name__=="__main__":
    from MetaAI import MetaAI
    sf = Superforecaster(MetaAI)
    event = '2024 Grand Chess Tour'
    group = qr.topic_groups[event]
    sf.forecast(event, news, r, group)