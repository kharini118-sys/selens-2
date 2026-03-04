import spacy

nlp = spacy.load("en_core_web_sm")

def extract_entities(text):

    doc = nlp(text)

    organizations = []
    persons = []
    dates = []

    for ent in doc.ents:
        if ent.label_ == "ORG":
            organizations.append(ent.text)
        elif ent.label_ == "PERSON":
            persons.append(ent.text)
        elif ent.label_ == "DATE":
            dates.append(ent.text)

    return {
        "organizations": list(set(organizations)),
        "persons": list(set(persons)),
        "dates": list(set(dates))
    }