from services.language_service import detect_language


text = input("Enter Text: ")

language = detect_language(text)

print(language)