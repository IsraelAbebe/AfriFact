from lm_eval.utils import weighted_f1_score


def doc_to_choice(doc):
    choices = ['supports','refutes','Not_Enough_Information']
    return choices


def doc_to_text_amharic(doc):
    output = """SYSTEM:
                You are a helpful assistant for automated fact-checking. Your task is to analyze the claims based on evidence 

                USER:
                You are an intelligent decision support system designed for automated fact-checking. Based only on the evidence provided below, Determine whether the evidence Supports, Refutes, or provides Not_Enough_Information for the given claim.


                "Veracity": "Support, Refute, Not_Enough_Information",
                "Justification": "Detailed reasoning addressing clarity, relevance, consistency, and sufficiency of the evidence",

                Definitions for Veracity labels:
                - Support: "The claim is accurate and there’s nothing significant missing."
                - Refute: "The claim is inaccurate, contradicted by the evidence, or makes an incorrect assertion."
                - Not_Enough_Information: "The evidence is insufficient, unrelated, or does not provide enough relevant information to determine whether the claim is true or false."

                Determine whether the claim is Supported, Refuted, or Not_Enough_Information based ONLY on the provided evidence.


                Document:
                {DOCUMENT}

                
                Evidence:
                {EVIDENCE}

                Claim:
                {CLAIM}

                Question:
                Based only on the evidence above, does the evidence Support, Refute, or Not_Enough_Information for the claim?

                Answer (choose supportes, refutes or Not_Enough_Information):
                """

    text = output.format(
        DOCUMENT=doc["amharic_document"],
        CLAIM=doc["amharic_claim"],
        EVIDENCE=doc["amharic_evidence"],
    )
    return text

def doc_to_text_english(doc):
    output = """SYSTEM:
                You are a helpful assistant for automated fact-checking. Your task is to analyze the claims based on evidence 

                USER:
                You are an intelligent decision support system designed for automated fact-checking. Based only on the evidence provided below, Determine whether the evidence Supports, Refutes, or provides Not_Enough_Information for the given claim.


                "Veracity": "Support, Refute, Not_Enough_Information",
                "Justification": "Detailed reasoning addressing clarity, relevance, consistency, and sufficiency of the evidence",

                Definitions for Veracity labels:
                - Support: "The claim is accurate and there’s nothing significant missing."
                - Refute: "The claim is inaccurate, contradicted by the evidence, or makes an incorrect assertion."
                - Not_Enough_Information: "The evidence is insufficient, unrelated, or does not provide enough relevant information to determine whether the claim is true or false."

                Determine whether the claim is Supported, Refuted, or Not_Enough_Information based ONLY on the provided evidence.


                Document:
                {DOCUMENT}

                
                Evidence:
                {EVIDENCE}

                Claim:
                {CLAIM}

                Question:
                Based only on the evidence above, does the evidence Support, Refute, or Not_Enough_Information for the claim?

                Answer (choose supportes, refutes or Not_Enough_Information):
                """

    text = output.format(
        DOCUMENT=doc["english_document"],
        CLAIM=doc["english_claim"],
        EVIDENCE=doc["english_evidence"],
    )
    return text

def doc_to_text_hausa(doc):
    output = """SYSTEM:
                You are a helpful assistant for automated fact-checking. Your task is to analyze the claims based on evidence 

                USER:
                You are an intelligent decision support system designed for automated fact-checking. Based only on the evidence provided below, Determine whether the evidence Supports, Refutes, or provides Not_Enough_Information for the given claim.


                "Veracity": "Support, Refute, Not_Enough_Information",
                "Justification": "Detailed reasoning addressing clarity, relevance, consistency, and sufficiency of the evidence",

                Definitions for Veracity labels:
                - Support: "The claim is accurate and there’s nothing significant missing."
                - Refute: "The claim is inaccurate, contradicted by the evidence, or makes an incorrect assertion."
                - Not_Enough_Information: "The evidence is insufficient, unrelated, or does not provide enough relevant information to determine whether the claim is true or false."

                Determine whether the claim is Supported, Refuted, or Not_Enough_Information based ONLY on the provided evidence.


                Document:
                {DOCUMENT}

                
                Evidence:
                {EVIDENCE}

                Claim:
                {CLAIM}

                Question:
                Based only on the evidence above, does the evidence Support, Refute, or Not_Enough_Information for the claim?

                Answer (choose supportes, refutes or Not_Enough_Information):
                """

    text = output.format(
        DOCUMENT=doc["hausa_document"],
        CLAIM=doc["hausa_claim"],
        EVIDENCE=doc["hausa_evidence"],
    )
    return text

def doc_to_text_swahili(doc):
    output = """SYSTEM:
                You are a helpful assistant for automated fact-checking. Your task is to analyze the claims based on evidence 

                USER:
                You are an intelligent decision support system designed for automated fact-checking. Based only on the evidence provided below, Determine whether the evidence Supports, Refutes, or provides Not_Enough_Information for the given claim.


                "Veracity": "Support, Refute, Not_Enough_Information",
                "Justification": "Detailed reasoning addressing clarity, relevance, consistency, and sufficiency of the evidence",

                Definitions for Veracity labels:
                - Support: "The claim is accurate and there’s nothing significant missing."
                - Refute: "The claim is inaccurate, contradicted by the evidence, or makes an incorrect assertion."
                - Not_Enough_Information: "The evidence is insufficient, unrelated, or does not provide enough relevant information to determine whether the claim is true or false."

                Determine whether the claim is Supported, Refuted, or Not_Enough_Information based ONLY on the provided evidence.


                Document:
                {DOCUMENT}

                
                Evidence:
                {EVIDENCE}

                Claim:
                {CLAIM}

                Question:
                Based only on the evidence above, does the evidence Support, Refute, or Not_Enough_Information for the claim?

                Answer (choose supportes, refutes or Not_Enough_Information):
                """

    text = output.format(
        DOCUMENT=doc["swahili_document"],
        CLAIM=doc["swahili_claim"],
        EVIDENCE=doc["swahili_evidence"],
    )
    return text

def doc_to_text_yoruba(doc):
    output = """SYSTEM:
                You are a helpful assistant for automated fact-checking. Your task is to analyze the claims based on evidence 

                USER:
                You are an intelligent decision support system designed for automated fact-checking. Based only on the evidence provided below, Determine whether the evidence Supports, Refutes, or provides Not_Enough_Information for the given claim.


                "Veracity": "Support, Refute, Not_Enough_Information",
                "Justification": "Detailed reasoning addressing clarity, relevance, consistency, and sufficiency of the evidence",

                Definitions for Veracity labels:
                - Support: "The claim is accurate and there’s nothing significant missing."
                - Refute: "The claim is inaccurate, contradicted by the evidence, or makes an incorrect assertion."
                - Not_Enough_Information: "The evidence is insufficient, unrelated, or does not provide enough relevant information to determine whether the claim is true or false."

                Determine whether the claim is Supported, Refuted, or Not_Enough_Information based ONLY on the provided evidence.


                Document:
                {DOCUMENT}

                
                Evidence:
                {EVIDENCE}

                Claim:
                {CLAIM}

                Question:
                Based only on the evidence above, does the evidence Support, Refute, or Not_Enough_Information for the claim?

                Answer (choose supportes, refutes or Not_Enough_Information):
                """

    text = output.format(
        DOCUMENT=doc["yoruba_document"],
        CLAIM=doc["yoruba_claim"],
        EVIDENCE=doc["yoruba_evidence"],
    )
    return text

def doc_to_text_zulu(doc):
    output = """SYSTEM:
                You are a helpful assistant for automated fact-checking. Your task is to analyze the claims based on evidence 

                USER:
                You are an intelligent decision support system designed for automated fact-checking. Based only on the evidence provided below, Determine whether the evidence Supports, Refutes, or provides Not_Enough_Information for the given claim.


                "Veracity": "Support, Refute, Not_Enough_Information",
                "Justification": "Detailed reasoning addressing clarity, relevance, consistency, and sufficiency of the evidence",

                Definitions for Veracity labels:
                - Support: "The claim is accurate and there’s nothing significant missing."
                - Refute: "The claim is inaccurate, contradicted by the evidence, or makes an incorrect assertion."
                - Not_Enough_Information: "The evidence is insufficient, unrelated, or does not provide enough relevant information to determine whether the claim is true or false."

                Determine whether the claim is Supported, Refuted, or Not_Enough_Information based ONLY on the provided evidence.


                Document:
                {DOCUMENT}

                
                Evidence:
                {EVIDENCE}

                Claim:
                {CLAIM}

                Question:
                Based only on the evidence above, does the evidence Support, Refute, or Not_Enough_Information for the claim?

                Answer (choose supportes, refutes or Not_Enough_Information):
                """

    text = output.format(
        DOCUMENT=doc["zulu_document"],
        CLAIM=doc["zulu_claim"],
        EVIDENCE=doc["zulu_evidence"],
    )
    return text


def doc_to_text_igbo(doc):
    output = """SYSTEM:
                You are a helpful assistant for automated fact-checking. Your task is to analyze the claims based on evidence 

                USER:
                You are an intelligent decision support system designed for automated fact-checking. Based only on the evidence provided below, Determine whether the evidence Supports, Refutes, or provides Not_Enough_Information for the given claim.


                "Veracity": "Support, Refute, Not_Enough_Information",
                "Justification": "Detailed reasoning addressing clarity, relevance, consistency, and sufficiency of the evidence",

                Definitions for Veracity labels:
                - Support: "The claim is accurate and there’s nothing significant missing."
                - Refute: "The claim is inaccurate, contradicted by the evidence, or makes an incorrect assertion."
                - Not_Enough_Information: "The evidence is insufficient, unrelated, or does not provide enough relevant information to determine whether the claim is true or false."

                Determine whether the claim is Supported, Refuted, or Not_Enough_Information based ONLY on the provided evidence.


                Document:
                {DOCUMENT}

                
                Evidence:
                {EVIDENCE}

                Claim:
                {CLAIM}

                Question:
                Based only on the evidence above, does the evidence Support, Refute, or Not_Enough_Information for the claim?

                Answer (choose supportes, refutes or Not_Enough_Information):
                """

    text = output.format(
        DOCUMENT=doc["igbo_document"],
        CLAIM=doc["igbo_claim"],
        EVIDENCE=doc["igbo_evidence"],
    )
    return text

def doc_to_text_oromo(doc):
    output = """SYSTEM:
                You are a helpful assistant for automated fact-checking. Your task is to analyze the claims based on evidence 

                USER:
                You are an intelligent decision support system designed for automated fact-checking. Based only on the evidence provided below, Determine whether the evidence Supports, Refutes, or provides Not_Enough_Information for the given claim.


                "Veracity": "Support, Refute, Not_Enough_Information",
                "Justification": "Detailed reasoning addressing clarity, relevance, consistency, and sufficiency of the evidence",

                Definitions for Veracity labels:
                - Support: "The claim is accurate and there’s nothing significant missing."
                - Refute: "The claim is inaccurate, contradicted by the evidence, or makes an incorrect assertion."
                - Not_Enough_Information: "The evidence is insufficient, unrelated, or does not provide enough relevant information to determine whether the claim is true or false."

                Determine whether the claim is Supported, Refuted, or Not_Enough_Information based ONLY on the provided evidence.


                Document:
                {DOCUMENT}

                
                Evidence:
                {EVIDENCE}

                Claim:
                {CLAIM}

                Question:
                Based only on the evidence above, does the evidence Support, Refute, or Not_Enough_Information for the claim?

                Answer (choose supportes, refutes or Not_Enough_Information):
                """

    text = output.format(
        DOCUMENT=doc["oromo_document"],
        CLAIM=doc["oromo_claim"],
        EVIDENCE=doc["oromo_evidence"],
    )
    return text

def doc_to_text_shona(doc):
    output = """SYSTEM:
                You are a helpful assistant for automated fact-checking. Your task is to analyze the claims based on evidence 

                USER:
                You are an intelligent decision support system designed for automated fact-checking. Based only on the evidence provided below, Determine whether the evidence Supports, Refutes, or provides Not_Enough_Information for the given claim.


                "Veracity": "Support, Refute, Not_Enough_Information",
                "Justification": "Detailed reasoning addressing clarity, relevance, consistency, and sufficiency of the evidence",

                Definitions for Veracity labels:
                - Support: "The claim is accurate and there’s nothing significant missing."
                - Refute: "The claim is inaccurate, contradicted by the evidence, or makes an incorrect assertion."
                - Not_Enough_Information: "The evidence is insufficient, unrelated, or does not provide enough relevant information to determine whether the claim is true or false."

                Determine whether the claim is Supported, Refuted, or Not_Enough_Information based ONLY on the provided evidence.


                Document:
                {DOCUMENT}

                
                Evidence:
                {EVIDENCE}

                Claim:
                {CLAIM}

                Question:
                Based only on the evidence above, does the evidence Support, Refute, or Not_Enough_Information for the claim?

                Answer (choose supportes, refutes or Not_Enough_Information):
                """

    text = output.format(
        DOCUMENT=doc["shona_document"],
        CLAIM=doc["shona_claim"],
        EVIDENCE=doc["shona_evidence"],
    )
    return text

def doc_to_text_twi(doc):
    output = """SYSTEM:
                You are a helpful assistant for automated fact-checking. Your task is to analyze the claims based on evidence 

                USER:
                You are an intelligent decision support system designed for automated fact-checking. Based only on the evidence provided below, Determine whether the evidence Supports, Refutes, or provides Not_Enough_Information for the given claim.


                "Veracity": "Support, Refute, Not_Enough_Information",
                "Justification": "Detailed reasoning addressing clarity, relevance, consistency, and sufficiency of the evidence",

                Definitions for Veracity labels:
                - Support: "The claim is accurate and there’s nothing significant missing."
                - Refute: "The claim is inaccurate, contradicted by the evidence, or makes an incorrect assertion."
                - Not_Enough_Information: "The evidence is insufficient, unrelated, or does not provide enough relevant information to determine whether the claim is true or false."

                Determine whether the claim is Supported, Refuted, or Not_Enough_Information based ONLY on the provided evidence.


                Document:
                {DOCUMENT}

                
                Evidence:
                {EVIDENCE}

                Claim:
                {CLAIM}

                Question:
                Based only on the evidence above, does the evidence Support, Refute, or Not_Enough_Information for the claim?

                Answer (choose supportes, refutes or Not_Enough_Information):
                """

    text = output.format(
        DOCUMENT=doc["twi_document"],
        CLAIM=doc["twi_claim"],
        EVIDENCE=doc["twi_evidence"],
    )
    return text

def doc_to_text_wolof(doc):
    output = """SYSTEM:
                You are a helpful assistant for automated fact-checking. Your task is to analyze the claims based on evidence 

                USER:
                You are an intelligent decision support system designed for automated fact-checking. Based only on the evidence provided below, Determine whether the evidence Supports, Refutes, or provides Not_Enough_Information for the given claim.


                "Veracity": "Support, Refute, Not_Enough_Information",
                "Justification": "Detailed reasoning addressing clarity, relevance, consistency, and sufficiency of the evidence",

                Definitions for Veracity labels:
                - Support: "The claim is accurate and there’s nothing significant missing."
                - Refute: "The claim is inaccurate, contradicted by the evidence, or makes an incorrect assertion."
                - Not_Enough_Information: "The evidence is insufficient, unrelated, or does not provide enough relevant information to determine whether the claim is true or false."

                Determine whether the claim is Supported, Refuted, or Not_Enough_Information based ONLY on the provided evidence.


                Document:
                {DOCUMENT}

                
                Evidence:
                {EVIDENCE}

                Claim:
                {CLAIM}

                Question:
                Based only on the evidence above, does the evidence Support, Refute, or Not_Enough_Information for the claim?

                Answer (choose supportes, refutes or Not_Enough_Information):
                """

    text = output.format(
        DOCUMENT=doc["wolof_document"],
        CLAIM=doc["wolof_claim"],
        EVIDENCE=doc["wolof_evidence"],
    )
    return text
