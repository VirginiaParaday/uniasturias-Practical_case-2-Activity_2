"""
Patrones personalizados para el reconocimiento de entidades jurídicas.
"""

patterns = [

    # =====================================================
    # NORMAS JURÍDICAS
    # =====================================================

    {
        "label": "NORMA_JURIDICA",
        "pattern": "Estatuto de los Trabajadores"
    },

    {
        "label": "NORMA_JURIDICA",
        "pattern": "Código Penal"
    },

    {
        "label": "NORMA_JURIDICA",
        "pattern": "Ley 39/2015"
    },

    {
        "label": "NORMA_JURIDICA",
        "pattern": "Ley General de la Seguridad Social"
    },


    # =====================================================
    # TIPOS DE VIOLENCIA
    # =====================================================

    {
        "label": "TIPO_VIOLENCIA",
        "pattern": "violencia de género"
    },

    {
        "label": "TIPO_VIOLENCIA",
        "pattern": "violencia económica"
    },


    # =====================================================
    # ORGANISMOS
    # =====================================================

    {
        "label": "ORGANISMO",
        "pattern": "Tribunal Supremo"
    },

    {
        "label": "ORGANISMO",
        "pattern": "Audiencia Provincial"
    },

    {
        "label": "ORGANISMO",
        "pattern": "Policía Nacional"
    },

    {
        "label": "ORGANISMO",
        "pattern": "Instituto Nacional de la Seguridad Social"
    },

    {
        "label": "ORGANISMO",
        "pattern": "Juzgado de Violencia sobre la Mujer"
    },

    {
        "label": "ORGANISMO",
        "pattern": "Consejería de Medio Ambiente"
    },

    {
        "label": "ORGANISMO",
        "pattern": "Comisión Nacional de los Mercados y la Competencia"
    }

]