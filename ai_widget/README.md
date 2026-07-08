# Always On-Top AI Command Center

A floating, always-on-top AI command center built with Python and Tkinter. It stays visible even when other applications are full screen, making it perfect for quick queries to AI models.

## Features
* **Always on Top:** Floating button and chat window stay above other windows.
* **Draggable Button:** Click and drag the floating 'AI' button anywhere on your screen.
* **Gemini Support:** Built-in integration with Google's Gemini API (`gemini-1.5-flash`).
* **Local Models Support:** Query local models via Ollama (defaults to `llama3`).
* **No Extra Dependencies:** Uses standard Python libraries (`tkinter`, `urllib`, `json`), meaning no `pip install requests` needed.

## Setup on Kali Linux

1. Ensure Python 3 and Tkinter are installed:
   ```bash
   sudo apt update
   sudo apt install python3 python3-tk
   ```

2. Set your Gemini API Key. Get one from Google AI Studio.
   ```bash
   export GEMINI_API_KEY="your_api_key_here"
   ```
   To make this permanent, add that line to your `~/.zshrc` or `~/.bashrc`.

3. (Optional) For local models, ensure Ollama is installed and running on `localhost:11434` with the `llama3` model pulled:
   ```bash
   ollama run llama3
   ```

## Running the Widget

Use the included script:
```bash
chmod +x run.sh
./run.sh
```

## Usage
1. Click the green "AI" button to open the chat window.
2. Select your desired model from the dropdown (Gemini or Local).
3. Type your message and hit `Send` or `Enter`. (Use `Shift+Enter` for a newline).
4. Right-click the green "AI" button and click "Quit" to exit the application completely.
