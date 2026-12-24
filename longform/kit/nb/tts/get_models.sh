#!/bin/bash
# Downloads the free English voice model (about 3 GB) into the folder given:  bash get_models.sh tts/hf
H=$1; mkdir -p $H/cbx
g() { [ -s "$3" ] || { curl -fsSL --retry 8 --retry-delay 10 --retry-all-errors -o "$3.part" "https://huggingface.co/$1/resolve/main/$2" && mv "$3.part" "$3"; } || { echo "FAILED $1 $2"; return 1; }; }
for f in added_tokens.json conds.pt merges.txt s3gen_meanflow.safetensors special_tokens_map.json t3_turbo_v1.safetensors t3_turbo_v1.yaml tokenizer_config.json ve.safetensors vocab.json; do g ResembleAI/chatterbox-turbo $f $H/cbx/$f; done
