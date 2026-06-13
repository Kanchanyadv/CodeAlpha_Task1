from deep_translator import GoogleTranslator

print("=== Language Translator ===")

source = input("Enter source language code (e.g. en, hi, fr): ")
target = input("Enter target language code (e.g. hi, en, fr): ")

text = input("Enter text to translate: ")

translated = GoogleTranslator(
    source=source,
    target=target
).translate(text)

print("\nTranslated Text:")
print(translated)