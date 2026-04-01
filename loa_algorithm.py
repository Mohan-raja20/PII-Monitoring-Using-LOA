import random

def loa_optimize(data):
    threshold = random.randint(50, 90)
    suspicious = []

    for d in data:
        if d["activity"] > threshold:
            suspicious.append(d)

    return suspicious, threshold