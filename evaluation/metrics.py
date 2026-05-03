def simple_accuracy(pred, truth):
    return int(pred.strip().lower() == truth.strip().lower())