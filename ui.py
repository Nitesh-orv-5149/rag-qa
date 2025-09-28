from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QFileDialog, QTextEdit

file_path = ""

def select_file():
    file_path, _ = QFileDialog.getOpenFileName(window, "Select a file", "", "All Files (*)")
    if file_path:
        file_label.setText(f"Selected file:\n{file_path}")
        window.selected_file = file_path

def send_prompt():
    prompt = prompt_input.toPlainText()
    path = getattr(window, 'selected_file', None)
    if not prompt and not path:
        result_label.setText("Enter a prompt or select a file!")
        return
    
    result_label.setText("Processing...")

    try:
        from rag import rag_agent
        response = rag_agent(prompt, path)
        result_label.setText(response)
    except Exception as e:
        result_label.setText(f"Error: {str(e)}")


app = QApplication([])

window = QWidget()
window.setWindowTitle("RAG Q&A Agent")
window.resize(600, 500)
window.selected_file = None

prompt_label = QLabel("Enter your prompt:")
prompt_input = QTextEdit()
prompt_input.setPlaceholderText("Type your question here...")

file_label = QLabel("No file selected")
file_button = QPushButton("Select File")
file_button.clicked.connect(select_file)

send_button = QPushButton("Send")
send_button.clicked.connect(send_prompt)

result_label = QLabel("Result will appear here")
result_label.setWordWrap(True) 

layout = QVBoxLayout()
layout.addWidget(prompt_label)
layout.addWidget(prompt_input)
layout.addWidget(file_label)
layout.addWidget(file_button)
layout.addWidget(send_button)
layout.addWidget(result_label)
layout.setContentsMargins(20, 20, 20, 20)
layout.setSpacing(15)

window.setStyleSheet("""
                        background-color: black;
                        color: white;
                     """)


file_button.setStyleSheet("""
    QPushButton {
        background-color: #1976d2; 
        color: white; 
        font-size: 14px;
        padding: 8px;
        border-radius: 5px;
    }
    QPushButton:hover {
        background-color: #0d47a1;
    }
""")
send_button.setStyleSheet("""
    QPushButton {
        background-color: #1976d2; 
        color: white; 
        font-size: 14px;
        padding: 8px;
        border-radius: 5px;
    }
    QPushButton:hover {
        background-color: #0d47a1;
    }
""")

window.setLayout(layout)
window.show()
app.exec_()
