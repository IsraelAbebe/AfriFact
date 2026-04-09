from lm_eval.utils import weighted_f1_score


def doc_to_choice(doc):
    choices = ['supports','refutes','Not_Enough_Information']
    return choices


def doc_to_text_amharic(doc):
    output = """Evidence-Based Fact Checking

            Role:
            You are a professional fact checker responsible for verifying factual claims.

            Objective:
            Assess the relationship between a claim and the provided evidence by determining whether the evidence supports the claim, contradicts it, or does not provide enough information to make a determination.

            Constraints:
            - Use only the evidence provided below.
            - Do not rely on prior knowledge, assumptions, or external information.
            - If the evidence does not clearly support or contradict the claim, select Not_Enough_Information.


            Document:
            {DOCUMENT}

            
            Evidence:
            {EVIDENCE}

            Claim:
            {CLAIM}

            Question:
            Based only on the evidence above, does the evidence Support, Refute, or provide Not_Enough_Information for the claim?

            Answer (choose supportes, refutes or Not_Enough_Information):
                """

    text = output.format(
        DOCUMENT=doc["amharic_document"],
        CLAIM=doc["claim"],
        EVIDENCE=doc["evidence"],
    )
    return text

def doc_to_text_english(doc):
    output = """Evidence-Based Fact Checking

            Role:
            You are a professional fact checker responsible for verifying factual claims.

            Objective:
            Assess the relationship between a claim and the provided evidence by determining whether the evidence supports the claim, contradicts it, or does not provide enough information to make a determination.

            Constraints:
            - Use only the evidence provided below.
            - Do not rely on prior knowledge, assumptions, or external information.
            - If the evidence does not clearly support or contradict the claim, select Not_Enough_Information.


            Document:
            {DOCUMENT}

            
            Evidence:
            {EVIDENCE}

            Claim:
            {CLAIM}

            Question:
            Based only on the evidence above, does the evidence Support, Refute, or provide Not_Enough_Information for the claim?

            Answer (choose supportes, refutes or Not_Enough_Information):
                """

    text = output.format(
        DOCUMENT=doc["english_document"],
        CLAIM=doc["claim"],
        EVIDENCE=doc["evidence"],
    )
    return text

def doc_to_text_hausa(doc):
    output = """Evidence-Based Fact Checking

        Role:
        You are a professional fact checker responsible for verifying factual claims.

        Objective:
        Assess the relationship between a claim and the provided evidence by determining whether the evidence supports the claim, contradicts it, or does not provide enough information to make a determination.

        Constraints:
        - Use only the evidence provided below.
        - Do not rely on prior knowledge, assumptions, or external information.
        - If the evidence does not clearly support or contradict the claim, select "Not Enough Information (unrelated)".


            Document:
            {DOCUMENT}

            
            Evidence:
            {EVIDENCE}

            Claim:
            {CLAIM}

            Question:
            Based only on the evidence above, does the evidence Support, Refute, or provide Not Enough Information (unrelated) for the claim?

            Answer (choose supportes, refutes or unrelated):
                """

    text = output.format(
        DOCUMENT=doc["hausa_document"],
        CLAIM=doc["claim"],
        EVIDENCE=doc["evidence"],
    )
    return text

def doc_to_text_swahili(doc):
    output = """Evidence-Based Fact Checking

        Role:
        You are a professional fact checker responsible for verifying factual claims.

        Objective:
        Assess the relationship between a claim and the provided evidence by determining whether the evidence supports the claim, contradicts it, or does not provide enough information to make a determination.

        Constraints:
        - Use only the evidence provided below.
        - Do not rely on prior knowledge, assumptions, or external information.
        - If the evidence does not clearly support or contradict the claim, select "Not Enough Information (unrelated)".


            Document:
            {DOCUMENT}

            
            Evidence:
            {EVIDENCE}

            Claim:
            {CLAIM}

            Question:
            Based only on the evidence above, does the evidence Support, Refute, or provide Not Enough Information (unrelated) for the claim?

            Answer (choose supportes, refutes or unrelated):
                """

    text = output.format(
        DOCUMENT=doc["swahili_document"],
        CLAIM=doc["claim"],
        EVIDENCE=doc["evidence"],
    )
    return text

def doc_to_text_yoruba(doc):
    output = """Evidence-Based Fact Checking

        Role:
        You are a professional fact checker responsible for verifying factual claims.

        Objective:
        Assess the relationship between a claim and the provided evidence by determining whether the evidence supports the claim, contradicts it, or does not provide enough information to make a determination.

        Constraints:
        - Use only the evidence provided below.
        - Do not rely on prior knowledge, assumptions, or external information.
        - If the evidence does not clearly support or contradict the claim, select "Not Enough Information (unrelated)".


            Document:
            {DOCUMENT}

            
            Evidence:
            {EVIDENCE}

            Claim:
            {CLAIM}

            Question:
            Based only on the evidence above, does the evidence Support, Refute, or provide Not Enough Information (unrelated) for the claim?

            Answer (choose supportes, refutes or unrelated):
                """

    text = output.format(
        DOCUMENT=doc["yoruba_document"],
        CLAIM=doc["claim"],
        EVIDENCE=doc["evidence"],
    )
    return text

def doc_to_text_zulu(doc):
    output = """Evidence-Based Fact Checking

        Role:
        You are a professional fact checker responsible for verifying factual claims.

        Objective:
        Assess the relationship between a claim and the provided evidence by determining whether the evidence supports the claim, contradicts it, or does not provide enough information to make a determination.

        Constraints:
        - Use only the evidence provided below.
        - Do not rely on prior knowledge, assumptions, or external information.
        - If the evidence does not clearly support or contradict the claim, select "Not Enough Information (unrelated)".


            Document:
            {DOCUMENT}

            
            Evidence:
            {EVIDENCE}

            Claim:
            {CLAIM}

            Question:
            Based only on the evidence above, does the evidence Support, Refute, or provide Not Enough Information (unrelated) for the claim?

            Answer (choose supportes, refutes or unrelated):
                """

    text = output.format(
        DOCUMENT=doc["zulu_document"],
        CLAIM=doc["claim"],
        EVIDENCE=doc["evidence"],
    )
    return text


def doc_to_text_igbo(doc):
    output = """Evidence-Based Fact Checking

            Role:
            You are a professional fact checker responsible for verifying factual claims.

            Objective:
            Assess the relationship between a claim and the provided evidence by determining whether the evidence supports the claim, contradicts it, or does not provide enough information to make a determination.

            Constraints:
            - Use only the evidence provided below.
            - Do not rely on prior knowledge, assumptions, or external information.
            - If the evidence does not clearly support or contradict the claim, select Not_Enough_Information.


            Document:
            {DOCUMENT}

            
            Evidence:
            {EVIDENCE}

            Claim:
            {CLAIM}

            Question:
            Based only on the evidence above, does the evidence Support, Refute, or provide Not_Enough_Information for the claim?

            Answer (choose supportes, refutes or Not_Enough_Information):
                """

    text = output.format(
        DOCUMENT=doc["igbo_document"],
        CLAIM=doc["claim"],
        EVIDENCE=doc["evidence"],
    )
    return text

def doc_to_text_oromo(doc):
    output = """Evidence-Based Fact Checking

            Role:
            You are a professional fact checker responsible for verifying factual claims.

            Objective:
            Assess the relationship between a claim and the provided evidence by determining whether the evidence supports the claim, contradicts it, or does not provide enough information to make a determination.

            Constraints:
            - Use only the evidence provided below.
            - Do not rely on prior knowledge, assumptions, or external information.
            - If the evidence does not clearly support or contradict the claim, select Not_Enough_Information.


            Document:
            {DOCUMENT}

            
            Evidence:
            {EVIDENCE}

            Claim:
            {CLAIM}

            Question:
            Based only on the evidence above, does the evidence Support, Refute, or provide Not_Enough_Information for the claim?

            Answer (choose supportes, refutes or Not_Enough_Information):
                """

    text = output.format(
        DOCUMENT=doc["oromo_document"],
        CLAIM=doc["claim"],
        EVIDENCE=doc["evidence"],
    )
    return text

def doc_to_text_shona(doc):
    output = """Evidence-Based Fact Checking

            Role:
            You are a professional fact checker responsible for verifying factual claims.

            Objective:
            Assess the relationship between a claim and the provided evidence by determining whether the evidence supports the claim, contradicts it, or does not provide enough information to make a determination.

            Constraints:
            - Use only the evidence provided below.
            - Do not rely on prior knowledge, assumptions, or external information.
            - If the evidence does not clearly support or contradict the claim, select Not_Enough_Information.


            Document:
            {DOCUMENT}

            
            Evidence:
            {EVIDENCE}

            Claim:
            {CLAIM}

            Question:
            Based only on the evidence above, does the evidence Support, Refute, or provide Not_Enough_Information for the claim?

            Answer (choose supportes, refutes or Not_Enough_Information):
                """

    text = output.format(
        DOCUMENT=doc["shona_document"],
        CLAIM=doc["claim"],
        EVIDENCE=doc["evidence"],
    )
    return text

def doc_to_text_twi(doc):
    output = """Evidence-Based Fact Checking

            Role:
            You are a professional fact checker responsible for verifying factual claims.

            Objective:
            Assess the relationship between a claim and the provided evidence by determining whether the evidence supports the claim, contradicts it, or does not provide enough information to make a determination.

            Constraints:
            - Use only the evidence provided below.
            - Do not rely on prior knowledge, assumptions, or external information.
            - If the evidence does not clearly support or contradict the claim, select Not_Enough_Information.


            Document:
            {DOCUMENT}

            
            Evidence:
            {EVIDENCE}

            Claim:
            {CLAIM}

            Question:
            Based only on the evidence above, does the evidence Support, Refute, or provide Not_Enough_Information for the claim?

            Answer (choose supportes, refutes or Not_Enough_Information):
                """

    text = output.format(
        DOCUMENT=doc["twi_document"],
        CLAIM=doc["claim"],
        EVIDENCE=doc["evidence"],
    )
    return text

def doc_to_text_wolof(doc):
    output = """Evidence-Based Fact Checking

            Role:
            You are a professional fact checker responsible for verifying factual claims.

            Objective:
            Assess the relationship between a claim and the provided evidence by determining whether the evidence supports the claim, contradicts it, or does not provide enough information to make a determination.

            Constraints:
            - Use only the evidence provided below.
            - Do not rely on prior knowledge, assumptions, or external information.
            - If the evidence does not clearly support or contradict the claim, select Not_Enough_Information.


            Document:
            {DOCUMENT}

            
            Evidence:
            {EVIDENCE}

            Claim:
            {CLAIM}

            Question:
            Based only on the evidence above, does the evidence Support, Refute, or provide Not_Enough_Information for the claim?

            Answer (choose supportes, refutes or Not_Enough_Information):
                """

    text = output.format(
        DOCUMENT=doc["wolof_document"],
        CLAIM=doc["claim"],
        EVIDENCE=doc["evidence"],
    )
    return text
