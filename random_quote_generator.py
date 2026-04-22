import tkinter as tk
from tkinter import ttk, messagebox
import random
import json
import os

# ==================== ЧАСТЬ 1: ДАННЫЕ ====================

# Предопределённые цитаты
DEFAULT_QUOTES = [
    {"text": "Будь изменением, которое ты хочешь видеть в мире.", "author": "Махатма Ганди", "topic": "мотивация"},
    {"text": "Жизнь — это то, что с тобой происходит, пока ты строишь планы.", "author": "Джон Леннон", "topic": "жизнь"},
    {"text": "Только тот, кто рискует идти далеко, может узнать, как далеко можно зайти.", "author": "Т.С. Элиот", "topic": "риск"},
    {"text": "Гнев — это кислота, которая причиняет больше вреда сосуду, чем тому, на кого выливается.", "author": "Марк Твен", "topic": "эмоции"},
    {"text": "Не важно, как медленно ты идёшь, главное — не останавливаться.", "author": "Конфуций", "topic": "настойчивость"},
    {"text": "Сложнее всего начать действовать, остальное зависит от упорства.", "author": "Амелия Эрхарт", "topic": "мотивация"},
    {"text": "Лучший способ предсказать будущее — изобрести его.", "author": "Алан Кей", "topic": "будущее"}
]

# Файл для хранения истории
HISTORY_FILE = "history.json"
QUOTES_FILE = "quotes.json"

# ==================== ЧАСТЬ 2: ЗАГРУЗКА И СОХРАНЕНИЕ ====================

def load_quotes():
    """Загружает список цитат из файла или использует стандартные"""
    if os.path.exists(QUOTES_FILE):
        with open(QUOTES_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    else:
        # Сохраняем стандартные цитаты в файл
        save_quotes(DEFAULT_QUOTES)
        return DEFAULT_QUOTES.copy()

def save_quotes(quotes):
    """Сохраняет список цитат в файл"""
    with open(QUOTES_FILE, "w", encoding="utf-8") as f:
        json.dump(quotes, f, ensure_ascii=False, indent=2)

def load_history():
    """Загружает историю из JSON файла"""
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_history(history):
    """Сохраняет историю в JSON файл"""
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(history, f, ensure_ascii=False, indent=2)

# ==================== ЧАСТЬ 3: ГЛАВНЫЙ КЛАСС ПРИЛОЖЕНИЯ ====================

class QuoteGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Quote Generator")
        self.root.geometry("900x600")
        
        # Данные
        self.quotes = load_quotes()
        self.history = load_history()
        self.current_filter_author = ""
        self.current_filter_topic = ""
        
        # Создаём интерфейс
        self.create_widgets()
        
        # Обновляем отображение
        self.refresh_quote_list()
        self.refresh_history_list()
    
    def create_widgets(self):
        """Создаёт все элементы интерфейса"""
        
        # ===== Верхняя панель с кнопкой генерации =====
        top_frame = tk.Frame(self.root)
        top_frame.pack(pady=10)
        
        self.generate_btn = tk.Button(
            top_frame, 
            text="🎲 Сгенерировать случайную цитату", 
            command=self.generate_random_quote,
            bg="lightgreen",
            font=("Arial", 12)
        )
        self.generate_btn.pack()
        
        # ===== Основная область (две колонки) =====
        main_frame = tk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # ЛЕВАЯ КОЛОНКА: Список всех цитат
        left_frame = tk.LabelFrame(main_frame, text="📚 Все цитаты", width=400)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        
        # Панель фильтров
        filter_frame = tk.Frame(left_frame)
        filter_frame.pack(fill=tk.X, padx=5, pady=5)
        
        # Фильтр по автору
        tk.Label(filter_frame, text="Автор:").grid(row=0, column=0, sticky="w")
        self.author_filter_entry = tk.Entry(filter_frame, width=20)
        self.author_filter_entry.grid(row=0, column=1, padx=5)
        
        tk.Label(filter_frame, text="Тема:").grid(row=0, column=2, sticky="w", padx=(10,0))
        self.topic_filter_entry = tk.Entry(filter_frame, width=20)
        self.topic_filter_entry.grid(row=0, column=3, padx=5)
        
        filter_btn_frame = tk.Frame(filter_frame)
        filter_btn_frame.grid(row=1, column=0, columnspan=4, pady=5)
        
        tk.Button(filter_btn_frame, text="🔍 Фильтровать", command=self.apply_filter).pack(side=tk.LEFT, padx=5)
        tk.Button(filter_btn_frame, text="❌ Сбросить фильтр", command=self.reset_filter).pack(side=tk.LEFT, padx=5)
        
        # Список цитат
        scrollbar_left = tk.Scrollbar(left_frame)
        scrollbar_left.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.quotes_listbox = tk.Listbox(left_frame, yscrollcommand=scrollbar_left.set, height=20)
        self.quotes_listbox.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        scrollbar_left.config(command=self.quotes_listbox.yview)
        
        # ПРАВАЯ КОЛОНКА: История
        right_frame = tk.LabelFrame(main_frame, text="📜 История цитат", width=400)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=5)
        
        scrollbar_right = tk.Scrollbar(right_frame)
        scrollbar_right.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.history_listbox = tk.Listbox(right_frame, yscrollcommand=scrollbar_right.set, height=20)
        self.history_listbox.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        scrollbar_right.config(command=self.history_listbox.yview)
        
        # Кнопка очистки истории
        tk.Button(right_frame, text="🗑 Очистить историю", command=self.clear_history, bg="lightcoral").pack(pady=5)
        
        # ===== Нижняя панель: Добавление новой цитаты =====
        bottom_frame = tk.LabelFrame(self.root, text="➕ Добавить новую цитату")
        bottom_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Поля ввода
        entry_frame = tk.Frame(bottom_frame)
        entry_frame.pack(padx=10, pady=10)
        
        tk.Label(entry_frame, text="Текст цитаты:").grid(row=0, column=0, sticky="w")
        self.text_entry = tk.Entry(entry_frame, width=60)
        self.text_entry.grid(row=0, column=1, padx=5, pady=2)
        
        tk.Label(entry_frame, text="Автор:").grid(row=1, column=0, sticky="w")
        self.author_entry = tk.Entry(entry_frame, width=30)
        self.author_entry.grid(row=1, column=1, padx=5, pady=2, sticky="w")
        
        tk.Label(entry_frame, text="Тема:").grid(row=2, column=0, sticky="w")
        self.topic_entry = tk.Entry(entry_frame, width=30)
        self.topic_entry.grid(row=2, column=1, padx=5, pady=2, sticky="w")
        
        tk.Button(entry_frame, text="💾 Добавить цитату", command=self.add_quote, bg="lightblue").grid(row=3, column=0, columnspan=2, pady=10)
    
    def refresh_quote_list(self):
        """Обновляет список отображаемых цитат"""
        self.quotes_listbox.delete(0, tk.END)
        
        filtered_quotes = self.quotes
        # Применяем фильтры
        if self.current_filter_author:
            filtered_quotes = [q for q in filtered_quotes if self.current_filter_author.lower() in q["author"].lower()]
        if self.current_filter_topic:
            filtered_quotes = [q for q in filtered_quotes if self.current_filter_topic.lower() in q["topic"].lower()]
        
        for quote in filtered_quotes:
            display_text = f'"{quote["text"]}" — {quote["author"]} (тема: {quote["topic"]})'
            self.quotes_listbox.insert(tk.END, display_text)
    
    def refresh_history_list(self):
        """Обновляет список истории"""
        self.history_listbox.delete(0, tk.END)
        for quote in self.history:
            display_text = f'"{quote["text"]}" — {quote["author"]}'
            self.history_listbox.insert(tk.END, display_text)
    
    def generate_random_quote(self):
        """Генерирует случайную цитату и добавляет в историю"""
        if not self.quotes:
            messagebox.showwarning("Нет цитат", "Сначала добавьте хотя бы одну цитату!")
            return
        
        random_quote = random.choice(self.quotes)
        self.history.append(random_quote)
        save_history(self.history)
        self.refresh_history_list()
        
        # Показываем уведомление
        messagebox.showinfo("Сгенерировано!", f'Цитата:\n"{random_quote["text"]}"\n\n— {random_quote["author"]}')
    
    def apply_filter(self):
        """Применяет фильтры по автору и теме"""
        self.current_filter_author = self.author_filter_entry.get().strip()
        self.current_filter_topic = self.topic_filter_entry.get().strip()
        self.refresh_quote_list()
    
    def reset_filter(self):
        """Сбрасывает все фильтры"""
        self.current_filter_author = ""
        self.current_filter_topic = ""
        self.author_filter_entry.delete(0, tk.END)
        self.topic_filter_entry.delete(0, tk.END)
        self.refresh_quote_list()
    
    def add_quote(self):
        """Добавляет новую цитату с проверкой на пустые строки"""
        text = self.text_entry.get().strip()
        author = self.author_entry.get().strip()
        topic = self.topic_entry.get().strip()
        
        # Проверка на пустые строки
        if not text:
            messagebox.showerror("Ошибка", "Текст цитаты не может быть пустым!")
            return
        if not author:
            messagebox.showerror("Ошибка", "Автор не может быть пустым!")
            return
        if not topic:
            messagebox.showerror("Ошибка", "Тема не может быть пустой!")
            return
        
        # Добавляем новую цитату
        new_quote = {"text": text, "author": author, "topic": topic}
        self.quotes.append(new_quote)
        save_quotes(self.quotes)
        
        # Очищаем поля ввода
        self.text_entry.delete(0, tk.END)
        self.author_entry.delete(0, tk.END)
        self.topic_entry.delete(0, tk.END)
        
        # Обновляем отображение
        self.refresh_quote_list()
        messagebox.showinfo("Успех", "Цитата успешно добавлена!")
    
    def clear_history(self):
        """Очищает историю"""
        if messagebox.askyesno("Подтверждение", "Вы уверены, что хотите очистить всю историю?"):
            self.history = []
            save_history(self.history)
            self.refresh_history_list()

# ==================== ЧАСТЬ 4: ЗАПУСК ПРИЛОЖЕНИЯ ====================

if __name__ == "__main__":
    root = tk.Tk()
    app = QuoteGenerator(root)
    root.mainloop()
