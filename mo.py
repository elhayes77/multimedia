import tkinter as tk
from tkinter import messagebox
import json
import os

class CafeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Cafe GUI")
        self.root.geometry("800x600")

        self.menu_items = [
            {"id": 1, "name": "Espresso", "price": 50},
            {"id": 2, "name": "Latte", "price": 60},
            {"id": 3, "name": "Cappuccino", "price": 55},
            {"id": 4, "name": "Mocha", "price": 65},
            {"id": 5, "name": "Tea", "price": 20},
        ]

        self.cart = {}

        self.menu_frame = tk.Frame(self.root)
        self.menu_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.cart_frame = tk.Frame(self.root, bg="#f0f0f0", width=260)
        self.cart_frame.pack(side=tk.RIGHT, fill=tk.Y)

        tk.Label(self.menu_frame, text="Menu", font=("Arial", 18)).pack(pady=10)
        self.items_container = tk.Frame(self.menu_frame)
        self.items_container.pack(pady=10)

        self.render_menu_items()

        tk.Label(self.cart_frame, text="Cart", font=("Arial", 18), bg="#f0f0f0").pack(pady=10)
        self.cart_items_frame = tk.Frame(self.cart_frame, bg="#f0f0f0")
        self.cart_items_frame.pack()

        self.total_label = tk.Label(self.cart_frame, text="Total: 0", font=("Arial", 14), bg="#f0f0f0")
        self.total_label.pack(pady=10)

        tk.Button(
            self.cart_frame,
            text="Place Order",
            command=self.place_order,
            width=20,
            bg="#4CAF50",
            fg="white"
        ).pack(pady=10)

    def render_menu_items(self):
        for widget in self.items_container.winfo_children():
            widget.destroy()

        for item in self.menu_items:
            row = tk.Frame(self.items_container)
            row.pack(fill="x", pady=5)

            tk.Label(row, text=f"{item['name']} - {item['price']}").pack(side=tk.LEFT)
            tk.Button(
                row,
                text="Add",
                command=lambda item_id=item["id"]: self.add_to_cart(item_id)
            ).pack(side=tk.RIGHT)

    def add_to_cart(self, item_id):
        if item_id not in self.cart:
            self.cart[item_id] = 1
        else:
            self.cart[item_id] += 1

        self.update_cart()

    def update_cart(self):
        for widget in self.cart_items_frame.winfo_children():
            widget.destroy()

        if not self.cart:
            tk.Label(self.cart_items_frame, text="Cart is empty", bg="#f0f0f0").pack()
            self.total_label.config(text="Total: 0")
            return

        total = 0

        for item_id, qty in self.cart.items():
            item = next((i for i in self.menu_items if i["id"] == item_id), None)
            if item:
                total += item["price"] * qty

                row = tk.Frame(self.cart_items_frame, bg="#f0f0f0")
                row.pack(fill="x", pady=5)

                tk.Label(row, text=f"{item['name']} (x{qty})", bg="#f0f0f0").pack(side=tk.LEFT)

                tk.Button(
                    row,
                    text="-",
                    command=lambda id=item_id: self.decrease(id),
                    width=3
                ).pack(side=tk.RIGHT)

                tk.Button(
                    row,
                    text="+",
                    command=lambda id=item_id: self.increase(id),
                    width=3
                ).pack(side=tk.RIGHT)

        self.total_label.config(text=f"Total: {total}")

    def increase(self, item_id):
        self.cart[item_id] += 1
        self.update_cart()

    def decrease(self, item_id):
        if self.cart[item_id] > 1:
            self.cart[item_id] -= 1
        else:
            del self.cart[item_id]
        self.update_cart()

    def place_order(self):
        if not self.cart:
            messagebox.showwarning("Warning", "Cart is empty")
            return

        if not os.path.exists("orders"):
            os.makedirs("orders")

        order_data = {
            "items": self.cart,
            "total": self.total_label.cget("text")
        }

        filename = f"orders/order_{len(os.listdir('orders')) + 1}.json"

        with open(filename, "w") as f:
            json.dump(order_data, f, indent=4)

        messagebox.showinfo("Success", "Order saved successfully\n" + filename)

        self.cart = {}
        self.update_cart()


root = tk.Tk()
app = CafeApp(root)
root.mainloop()
