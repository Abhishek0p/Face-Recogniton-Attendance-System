from tkinter import *
from tkinter import ttk
from tkinter import filedialog
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector 
import cv2
import os
import numpy as np
from train import train
from datetime import datetime     
import csv

mydata=[]
class AttendanceWindow:
    
    def __init__(self, root):

        self.root = root
        self.root.state('zoomed') 
        self.root.title("attendance system")
        self.root.configure(bg="#F0F0F0")
        title_lbl = Label(self.root, text="ATTENDANCE SYSTEM", font=("verdana", 35, "bold"), bg="darkslategray", fg="white")   
        title_lbl.pack(side=TOP, fill=X)

        #variables
        self.var_attendance_id=StringVar()
        self.var_roll=StringVar()
        self.var_name=StringVar()
        self.var_department=StringVar()
        self.var_time=StringVar()
        self.var_date=StringVar()
        self.var_attendance_status=StringVar()


        img_top = Image.open(r"C:\projects\face-regonition\images\attendance.png")
        img_top = img_top.resize((300,300), Image.Resampling.LANCZOS)  
        img_top = ImageTk.PhotoImage(img_top)

        main_frame = Frame(self.root, bd=2, bg="white")
        main_frame.place(x=0, y=70, width=1600, height=800)

        Left_frame=LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE, text="Attendance Details", font=("verdana", 12, "bold"))
        Left_frame.place(x=10, y=10, width=780, height=600)

        Right_frame=LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE, text="student Details", font=("verdana", 12, "bold"))
        Right_frame.place(x=800, y=10, width=780, height=600)

        Left_inside_frame=LabelFrame(Left_frame, bd=2, bg="white", relief=RIDGE)
        Left_inside_frame.place(x=10, y=10, width=760, height=580)
        

        #labeled entry
        attendance_id_label=Label(Left_inside_frame,text="Attendance ID", font=("verdana", 12, "bold"), bg="white")
        attendance_id_label.grid(row=0, column=0, padx=10, pady=5,sticky=W)

        attendance_id_entry=Entry(Left_inside_frame, width=20, font=("verdana", 12, "bold"), textvariable=self.var_attendance_id)
        attendance_id_entry.grid(row=0, column=1, padx=10, pady=5,sticky=W)

        roll_label=Label(Left_inside_frame, text="Roll No", font=("verdana", 12, "bold"), bg="white")
        roll_label.grid(row=0, column=2, padx=10, pady=5,sticky=W)

        roll_entry=Entry(Left_inside_frame, width=15, font=("verdana", 12, "bold"),textvariable=self.var_roll)
        roll_entry.grid(row=0, column=3, padx=10, pady=5,sticky=W)

        name_label=Label(Left_inside_frame, text="Name", font=("verdana", 12, "bold"), bg="white")
        name_label.grid(row=1, column=0, padx=10, pady=5,sticky=W)

        name_entry=Entry(Left_inside_frame, width=20, font=("verdana", 12, "bold"), textvariable=self.var_name)
        name_entry.grid(row=1, column=1, padx=10, pady=5,sticky=W)

    

        department_label=Label(Left_inside_frame, text="Department", font=("verdana", 12, "bold"), bg="white")
        department_label.grid(row=1, column=2, padx=10, pady=5,sticky=W)

        department_entry=Entry(Left_inside_frame, width=15, font=("verdana", 12, "bold"), textvariable=self.var_department )
        department_entry.grid(row=1, column=3, padx=10, pady=5,sticky=W)

        #time
        time_label=Label(Left_inside_frame, text="Time", font=("verdana", 12, "bold"), bg="white")
        time_label.grid(row=2, column=0, padx=10, pady=5,sticky=W)

        time_entry=Entry(Left_inside_frame, width=15, font=("verdana", 12, "bold"), textvariable=self.var_time)
        time_entry.grid(row=2, column=1, padx=10, pady=5,sticky=W)

        #date
        datelabel=Label(Left_inside_frame, text="Date", font=("verdana", 12, "bold"), bg="white")
        datelabel.grid(row=2, column=2, padx=10, pady=5,sticky=W)

        date_entry=Entry(Left_inside_frame, width=15, font=("verdana", 12, "bold"), textvariable=self.var_date)
        date_entry.grid(row=2, column=3, padx=10, pady=5,sticky=W)
        
        #attendance status
        attendance_status_label=Label(Left_inside_frame, text="Attendance Status", font=("verdana", 12, "bold"), bg="white")
        attendance_status_label.grid(row=3, column=0, padx=10, pady=5,sticky=W)

        attendance_status_combo=ttk.Combobox(Left_inside_frame, font=("verdana", 12, "bold"), state="readonly", width=18,textvariable=self.var_attendance_status)
        attendance_status_combo["values"]=("Status", "Present", "Absent")
        attendance_status_combo.grid(row=3, column=1, padx=10, pady=5,sticky=W)
    

        #buttons_frame
        btn_frame=Frame(Left_inside_frame, bd=2, relief=RIDGE, bg="white")
        btn_frame.place(x=10, y=400, width=740, height=150)

        import_btn=Button(btn_frame,command=self.ImportCsv, text="Import csv", width=15, font=("verdana", 12, "bold"), bg="darkslategray", fg="white")
        import_btn.grid(row=0, column=0, padx=10, pady=10)

        export_btn=Button(btn_frame, command=self.exportCsv, text="Export csv", width=15, font=("verdana", 12, "bold"), bg="darkslategray", fg="white")
        export_btn.grid(row=0, column=1, padx=10, pady=10)

        update_btn=Button(btn_frame, command=self.update_data, text="Update", width=15, font=("verdana", 12, "bold"), bg="darkslategray", fg="white")
        update_btn.grid(row=0, column=2, padx=10, pady=10)

        reset_btn=Button(btn_frame, command=self.reset_data, text="Reset", width=15, font=("verdana", 12, "bold"), bg="darkslategray", fg="white")
        reset_btn.grid(row=0, column=3, padx=10, pady=10)

        
        #table_frame
        table_frame=Frame(Right_frame, bd=2, relief=RIDGE, bg="white")
        table_frame.place(x=10, y=10, width=700, height=505)

        #scroll bar
        Scroll_x=ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        Scroll_y=ttk.Scrollbar(table_frame, orient=VERTICAL)

        self.attendance_table=ttk.Treeview(table_frame, column=("id", "roll", "name", "department", "time", "date", "status"), xscrollcommand=Scroll_x.set, yscrollcommand=Scroll_y.set)
        Scroll_x.pack(side=BOTTOM, fill=X)
        Scroll_y.pack(side=RIGHT, fill=Y)
        Scroll_x.config(command=self.attendance_table.xview)
        Scroll_y.config(command=self.attendance_table.yview)
        self.attendance_table.heading("id", text="Attendance ID")
        self.attendance_table.heading("roll", text="Roll No")
        self.attendance_table.heading("name", text="Name")
        self.attendance_table.heading("department", text="Department")
        self.attendance_table.heading("time", text="Time")
        self.attendance_table.heading("date", text="Date")
        self.attendance_table.heading("status", text="Attendance Status")

        self.attendance_table["show"]="headings"

        self.attendance_table.pack(fill=BOTH, expand=1)
        self.attendance_table.bind("<ButtonRelease>", self.get_cursor)

    #fetch data
    def fetch_data(self,rows):
        self.attendance_table.delete(*self.attendance_table.get_children())
        for i in rows:
            self.attendance_table.insert("", END, values=i)

    def ImportCsv(self):
        global mydata
        mydata.clear()  # Clear existing data before importing new data
        fln=filedialog.askopenfilename(initialdir=os.getcwd(), title="Open CSV", filetypes=(("CSV File", "*.csv"), ("All File", "*.*")), parent=self.root)
        with open(fln) as myfile:
            csvread=csv.reader(myfile, delimiter=",")
            for i in csvread:
                mydata.append(i)
            self.fetch_data(mydata)
            
    def exportCsv(self):
        try:
            if len(mydata) < 1:
                messagebox.showerror("No Data", "No data available to export", parent=self.root)
                return
            fln=filedialog.asksaveasfilename(initialdir=os.getcwd(), title="Save CSV", filetypes=(("CSV File", "*.csv"), ("All File", "*.*")), parent=self.root)
            with open(fln, mode="w", newline="") as myfile:
                exp_write=csv.writer(myfile, delimiter=",")
                for i in mydata:
                    exp_write.writerow(i)
                messagebox.showinfo("Data Exported", f"Your data has been exported to {os.path.basename(fln)} successfully.", parent=self.root)
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred while exporting data: {str(e)}", parent=self.root)
    def update_data(self):
        global mydata
        if len(mydata) < 1:
            messagebox.showerror("Error", "No data available to update.", parent=self.root)
            return
            
        selected_item = self.attendance_table.focus()
        if not selected_item:
            messagebox.showerror("Error", "Please select a record from the table to update.", parent=self.root)
            return
            
        att_id = self.var_attendance_id.get()
        roll = self.var_roll.get()
        name = self.var_name.get()
        dep = self.var_department.get()
        time = self.var_time.get()
        date = self.var_date.get()
        status = self.var_attendance_status.get()
        
        if att_id == "" or roll == "" or name == "" or dep == "" or time == "" or date == "" or status == "" or status == "Status":
            messagebox.showerror("Error", "All fields are required.", parent=self.root)
            return
            
        try:
            update = messagebox.askyesno("Update", "Do you want to update this attendance record?", parent=self.root)
            if update > 0:
                idx = self.attendance_table.index(selected_item)
                if idx < len(mydata):
                    mydata[idx] = [att_id, roll, name, dep, time, date, status]
                    self.fetch_data(mydata)
                    messagebox.showinfo("Success", "Attendance details updated successfully.", parent=self.root)
                else:
                    messagebox.showerror("Error", "Error updating: Data index mismatch.", parent=self.root)
        except Exception as e:
            messagebox.showerror("Error", f"Due to: {str(e)}", parent=self.root)

    def reset_data(self):
        self.var_attendance_id.set("")
        self.var_roll.set("")
        self.var_name.set("")
        self.var_department.set("")
        self.var_time.set("")
        self.var_date.set("")
        self.var_attendance_status.set("Status")

    def get_cursor(self, event=""):
        cursor_row=self.attendance_table.focus()
        content=self.attendance_table.item(cursor_row)
        rows=content["values"]
        self.var_attendance_id.set(rows[0])
        self.var_roll.set(rows[1])
        self.var_name.set(rows[2])
        self.var_department.set(rows[3])
        self.var_time.set(rows[4])
        self.var_date.set(rows[5])
        self.var_attendance_status.set(rows[6])


if __name__ == "__main__":
    root = Tk()
    app = AttendanceWindow(root)
    root.mainloop()