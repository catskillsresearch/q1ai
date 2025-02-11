from Agent import Agent
import os, json
from config import config

class QuestionRelator(Agent):
    def __init__(self, llm):
        self.root = f'{config.project}/groups'
        os.makedirs(self.root, exist_ok=True)
        self.system_role = f"""
You are prompted with list of forecasting questions, each with an id and a title and a set of possible answers.
Label each question with an underlying event.
If the questions are for the same event and have the same possible answers, use the same name for the underlying event, otherwise pick a different name.
For questions that are Yes/No questions the event name starts with "Binary ".
Otherwise the event name starts with "Multiple Choice " followed by the possible answers followed by the category.
Please return as separate lines formatted as |event name|id|title|, do not add any other formatting.
"""
        super().__init__(self.system_role, llm)

    def relate(self, ifps):
        ids = '_'.join([str(x) for x in sorted(ifps.keys())])
        fn = f'{self.root}/{ids}.json'
        if os.path.exists(fn):
            with open(fn, 'r') as f:
                self.topic_map = json.load(f)     
        else:
            prompt = '\n'.join([f"{ifp.id}: {ifp.title} with possible answers {','.join(ifp.question_details['categories'])}" for ifp in ifps.values()])
            KL = self.chat(prompt)
            K1 = [x.split('|') for x in KL.split('\n')]
            self.topic_map = [(int(id),event) for _,event,id,_,_ in K1]
            with open(fn, 'w') as f:
                json.dump(self.topic_map, f, indent=4)  
        self.topics = set([event for id,event in self.topic_map])
        self.topic_groups = {topic: [ifps[x] for x,y in self.topic_map if y == topic] for topic in self.topics}
        for id,event in self.topic_map :
            ifps[id].event = event
        return self.topic_groups

if __name__=="__main__":
    from MetaAI import MetaAI
    
    try:
        ifps
    except:
        test_day = '01AUG24'
        ifps = {id: IFP(id) for id in history[test_day]}
    qr = QuestionRelator(MetaAI)
    print(qr.relate(ifps))