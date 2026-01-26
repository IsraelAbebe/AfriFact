from lm_eval.utils import weighted_f1_score
import ast

def doc_to_text_amharic(doc):
    evidence = doc['amharic_evidence']
    
    return evidence

def doc_to_target_amharic(doc):
    output = """Extractive Evidence Extraction for Fact Checking

                    Role:
                    You are an extractive evidence selector assisting a fact checker.

                    Objective:
                    Identify and extract the exact sentence(s) from the document that are relevant for verifying the claim. The document and the claim may be written in different languages.

                    Language Tags:
                    - Document language: {LANG}
                    - Claim language: {LANG}

                    Constraints:
                    - The extracted evidence MUST be copied verbatim from the document in its original language.
                    - Do NOT paraphrase, summarize, translate, or modify the text.
                    - Select only sentences that directly support or contradict the claim, regardless of language.
                    - If no such sentence exists in the document, output "No relevant evidence found".

                    Document ({LANG}):
                    {DOCUMENT}

                    Claim ({LANG}):
                    {CLAIM}

                    Extracted Evidence ({LANG}):"""      

    text = output.format(
        DOCUMENT=doc["amharic_document"],
        CLAIM=doc["amharic_claim"],
        LANG="Amharic"
    )
    return text

def doc_to_text_english(doc):
    evidence = doc['english_evidence']
    
    return evidence

def doc_to_target_english(doc):
    output = """Extractive Evidence Extraction for Fact Checking

                    Role:
                    You are an extractive evidence selector assisting a fact checker.

                    Objective:
                    Identify and extract the exact sentence(s) from the document that are relevant for verifying the claim. The document and the claim may be written in different languages.

                    Language Tags:
                    - Document language: {LANG}
                    - Claim language: {LANG}

                    Constraints:
                    - The extracted evidence MUST be copied verbatim from the document in its original language.
                    - Do NOT paraphrase, summarize, translate, or modify the text.
                    - Select only sentences that directly support or contradict the claim, regardless of language.
                    - If no such sentence exists in the document, output "No relevant evidence found".

                    Document ({LANG}):
                    {DOCUMENT}

                    Claim ({LANG}):
                    {CLAIM}

                    Extracted Evidence ({LANG}):"""      

    text = output.format(
        DOCUMENT=doc["english_document"],
        CLAIM=doc["english_claim"],
        LANG="English"
    )
    return text

def doc_to_text_hausa(doc):
    evidence = doc['hausa_evidence']
    
    return evidence

def doc_to_target_hausa(doc):
    output = """Extractive Evidence Extraction for Fact Checking

                    Role:
                    You are an extractive evidence selector assisting a fact checker.

                    Objective:
                    Identify and extract the exact sentence(s) from the document that are relevant for verifying the claim. The document and the claim may be written in different languages.

                    Language Tags:
                    - Document language: {LANG}
                    - Claim language: {LANG}

                    Constraints:
                    - The extracted evidence MUST be copied verbatim from the document in its original language.
                    - Do NOT paraphrase, summarize, translate, or modify the text.
                    - Select only sentences that directly support or contradict the claim, regardless of language.
                    - If no such sentence exists in the document, output "No relevant evidence found".

                    Document ({LANG}):
                    {DOCUMENT}

                    Claim ({LANG}):
                    {CLAIM}

                    Extracted Evidence ({LANG}):"""      

    text = output.format(
        DOCUMENT=doc["hausa_document"],
        CLAIM=doc["hausa_claim"],
        LANG="Hausa"
    )
    return text

def doc_to_text_swahili(doc):
    evidence = doc['swahili_evidence']
    
    return evidence

def doc_to_target_swahili(doc):
    output = """Extractive Evidence Extraction for Fact Checking

                    Role:
                    You are an extractive evidence selector assisting a fact checker.

                    Objective:
                    Identify and extract the exact sentence(s) from the document that are relevant for verifying the claim. The document and the claim may be written in different languages.

                    Language Tags:
                    - Document language: {LANG}
                    - Claim language: {LANG}

                    Constraints:
                    - The extracted evidence MUST be copied verbatim from the document in its original language.
                    - Do NOT paraphrase, summarize, translate, or modify the text.
                    - Select only sentences that directly support or contradict the claim, regardless of language.
                    - If no such sentence exists in the document, output "No relevant evidence found".

                    Document ({LANG}):
                    {DOCUMENT}

                    Claim ({LANG}):
                    {CLAIM}

                    Extracted Evidence ({LANG}):"""      

    text = output.format(
        DOCUMENT=doc["swahili_document"],
        CLAIM=doc["swahili_claim"],
        LANG="Swahili"
    )
    return text

def doc_to_text_yoruba(doc):
    evidence = doc['yoruba_evidence']
    
    return evidence

def doc_to_target_yoruba(doc):
    output = """Extractive Evidence Extraction for Fact Checking

                    Role:
                    You are an extractive evidence selector assisting a fact checker.

                    Objective:
                    Identify and extract the exact sentence(s) from the document that are relevant for verifying the claim. The document and the claim may be written in different languages.

                    Language Tags:
                    - Document language: {LANG}
                    - Claim language: {LANG}

                    Constraints:
                    - The extracted evidence MUST be copied verbatim from the document in its original language.
                    - Do NOT paraphrase, summarize, translate, or modify the text.
                    - Select only sentences that directly support or contradict the claim, regardless of language.
                    - If no such sentence exists in the document, output "No relevant evidence found".

                    Document ({LANG}):
                    {DOCUMENT}

                    Claim ({LANG}):
                    {CLAIM}

                    Extracted Evidence ({LANG}):"""      

    text = output.format(
        DOCUMENT=doc["yoruba_document"],
        CLAIM=doc["yoruba_claim"],
        LANG="Yoruba"
    )
    return text

def doc_to_text_zulu(doc):
    evidence = doc['zulu_evidence']
    
    return evidence

def doc_to_target_zulu(doc):
    output = """Extractive Evidence Extraction for Fact Checking

                    Role:
                    You are an extractive evidence selector assisting a fact checker.

                    Objective:
                    Identify and extract the exact sentence(s) from the document that are relevant for verifying the claim. The document and the claim may be written in different languages.

                    Language Tags:
                    - Document language: {LANG}
                    - Claim language: {LANG}

                    Constraints:
                    - The extracted evidence MUST be copied verbatim from the document in its original language.
                    - Do NOT paraphrase, summarize, translate, or modify the text.
                    - Select only sentences that directly support or contradict the claim, regardless of language.
                    - If no such sentence exists in the document, output "No relevant evidence found".

                    Document ({LANG}):
                    {DOCUMENT}

                    Claim ({LANG}):
                    {CLAIM}

                    Extracted Evidence ({LANG}):"""      

    text = output.format(
        DOCUMENT=doc["zulu_document"],
        CLAIM=doc["zulu_claim"],
        LANG="Zulu"
    )
    return text

def doc_to_text_igbo(doc):
    evidence = doc['igbo_evidence']
    
    return evidence

def doc_to_target_igbo(doc):
    output = """Extractive Evidence Extraction for Fact Checking

                    Role:
                    You are an extractive evidence selector assisting a fact checker.

                    Objective:
                    Identify and extract the exact sentence(s) from the document that are relevant for verifying the claim. The document and the claim may be written in different languages.

                    Language Tags:
                    - Document language: {LANG}
                    - Claim language: {LANG}

                    Constraints:
                    - The extracted evidence MUST be copied verbatim from the document in its original language.
                    - Do NOT paraphrase, summarize, translate, or modify the text.
                    - Select only sentences that directly support or contradict the claim, regardless of language.
                    - If no such sentence exists in the document, output "No relevant evidence found".

                    Document ({LANG}):
                    {DOCUMENT}

                    Claim ({LANG}):
                    {CLAIM}

                    Extracted Evidence ({LANG}):"""      

    text = output.format(
        DOCUMENT=doc["igbo_document"],
        CLAIM=doc["igbo_claim"],
        LANG="Igbo"
    )
    return text

def doc_to_text_oromo(doc):
    evidence = doc['oromo_evidence']
    
    return evidence

def doc_to_target_oromo(doc):
    output = """Extractive Evidence Extraction for Fact Checking

                    Role:
                    You are an extractive evidence selector assisting a fact checker.

                    Objective:
                    Identify and extract the exact sentence(s) from the document that are relevant for verifying the claim. The document and the claim may be written in different languages.

                    Language Tags:
                    - Document language: {LANG}
                    - Claim language: {LANG}

                    Constraints:
                    - The extracted evidence MUST be copied verbatim from the document in its original language.
                    - Do NOT paraphrase, summarize, translate, or modify the text.
                    - Select only sentences that directly support or contradict the claim, regardless of language.
                    - If no such sentence exists in the document, output "No relevant evidence found".

                    Document ({LANG}):
                    {DOCUMENT}

                    Claim ({LANG}):
                    {CLAIM}

                    Extracted Evidence ({LANG}):"""      

    text = output.format(
        DOCUMENT=doc["oromo_document"],
        CLAIM=doc["oromo_claim"],
        LANG="Oromo"
    )
    return text

def doc_to_text_shona(doc):
    evidence = doc['shona_evidence']
    
    return evidence

def doc_to_target_shona(doc):
    output = """Extractive Evidence Extraction for Fact Checking

                    Role:
                    You are an extractive evidence selector assisting a fact checker.

                    Objective:
                    Identify and extract the exact sentence(s) from the document that are relevant for verifying the claim. The document and the claim may be written in different languages.

                    Language Tags:
                    - Document language: {LANG}
                    - Claim language: {LANG}

                    Constraints:
                    - The extracted evidence MUST be copied verbatim from the document in its original language.
                    - Do NOT paraphrase, summarize, translate, or modify the text.
                    - Select only sentences that directly support or contradict the claim, regardless of language.
                    - If no such sentence exists in the document, output "No relevant evidence found".

                    Document ({LANG}):
                    {DOCUMENT}

                    Claim ({LANG}):
                    {CLAIM}

                    Extracted Evidence ({LANG}):"""      

    text = output.format(
        DOCUMENT=doc["shona_document"],
        CLAIM=doc["shona_claim"],
        LANG="Shona"
    )
    return text

def doc_to_text_twi(doc):
    evidence = doc['twi_evidence']
    
    return evidence

def doc_to_target_twi(doc):
    output = """Extractive Evidence Extraction for Fact Checking

                    Role:
                    You are an extractive evidence selector assisting a fact checker.

                    Objective:
                    Identify and extract the exact sentence(s) from the document that are relevant for verifying the claim. The document and the claim may be written in different languages.

                    Language Tags:
                    - Document language: {LANG}
                    - Claim language: {LANG}

                    Constraints:
                    - The extracted evidence MUST be copied verbatim from the document in its original language.
                    - Do NOT paraphrase, summarize, translate, or modify the text.
                    - Select only sentences that directly support or contradict the claim, regardless of language.
                    - If no such sentence exists in the document, output "No relevant evidence found".

                    Document ({LANG}):
                    {DOCUMENT}

                    Claim ({LANG}):
                    {CLAIM}

                    Extracted Evidence ({LANG}):"""      

    text = output.format(
        DOCUMENT=doc["twi_document"],
        CLAIM=doc["twi_claim"],
        LANG="Twi"
    )
    return text

def doc_to_text_wolof(doc):
    evidence = doc['wolof_evidence']
    
    return evidence

def doc_to_target_wolof(doc):
    output = """Extractive Evidence Extraction for Fact Checking

                    Role:
                    You are an extractive evidence selector assisting a fact checker.

                    Objective:
                    Identify and extract the exact sentence(s) from the document that are relevant for verifying the claim. The document and the claim may be written in different languages.

                    Language Tags:
                    - Document language: {LANG}
                    - Claim language: {LANG}

                    Constraints:
                    - The extracted evidence MUST be copied verbatim from the document in its original language.
                    - Do NOT paraphrase, summarize, translate, or modify the text.
                    - Select only sentences that directly support or contradict the claim, regardless of language.
                    - If no such sentence exists in the document, output "No relevant evidence found".

                    Document ({LANG}):
                    {DOCUMENT}

                    Claim ({LANG}):
                    {CLAIM}

                    Extracted Evidence ({LANG}):"""      

    text = output.format(
        DOCUMENT=doc["wolof_document"],
        CLAIM=doc["wolof_claim"],
        LANG="Wolof"
    )
    return text
