cp -r /home/azime/localization-evaluation/ .
cd localization-evaluation/

# export PATH="$HOME/.local/bin:$PATH"


new_devices=""
IFS=',' read -ra my_array <<< "$CUDA_VISIBLE_DEVICES"
for id in ${my_array[@]};
do
    new_devices=${new_devices}`nvidia-smi -L | grep $id | sed -E "s/^GPU ([0-9]+):.*$/\1/"`,
done
export CUDA_VISIBLE_DEVICES=${new_devices%?}
echo "now: CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES}"

export DISABLE_VERSION_CHECK=1



export HUGGINGFACE_TOKEN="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"

hf auth login --token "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" --add-to-git-credential


batch_size=1
FEWSHOTS=( 0 5 )

MODELS=( "meta-llama/Meta-Llama-3-70B-Instruct" "google/gemma-3-27b-it" "McGill-NLP/AfriqueQwen-14B" "McGill-NLP/AfriqueGemma-12B" )
# "meta-llama/Llama-3.2-1B-Instruct" 
# "google/gemma-3-1b-it" 
# "google/gemma-3-12b-it"
# "meta-llama/Llama-3.1-8B-Instruct" 
# "CohereLabs/c4ai-command-r7b-12-2024" 
# "CohereLabs/c4ai-command-r-v01"



LANGUAGES="amharic,english,hausa,swahili,yoruba,zulu,igbo,oromo,shona,twi,wolof"

for MODEL_NAME in "${MODELS[@]}"; do
  for num_fewshot in "${FEWSHOTS[@]}"; do
    for prompt in p1 p2 p3
    do
        TASKS=$(echo $LANGUAGES | sed "s/[^,]*/&_labeling_choice_$prompt/g")
        echo $TASKS
        CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES} lm_eval --model hf \
                --model_args pretrained=$MODEL_NAME,parallelize=True \
                --tasks $TASKS \
                --batch_size ${batch_size} \
                --output_path  afrifact_output/without-evidence/${num_fewshot}-shot/$MODEL_NAME \
                --verbosity DEBUG \
                --num_fewshot ${num_fewshot} \
                --log_samples \
                --apply_chat_template

        cp -r afrifact_output/ /home/azime/localization-evaluation/.
    done
  done
done

for MODEL_NAME in "${MODELS[@]}"; do
  for num_fewshot in "${FEWSHOTS[@]}"; do
    for prompt in p1 p2 p3
    do
        TASKS=$(echo $LANGUAGES | sed "s/[^,]*/&_labeling_choice_evidence_$prompt/g")
        echo $TASKS
        CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES} lm_eval --model hf \
                --model_args pretrained=$MODEL_NAME,parallelize=True \
                --tasks $TASKS \
                --batch_size ${batch_size} \
                --output_path  afrifact_output/with-evidence/${num_fewshot}-shot/$MODEL_NAME \
                --verbosity DEBUG \
                --num_fewshot ${num_fewshot} \
                --log_samples \
                --apply_chat_template
        cp -r afrifact_output/ /home/azime/localization-evaluation/.
    done
  done
done



