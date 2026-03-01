# Set HuggingFace cache to D: drive
$env:HF_HOME="D:/scienceos_data/huggingface_cache"
$env:TRANSFORMERS_CACHE="D:/scienceos_data/huggingface_cache"

# Run the command passed as argument
& $args
