import tkinter as tk
from tkinter import ttk

def tampilkan (frame):
    frame.tkraise()


window=tk.Tk()
window.title('Aplikasi Data Peserta Didik A1')
window.geometry('1000x600')
window.config(bg='yellow')
datasis=[]

hal1=tk.Frame(window)
halsave=tk.Frame(window)
halsee=tk.Frame(window)
halsear=tk.Frame(window)

#def hal save
def data1():
    nama=entrynama1.get()
    kelas=entrykel1.get()
    alamat=entryala1.get()

    if not nama or not kelas or not alamat:
        labna1.config(text='Semua kolom harus diisi!',fg='red')
        labkel1.config(text='')
        labala1.config(text='')

    else:
        labna1.config(text='Data berhasil disimpan!',fg='green')
        labkel1.config(text='')
        labala1.config(text='')
        datasis.append((nama,kelas,alamat))
        entrynama1.delete(0, tk.END)
        entrykel1.delete(0, tk.END)
        entryala1.delete(0, tk.END)
        
    

#HAL 2
tree = ttk.Treeview(halsee)
tree['columns'] = ("Nama", "Kelas", "Alamat")

tree.column("#0", width=0, stretch=tk.NO)
tree.column("Nama", anchor=tk.W, width=200)
tree.column("Kelas", anchor=tk.CENTER, width=100)
tree.column("Alamat", anchor=tk.W, width=300)

tree.heading("#0", text="", anchor=tk.W)
tree.heading("Nama", text="Nama", anchor=tk.W)
tree.heading("Kelas", text="Kelas", anchor=tk.CENTER)
tree.heading("Alamat", text="Alamat", anchor=tk.W)
tree.pack(pady=20)

def tampildata():
    for i in tree.get_children():
        tree.delete(i)
    for i, item in enumerate(datasis):
        tree.insert(parent='', index='end', iid=i, text='', values=item)


#HAL 1
labelmaintitle=tk.Label(hal1,text='Form Tambah Data Peserta Didik A1' ,font=('Poppin',14, 'bold'))
labelmaintitle.pack(pady=10)

labelnama=tk.Label(hal1,text='Nama:' ,font=('Roboto',14))
labelnama.pack()

entrynama1=tk.Entry(hal1)
entrynama1.pack(ipadx=50)

labelkelas=tk.Label(hal1,text='Kelas:' ,font=('Roboto',14))
labelkelas.pack()
entrykel1=tk.Entry(hal1)
entrykel1.pack(ipadx=50)

labelAlamat=tk.Label(hal1,text='Alamat:' ,font=('Roboto',14))
labelAlamat.pack()

entryala1=tk.Entry(hal1)
entryala1.pack(ipadx=50) #bikin entry nya tambah panjanggg

#OUTPUT HAL 1
labna1=tk.Label(hal1,text='')
labna1.pack()

labkel1=tk.Label(hal1,text='')
labkel1.pack()

labala1=tk.Label(hal1,text='')
labala1.pack()

def reset_data():
    entrynama1.delete(0, tk.END)
    entrykel1.delete(0, tk.END)
    entryala1.delete(0, tk.END)
    labna1.config(text='')
    labkel1.config(text='')
    labala1.config(text='')
    tampilkan(hal1)

    
def cari_data():
    keyword = entrysear.get().lower()
    # hapus dulu treeview
    for i in tree_cari.get_children():
        tree_cari.delete(i)
    # insert data yang cocok
    for i, (nama, kelas, alamat) in enumerate(datasis):
        if keyword in nama.lower():
            tree_cari.insert(parent='', index='end', iid=i, text='', values=(nama, kelas, alamat))


labelsear=tk.Label(halsear, text="Masukkan Nama:", font=('Roboto',12))
labelsear.pack(pady=5)

entrysear = tk.Entry(halsear)
entrysear.pack(pady=5)

butcar=tk.Button(halsear, text='Cari', font=('Roboto',12), command=cari_data)
butcar.pack()

butkembali=tk.Button(halsear,text='Kembali',command=lambda:tampilkan (hal1))
butkembali.pack()

tree_cari = ttk.Treeview(halsear)
tree_cari['columns'] = ("Nama","Kelas","Alamat")
tree_cari.column("#0", width=0, stretch=tk.NO)
tree_cari.column("Nama", anchor=tk.W, width=200)
tree_cari.column("Kelas", anchor=tk.CENTER, width=100)
tree_cari.column("Alamat", anchor=tk.W, width=300)
tree_cari.heading("#0", text="", anchor=tk.W)
tree_cari.heading("Nama", text="Nama", anchor=tk.W)
tree_cari.heading("Kelas", text="Kelas", anchor=tk.CENTER)
tree_cari.heading("Alamat", text="Alamat", anchor=tk.W)
tree_cari.pack(pady=20)





def cari_data(keyword):
    keyword = keyword.lower()
    for item in tree.get_children():
        tree.delete(item)
    for i, (nama, kelas, alamat) in enumerate(datasis):
        if keyword in nama.lower():
            tree.insert(parent='', index='end', iid=i, text='', values=(nama, kelas, alamat))

    tampilkan(halsear)

#BUTTONNNNNNNNNN
framebut=tk.Frame(hal1) #wadah ngatur posisi
framebut.pack(pady=10) #bikin tombol di posisi tengah

butsave=tk.Button(framebut,text='Simpan Data',font=('Roboto',12),command=data1)
butsave.pack(pady=10)

framesejajar=tk.Frame(framebut)
framesejajar.pack()

butsee=tk.Button(framesejajar,text='Lihat Data',font=('Roboto',12),command=lambda: [tampilkan(halsee), tampildata()])
butsee.pack(side='left',padx=10)

butsear=tk.Button(framesejajar,text='Cari Data',font=('Roboto',12),command=lambda: [cari_data(entrysear.get())])
butsear.pack(side='left',padx=10)

butback=tk.Button(halsee,text='Kembali ke halaman utama',command=lambda:[tampilkan (hal1),reset_data()])
butback.pack()



for frame in (hal1,halsave,halsee,halsear):
    frame.place(x=0, y=0, relwidth=1, relheight=1)


tampilkan (hal1)
window.mainloop()