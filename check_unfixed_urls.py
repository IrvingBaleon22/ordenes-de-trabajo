#!/usr/bin/env python3
"""
Script to check for unfixed URLs in templates
"""
import os
import re

def find_unfixed_urls():
    templates_dirs = ['templates', 'consulta/templates', 'ordenes_trabajo/templates', 'cronograma/templates', 'articulos/templates', 'llegadas/templates']

    for templates_dir in templates_dirs:
        if os.path.exists(templates_dir):
            for root, dirs, files in os.walk(templates_dir):
                for file in files:
                    if file.endswith('.html'):
                        filepath = os.path.join(root, file)
                        try:
                            with open(filepath, 'r', encoding='utf-8') as f:
                                content = f.read()

                            # Check for unfixed URLs
                            unfixed_patterns = [
                                r"{% url 'orden_trabajo_\w+' %}",
                                r"{% url 'consulta_\w+' %}",
                                r"{% url 'articulo_\w+' %}",
                                r"{% url 'llegada_\w+' %}",
                                r"{% url 'cronograma_\w+' %}",
                                r"{% url '(index|about|contact|pricing|profile)' %}"
                            ]

                            for pattern in unfixed_patterns:
                                if re.search(pattern, content):
                                    print(f'Unfixed URLs in: {filepath}')
                                    break
                        except Exception as e:
                            print(f'Error reading {filepath}: {e}')

if __name__ == '__main__':
    find_unfixed_urls()
