import tkinter as tk
from tkinter import ttk,messagebox

class RestaurantApp:
    def __init__(self,root):
        self.root=root
        self.root.title("Restaurant App")
        self.root.geometry("500x400")
        
        self.menu={
            "burger":3,
            "pizza":4,
            "fries":2,
            "drinks":1
            
        }
        self.entries={}
        
        ttk.Label(
        root,
        text="restaurant order management",
        font=("Arial",16,"bold")    
        ).pack(pady=10)
        
        frame=ttk.Frame(root)
        frame.pack()
        
        for item,price in self.menu.items():
            row=ttk.Frame(frame)
            row.pack(pady=5)
            
            ttk.Label(
            row,
            text=f"{item} (${price})",
            width=20
            ).pack(side="left")
            
            entry=ttk.Entry(row,width=5)
            entry.pack(side="left")
            self.entries[item]=entry
        ttk.Button(
            root,
            text="place order",
            command=self.place_order
        ).pack(pady=20)
    def place_order(self):
        total=0
        summary="order summary:\n"
        for item,entry in self.entries.items():
            qty=entry.get()
            if qty.isdigit():
                qty=int(qty)
                if qty>0:
                    cost=qty*self.menu[item]
                    total+=cost
                    summary+=f"{item}: {qty} x ${self.menu[item]} = ${cost}\n"
        if total>0:
            summary+=f"\ntotal: ${total}"
            messagebox.showinfo("order placed",summary)
        else:
            messagebox.showerror("invalid order", "please enter a valid quantity for at least one item.")
root=tk.Tk()
app=RestaurantApp(root)
root.mainloop()