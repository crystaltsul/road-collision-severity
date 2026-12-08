import nbformat
import re

def count_words_in_markdown(notebook_path):
    """
    Count the number of words in the markdown cells of a Jupyter Notebook.

    Parameters:
    - notebook_path (str): Path to the Jupyter Notebook file.

    Returns:
    - int: Total number of words in the markdown cells.
    """
    # Load the notebook
    with open(notebook_path, 'r', encoding='utf-8') as notebook_file:
        notebook_content = nbformat.read(notebook_file, as_version=4)

    # Initialize word count
    word_count = 0

    # Iterate through the cells
    for cell in notebook_content['cells']:
        if cell['cell_type'] == 'markdown':
            # Extract text from the markdown cell
            markdown_text = cell['source']

            # Use regex to split the text into words
            words = re.findall(r'\b\w+\b', markdown_text)

            # Update word count
            word_count += len(words)

    return word_count