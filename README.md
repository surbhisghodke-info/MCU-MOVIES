
# MCU Movie Chatbot Assignment
ive used the marvel Cenematic universe Data set (somthing light hearted) data consiste of movie ,realase year ,lead role and the synopsis along 
please go through details as below:

This project provides two main chatbot modes:
- **Flow-Based Chatbot:** Guided wizard, step-by-step Q&A.
- **RAG-Based Chatbot:** Ask document-based questions using a Retrieval-Augmented Generation pipeline.

## How to run
1. Install requirements: pip install -r requirements.txt
2. Run: streamlit run app.py
3. Use the sidebar to choose mode (Flow or RAG).

## Libraries used
- streamlit
- pandas
- scikit-learn

## Limitations
- Basic flow, demo-grade RAG (no cloud DB)
- Only supports the provided MCU CSV sample
- generate random answer even  after training
## Files
- `app.py`: Main interface, mode toggle
- `flow_chatbot.py`: Flow-based chatbot
- `rag_chatbot.py`: RAG-based chatbot
- `mcu_movies_mini.csv`: Sample dataset


Structure
movie_chatbot/
│── app/                 # FastAPI backend
│   └── main.py
│── data/
│   └── mcu_movies_mini.csv
│── streamlit_app.py     # Streamlit interface
│── requirements.txt
│── README.md

Setup & Installation
1. Unzip the project

Download the ZIP file and unzip it into a folder, e.g. movie_chatbot/.

2. Create & activate a virtual environment
python -m venv venv
Windows

3.venv\Scripts\activate
macOS/Linux
source venv/bin/activate
4. Install dependencies
pip install -r requirements.txt
Start FastAPI backend

uvicorn app.main:app --reload
Runs at → http://127.0.0.1:8000/

2. Start Streamlit app
streamlit run streamlit_app.py


Opens in browser → http://localhost:8501

Flow Mode → Input your name, select a favorite genre, and choose a preferred release year → get recommended MCU movies.

RAG Mode → Ask any question about MCU movies (e.g., “Which MCU movie introduced Doctor Strange?”).
Activate venv
venv\Scripts\activate   # (Windows)
source venv/bin/activate # (Mac/Linux)

# Run backend
uvicorn app.main:app --reload

# Run frontend
streamlit run streamlit_app.py
