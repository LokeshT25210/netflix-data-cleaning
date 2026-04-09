import pandas as pd

df = pd.read_csv("data/netflix_titles.csv")
df.fillna("Unknown", inplace=True)
df.drop_duplicates(inplace=True)

for col in ['type', 'country', 'rating']:
    df[col] = df[col].str.strip().str.lower()

df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
df.columns = df.columns.str.lower().str.replace(" ", "_")
df['release_year'] = df['release_year'].astype(int)

df.to_csv("data/cleaned_netflix.csv", index=False)

print("Done ✅")