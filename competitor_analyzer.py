"""Competitor Analyzer — score competitors on price, quality and features."""
import sys


def score(price, rating, features, max_price):
    price_score = max(0.0, 10 - (price / max_price) * 10)
    return round((price_score + rating * 2 + features) / 4, 2)


def demo():
    comps = [
        ("You", 499, 4.8, 9),
        ("Rival A", 999, 4.2, 7),
        ("Rival B", 299, 3.9, 5),
    ]
    max_price = max(c[1] for c in comps)
    print("=== Competitor Analyzer (demo) ===")
    print(f"{'Name':<10}{'Price':>8}{'Rating':>8}{'Features':>10}{'Score':>8}")
    for name, price, rating, feats in comps:
        print(f"{name:<10}{price:>8}{rating:>8}{feats:>10}{score(price, rating, feats, max_price):>8}")
    print("\nBest score wins. Find the gap: cheaper than A, better than B.")


def main():
    if "--demo" in sys.argv:
        demo()
        return
    print("=== Competitor Analyzer ===")
    n = int(input("How many competitors (including you)? "))
    comps = []
    for i in range(n):
        print(f"--- Competitor {i + 1} ---")
        name = input("Name: ")
        price = float(input("Price (Rs): "))
        rating = float(input("Customer rating (0-5): "))
        feats = int(input("Feature count (0-10): "))
        comps.append((name, price, rating, feats))
    max_price = max(c[1] for c in comps)
    print(f"\n{'Name':<15}{'Price':>8}{'Rating':>8}{'Features':>10}{'Score':>8}")
    ranked = sorted(comps, key=lambda c: score(c[1], c[2], c[3], max_price), reverse=True)
    for name, price, rating, feats in ranked:
        print(f"{name:<15}{price:>8.0f}{rating:>8}{feats:>10}{score(price, rating, feats, max_price):>8}")
    print(f"\nLeader: {ranked[0][0]} — study what they do best.")


if __name__ == "__main__":
    main()
