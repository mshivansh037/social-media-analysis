import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import pandas as pd
import os
import matplotlib.pyplot as plt

# ========== CONFIGURATION ==========
csv_file = "TCS_Instagram_Data.csv"

# ========== INITIAL DATA CREATION ==========
if os.path.exists(csv_file):
    df = pd.read_csv(csv_file)
else:
    data = {
        "Date": [
            "18 Sept", "21 Sept", "25 Sept", "28 Sept", "2 Oct",
            "6 Oct", "10 Oct", "14 Oct", "18 Oct", "23 Oct"
        ],
        "Image": [1, 0, 1, 1, 0, 0, 1, 0, 0, 1],
        "Video": [0, 1, 0, 0, 1, 1, 0, 1, 1, 0],
        "Collab": ["No", "Yes", "No", "No", "No", "Yes", "No", "No", "Yes", "No"],
        "Likes": [12600, 21500, 15400, 18200, 16800, 19300, 17100, 14800, 22400, 20900],
        "Comments": [235, 412, 318, 354, 276, 425, 297, 264, 487, 398],
        "Shares": [87, 103, 96, 112, 91, 124, 107, 83, 156, 131]
    }
    df = pd.DataFrame(data)
    df.to_csv(csv_file, index=False)

# ========== GUI WINDOW ==========
root = tk.Tk()
root.title("Social Media Analysis")
root.geometry("700x550")

# 🖼 ADD BACKGROUND IMAGE HERE
# Replace <IMAGE_PATH> with your image file path (example below)
bg_image_path = r"C:\Users\Admin\Desktop\bg.jpg.jpg" # 👉 e.g. "C:/Users/Shivansh/Desktop/bg.jpg"

try:
    bg = Image.open(bg_image_path).resize((700, 550))
    bg = ImageTk.PhotoImage(bg)
    tk.Label(root, image=bg).place(x=0, y=0)
except:
    root.configure(bg="#D6EAF8")

title_label = tk.Label(root, text="📊 Social Media Analysis", font=("Arial", 22, "bold"), fg="white", bg="#2E86C1")
title_label.pack(fill="x", pady=10)

# ========== FUNCTIONS ==========

def show_graphs():
    """Show previous data graphs one by one"""
    df = pd.read_csv(csv_file)
    messagebox.showinfo("Info", "📈 Showing previous company data...")

    # Graph 1: Likes Trend
    plt.figure()
    plt.plot(df["Date"], df["Likes"], marker='o', linestyle='-', label="Likes")
    plt.title("Likes Trend Over Time")
    plt.xlabel("Date")
    plt.ylabel("Likes")
    plt.legend()
    plt.show(block=False)
    plt.pause(2)
    plt.close()

    # Graph 2: Comments Trend
    plt.figure()
    plt.plot(df["Date"], df["Comments"], marker='o', linestyle='-', color='orange', label="Comments")
    plt.title("Comments Trend Over Time")
    plt.xlabel("Date")
    plt.ylabel("Comments")
    plt.legend()
    plt.show(block=False)
    plt.pause(2)
    plt.close()

    # Graph 3: Shares Trend
    plt.figure()
    plt.plot(df["Date"], df["Shares"], marker='o', linestyle='-', color='green', label="Shares")
    plt.title("Shares Trend Over Time")
    plt.xlabel("Date")
    plt.ylabel("Shares")
    plt.legend()
    plt.show(block=False)
    plt.pause(2)
    plt.close()

    # Graph 4: Engagement Comparison
    plt.figure()
    plt.bar(df["Date"], df["Likes"], color='blue', alpha=0.6, label="Likes")
    plt.bar(df["Date"], df["Comments"], color='orange', alpha=0.6, label="Comments")
    plt.bar(df["Date"], df["Shares"], color='green', alpha=0.6, label="Shares")
    plt.title("Engagement Comparison per Post")
    plt.xlabel("Date")
    plt.ylabel("Count")
    plt.legend()
    plt.xticks(rotation=45)
    plt.show(block=False)
    plt.pause(3)
    plt.close()

    root.destroy()

def open_form():
    """Open data entry form for new month"""
    ask_frame.destroy()
    form_frame = tk.Frame(root, bg="#f4f4f4")
    form_frame.pack(pady=20)

    labels = ["Date (e.g. 5 Nov)", "Image (1=Yes, 0=No)", "Video (1=Yes, 0=No)",
              "Collab (Yes/No)", "Likes", "Comments", "Shares"]
    entries = []

    for i, text in enumerate(labels):
        tk.Label(form_frame, text=text, font=("Arial", 12), bg="#f4f4f4").grid(row=i, column=0, sticky="w", pady=5)
        e = tk.Entry(form_frame, width=30)
        e.grid(row=i, column=1, pady=5)
        entries.append(e)

    def submit():
        try:
            new_data = {
                "Date": entries[0].get(),
                "Image": int(entries[1].get()),
                "Video": int(entries[2].get()),
                "Collab": entries[3].get().capitalize(),
                "Likes": int(entries[4].get()),
                "Comments": int(entries[5].get()),
                "Shares": int(entries[6].get())
            }

            df = pd.read_csv(csv_file)
            df = pd.concat([df, pd.DataFrame([new_data])], ignore_index=True)
            df.to_csv(csv_file, index=False)
            messagebox.showinfo("Success", "✅ New data added successfully!")
            root.destroy()
        except Exception as e:
            messagebox.showerror("Error", f"❌ Invalid input: {e}")

    tk.Button(form_frame, text="Submit", command=submit, bg="#2E86C1", fg="white",
              font=("Arial", 12, "bold")).grid(row=len(labels), columnspan=2, pady=20)

# ========== MAIN QUESTION FRAME ==========
ask_frame = tk.Frame(root, bg="#D6EAF8")
ask_frame.pack(expand=True)

tk.Label(ask_frame, text="Do you want to add new month data?",
         font=("Arial", 16, "bold"), bg="#D6EAF8").pack(pady=30)
tk.Button(ask_frame, text="Yes", command=open_form, bg="green", fg="white",
          width=12, font=("Arial", 13, "bold")).pack(pady=5)
tk.Button(ask_frame, text="No", command=show_graphs, bg="red", fg="white",
          width=12, font=("Arial", 13, "bold")).pack(pady=5)

root.mainloop()