from PySide6.QtWidgets import QApplication, QMainWindow, QMenuBar, QTextEdit,QFileDialog, QMessageBox
from PySide6.QtGui import QTextCharFormat, QColor, QTextCursor, QFont
from PySide6.QtCore import Qt
import re
import os

current_file = ""

highlight_colors = {
    "string": "#2aed51",
    "keyword": "#32c2ee",
    "comment": Qt.darkGray
}

def highlight_python_code(text_edit):
    # Block signals to prevent recursion
    text_edit.blockSignals(True)

    # Save current cursor position so we can restore it later
    cursor_pos = text_edit.textCursor().position()

    # Reset formatting for entire document
    cursor = QTextCursor(text_edit.document())
    cursor.beginEditBlock()
    cursor.select(QTextCursor.Document)
    cursor.setCharFormat(QTextCharFormat())
    cursor.endEditBlock()

    # Define patterns
    keywords = [
        "def", "class", "if", "else", "elif", "import", "from", "as",
        "return", "while", "for", "in", "try", "except", "with", "lambda",
        "True", "False", "None", "pass", "break", "continue", "raise"
    ]
    keyword_pattern = r'\b(' + '|'.join(keywords) + r')\b'
    string_pattern = r'(\".*?\"|\'.*?\')'
    comment_pattern = r'(#.*)'

    # Define formats
    string_format = QTextCharFormat()
    string_format.setForeground(QColor(highlight_colors["string"]))

    keyword_format = QTextCharFormat()
    keyword_format.setForeground(QColor(highlight_colors["keyword"]))
    keyword_format.setFontWeight(QFont.Bold)


    comment_format = QTextCharFormat()
    comment_format.setForeground(QColor(highlight_colors["comment"]))

    text = text_edit.toPlainText()

    def apply_format(pattern, fmt):
        for match in re.finditer(pattern, text, re.MULTILINE):
            start, end = match.start(), match.end()
            cursor.setPosition(start)
            cursor.setPosition(end, QTextCursor.KeepAnchor)
            cursor.setCharFormat(fmt)

    cursor.beginEditBlock()
    apply_format(keyword_pattern, keyword_format)
    apply_format(comment_pattern, comment_format)
    apply_format(string_pattern, string_format)
    cursor.endEditBlock()

    # Restore cursor position
    cursor = text_edit.textCursor()
    cursor.setPosition(cursor_pos)
    text_edit.setTextCursor(cursor)

    # Unblock signals
    text_edit.blockSignals(False)

def set_theme(mode):
    global highlight_colors
    if mode == "dark":
        highlight_colors = {
            "string": "#2aed51",
            "keyword": "#32c2ee",
            "comment": Qt.darkGray
        }
    elif mode == "light":
        highlight_colors = {
            "string": Qt.darkGreen,
            "keyword": Qt.blue,
            "comment": Qt.darkGray
        }
    editor.setPlainText(editor.toPlainText())

def handle_help_action():
    QMessageBox.information(None, "Help", "This is a simple python code highlighter and you can say a Python IDE.\nMade with 💚 by Talha Usman.")
    


def handle_new_file_action():
    global current_file
    current_file = ""
    window.setWindowTitle(f"PyCode")
    editor.setPlainText("")

def handle_saveas_file_action():
    global current_file
    file_path, _ = QFileDialog.getSaveFileName(
            None, "Save File", "", "Python (*.py)"
    )
    if file_path:
        current_file = file_path
        window.setWindowTitle(f"PyCode - {os.path.basename(current_file)}")
        with open(file_path, "w") as f:
            f.write(editor.toPlainText())

def handle_save_file_action():
    global current_file
    if current_file:
        with open(current_file, "w") as f:
            f.write(editor.toPlainText())
    else:
        handle_saveas_file_action()

def handle_open_file_action():
    global current_file
    file_path, _ = QFileDialog.getOpenFileName(
            None, "Open File", "", "Python (*.py)"
    )
    if file_path:
        current_file = file_path
        window.setWindowTitle(f"PyCode - {os.path.basename(current_file)}")
        with open(file_path) as f:
            editor.setPlainText(f.read())

app = QApplication()
window = QMainWindow()
window.setWindowTitle("PyCode")

mainmenu = QMenuBar()
filemenu = mainmenu.addMenu("File")
help_action = mainmenu.addAction("Help")
fontmenu = mainmenu.addMenu("Font")

new_file_action = filemenu.addAction("New File")
open_file_action = filemenu.addAction("Open File")
save_file_action = filemenu.addAction("Save")
saveas_file_action = filemenu.addAction("Save As")


fontmenu_15px_action = fontmenu.addAction("Font 15px")
fontmenu_20px_action = fontmenu.addAction("Font 20px")
fontmenu_25px_action = fontmenu.addAction("Font 25px")
dark_theme_action = fontmenu.addAction("Dark Color Theme")
light_theme_action = fontmenu.addAction("Light Color Theme")

# ! Handling actions
help_action.triggered.connect(handle_help_action)
new_file_action.triggered.connect(handle_new_file_action)
open_file_action.triggered.connect(handle_open_file_action)
saveas_file_action.triggered.connect(handle_saveas_file_action)
save_file_action.triggered.connect(handle_save_file_action)
fontmenu_15px_action.triggered.connect(lambda: editor.setStyleSheet("QTextEdit{font-size: 15px}"))
fontmenu_20px_action.triggered.connect(lambda: editor.setStyleSheet("QTextEdit{font-size: 20px}"))
fontmenu_25px_action.triggered.connect(lambda: editor.setStyleSheet("QTextEdit{font-size: 25px}"))
dark_theme_action.triggered.connect(lambda: set_theme("dark"))
light_theme_action.triggered.connect(lambda: set_theme("light"))

editor = QTextEdit()
editor.setStyleSheet("QTextEdit{font-size: 20px}")

# Connect the highlighting function
editor.textChanged.connect(lambda: highlight_python_code(editor))

window.setCentralWidget(editor)
window.setMenuBar(mainmenu)
window.show()

app.exec()
