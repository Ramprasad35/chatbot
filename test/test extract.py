from src.extract import extract_text

file_path = "data/CVxIM demo test 1.pptx"
text = extract_text(file_path)

print(text)