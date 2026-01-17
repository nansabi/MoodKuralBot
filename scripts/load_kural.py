# load_kural.py
from datasets import load_dataset # a tool to download a thirukkural
import os # tool to create a folder

# Create a data folder if it doesn't exist
os.makedirs("data", exist_ok=True)

# Load the Thirukural dataset and save it in the variable named dataset
dataset = load_dataset("Selvakumarduraipandian/Thirukural") # train = the main big list of all Kurals.  .to_parquet is a function => this saves the dataset into a file on the laptop it like a file format=> (.txt , .csv , .jpg)

# Save the train split to a Parquet file
dataset["train"].to_parquet("data/train-00000-of-00001.parquet")

# Print the first row to check
print(dataset["train"][0])
