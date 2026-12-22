# print("Pandas")
import requests
import pandas as pd
pd.set_option("display.max_columns", None)  # to view full data instead ...
pd.set_option("display.max_rows", None)
# pd.set_option("display.max_rows", 10)
# pd.set_option("display.width", None)    # to view all data
# pd.set_option("display.max.colwidth", None)    # to view all data


# Step 1 -- GitHub API URL
# url = "https://api.github.com/repos/squareshift/stock_analysis"
# url = "https://sparkbyexamples.com/"

# Step 2 -- Get file list
# a = requests.get(url)
# print(a.status_code)
# print(a.text)

# url = "https://api.github.com/repos/squareshift/stock_analysis"
# url = "https://api.github.com/repos/squareshift/stock_analysi"    $ 404 error
# try:
#     a = requests.get(url, timeout = 5) # 5 seconds max
#     print(a.status_code)
#     print(a.text)
# except requests.exceptions.Timeout:
#     print("Request Time Out...! Try Again Later...")

# Analysis
# Tried with 3 iteration getting the status code as {status_code} and {message}

# url = "https://github.com/squareshift/stock_analysis"

url = "https://api.github.com/repos/squareshift/stock_analysis/contents/"

# Step 2 -- Get file list
response = requests.get(url)
response.raise_for_status()       # to come 404 error but without getting error
files = response.json()
# print(files)

csv_files = [f["download_url"] for f in files if f["name"].endswith(".csv")]
# csv_files = [f["size"] for f in files if f["name"].endswith(".csv")]  # to shown the size count
# print(csv_files)
sector_file = csv_files.pop()     # to remove last 2491
# print(sector_file)
# print(csv_files)

sector_df = pd.read_csv(sector_file)    # to take last data
# print(sector_df)

dataframes = []

for file_url in csv_files:
    symbol = file_url.split("/")[-1].replace(".csv", "")
    df = pd.read_csv(file_url)
    df["Symbol"] = symbol
    dataframes.append(df)

# a = "https://raw.githubusercontent.com/squareshift/stock_analysis/main/A.csv"
# # symbol = a.split("/")
# symbol = a.split("/")[-1]   # [-1] very fast and last one
# print(symbol)
# print(dataframes)

combined_df = pd.concat(dataframes, ignore_index = True)
# print(combined_df)
# print(type(combined_df))

# merged_df = pd.merge(combined_df, sector_df, on="Symbol", how="left")
merged_df = pd.merge(combined_df, sector_df, on="Symbol", how="inner")  # default join is inner
# print(sector_df)
# print(combined_df.count())
# print(combined_df.columns)
# print(sector_df.columns)
# # print(merged_df.columns)
print(merged_df)
dpath = r"D:\0000_OutPuts_DE\output_pandas_pj.csv"  # if exiting data is present in the name it will re-write
merged_df.to_csv(dpath)
print("OutPut Successfully Stored in the OutPut Folder!!!")     # From API to CSV the data
























































































