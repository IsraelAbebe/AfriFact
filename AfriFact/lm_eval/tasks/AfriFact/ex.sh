lm_eval --model hf \
        --model_args pretrained="meta-llama/Llama-3.2-1B-Instruct" \
        --tasks amharic_extraction_generation_p1 \
        --batch_size 1 \
        --limit 1 \
        --output_path  output/evidence\
        --verbosity DEBUG \
        --log_samples \
        --apply_chat_template