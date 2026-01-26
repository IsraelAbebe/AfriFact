MODELS=("google/gemma-3-1b-it" "meta-llama/Llama-3.2-1B-Instruct"  "google/gemma-3-12b-it" "meta-llama/Llama-3.1-8B-Instruct" "CohereLabs/c4ai-command-r7b-12-2024" "CohereLabs/c4ai-command-r-v01")

LANGUAGES="amharic,english,hausa,swahili,yoruba,zulu,igbo,oromo,shona,twi,wolof"

for MODEL_NAME in "${MODELS[@]}"; do
        for prompt in p1 p2 p3
        do
        TASKS=$(echo $LANGUAGES | sed "s/[^,]*/&_labeling_choice_$prompt/g")
        echo $TASKS
        lm_eval --model hf \
                --model_args pretrained=$MODEL_NAME,parallelize=True \
                --tasks $TASKS \
                --batch_size 1 \
                --limit 1 \
                --output_path  output/wihtout-evidence-$MODEL_NAME \
                --verbosity DEBUG \
                --log_samples \
                --apply_chat_template
        done
done

for MODEL_NAME in "${MODELS[@]}"; do
        for prompt in p1 p2 p3
        do
        TASKS=$(echo $LANGUAGES | sed "s/[^,]*/&_labeling_choice_evidence_$prompt/g")
        echo $TASKS
        lm_eval --model hf \
                --model_args pretrained=$MODEL_NAME,parallelize=True \
                --tasks $TASKS \
                --batch_size 1 \
                --limit 1 \
                --output_path  output/wihtout-evidence-$MODEL_NAME \
                --verbosity DEBUG \
                --log_samples \
                --apply_chat_template
        done
done
