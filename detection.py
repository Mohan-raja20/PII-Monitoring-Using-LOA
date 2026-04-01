from loa_algorithm import loa_optimize

def detect_pii_leak(data):
    suspicious, threshold = loa_optimize(data)

    results = []
    for d in data:
        if d in suspicious:
            results.append(f"⚠️ Suspicious Activity: {d['user']} (>{threshold})")
        else:
            results.append(f"✅ Normal: {d['user']}")

    return results