import tkinter as tk
def calculate():
    m1 = int(e1.get())
    m2 = int(e2.get())
    m3 = int(e3.get())

    total = m1 + m2 + m3
    avg = total / 3
    if m1 < 35 or m2 < 35 or m3 < 35:
        grade = "ATKT"
    elif avg >= 90:
        grade = "A+"
    elif avg >= 75:
        grade = "A"
    elif avg >= 60:
        grade = "B"
    elif avg >= 50:
        grade = "C"
    else:
        grade = "Fail"

    label1.config(text="Total Marks: " + str(total))
    label2.config(text="Average Marks: " + str(round(avg)))
    label3.config(text="Grade: " + grade)

root = tk.Tk()
root.title("Student Grade Calculator")
root.geometry("300x300")

label4 = tk.Label(root, text="Subject 1")
label4.pack()
e1 = tk.Entry(root)
e1.pack()

label5 = tk.Label(root, text="Subject 2")
label5.pack()
e2 = tk.Entry(root)
e2.pack()

Label6 = tk.Label(root, text="Subject 3")
Label6.pack()
e3 = tk.Entry(root)
e3.pack()

button1 = tk.Button(root, text="Calculate", command=calculate)
button1.pack(pady=10)

label1 = tk.Label(root, text="")
label1.pack()

label2 = tk.Label(root, text="")
label2.pack()

label3 = tk.Label(root, text="")
label3.pack()

root.mainloop()