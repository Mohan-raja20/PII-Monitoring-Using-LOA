from detection import detect_pii_leak

def main():
    print("🔐 PII Monitoring System Started...\n")

    data = [
        {"user": "A", "activity": 10},
        {"user": "B", "activity": 80},
        {"user": "C", "activity": 30},
        {"user": "D", "activity": 95},
    ]

    results = detect_pii_leak(data)

    print("📊 Detection Results:")
    for r in results:
        print(r)

if __name__ == "__main__":
    main()