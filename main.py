
from tkinter import *
from tkinter import messagebox
import base64

def encode(key, clear):
    enc = []
    for i in range(len(clear)):
        key_c = key[i % len(key)]
        enc_c = chr((ord(clear[i]) + ord(key_c)) % 256)
        enc.append(enc_c)
    return base64.urlsafe_b64encode("".join(enc).encode()).decode()

def decode(key, enc):
    dec = []
    enc = base64.urlsafe_b64decode(enc).decode()
    for i in range(len(enc)):
        key_c = key[i % len(key)]
        dec_c = chr((256 + ord(enc[i]) - ord(key_c)) % 256)
        dec.append(dec_c)
    return "".join(dec)

def save_encrypt():
    title = title_input.get()
    info = note_secret_input.get("1.0", END)
    master_key = master_key_input.get()



    if len(title) == 0 or len(info) == 0 or len(master_key) == 0:
        messagebox.showinfo("Error", "Please enter all required information!")
    else:
        message_encrypted = encode(master_key, info)

        with open("secretNote.txt", "a") as file:
                file.write(f"{title}\n{message_encrypted}\n")

def decrpyt():
    message_encrypted = note_secret_input.get("1.0", END)
    master_key = master_key_input.get()

    if len(message_encrypted) == 0 or len(master_key) == 0:
        messagebox.showinfo("Error", "Please enter all required information!")
    else:
        try:
            decrypted_message = decode(master_key, message_encrypted)
            note_secret_input.delete("1.0", END)
            note_secret_input.insert("1.0", decrypted_message)
        except:
            messagebox.showinfo("Error", "Please enter encrypted message!")


FONT = ("Cascadia Code", 15,"bold")
button_FONT = ("Franklin Gothic Heavy", 10,"normal")
text_FONT = ("Times New Roman", 10, "normal")
window = Tk()
window.title("Secret Notes")
window.config(padx=50, pady=50)


photo = PhotoImage(file="TopSecretLogo.png").subsample(6)
photo_label = Label(image=photo)
photo_label.pack()


note_title = Label(text="Enter your title", font= FONT)
note_title.pack()
title_input = Entry(width=40, font=text_FONT)
title_input.pack()

note_secret_ = Label(text="Enter your secret", font= FONT)
note_secret_.pack()

note_secret_input = Text(width=40, height=20 ,font= text_FONT)
note_secret_input.pack()

master_key = Label(text="Enter your master key", font= FONT)
master_key.pack()

master_key_input = Entry(width=40, font=text_FONT)
master_key_input.pack()

save_encrypt =  Button(text="Save & Encrypt", command= save_encrypt, font= button_FONT)
save_encrypt.pack(pady=10)

decrypt = Button(text="Decrypt", command=decrpyt, font= button_FONT)
decrypt.pack()

window.mainloop()