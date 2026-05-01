import tkinter as tk
from tkinter import messagebox,simpledialog
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
total_seconds=0
timer_running=False
def update_timer():
    global total_seconds,timer_running
    if timer_running:
        total_seconds=total_seconds+1
        h=total_seconds//3600
        m=(total_seconds%3600)//60
        s=total_seconds%60
        time_string=f"{h:02}:{m:02}:{s:02}"
        timer_label.config(text=time_string)
        root.after(1000,update_timer)
def press_start():
    global timer_running
    if timer_running==False:
        task=task_entry.get().strip()
        vibe=vibe_var.get()
        if task=="" or vibe=="Select Vibe":
            messagebox.showwarning("Error","Please fill in the task and vibe!")
            return
        timer_running=True
        update_timer()
def press_stop():
    global timer_running,total_seconds
    if timer_running==False and total_seconds==0:
        messagebox.showinfo("Note","Start the timer first!")
        return
    timer_running=False
    done=messagebox.askyesno("Syncro","Did you finish?")
    focus_level=simpledialog.askinteger("Focus","Focus rating (1-10):",minvalue=1,maxvalue=10)
    if focus_level is not None:
        if done==True:
            status="Completed"
            advice="Great work! Take a break."
        else:
            status="Pending"
            tips_list=["Drink water","Stretch","Try different music","Deep breaths"]
            advice="Tip: "+np.random.choice(tips_list)
        messagebox.showinfo("Advice",advice)
        new_row={"Task":[task_entry.get()],"Vibe":[vibe_var.get()],"Focus":[focus_level],"Status":[status]}
        df_new=pd.DataFrame(new_row)
        try:
            pd.read_csv("syncro_data.csv")
            df_new.to_csv("syncro_data.csv",mode='a',index=False,header=False)
        except:
            df_new.to_csv("syncro_data.csv",index=False)
        task_entry.delete(0,tk.END)
        vibe_var.set("Select Vibe")
        total_seconds=0
        timer_label.config(text="00:00:00")
        messagebox.showinfo("Saved","Data added to history.")
def show_graphs():
    try:
        my_data=pd.read_csv("syncro_data.csv")
        plt.figure(figsize=(10,5))
        plt.subplot(1,2,1)
        avg_focus=my_data.groupby("Vibe")["Focus"].mean()
        avg_focus.plot(kind='bar',color='lightblue')
        plt.title("Average Focus")
        plt.ylabel("Rating")
        plt.subplot(1,2,2)
        my_data['Group']=my_data['Vibe']+" ("+my_data['Status']+")"
        counts=my_data['Group'].value_counts()
        my_colors=['pink','lightgreen','orange', 'violet']
        counts.plot(kind='pie',autopct='%1.1f%%',colors=my_colors)
        plt.title("Sessions Breakdown")
        plt.ylabel("")
        plt.tight_layout()
        plt.show()
    except:
        messagebox.showwarning("Oops","No data saved yet!")
root=tk.Tk()
root.title("Syncro: Vibe and Focus Analyzer")
root.geometry("400x600")
root.configure(bg="pink")
tk.Label(root,text="SYNCRO",font=("Arial",26,"bold"),bg="pink").pack(pady=20)
tk.Label(root,text="Enter Task:",bg="pink").pack()
task_entry=tk.Entry(root,font=("Arial",12))
task_entry.pack(pady=5)
vibe_var=tk.StringVar(root)
vibe_var.set("Select Vibe")
vibe_list=["Soft Music","Silence","Cafe","Nature"]
vibe_menu=tk.OptionMenu(root,vibe_var,*vibe_list)
vibe_menu.pack(pady=10)
timer_label=tk.Label(root,text="00:00:00",font=("Arial",30),bg="pink")
timer_label.pack(pady=30)
tk.Button(root,text="START",width=15,bg="white",command=press_start).pack(pady=5)
tk.Button(root,text="STOP & SAVE",width=15,bg="white",command=press_stop).pack(pady=5)
tk.Button(root,text="ANALYSIS",width=15,bg="white",command=show_graphs).pack(pady=20)
root.mainloop()
