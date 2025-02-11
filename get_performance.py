from omegaconf import OmegaConf

def get_performance(question):
    posted = question.api_json['question']['open_time']
    close = question.api_json['question']['actual_resolve_time']
    try:
        forecast = question.api_json['question']['my_forecasts']['history'][-1]['forecast_values'][1]
    except:
        forecast = None
    try:
        my_baseline_score, my_peer_score = [question.api_json['question']['my_forecasts']['score_data'][x] for x in ['baseline_score', 'peer_score']]
    except:
        my_peer_score, my_baseline_score = None, None
    try:
        community_baseline_score, community_peer_score = [question.api_json['question']['aggregations']['recency_weighted']['score_data'][x] for x in ['baseline_score', 'peer_score']]
    except:
        community_baseline_score, community_peer_score = None, None
    id = question.id_of_post
    template = question.api_json['question']['type']
    choices = question.api_json['question']['options']
    units = question.api_json['question']['group_variable']
    answer = question.api_json['question']['resolution']
    return OmegaConf.create({'id': id,
                             'open': posted,
                             'close': close,
                             'template': template,
                             'units': units,
                             'answer': answer,
                             'question': question.question_text,
                             'forecast': forecast,
                             'my_baseline_score': my_baseline_score,
                             'my_peer_score': my_peer_score,
                             'community_baseline_score': community_baseline_score,
                             'community_peer_score': community_peer_score})