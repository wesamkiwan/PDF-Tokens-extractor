"""Main window for the PDF Tokens Extractor GUI."""

import json
import sys
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QFont
from PySide6.QtWidgets import (
    QApplication,
    QFileDialog,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QSplitter,
    QStatusBar,
    QTableWidget,
    QTableWidgetItem,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from pdf_tokens_extractor.core.extractor import extract_form_tokens


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("PDF Tokens Extractor")
        self.resize(900, 600)

        self._tokens: dict = {}
        self._current_path: Path | None = None

        self._build_ui()

    def _build_ui(self) -> None:
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        top_bar = QHBoxLayout()
        self.open_btn = QPushButton("Open PDF…")
        self.open_btn.clicked.connect(self.open_pdf)
        self.path_label = QLabel("No file loaded")
        self.path_label.setStyleSheet("color: gray;")
        top_bar.addWidget(self.open_btn)
        top_bar.addWidget(self.path_label, stretch=1)
        layout.addLayout(top_bar)

        splitter = QSplitter(Qt.Orientation.Horizontal)

        self.table = QTableWidget(0, 2)
        self.table.setHorizontalHeaderLabels(["Field Name", "Value"])
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        splitter.addWidget(self.table)

        self.json_view = QTextEdit()
        self.json_view.setReadOnly(True)
        self.json_view.setFont(QFont("Consolas", 10))
        splitter.addWidget(self.json_view)

        splitter.setSizes([450, 450])
        layout.addWidget(splitter, stretch=1)

        bottom_bar = QHBoxLayout()
        self.copy_btn = QPushButton("Copy JSON")
        self.copy_btn.clicked.connect(self.copy_json)
        self.copy_btn.setEnabled(False)
        self.save_btn = QPushButton("Save JSON…")
        self.save_btn.clicked.connect(self.save_json)
        self.save_btn.setEnabled(False)
        bottom_bar.addStretch(1)
        bottom_bar.addWidget(self.copy_btn)
        bottom_bar.addWidget(self.save_btn)
        layout.addLayout(bottom_bar)

        self.setStatusBar(QStatusBar())

    def open_pdf(self) -> None:
        path_str, _ = QFileDialog.getOpenFileName(self, "Open PDF", "", "PDF Files (*.pdf)")
        if not path_str:
            return

        path = Path(path_str)
        try:
            tokens = extract_form_tokens(path)
        except Exception as exc:
            QMessageBox.critical(self, "Extraction failed", str(exc))
            return

        self._tokens = tokens
        self._current_path = path
        self.path_label.setText(str(path))
        self._populate_table(tokens)
        self._populate_json(tokens)
        self.copy_btn.setEnabled(True)
        self.save_btn.setEnabled(True)
        self.statusBar().showMessage(f"{len(tokens)} field(s) found", 5000)

    def _populate_table(self, tokens: dict) -> None:
        self.table.setRowCount(0)
        for row, (name, value) in enumerate(tokens.items()):
            self.table.insertRow(row)
            self.table.setItem(row, 0, QTableWidgetItem(name))

            display = "null" if value is None else str(value)
            value_item = QTableWidgetItem(display)
            if value is None:
                value_item.setForeground(QColor("gray"))
            self.table.setItem(row, 1, value_item)

    def _populate_json(self, tokens: dict) -> None:
        self.json_view.setPlainText(json.dumps(tokens, indent=2, ensure_ascii=False))

    def copy_json(self) -> None:
        QApplication.clipboard().setText(self.json_view.toPlainText())
        self.statusBar().showMessage("JSON copied to clipboard", 3000)

    def save_json(self) -> None:
        default_name = (self._current_path.stem + ".json") if self._current_path else "tokens.json"
        path_str, _ = QFileDialog.getSaveFileName(self, "Save JSON", default_name, "JSON Files (*.json)")
        if not path_str:
            return
        Path(path_str).write_text(json.dumps(self._tokens, indent=2, ensure_ascii=False), encoding="utf-8")
        self.statusBar().showMessage(f"Saved to {path_str}", 5000)


def main() -> None:
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
