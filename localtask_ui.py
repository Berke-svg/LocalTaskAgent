"""Desktop dashboard for LocalTaskAgent. Run from the repository root."""
import tkinter as tk
from tkinter import ttk
from datetime import date
import calendar
import re
import os
from pathlib import Path

os.chdir(Path(__file__).resolve().parent)
from tools.task_tools import add_task, list_tasks, complete_task

LAVENDER, PURPLE, INK, TEAL, SKY, PALE = '#B9ACDD', '#786B94', '#3F5E6F', '#67919E', '#93B8C2', '#B5D6DC'
BG, WHITE, TEXT = '#F5F7FA', '#FFFFFF', '#253E4A'

class Dashboard(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('LocalTaskAgent | Your personal workspace')
        self.geometry('1180x760'); self.minsize(940, 650); self.configure(bg=BG)
        self.filter = 'All tasks'
        self.command = tk.StringVar()
        self.message = tk.StringVar(value='Ready to help. Try: add Read a chapter')
        self.sidebar = tk.Frame(self, bg=WHITE, width=205)
        self.sidebar.pack(side='left', fill='y'); self.sidebar.pack_propagate(False)
        self.label(self.sidebar, '✦  LocalTaskAgent', 16, INK, bold=True).pack(anchor='w', padx=17, pady=(28,4))
        self.label(self.sidebar, 'PERSONAL WORKSPACE', 9, PURPLE).pack(anchor='w', padx=18, pady=(0,30))
        self.nav = {}
        for name in ('Dashboard','All tasks','Pending','Completed'):
            b = self.button(self.sidebar, name, lambda n=name:self.navigate(n), WHITE, INK, anchor='w')
            b.pack(fill='x', padx=12, pady=4); self.nav[name]=b
        self.label(self.sidebar, 'LOCAL MODE', 10, PURPLE, bold=True).pack(side='bottom', pady=24)
        self.main = tk.Frame(self,bg=BG); self.main.pack(side='left',fill='both',expand=True,padx=25,pady=22)
        self.label(self.main,date.today().strftime('%A, %d %B'),10,INK,bg=BG).pack(anchor='w')
        self.label(self.main,'Hello, Berke',26,TEXT,bold=True,bg=BG).pack(anchor='w',pady=(5,0))
        self.label(self.main,'How can I help you today?',19,TEAL,bg=BG).pack(anchor='w',pady=(0,17))
        composer = tk.Frame(self.main,bg=PALE,padx=14,pady=12); composer.pack(fill='x')
        entry = tk.Entry(composer,textvariable=self.command,font=('Segoe UI',12),bg=WHITE,fg=TEXT,relief='flat')
        entry.pack(side='left',fill='x',expand=True,ipady=9,padx=(0,10)); entry.bind('<Return>',lambda e:self.send())
        self.button(composer,'✦  Ask Agent',self.send,PURPLE,WHITE).pack(side='right')
        self.label(self.main,'Commands: add <title>  •  list  •  complete <ID>',10,INK,bg=BG).pack(anchor='w',pady=(7,12))
        body=tk.Frame(self.main,bg=BG); body.pack(fill='both',expand=True)
        body.columnconfigure(0,weight=3); body.columnconfigure(1,weight=2); body.rowconfigure(0,weight=1)
        left=tk.Frame(body,bg=BG); left.grid(row=0,column=0,sticky='nsew',padx=(0,12))
        right=tk.Frame(body,bg=BG); right.grid(row=0,column=1,sticky='nsew')
        task=self.card(left,'My Tasks'); task.pack(fill='both',expand=True)
        style=ttk.Style(self); style.theme_use('clam'); style.configure('Treeview',background=WHITE,fieldbackground=WHITE,foreground=TEXT,rowheight=34,borderwidth=0,font=('Segoe UI',10)); style.configure('Treeview.Heading',background=PALE,foreground=INK,font=('Segoe UI',10,'bold'),relief='flat'); style.map('Treeview',background=[('selected',LAVENDER)],foreground=[('selected',TEXT)])
        self.tree=ttk.Treeview(task,columns=('id','title','status','due'),show='headings',selectmode='browse',height=7)
        for col,title,w in [('id','ID',42),('title','Task',180),('status','Status',90),('due','Due date',90)]:
            self.tree.heading(col,text=title); self.tree.column(col,width=w,minwidth=35,stretch=col=='title')
        self.tree.pack(fill='both',expand=True,pady=10)
        controls=tk.Frame(task,bg=WHITE); controls.pack(fill='x')
        self.button(controls,'+ Add task',self.add_dialog,PURPLE,WHITE).pack(side='left')
        self.button(controls,'Complete selected',self.complete_selected,PALE,INK).pack(side='left',padx=8)
        self.button(controls,'Refresh',self.refresh,WHITE,INK).pack(side='right')
        progress=self.card(left,'My Progress'); progress.pack(fill='x',pady=(12,0))
        self.progress_text=self.label(progress,'',12,INK,bold=True); self.progress_text.pack(anchor='w',pady=8)
        style.configure('Task.Horizontal.TProgressbar',troughcolor=PALE,background=TEAL,borderwidth=0)
        self.bar=ttk.Progressbar(progress,style='Task.Horizontal.TProgressbar',maximum=100); self.bar.pack(fill='x',pady=(0,8))
        overview=self.card(right,'Workspace Overview'); overview.pack(fill='x')
        self.stats=tk.Frame(overview,bg=WHITE); self.stats.pack(fill='x',pady=10)
        self.counts=[]
        for i,(name,color) in enumerate([('Total',PALE),('Pending',LAVENDER),('Done',SKY)]):
            f=tk.Frame(self.stats,bg=color,padx=8,pady=10); f.pack(side='left',fill='both',expand=True,padx=(0,5))
            n=self.label(f,'0',20,INK,bold=True,bg=color); n.pack(); self.counts.append(n); self.label(f,name,10,INK,bg=color).pack()
        cal=self.card(right,'Calendar'); cal.pack(fill='x',pady=12)
        today=date.today(); self.label(cal,today.strftime('%B %Y'),12,INK,bold=True).pack(anchor='w',pady=8)
        grid=tk.Frame(cal,bg=WHITE); grid.pack(fill='x')
        for i,d in enumerate(['Mon','Tue','Wed','Thu','Fri','Sat','Sun']):
            grid.columnconfigure(i,weight=1); self.label(grid,d,9,INK).grid(row=0,column=i,pady=3)
        for r,week in enumerate(calendar.monthcalendar(today.year,today.month),1):
            for c,d in enumerate(week):
                self.label(grid,str(d) if d else '',10,WHITE if d==today.day else TEXT,bg=PURPLE if d==today.day else WHITE).grid(row=r,column=c,sticky='nsew',ipady=5)
        response=self.card(right,'Agent Activity'); response.pack(fill='both',expand=True)
        tk.Label(response,textvariable=self.message,bg=PALE,fg=INK,font=('Segoe UI',11),wraplength=260,justify='left',padx=12,pady=12).pack(fill='x',pady=12)
        self.navigate('Dashboard')

    def label(self,parent,text,size,color,bold=False,bg=None):
        return tk.Label(parent,text=text,font=('Segoe UI',size,'bold' if bold else 'normal'),fg=color,bg=bg or parent.cget('bg'))
    def button(self,parent,text,action,bg,fg,anchor='center'):
        return tk.Button(parent,text=text,command=action,bg=bg,fg=fg,activebackground=LAVENDER,activeforeground=TEXT,relief='flat',bd=0,padx=12,pady=9,font=('Segoe UI',10,'bold'),cursor='hand2',anchor=anchor)
    def card(self,parent,title):
        f=tk.Frame(parent,bg=WHITE,padx=15,pady=14,highlightbackground='#E1E7EC',highlightthickness=1)
        self.label(f,title,13,INK,bold=True).pack(anchor='w'); return f
    def navigate(self,name):
        self.filter='All tasks' if name=='Dashboard' else name
        for key,b in self.nav.items(): b.configure(bg=LAVENDER if key==name else WHITE)
        self.refresh()
    def refresh(self):
        try: rows=list_tasks()
        except Exception as exc: self.message.set(str(exc)); return
        done=sum(str(row[3]).lower()=='completed' for row in rows)
        for widget,value in zip(self.counts,[len(rows),len(rows)-done,done]): widget.configure(text=str(value))
        pct=round(100*done/len(rows)) if rows else 0
        self.bar['value']=pct; self.progress_text.configure(text=f'{done} of {len(rows)} tasks completed  •  {pct}%')
        self.tree.delete(*self.tree.get_children())
        for task_id,title,due,status,created in rows:
            completed=str(status).lower()=='completed'
            if self.filter=='Completed' and not completed: continue
            if self.filter=='Pending' and completed: continue
            self.tree.insert('', 'end',values=(task_id,title,'Completed' if completed else 'Pending',due or '—'))
    def act(self,action):
        try: self.message.set(str(action())); self.refresh()
        except Exception as exc: self.message.set(f'Error: {exc}')
    def send(self):
        command=self.command.get().strip()
        if command.lower().startswith('add ') and command[4:].strip(): self.act(lambda:add_task(command[4:].strip()))
        elif command.lower() in ('list','list tasks','list my tasks'): self.navigate('All tasks'); self.message.set('Showing all tasks.')
        elif (match:=re.fullmatch(r'complete\s+(?:task\s+)?(\d+)',command,re.I)): self.act(lambda:complete_task(int(match.group(1))))
        else: self.message.set('Try add <title>, list, or complete <ID>.'); return
        self.command.set('')
    def add_dialog(self):
        from tkinter.simpledialog import askstring
        title=askstring('Add task','Task title:',parent=self)
        if title and title.strip(): self.act(lambda:add_task(title.strip()))
    def complete_selected(self):
        selected=self.tree.selection()
        if not selected: self.message.set('Select a task first.'); return
        task_id=int(self.tree.item(selected[0],'values')[0]); self.act(lambda:complete_task(task_id))

if __name__=='__main__':
    Dashboard().mainloop()
