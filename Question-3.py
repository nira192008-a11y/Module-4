import os

file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "story.txt")
count = 0

with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        if line.strip() and not line.startswith('T'):
            count += 1

print("Number of lines not starting with 'T':", count)
