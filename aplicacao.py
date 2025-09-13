from frontend import Gui
import backend as core
import tkinter as tk  

app = None
selected = None

def view_command():
    rows = core.view()
    app.listClientes.delete(0, tk.END)
    for r in rows:
        app.listClientes.insert(tk.END, r)

def search_command():
    app.listClientes.delete(0, tk.END)
    rows = core.search(app.txtNome.get(), app.txtSobrenome.get(),
                       app.txtEmail.get(), app.txtCpf.get())
    for r in rows:
        app.listClientes.insert(tk.END, r)

def insert_command():
    core.insert(app.txtNome.get(), app.txtSobrenome.get(),
                app.txtEmail.get(), app.txtCpf.get())
    view_command()

def update_command():
    global selected
    if selected:
        core.update(selected[0], app.txtNome.get(), app.txtSobrenome.get(),
                    app.txtEmail.get(), app.txtCpf.get())
        view_command()
    else:
        print("Nenhum item selecionado para atualizar.")

def del_command():
    global selected
    if selected:
        core.delete(selected[0])
        view_command()
        selected = None
    else:
        print("Nenhum item selecionado para deletar.")

def getSelectedRow(event):
    global selected
    if not app.listClientes.curselection():
        return
    index = app.listClientes.curselection()[0]
    selected = app.listClientes.get(index)

    app.entNome.delete(0, tk.END)
    app.entNome.insert(tk.END, selected[1])

    app.entSobrenome.delete(0, tk.END)
    app.entSobrenome.insert(tk.END, selected[2])

    app.entEmail.delete(0, tk.END)
    app.entEmail.insert(tk.END, selected[3])

    app.txtCpf.set(selected[4])

if __name__ == "__main__":
    app = Gui()
    app.listClientes.bind('<<ListboxSelect>>', getSelectedRow)

    app.btnViewAll.configure(command=view_command)
    app.btnBuscar.configure(command=search_command)
    app.btnInserir.configure(command=insert_command)
    app.btnUpdate.configure(command=update_command)
    app.btnDel.configure(command=del_command)

    app.run()
