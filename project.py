import tkinter as tk
from tkinter import ttk, messagebox
import json

COLORS = {
    'bg_dark': '#0F172A',
    'bg_medium': '#1E293B',
    'bg_light': '#334155',
    'accent': '#F97316',
    'success': '#22C55E',
    'text': '#F8FAFC',
    'text_dim': '#94A3B8'
}

def main():
    app = App()
    app.mainloop()



class App(tk.Tk): 
    def __init__(self):
        super().__init__()
        self.title('Productivity App')
        self.geometry('600x700')
        self.resizable(False, False)
        self.configure(bg=COLORS['bg_dark'])

        self.create_tabs()
    
    def create_tabs(self):
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)

        self.tasks_frame = TasksTab(self.notebook)
        self.notebook.add(self.tasks_frame, text='Tasks')

        self.timer_frame = TimerTab(self.notebook)
        self.notebook.add(self.timer_frame, text='Timer')


class TasksTab(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=COLORS['bg_dark'])
        
        self.columnconfigure(0, weight=3)
        self.columnconfigure(1, weight=1)
        self.columnconfigure(2, weight=1)
        self.rowconfigure(2, weight=1)

        self.tasks = []
        self.next_id = 1

        title = tk.Label(
            self, 
            text='🗒️Tasks',
            font=('Arial', 20, 'bold'),
            bg=COLORS['bg_dark'],
            fg=COLORS['text']
        )
        title.grid(row=0, column=0, columnspan=3, pady=20)



        self.entry = tk.Entry(
            self, 
            font=('Arial', 14),
            bg=COLORS['bg_light'],
            fg=COLORS['text'],
            insertbackground=COLORS['text'],
            relief='flat'
        )
        self.entry.grid(row=1, column=0, sticky='new', padx=(20, 5), pady=10, ipady=3)
        self.entry.bind('<Return>', self.add)



        self.button = tk.Button(
            self, 
            text='+Add', 
            command=self.add,
            font=('Arial', 10, 'bold'),
            bg=COLORS['accent'],
            fg='#1A1A2E',
            cursor='hand2',
            relief='flat',
            activebackground='#D63651'

        )
        self.button.grid(row=1, column=1, sticky='new', padx=5, pady=10)


        self.button1 = tk.Button(
            self, 
            text='×Delete',
            command=self.remove,
            font=('Arial', 10, 'bold'),
            bg=COLORS['accent'],
            fg='#1A1A2E',
            cursor='hand2',
            relief='flat',
            activebackground='#0D1929'
        )
        self.button1.grid(row=1, column=2, sticky='new', padx=(5, 20), pady=10)



        self.lists = tk.Listbox(
            self, 
            font=('Arial', 11),
            bg=COLORS['bg_medium'],
            fg=COLORS['text'],
            selectbackground=COLORS['accent'],
            selectforeground='white',
            relief='flat',
            highlightthickness=0,
            selectmode=tk.EXTENDED
        )
        self.lists.grid(row=2, column=0, columnspan=3, sticky='nsew', padx=20, pady=(0, 20))

        self.lists.bind('<Double-Button-1>', self.toggle_completed)

        self.load_tasks()

    # double click ederek tapsiriği tamamlanmış olaraq qeyd ede bilersiniz / yeniden double click etseniz tamamlanmamış versiyasina qayidir
    def toggle_completed(self, event=None):
        index = self.lists.nearest(event.y)
        if index < 0 or index >= len(self.tasks):
            return 
        
        self.tasks[index]['completed'] = not self.tasks[index]['completed']
       
        self.render_tasks()

        self.lists.selection_clear(0, tk.END)
        self.lists.selection_set(index)
        self.save_tasks()


    
    def render_tasks(self):
        self.lists.delete(0, tk.END)
        for task in self.tasks:
            prefix = '✓' if task['completed'] else '○'
            self.lists.insert(tk.END, f"{prefix} {task['text']}")

    

    def add(self, _event=None):
        item = self.entry.get().strip()
        if not item:
            messagebox.showwarning('Empty task', 'Please enter a task')
            return 
        
        self.tasks.append({
            'id': self.next_id,
            'text': item,
            'completed': False
        })

        self.next_id += 1
        self.entry.delete(0, tk.END)
        self.render_tasks()
        self.save_tasks()


    # ctrl/shift basili tutub birden cox tapsiriq secib sile bilersiniz
    def remove(self, _event=None):
        selected = self.lists.curselection()
        if not selected:
            messagebox.showinfo('No selection', 'Please select a task/tasks to delete!')
            return 
        
        for i in reversed(selected):
            del self.tasks[i]
        
        self.render_tasks()
        self.save_tasks()

    def save_tasks(self):
        with open('tasks.json', 'w') as f:
            json.dump(self.tasks, f)
    
    def load_tasks(self):
        try:
            with open('tasks.json', 'r') as f:
                self.tasks = json.load(f)
                self.render_tasks()
        except:
            pass

class TimerTab(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=COLORS['bg_dark'])
        
        self.time_left = 25 * 60
        self.timer_running = False

        self.create_ui() 



    def create_ui(self):
        title = tk.Label(
            self,
            text='⏲Timer',
            font=('Arial', 20, 'bold'),
            bg=COLORS['bg_dark'],
            fg=COLORS['text']
        )
        title.pack(padx=(5, 10), pady=10)

  
        self.timer_display = tk.Label(
            self, 
            text= '25:00',
            font=('Arial', 48, 'bold'),
            bg=COLORS['bg_dark'],
            fg=COLORS['accent']
        )
        self.timer_display.pack(pady=50)

        button_frame = tk.Frame(self, bg=COLORS['bg_dark'])
        button_frame.pack(pady=20)

        self.start_button = tk.Button(
            button_frame,
            text='▶︎Start',
            command=self.toggle_timer,
            font=('Arial', 12, 'bold'),
            bg=COLORS['accent'],
            fg=COLORS['bg_dark'],
            width=10,
            cursor='hand2',
            relief='flat'
        )
        self.start_button.pack(side='left', padx=10)

        self.reset_button = tk.Button(
            button_frame,
            text='↺Reset',
            command=self.reset_timer,
            font=('Arial', 12, 'bold'),
            bg=COLORS['accent'],
            fg=COLORS['bg_dark'],
            width=10,
            cursor='hand2',
            relief='flat'
        )
        self.reset_button.pack(side='left', padx=10)
    
    def toggle_timer(self):
        if not self.timer_running:
            self.timer_running = True
            self.start_button.config(text='⏸Pause')
            self.countdown()
        else:
            self.timer_running = False
            self.start_button.config(text='▸Start')

    def countdown(self):
        if self.timer_running and self.time_left > 0:
            mins = self.time_left // 60
            secs = self.time_left % 60

            self.timer_display.config(text=f"{mins:02d}:{secs:02d}")
            self.time_left -= 1
            self.after(1000, self.countdown)
        elif self.time_left == 0:
            self.timer_display.config(text='Done!', fg=COLORS['success'])
            self.timer_running=False
            self.start_button.config(text='Start')        

    def reset_timer(self):
        self.timer_running = False
        self.time_left = 25 * 60
        self.timer_display.config(text='25:00', fg=COLORS['accent'])
        self.start_button.config(text='Start')

if __name__ == '__main__':
    main()