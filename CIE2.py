import sys


scores = [85, 60, 70]


for i in range(1, min(4, len(sys.argv))):
    scores[i-1] = int(sys.argv[i])


total = sum(scores)


status = "PASS" if all(s >= 40 for s in scores) and total >= 120 else "FAIL"

print("Scores:", scores)
print("Total:", total)
print("Status:", status)