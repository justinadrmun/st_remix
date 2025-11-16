# Initialise uv dependencies
init:
    @echo "Installing uv if not present..."
    @which uv > /dev/null || curl -LsSf https://astral.sh/uv/install.sh | sh
    @echo "Installing project dependencies..."
    @export PATH="$HOME/.local/bin:$PATH" && uv sync

# Run the Streamlit application
streamlit:
    uv run streamlit run app.py