import tkinter as tk
from tkinter import ttk

def submit():
 name = E_name.get()
 dob = E_dob.get()
 gender = Gvalue.get()
 pointer = S_pointer.get()
 languages = []
 for i in range(3):
  if(LangValues[i].get() == 1):
   languages.append(Lang_labels[i])
 languages = ", ".join(languages)

 T_result.delete(1.0, tk.END)
 T_result.insert(tk.END, f"Name: {name}\n")
 T_result.insert(tk.END, f"Gender: {gender}\n")
 T_result.insert(tk.END, f"Date of Birth: {dob}\n")
 T_result.insert(tk.END, f"Languages: {languages}\n")
 T_result.insert(tk.END, f"Pointer: {pointer}\n")

# Creating the main window
main = tk.Tk()
main.geometry("500x700")
main.title("Student Information Form")

# Creating label & input feild for name
L_name = tk.Label(main, text="Name:").pack()
E_name = tk.Entry(main)
E_name.pack()

# Creating radio buttons & labels for gender
L_gender = tk.Label(main, text="Gender").pack()
Gvalue = tk.StringVar()
R_genderM = tk.Radiobutton(main, text="Male",variable=Gvalue, value="Male").pack()
R_genderW = tk.Radiobutton(main, text="Female",variable=Gvalue, value="Female").pack()
R_genderO = tk.Radiobutton(main, text="Other",variable=Gvalue, value="Wallmart Bag").pack()

# Creating label & input field for date of birth
L_dob = tk.Label(main, text="Date of birth(DD-MM-YYYY):").pack()
E_dob = tk.Entry(main)
E_dob.pack()

# Creating a label & checkbox list for languages
L_lang = tk.Label(main, text="Languages you know:").pack()
Lang_labels = ["English", "Hindi", "Marathi"]
LangValues = [tk.IntVar() for _ in range(3)]
CB_langE = tk.Checkbutton(main, text=Lang_labels[0], variable=LangValues[0]).pack()
CB_langH = tk.Checkbutton(main, text=Lang_labels[1], variable=LangValues[1]).pack()
CB_langM = tk.Checkbutton(main, text=Lang_labels[2], variable=LangValues[2]).pack()

# Creating a label & a slider for pointer
L_pointer = tk.Label(main, text="Your pointer:").pack()
S_pointer = ttk.Scale(main, from_=1, to=10, orient=tk.HORIZONTAL)
S_pointer.pack()

# Creating submit button
B_submit = tk.Button(main, text="Submit", command=submit).pack()

# Creating display text field
T_result = tk.Text(main, width=40, height=15)
T_result.pack()

main.mainloop()