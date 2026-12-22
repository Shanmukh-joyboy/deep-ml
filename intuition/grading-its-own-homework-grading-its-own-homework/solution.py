import numpy as np

def honest_score(predictions, answers, trained_on):
    unseen = trained_on == 0
    if not unseen.any():  # it saw every answer, so there's no evidence
        return 0.0
    return np.mean(predictions[unseen] == answers[unseen])