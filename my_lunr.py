import lunr

# 1. Define your documents
documents = [
    {'id': '1', 'title': 'Python Lunr Tutorial', 'body': 'Lunr is a simple full text search solution for situations where deploying a full scale solution like Elasticsearch isn\'t possible.'},
    {'id': '2', 'title': 'Installation Guide', 'body': 'Simply pip install lunr for the english only, best compatibility with Lunr.js version.'},
    {'id': '3', 'title': 'Language Support', 'body': 'Optional and experimental support for other languages via the Natural Language Toolkit stemmers is also available.'},
]

# 2. Build the index
# The builder function defines the fields to index and the unique reference field ('ref')
idx = lunr.lunr(ref='id', fields=('title', 'body'), documents=documents)

# 3. Perform a search
# search_results = idx.search('installation')
search_results = idx.search('other languages support')

# The results only provide the references of the matching documents.
# You need to map these references back to your original documents.
for result in search_results:
    doc_id = result['ref']
    # You would typically have a separate dictionary or database to retrieve the full document
    print(f"Found document ID: {doc_id}, Score: {result['score']}")
