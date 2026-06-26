import spacy

print("=" * 50)
print("Practical Case 2 - Activity 2")
print("=" * 50)

# Cargar el modelo
nlp = spacy.load("es_core_news_md")

print("✓ spaCy cargado correctamente")
print("✓ Modelo:", nlp.meta["name"])
print("✓ Idioma:", nlp.meta["lang"])
print("✓ Versión spaCy:", spacy.__version__)