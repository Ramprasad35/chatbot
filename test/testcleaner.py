from src.cleaner import clean_text
sample_text = """
hello     world 


THis is ai """

cleaned = clean_text(sample_text)
print(cleaned)