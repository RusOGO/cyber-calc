import tkinter as tk
from tkinter import ttk

class CyberCalc:
    def __init__(self, root):
        self.root = root
        self.root.title("ULTIMATE CONVERTER - RUSLAN OGO")
        self.root.geometry("500x920")
        self.root.configure(bg="#0f172a")

        # Дисплей калькулятора
        self.screen_frame = tk.Frame(root, bg="#0f172a", highlightbackground="#38bdf8", highlightthickness=2)
        self.screen_frame.pack(pady=10, padx=20, fill="x")
        self.entry = tk.Entry(self.screen_frame, font=("Arial", 20), justify="right", bd=0, bg="#1e293b", fg="#38bdf8")
        self.entry.pack(pady=10, padx=10, fill="x")

        # --- БЛОК УНІВЕРСАЛЬНОГО КОНВЕРТЕРА ---
        tk.Label(root, text="🚀 СИСТЕМА ВСІХ ВИМІРЮВАНЬ", bg="#0f172a", fg="#10b981", font=("Arial", 12, "bold")).pack(pady=5)

        self.tabs = ttk.Notebook(root)
        self.tabs.pack(pady=5, padx=10, fill="x")

        # Вкладки для всіх вимірів
        self.create_tab("Вага", ["кг", "г", "фунти", "тонни"])
        self.create_tab("Довжина", ["м", "см", "дюйми", "дм", "км"])
        self.create_tab("Темп.", ["C", "F"])
        self.create_tab("Час", ["сек", "хв", "год", "дні", "роки"])

        # Кнопки калькулятора
        self.create_buttons()

        # Історія / Статус
        self.status_label = tk.Label(root, text="СИСТЕМА ГОТОВА ДО РОБОТИ", bg="#0f172a", fg="#38bdf8", font=("Courier", 10))
        self.status_label.pack(pady=5)

        # --- ОНОВЛЕНИЙ ФУТЕР З ТВОЄЮ КАРТОЮ ---
        self.footer_frame = tk.Frame(root, bg="#1e293b", pady=10)
        self.footer_frame.pack(side="bottom", fill="x")
        
        tk.Label(self.footer_frame, text="РОЗРОБНИК: RUSLAN OGO", 
                 bg="#1e293b", fg="#ffffff", font=("Arial", 10, "bold")).pack()
        
        tk.Label(self.footer_frame, text="ПІДТРИМАТИ ПРОЄКТ (ДОПОМОГА РОЗРОБНИКУ):", 
                 bg="#1e293b", fg="#10b981", font=("Arial", 9)).pack()
        
        tk.Label(self.footer_frame, text="4441 1111 6576 8541", 
                 bg="#1e293b", fg="#f59e0b", font=("Arial", 11, "bold")).pack()

    def create_tab(self, name, units):
        frame = tk.Frame(self.tabs, bg="#1e293b")
        self.tabs.add(frame, text=name)
        val_entry = tk.Entry(frame, width=10, font=("Arial", 12))
        val_entry.grid(row=0, column=0, padx=5, pady=15)
        u_from = ttk.Combobox(frame, values=units, width=7, state="readonly")
        u_from.current(0)
        u_from.grid(row=0, column=1, padx=5)
        tk.Label(frame, text="➔", bg="#1e293b", fg="white").grid(row=0, column=2)
        u_to = ttk.Combobox(frame, values=units, width=7, state="readonly")
        u_to.current(1 if len(units)>1 else 0)
        u_to.grid(row=0, column=3, padx=5)
        tk.Button(frame, text="ОК", command=lambda: self.universal_convert(val_entry, u_from, u_to, name), 
                  bg="#8b5cf6", fg="white", bd=0, padx=10).grid(row=0, column=4, padx=5)

    def universal_convert(self, entry, u_from, u_to, mode):
        try:
            val = float(entry.get())
            f, t = u_from.get(), u_to.get()
            res = 0
            if mode == "Вага":
                rates = {"кг": 1, "г": 0.001, "фунти": 0.453, "тонни": 1000}
                res = val * rates[f] / rates[t]
            elif mode == "Довжина":
                rates = {"м": 1, "см": 0.01, "дюйми": 0.0254, "дм": 0.1, "км": 1000}
                res = val * rates[f] / rates[t]
            elif mode == "Темп.":
                if f == "C" and t == "F": res = (val * 9/5) + 32
                elif f == "F" and t == "C": res = (val - 32) * 5/9
                else: res = val
            elif mode == "Час":
                rates = {"сек": 1, "хв": 60, "год": 3600, "дні": 86400, "роки": 31536000}
                res = val * rates[f] / rates[t]
            self.entry.delete(0, tk.END)
            self.entry.insert(0, str(round(res, 4)))
        except:
            self.entry.delete(0, tk.END)
            self.entry.insert(0, "ПОМИЛКА")

    def create_buttons(self):
        btn_frame = tk.Frame(self.root, bg="#0f172a")
        btn_frame.pack(pady=5)
        layout = [
            ('C', '#ef4444'), ('/', '#8b5cf6'), ('%', '#8b5cf6'), ('DEL', '#f59e0b'),
            ('7', '#334155'), ('8', '#334155'), ('9', '#334155'), ('*', '#f59e0b'),
            ('4', '#334155'), ('5', '#334155'), ('6', '#334155'), ('-', '#f59e0b'),
            ('1', '#334155'), ('2', '#334155'), ('3', '#334155'), ('+', '#f59e0b'),
            ('0', '#334155'), ('.', '#334155'), ('=', '#10b981')
        ]
        r, c = 0, 0
        for text, color in layout:
            btn = tk.Button(btn_frame, text=text, bg=color, fg="white", font=("Arial", 12, "bold"), width=5, height=2,
                           command=lambda t=text: self.on_click(t) if t not in ['=','C','DEL'] else (self.calculate() if t=='=' else (self.clear() if t=='C' else self.delete())))
            btn.grid(row=r, column=c, padx=4, pady=4)
            c += 1
            if c > 3: c = 0; r += 1

    def on_click(self, char): self.entry.insert(tk.END, char)
    def clear(self): self.entry.delete(0, tk.END)
    def delete(self): self.entry.delete(len(self.entry.get())-1)
    def calculate(self):
        try:
            res = eval(self.entry.get())
            self.entry.delete(0, tk.END); self.entry.insert(0, str(res))
        except: self.entry.delete(0, tk.END); self.entry.insert(0, "ERROR")

if __name__ == "__main__":
    root = tk.Tk(); app = CyberCalc(root); root.mainloop()