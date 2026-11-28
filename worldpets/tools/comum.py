"""Funções partilhadas pelos geradores do World Pets."""
from urllib.parse import quote_plus


def amazon(pesquisa, texto):
    """Link de pesquisa na Amazon.es. O tag de afiliado é posto por assets/js/afiliados.js."""
    url = "https://www.amazon.es/s?k=" + quote_plus(pesquisa)
    return f'<a href="{url}" data-amazon rel="sponsored nofollow noopener" target="_blank">{texto}</a>'
