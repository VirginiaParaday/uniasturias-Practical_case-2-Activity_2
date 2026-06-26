from pathlib import Path
import spacy
from spacy.pipeline import EntityRuler

from patterns import patterns


def main():

    print("=" * 60)
    print("Practical Case 2 - Activity 2")
    print("Reconocimiento de Entidades Nombradas (NER)")
    print("=" * 60)

    # Cargar modelo en español
    nlp = spacy.load("es_core_news_md")

    # Crear EntityRuler
    ruler = nlp.add_pipe("entity_ruler", before="ner")

    # Agregar patrones personalizados
    ruler.add_patterns(patterns)

    # Leer archivo de textos jurídicos
    ruta = Path("data/textos_juridicos.txt")
    texto = ruta.read_text(encoding="utf-8")

    # Separar cada caso
    casos = texto.split("\n\n")

    print(f"\nSe cargaron {len(casos)} textos jurídicos.\n")

    # Procesar cada caso
    for i, caso in enumerate(casos, start=1):

        print("=" * 60)
        print(f"CASO {i}")
        print("=" * 60)

        print(caso)

        # Procesar texto
        doc = nlp(caso)

        print("\nEntidades encontradas:")

        if doc.ents:

            for entidad in doc.ents:
                print(f"• {entidad.text}")
                print(f"  Tipo: {entidad.label_}\n")

        else:
            print("No se encontraron entidades.")

        print()


if __name__ == "__main__":
    main()