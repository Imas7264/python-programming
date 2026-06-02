import mysql.connector
from tkinter import *
from tkinter import messagebox as MB

db = mysql.connector.connect(
 host = "127.0.0.1",
 user = "root",
 password = "123456",
 database = "student"
)

mycur = db.cursor()


def create():
 adno = AdNo_var.get()
 name = Name_var.get()
 _class = Class_var.get()
 mobno = MobNo_var.get()

 if not adno or not name or not _class or not mobno:
  MB.showerror("ERROR", "Please enter all details")
  return

 mycur.execute("insert into Students values (%s, %s, %s, %s)", (adno, name, _class, mobno))
 MB.showinfo("Success", "Record inserted successfully.")
 db.commit()
 clear()


def read():
 adno = AdNo_var.get()
 if adno == '':
  MB.showerror("ERROR", "Please enter admission number!!!")
  return
 
 mycur.execute("select * from Students where Admission_No=%s", (adno, ))
 result = mycur.fetchone()

 if result:
  AdNo_var.set(result[0])
  Name_var.set(result[1])
  Class_var.set(result[2])
  MobNo_var.set(result[3])
 else:
  MB.showerror("ERROR", "No such student exists!!!")


def update():
 adno = AdNo_var.get()
 name = Name_var.get()
 _class = Class_var.get()
 mobno = MobNo_var.get()

 if not adno or not name or not _class or not mobno:
  MB.showerror("ERROR", "Please enter all details")
  return

 mycur.execute("update Students set Name=%s, Class=%s, Mobile_No=%s where Admission_No=%s", (name, _class, mobno, adno))
 MB.showinfo("Success", "Record updated successfully")
 db.commit()
 clear()


def delete():
 adno = AdNo_var.get()
 if adno == '':
  MB.showerror("ERROR", "Please enter admission number!!!")
  return
 
 confirm = MB.askyesno("Confirm", "Are you sure?")
 if confirm:
  mycur.execute("delete from Students where Admission_No=%s", (adno, ))
  db.commit()
  clear()
  MB.showinfo("Success", "Record deleted successfully")


def clear():
 AdNo_var.set('')
 Name_var.set('')
 Class_var.set('')
 MobNo_var.set('')


main = Tk()
main.geometry("265x300")
main.title("Student Information Form")

L_AdNo = Label(main, text="Admission No.: ").grid(row = 0, column = 0, padx=10, pady=10)
AdNo_var = StringVar()
E_AdNo = Entry(main, textvariable=AdNo_var).grid(row = 0, column = 1, padx=10, pady=10)

L_Name = Label(main, text="Name: ").grid(row = 2, column = 0, padx=10, pady=10)
Name_var = StringVar()
E_Name = Entry(main, textvariable=Name_var).grid(row = 2, column = 1, padx=10, pady=10)

L_Class = Label(main, text="Class: ").grid(row = 4, column = 0, padx=10, pady=10)
Class_var = StringVar()
E_Class = Entry(main, textvariable=Class_var).grid(row = 4, column = 1, padx=10, pady=10)

L_MobNo = Label(main, text="Mobile No. : ").grid(row = 6, column = 0, padx=10, pady=10)
MobNo_var = StringVar()
E_MobNo = Entry(main, textvariable=MobNo_var).grid(row = 6, column = 1, padx=10, pady=10)

B_Create = Button(main, text="Create", command=create, width=10).grid(row=9, column=0, padx=10, pady=10)
B_Read = Button(main, text="Read", command=read, width=10).grid(row=9, column=1, padx=10, pady=10)
B_Update = Button(main, text="Update", command=update, width=10).grid(row=10, column=0, padx=10, pady=10)
B_Delete = Button(main, text="Delete", command=delete, width=10).grid(row=10, column=1, padx=10, pady=10)
B_Clear = Button(main, text="Clear", command=clear, width=10).grid(row=11, columnspan=2, column=0)

main.mainloop()

mycur.close()
db.close()