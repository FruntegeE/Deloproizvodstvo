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
