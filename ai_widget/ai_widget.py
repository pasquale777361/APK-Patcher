import tkinter as tk
from tkinter import scrolledtext, ttk
import urllib.request
import json
import os
import threading

class AIWidget:
    def __init__(self, root):
        self.root = root
        self.root.title("AI Widget")

        # Always on top
        self.root.attributes('-topmost', True)

        # Remove window decorations (borderless) for a floating look,
        # but keep it if we want to be able to drag easily for now.
        # Let's use a standard window with a small title bar for easier movement.
        # self.root.overrideredirect(True)

        self.root.geometry("400x500+100+100")  # Default position and size
        self.root.configure(bg='#2b2b2b')

        self.setup_ui()

    def setup_ui(self):
        # Header frame with drag support if we used overrideredirect
        self.header_frame = tk.Frame(self.root, bg='#1e1e1e', height=30)
        self.header_frame.pack(fill='x', side='top')

        self.title_label = tk.Label(self.header_frame, text="AI Command Center", bg='#1e1e1e', fg='white', font=('Arial', 10, 'bold'))
        self.title_label.pack(side='left', padx=10, pady=5)

        self.close_btn = tk.Button(self.header_frame, text="X", bg='#1e1e1e', fg='white', bd=0, command=self.root.quit)
        self.close_btn.pack(side='right', padx=10)

        # Model selection
        self.model_frame = tk.Frame(self.root, bg='#2b2b2b')
        self.model_frame.pack(fill='x', padx=10, pady=5)

        tk.Label(self.model_frame, text="Model:", bg='#2b2b2b', fg='white').pack(side='left')
        self.model_var = tk.StringVar(value="Gemini")
        self.model_combo = ttk.Combobox(self.model_frame, textvariable=self.model_var, values=["Gemini", "Local (Ollama)"], state="readonly", width=15)
        self.model_combo.pack(side='left', padx=5)

        # Chat display
        self.chat_display = scrolledtext.ScrolledText(self.root, wrap=tk.WORD, bg='#1e1e1e', fg='white', font=('Arial', 10))
        self.chat_display.pack(expand=True, fill='both', padx=10, pady=5)
        self.chat_display.config(state=tk.DISABLED)

        # Input area
        self.input_frame = tk.Frame(self.root, bg='#2b2b2b')
        self.input_frame.pack(fill='x', side='bottom', padx=10, pady=10)

        self.input_box = tk.Text(self.input_frame, height=3, bg='#1e1e1e', fg='white', font=('Arial', 10), wrap=tk.WORD)
        self.input_box.pack(side='left', expand=True, fill='both')
        self.input_box.bind("<Return>", self.handle_return)
        self.input_box.bind("<Shift-Return>", self.handle_shift_return)

        self.send_btn = tk.Button(self.input_frame, text="Send", bg='#4CAF50', fg='white', bd=0, command=self.send_message)
        self.send_btn.pack(side='right', padx=5, fill='y')

    def append_message(self, sender, text):
        self.chat_display.config(state=tk.NORMAL)
        self.chat_display.insert(tk.END, f"{sender}: ", "sender")
        self.chat_display.insert(tk.END, f"{text}\n\n", "text")

        self.chat_display.tag_config("sender", foreground="#4CAF50" if sender == "You" else "#2196F3", font=('Arial', 10, 'bold'))
        self.chat_display.tag_config("text", foreground="white")

        self.chat_display.see(tk.END)
        self.chat_display.config(state=tk.DISABLED)

    def handle_return(self, event):
        self.send_message()
        return "break" # Prevent default newline

    def handle_shift_return(self, event):
        # Allow newline
        return None

    def send_message(self):
        message = self.input_box.get("1.0", tk.END).strip()
        if not message:
            return

        self.input_box.delete("1.0", tk.END)
        self.append_message("You", message)

        # Disable input while processing
        self.input_box.config(state=tk.DISABLED)
        self.send_btn.config(state=tk.DISABLED)

        model = self.model_var.get()
        threading.Thread(target=self.process_message, args=(model, message), daemon=True).start()

    def process_message(self, model, message):
        try:
            if model == "Gemini":
                response = self.call_gemini(message)
            else:
                response = self.call_ollama(message)

            self.root.after(0, self.append_message, "AI", response)
        except Exception as e:
            self.root.after(0, self.append_message, "System", f"Error: {str(e)}")
        finally:
            self.root.after(0, self.enable_input)

    def enable_input(self):
        self.input_box.config(state=tk.NORMAL)
        self.send_btn.config(state=tk.NORMAL)
        self.input_box.focus()

    def call_gemini(self, prompt):
        api_key = os.environ.get("GEMINI_API_KEY")
        if not api_key:
            return "Error: GEMINI_API_KEY environment variable not set."

        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={api_key}"

        data = {
            "contents": [{
                "parts": [{"text": prompt}]
            }]
        }

        req = urllib.request.Request(url, data=json.dumps(data).encode('utf-8'), method='POST')
        req.add_header('Content-Type', 'application/json')

        try:
            with urllib.request.urlopen(req) as response:
                result = json.loads(response.read().decode('utf-8'))
                try:
                    return result['candidates'][0]['content']['parts'][0]['text']
                except (KeyError, IndexError):
                    return f"Unexpected response format: {json.dumps(result)}"
        except Exception as e:
            return f"API Call Failed: {str(e)}"

    def call_ollama(self, prompt):
        url = "http://localhost:11434/api/generate"

        # Try to use a common local model, like llama3 or mistral.
        # User might need to change this if they use a different default.
        data = {
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }

        req = urllib.request.Request(url, data=json.dumps(data).encode('utf-8'), method='POST')
        req.add_header('Content-Type', 'application/json')

        try:
            with urllib.request.urlopen(req) as response:
                result = json.loads(response.read().decode('utf-8'))
                return result.get('response', "No response field in output")
        except urllib.error.URLError:
            return "Connection refused. Is Ollama running on localhost:11434? (e.g. 'systemctl start ollama')"
        except Exception as e:
            return f"Local API Call Failed: {str(e)}"

class FloatingButton:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("AI Floating Button")

        self.root.attributes('-topmost', True)
        self.root.overrideredirect(True) # Borderless

        # Start in top right corner
        screen_width = self.root.winfo_screenwidth()
        self.root.geometry(f"50x50+{screen_width-70}+50")
        self.root.configure(bg='black') # Transparent color key base

        # Use transparent color (works differently on different OS)
        # On Linux (X11) this might require a compositor to work nicely,
        # otherwise we just use a dark background.

        self.btn = tk.Button(self.root, text="AI", bg='#4CAF50', fg='white', font=('Arial', 12, 'bold'), bd=0,
                             activebackground='#45a049', command=self.toggle_widget)
        self.btn.pack(expand=True, fill='both')

        # Dragging support
        self.btn.bind("<Button-1>", self.start_drag)
        self.btn.bind("<B1-Motion>", self.do_drag)

        # Right click menu
        self.menu = tk.Menu(self.root, tearoff=0)
        self.menu.add_command(label="Quit", command=self.quit_app)
        self.btn.bind("<Button-3>", self.show_menu)

        self.widget_window = None

    def start_drag(self, event):
        self.x = event.x
        self.y = event.y

    def do_drag(self, event):
        x = self.root.winfo_x() + (event.x - self.x)
        y = self.root.winfo_y() + (event.y - self.y)
        self.root.geometry(f"+{x}+{y}")

    def show_menu(self, event):
        self.menu.tk_popup(event.x_root, event.y_root)

    def toggle_widget(self):
        if self.widget_window is None or not tk.Toplevel.winfo_exists(self.widget_window):
            self.widget_window = tk.Toplevel(self.root)
            # Position near the floating button
            x = self.root.winfo_x() - 400
            y = self.root.winfo_y()
            if x < 0: x = 0
            self.widget_window.geometry(f"+{x}+{y}")

            # Intercept window close to just hide instead of destroy if we wanted,
            # but creating/destroying is fine too.
            self.app = AIWidget(self.widget_window)
        else:
            self.widget_window.destroy()
            self.widget_window = None

    def quit_app(self):
        self.root.quit()

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = FloatingButton()
    app.run()
