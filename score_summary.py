# Small data-analysis example using Python's standard library.
scores = [78, 85, 92, 67, 85, 90, 73]

average = sum(scores) / len(scores)
above_average = [score for score in scores if score > average]

print(f"Number of scores: {len(scores)}")
print(f"Average score: {average:.2f}")
print(f"Highest score: {max(scores)}")
print(f"Scores above average: {above_average}")
