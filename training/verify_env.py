import sys
try:
    import fastapi
    import langchain
    import langchain_community
    import langchain_huggingface
    import chromadb
    import sentence_transformers
    print("SUCCESS: All critical modules installed correctly.")
except ImportError as e:
    print(f"FAILURE: {e}")
    sys.exit(1)
