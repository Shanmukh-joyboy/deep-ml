import math

def standout(score, class_scores):
    average = sum(class_scores) / len(class_scores)
    squared_gaps = [(s - average) ** 2 for s in class_scores]
    spread = math.sqrt(sum(squared_gaps) / len(class_scores))

    if spread == 0:  # everyone got the same mark
        return 0.0
    return (score - average) / spread