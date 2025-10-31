import os, sys, uvicorn

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.append(BASE_DIR)

if __name__ == "__main__":
    # Use this launcher to avoid reload sub-process path problems on Windows
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True, reload_dirs=[BASE_DIR])
