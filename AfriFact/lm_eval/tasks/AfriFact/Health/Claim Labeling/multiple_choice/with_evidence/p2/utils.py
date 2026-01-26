from lm_eval.utils import weighted_f1_score


def doc_to_choice(doc):
    choices = ['supports','refutes','unrelated']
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
        DOCUMENT=doc["amharic_document"],
        CLAIM=doc["amharic_claim"],
        EVIDENCE=doc["amharic_evidence"],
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
        DOCUMENT=doc["english_document"],
        CLAIM=doc["english_claim"],
        EVIDENCE=doc["english_evidence"],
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
        CLAIM=doc["hausa_claim"],
        EVIDENCE=doc["hausa_evidence"],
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
        CLAIM=doc["swahili_claim"],
        EVIDENCE=doc["swahili_evidence"],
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
        CLAIM=doc["yoruba_claim"],
        EVIDENCE=doc["yoruba_evidence"],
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
        CLAIM=doc["zulu_claim"],
        EVIDENCE=doc["zulu_evidence"],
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
        DOCUMENT=doc["igbo_document"],
        CLAIM=doc["igbo_claim"],
        EVIDENCE=doc["igbo_evidence"],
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
        DOCUMENT=doc["oromo_document"],
        CLAIM=doc["oromo_claim"],
        EVIDENCE=doc["oromo_evidence"],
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
        DOCUMENT=doc["shona_document"],
        CLAIM=doc["shona_claim"],
        EVIDENCE=doc["shona_evidence"],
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
        DOCUMENT=doc["twi_document"],
        CLAIM=doc["twi_claim"],
        EVIDENCE=doc["twi_evidence"],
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
        DOCUMENT=doc["wolof_document"],
        CLAIM=doc["wolof_claim"],
        EVIDENCE=doc["wolof_evidence"],
    )
    return text
