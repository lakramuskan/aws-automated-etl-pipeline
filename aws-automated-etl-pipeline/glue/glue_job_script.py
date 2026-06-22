import pandas as pd

input_file = "input.csv"

df = pd.read_csv(input_file)

df.drop_duplicates(inplace=True)

df.columns = [col.lower() for col in df.columns]

df.to_csv("output.csv", index=False)

print("Transformation Completed")
