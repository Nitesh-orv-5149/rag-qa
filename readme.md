# **RAG Q&A Agent**
*Here i have built a simple and quick RAG agent using :*
- openrouter's free deepseek api as the llm
- langchain libraries for the agent based execution
- PyQt5 for basic UI
- PyPdf2 for pdf reader
- faiss-cpu for storing the text as vectorised indexes

```bash
# first clone the project into your directory
git clone https://github.com/Nitesh-orv-5149/rag-qa

# install the required libraries
pip install requirements.txt

# run the ui 
python ui.py
```

## **Files :**
- **ui.py :** This contains the PyQt5 UI which accepts User prompt and the file.
- **file_reader.py :** This contains the functions to read and store the text content as a vector representation in FAISS.
- **Agent.py :** This contains the langchain agent, the llm is openrouters `deepseek/deepseek-chat-v3.1:free` model api.

## **Usage :**
You can upload any file containing less number of pages into the agent and ask any question in the pdf you will get the appropriate answer for it.