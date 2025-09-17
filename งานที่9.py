import requests
from bs4 import BeautifulSoup
import tkinter as tk
from tkinter import messagebox


def get_lottery_data():
    url = "https://www.lottery.co.th/small"
    try:
        response = requests.get(url)
        response.raise_for_status() 
        soup = BeautifulSoup(response.text, 'html.parser')

        
        lottery_results = soup.find_all('div', class_='lottery-result')  
        results = []
        for result in lottery_results:
            result_text = result.get_text().strip()
            results.append(result_text)
        return results
    except requests.exceptions.RequestException as e:
        messagebox.showerror("Error", f"เกิดข้อผิดพลาดในการดึงข้อมูล: {e}")
        return []


def show_lottery_results():
    results = get_lottery_data()
    if results:
        
        result_window = tk.Toplevel(root)
        result_window.title("ผลสลากกินแบ่ง")
        result_window.geometry("300x300")
        
        
        listbox = tk.Listbox(result_window, height=10, width=40)
        for result in results:
            listbox.insert(tk.END, result)
        listbox.pack(padx=20, pady=20)
    else:
        messagebox.showinfo("ข้อมูล", "ไม่พบข้อมูลผลสลาก")


root = tk.Tk()
root.title("โปรแกรมตรวจหวย")
root.geometry("400x200")


button = tk.Button(root, text="แสดงผลสลาก", command=show_lottery_results, width=20, height=2)
button.pack(pady=50)

root.mainloop()
