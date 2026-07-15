import tkinter as tk
from tkinter import ttk
from deep_translator import GoogleTranslator
import pyttsx3

engine = pyttsx3.init()

def translate_text():
    text = input_text.get("1.0", tk.END)

    source = source_lang.get()
    target = target_lang.get()

    translated = GoogleTranslator(source=source, target=target).translate(text)

    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, translated)

def speak():
    text = output_text.get("1.0", tk.END)
    engine.say(text)
    engine.runAndWait()

def copy():
    window.clipboard_clear()
    window.clipboard_append(output_text.get("1.0", tk.END))

window = tk.Tk()
window.title("Language Translator")
window.geometry("600x500")

languages = {
    "English":"en",
    "Hindi":"hi",
    "Marathi":"mr",
    "French":"fr",
    "German":"de",
    "Spanish":"es"
}

source_lang = tk.StringVar()
target_lang = tk.StringVar()

source_lang.set("en")
target_lang.set("mr")

tk.Label(window,text="Enter Text").pack()

input_text = tk.Text(window,height=8)
input_text.pack()

tk.Label(window,text="From").pack()

from_menu = ttk.Combobox(window,textvariable=source_lang)

from_menu['values']=list(languages.values())
from_menu.pack()

tk.Label(window,text="To").pack()

to_menu = ttk.Combobox(window,textvariable=target_lang)

to_menu['values']=list(languages.values())
to_menu.pack()

translate_btn = tk.Button(window,text="Translate",command=translate_text)
translate_btn.pack(pady=10)

tk.Label(window,text="Translated Text").pack()

output_text = tk.Text(window,height=8)
output_text.pack()

copy_btn = tk.Button(window,text="Copy",command=copy)
copy_btn.pack()

speak_btn = tk.Button(window,text="Speak",command=speak)
speak_btn.pack()

window.mainloop()