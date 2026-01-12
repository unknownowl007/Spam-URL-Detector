import os
import pandas as pd

print("Current Working Directory:", os.getcwd())
print("Files in this folder:", os.listdir())

if os.path.exists("dataset/Training.csv"):
    print("✅ Found it inside dataset folder!")
elif os.path.exists("Training.csv"):
    print("✅ Found it in the main folder!")
else:
    print("❌ I still can't see the file. It's a path issue.")
    