from pathlib import Path
import os

import spacy
from spacy import displacy

from patterns import patterns


def main():

    print("=" * 60)
    print("Practical Case 2 - Activity 2")
    print("Reconocimiento de Entidades Nombradas (NER)")
    print("=" * 60)

    # ==========================================
    # Cargar modelo de spaCy
    # ==========================================

    nlp = spacy.load("es_core_news_md")

    # Agregar EntityRuler
    ruler = nlp.add_pipe("entity_ruler", before="ner")
    ruler.add_patterns(patterns)

    # ==========================================
    # Leer textos jurídicos
    # ==========================================

    ruta = Path("data/textos_juridicos.txt")
    texto = ruta.read_text(encoding="utf-8")

    casos = texto.split("\n\n")

    print(f"\nSe cargaron {len(casos)} textos jurídicos.\n")

    # Lista de documentos para displacy
    documentos = []

    # ==========================================
    # Procesar cada caso
    # ==========================================

    for i, caso in enumerate(casos, start=1):

        print("=" * 60)
        print(f"CASO {i}")
        print("=" * 60)

        print(caso)
        print()

        doc = nlp(caso)

        documentos.append(doc)

        print("Entidades encontradas:\n")

        if doc.ents:

            for entidad in doc.ents:

                print(f"• {entidad.text}")
                print(f"  Tipo: {entidad.label_}\n")

        else:

            print("No se encontraron entidades.")

        print()

    # ==========================================
    # Generar visualización HTML
    # ==========================================

    print("=" * 60)
    print("Generando visualización HTML...")
    print("=" * 60)

    html = displacy.render(
        documentos,
        style="ent",
        page=True
    )

    # Crear carpeta output
    output = Path("output")
    output.mkdir(exist_ok=True)

    archivo_html = output / "resultado.html"

    archivo_html.write_text(
        html,
        encoding="utf-8"
    )

    print("\nVisualización creada correctamente.")

    # Abrir automáticamente el navegador
    os.startfile(archivo_html)

    print("\n" + "=" * 60)
    print("Proyecto finalizado correctamente.")
    print(f"Visualización disponible en: {archivo_html}")
    print("=" * 60)


if __name__ == "__main__":
    main()