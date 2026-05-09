import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from datetime import datetime

DATA_FILE = "transactions.json"


class FinanceApp(tk.Tk):

    def __init__(self):
        super().__init__()

        self.title("💰 Family Finance Management System")
        self.geometry("1550x850")
        self.configure(bg="#121212")

        self.daily_budget = 5000
        self.saving_goal = 100000

        self.transactions = self.load_transactions()

        self.selected_index = None

        self.setup_styles()
        self.create_ui()
        self.refresh_table()

   
    # STYLES
    

    def setup_styles(self):

        style = ttk.Style()

        style.theme_use("clam")

        # TREEVIEW BODY
        style.configure(
            "Treeview",
            background="#1e1e1e",
            foreground="white",
            fieldbackground="#1e1e1e",
            rowheight=38,
            font=("Segoe UI", 10),
            borderwidth=0
        )

        # TREEVIEW HEADER
        style.configure(
            "Treeview.Heading",
            background="#2c2c2c",
            foreground="white",
            font=("Segoe UI", 11, "bold"),
            relief="flat",
            borderwidth=0
        )

        # FIX HOVER / SELECTION
        style.map(
            "Treeview",
            background=[
                ("selected", "#4CAF50"),
                ("active", "#1e1e1e")
            ],
            foreground=[
                ("selected", "white"),
                ("active", "white")
            ]
        )

        style.map(
            "Treeview.Heading",
            background=[("active", "#3a3a3a")],
            foreground=[("active", "white")]
        )

    
    # LOAD DATA
    

    def load_transactions(self):

        if not os.path.exists(DATA_FILE):
            return []

        with open(DATA_FILE, "r") as f:
            return json.load(f)

   
    # SAVE DATA
   

    def save_transactions(self):

        with open(DATA_FILE, "w") as f:
            json.dump(self.transactions, f, indent=4)

    
    # UI
   

    def create_ui(self):

        # TITLE

        title = tk.Label(
            self,
            text="💰 Family Finance Management System",
            font=("Segoe UI", 28, "bold"),
            bg="#121212",
            fg="white"
        )
        title.pack(pady=20)

        # INPUT FRAME

        top_frame = tk.Frame(
            self,
            bg="#1e1e1e"
        )
        top_frame.pack(fill="x", padx=20, pady=10)

        # TYPE

        tk.Label(
            top_frame,
            text="Type",
            bg="#1e1e1e",
            fg="white",
            font=("Segoe UI", 10, "bold")
        ).grid(row=0, column=0, padx=8, pady=5)

        self.type_var = ttk.Combobox(
            top_frame,
            values=["Income", "Expense"],
            state="readonly",
            width=15
        )
        self.type_var.grid(row=1, column=0, padx=8)

        # AMOUNT

        tk.Label(
            top_frame,
            text="Amount",
            bg="#1e1e1e",
            fg="white",
            font=("Segoe UI", 10, "bold")
        ).grid(row=0, column=1, padx=8)

        self.amount_entry = tk.Entry(
            top_frame,
            width=18,
            font=("Segoe UI", 10)
        )
        self.amount_entry.grid(row=1, column=1, padx=8)

        # CATEGORY

        tk.Label(
            top_frame,
            text="Category",
            bg="#1e1e1e",
            fg="white",
            font=("Segoe UI", 10, "bold")
        ).grid(row=0, column=2, padx=8)

        self.category_var = ttk.Combobox(
            top_frame,
            values=[
                "Salary",
                "Food",
                "Bills",
                "Shopping",
                "Travel",
                "Medicine",
                "Rent",
                "Entertainment"
            ],
            width=18
        )
        self.category_var.grid(row=1, column=2, padx=8)

        # FAMILY MEMBER

        tk.Label(
            top_frame,
            text="Family Member",
            bg="#1e1e1e",
            fg="white",
            font=("Segoe UI", 10, "bold")
        ).grid(row=0, column=3, padx=8)

        self.member_var = ttk.Combobox(
            top_frame,
            values=[
                "Father",
                "Mother",
                "Brother",
                "Me"
            ],
            width=18
        )
        self.member_var.grid(row=1, column=3, padx=8)

        # DESCRIPTION

        tk.Label(
            top_frame,
            text="Description",
            bg="#1e1e1e",
            fg="white",
            font=("Segoe UI", 10, "bold")
        ).grid(row=0, column=4, padx=8)

        self.description_entry = tk.Entry(
            top_frame,
            width=25,
            font=("Segoe UI", 10)
        )
        self.description_entry.grid(row=1, column=4, padx=8)

        # BUTTON FRAME

        button_frame = tk.Frame(
            top_frame,
            bg="#1e1e1e"
        )
        button_frame.grid(row=1, column=5, padx=10)

        # ADD BUTTON

        add_btn = tk.Button(
            button_frame,
            text="➕ Add",
            bg="#4CAF50",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            width=10,
            relief="flat",
            command=self.add_transaction
        )
        add_btn.pack(side="left", padx=5)

        # UPDATE BUTTON

        update_btn = tk.Button(
            button_frame,
            text="✏ Update",
            bg="#ff9800",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            width=10,
            relief="flat",
            command=self.update_transaction
        )
        update_btn.pack(side="left", padx=5)

        # DELETE BUTTON

        delete_btn = tk.Button(
            button_frame,
            text="🗑 Delete",
            bg="#f44336",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            width=10,
            relief="flat",
            command=self.delete_transaction
        )
        delete_btn.pack(side="left", padx=5)

        # SEARCH FRAME

        search_frame = tk.Frame(
            self,
            bg="#121212"
        )
        search_frame.pack(fill="x", padx=25, pady=10)

        tk.Label(
            search_frame,
            text="🔍 Search",
            bg="#121212",
            fg="white",
            font=("Segoe UI", 11, "bold")
        ).pack(side="left", padx=5)

        self.search_entry = tk.Entry(
            search_frame,
            width=35,
            font=("Segoe UI", 10)
        )
        self.search_entry.pack(side="left", padx=10)

        search_btn = tk.Button(
            search_frame,
            text="Search",
            bg="#2196F3",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            command=self.search_transaction
        )
        search_btn.pack(side="left", padx=5)

        show_all_btn = tk.Button(
            search_frame,
            text="Show All",
            bg="#9E9E9E",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            command=self.refresh_table
        )
        show_all_btn.pack(side="left", padx=5)

        # SUMMARY FRAME

        summary_frame = tk.Frame(
            self,
            bg="#121212"
        )
        summary_frame.pack(fill="x", padx=20, pady=15)

        # TODAY CARD

        self.today_card = tk.Label(
            summary_frame,
            text="Today's Report",
            bg="#1976D2",
            fg="white",
            width=35,
            height=6,
            font=("Segoe UI", 11, "bold")
        )
        self.today_card.pack(side="left", padx=10)

        # MONTH CARD

        self.month_card = tk.Label(
            summary_frame,
            text="Monthly Report",
            bg="#7B1FA2",
            fg="white",
            width=35,
            height=6,
            font=("Segoe UI", 11, "bold")
        )
        self.month_card.pack(side="left", padx=10)

        # GOAL CARD

        self.goal_card = tk.Label(
            summary_frame,
            text="Saving Goal",
            bg="#388E3C",
            fg="white",
            width=35,
            height=6,
            font=("Segoe UI", 11, "bold")
        )
        self.goal_card.pack(side="left", padx=10)

        # TABLE FRAME

        table_frame = tk.Frame(
            self,
            bg="#1e1e1e"
        )
        table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=15
        )

        columns = (
            "Type",
            "Amount",
            "Category",
            "Member",
            "Description",
            "Date"
        )

        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        for col in columns:

            self.tree.heading(col, text=col)

            self.tree.column(
                col,
                anchor="center",
                width=220
            )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.tree.yview
        )

        self.tree.configure(
            yscrollcommand=scrollbar.set
        )

        self.tree.pack(
            side="left",
            fill="both",
            expand=True
        )

        # ZEBRA ROW COLORS

        self.tree.tag_configure(
            "oddrow",
            background="#1f1f1f",
            foreground="white"
        )

        self.tree.tag_configure(
            "evenrow",
            background="#2a2a2a",
            foreground="white"
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.tree.bind(
            "<<TreeviewSelect>>",
            self.select_transaction
        )

    
    # ADD TRANSACTION
   

    def add_transaction(self):

        t_type = self.type_var.get()
        amount = self.amount_entry.get()
        category = self.category_var.get()
        member = self.member_var.get()
        description = self.description_entry.get()

        if not t_type or not amount or not category or not member:

            messagebox.showerror(
                "Error",
                "Please fill all fields."
            )
            return

        try:
            amount = float(amount)

            if amount <= 0:
                raise ValueError

        except:

            messagebox.showerror(
                "Error",
                "Invalid amount."
            )
            return

        transaction = {
            "type": t_type,
            "amount": amount,
            "category": category,
            "member": member,
            "description": description,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        self.transactions.append(transaction)

        self.save_transactions()

        self.refresh_table()

        self.clear_inputs()

        messagebox.showinfo(
            "Success",
            "Transaction Added Successfully!"
        )

    
    # SELECT TRANSACTION
    

    def select_transaction(self, event):

        selected = self.tree.selection()

        if selected:

            item = selected[0]

            self.selected_index = self.tree.index(item)

            values = self.tree.item(item, "values")

            self.type_var.set(values[0])

            amount = values[1].replace("Rs", "")

            self.amount_entry.delete(0, tk.END)
            self.amount_entry.insert(0, amount)

            self.category_var.set(values[2])

            self.member_var.set(values[3])

            self.description_entry.delete(0, tk.END)
            self.description_entry.insert(0, values[4])

    
    # UPDATE TRANSACTION
  

    def update_transaction(self):

        if self.selected_index is None:

            messagebox.showwarning(
                "Warning",
                "Please select transaction."
            )
            return

        try:
            amount = float(self.amount_entry.get())

        except:

            messagebox.showerror(
                "Error",
                "Invalid amount."
            )
            return

        self.transactions[self.selected_index] = {
            "type": self.type_var.get(),
            "amount": amount,
            "category": self.category_var.get(),
            "member": self.member_var.get(),
            "description": self.description_entry.get(),
            "date": self.transactions[self.selected_index]["date"]
        }

        self.save_transactions()

        self.refresh_table()

        self.clear_inputs()

        messagebox.showinfo(
            "Updated",
            "Transaction Updated!"
        )

    
    # DELETE TRANSACTION
    

    def delete_transaction(self):

        selected = self.tree.selection()

        if not selected:

            messagebox.showwarning(
                "Warning",
                "Select transaction first."
            )
            return

        item = selected[0]

        index = self.tree.index(item)

        del self.transactions[index]

        self.save_transactions()

        self.refresh_table()

        self.clear_inputs()

        messagebox.showinfo(
            "Deleted",
            "Transaction Deleted!"
        )

    
    # SEARCH
    

    def search_transaction(self):

        keyword = self.search_entry.get().lower()

        for row in self.tree.get_children():
            self.tree.delete(row)

        count = 0

        for txn in self.transactions:

            if (
                keyword in txn["category"].lower()
                or keyword in txn["member"].lower()
                or keyword in txn["type"].lower()
                or keyword in txn["description"].lower()
            ):

                tag = "evenrow" if count % 2 == 0 else "oddrow"

                self.tree.insert(
                    "",
                    tk.END,
                    values=(
                        txn["type"],
                        f"Rs{txn['amount']}",
                        txn["category"],
                        txn["member"],
                        txn["description"],
                        txn["date"]
                    ),
                    tags=(tag,)
                )

                count += 1

    
    # REFRESH TABLE
    

    def refresh_table(self):

        for row in self.tree.get_children():
            self.tree.delete(row)

        today_income = 0
        today_expense = 0

        month_income = 0
        month_expense = 0

        total_income = 0
        total_expense = 0

        today = datetime.now().strftime("%Y-%m-%d")

        current_month = datetime.now().strftime("%Y-%m")

        count = 0

        for txn in self.transactions:

            tag = "evenrow" if count % 2 == 0 else "oddrow"

            self.tree.insert(
                "",
                tk.END,
                values=(
                    txn["type"],
                    f"Rs{txn['amount']}",
                    txn["category"],
                    txn["member"],
                    txn["description"],
                    txn["date"]
                ),
                tags=(tag,)
            )

            count += 1

            if txn["type"] == "Income":
                total_income += txn["amount"]
            else:
                total_expense += txn["amount"]

            # TODAY REPORT

            if txn["date"].startswith(today):

                if txn["type"] == "Income":
                    today_income += txn["amount"]
                else:
                    today_expense += txn["amount"]

            # MONTH REPORT

            if txn["date"].startswith(current_month):

                if txn["type"] == "Income":
                    month_income += txn["amount"]
                else:
                    month_expense += txn["amount"]

        total_savings = total_income - total_expense

        today_savings = today_income - today_expense

        month_savings = month_income - month_expense

        # UPDATE CARDS

        self.today_card.config(
            text=
            f"📅 TODAY REPORT\n\n"
            f"Income : Rs{today_income}\n"
            f"Expense : Rs{today_expense}\n"
            f"Savings : Rs{today_savings}"
        )

        self.month_card.config(
            text=
            f"📆 MONTHLY REPORT\n\n"
            f"Income : Rs{month_income}\n"
            f"Expense : RS{month_expense}\n"
            f"Savings : Rs{month_savings}"
        )

        self.goal_card.config(
            text=
            f"🎯 SAVING GOAL\n\n"
            f"Goal : RS{self.saving_goal}\n"
            f"Saved : RS{total_savings}\n"
            f"Remaining : RS{self.saving_goal - total_savings}"
        )

        # NOTIFICATIONS

        if today_expense > self.daily_budget:

            messagebox.showwarning(
                "Budget Warning",
                "⚠ Daily Budget Exceeded!"
            )

        if total_savings >= self.saving_goal:

            messagebox.showinfo(
                "Goal Achieved",
                "🎉 Saving Goal Achieved!"
            )

    # CLEAR INPUTS
    

    def clear_inputs(self):

        self.type_var.set("")
        self.amount_entry.delete(0, tk.END)
        self.category_var.set("")
        self.member_var.set("")
        self.description_entry.delete(0, tk.END)

        self.selected_index = None

    
    # RUN
 


if __name__ == "__main__":

    app = FinanceApp()

    app.mainloop() 