import tkinter as tk

def calculate_km():
    miles = float(miles_input.get().strip() or 0)
    km = miles * 1.60934
    km_val_label['text'] = round(km,1)

window = tk.Tk()
window.title('Miles to Km Converter')
window.minsize(300, 100)
window.config(padx=20, pady=20)

#miles text box
miles_input = tk.Entry()
miles_input.insert(0, "0")
# miles_input.config(width=10)
miles_input.grid(row=0, column=1)

#miles label
miles_label = tk.Label(window, text='Miles')
miles_label.grid(row=0, column=2)

#isequalto label
is_equal_label = tk.Label(window, text='is equal to')
is_equal_label.grid(row=1, column=0)

#km_val_label label
km_val_label = tk.Label(window, text='0')
km_val_label.grid(row=1, column=1)

#isequalto label
km_label = tk.Label(window, text='Km')
km_label.grid(row=1, column=2)

#button
button = tk.Button(window, text="Calculate", command=calculate_km)
# button.pack()
button.grid(row=2, column=1)

window.mainloop()