documents = []

def register_document(number, title):
    document = {
        "number": number,
        "title": title,
        "status": "Registered"
    }
    documents.append(document)
    return document

def get_documents():
    return documents

def search_document(number):
    for document in documents:
        if document["number"] == number:
            return document
    return None
