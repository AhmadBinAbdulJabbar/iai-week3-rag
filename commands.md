cd /Users/ahmad/dev/IAI/sharerd-week3-rag

# Create a venv with the right Python version and install deps
uv venv --python 3.12
uv pip install -r requirements.txt

# Run scripts through the venv
uv run python prep_week3.py
uv run python prep_week3.py --full
uv run python code/00_env_check.py
uv run python code/01_embedding_playground.py --live




python code/02_build_the_assistant.py --corpus mydocs/ --ask "jurmana jama karane ki muddat kitne din hai?" --show-prompt

python code/02_build_the_assistant.py --corpus mydocs/ --ask "admission cancel kis surat mein hoti hai?"