from customtkinter import *
from PIL import Image
from tkinter import messagebox
import os

def login():
    if usernameEntry.get()=='' or passwordEntry.get()=='':
        messagebox.showerror('Error','All fields are required')
    elif usernameEntry.get()=='Himanshu' and passwordEntry.get()=='0055':
        messagebox.showinfo('Success','Login is successful')
        root.destroy()
        import ems
    else:
        messagebox.showerror('Error','Wrong credentials')

root = CTk()
root.geometry('930x478')
root.resizable(False, False)
root.title('Login Page')

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
image_path = os.path.join(BASE_DIR, 'cover.jpg')

image = CTkImage(Image.open(image_path), size=(930,478))
imageLabel = CTkLabel(root, image=image, text='')
imageLabel.place(x=0, y=0)

headinglabel = CTkLabel(
    root,
    text='Employee Management System',
    bg_color='#FAFAFA',
    font=('Goudy Old Style',20,'bold'),
    text_color='dark blue'
)
headinglabel.place(x=20,y=100)

usernameEntry = CTkEntry(root, placeholder_text='Enter Your Username', width=180)
usernameEntry.place(x=50,y=150)

passwordEntry = CTkEntry(root, placeholder_text='Enter Your Password', width=180, show='*')
passwordEntry.place(x=50,y=200)

loginButton = CTkButton(root, text='Login', command=login)
loginButton.place(x=70,y=250)

root.mainloop()
