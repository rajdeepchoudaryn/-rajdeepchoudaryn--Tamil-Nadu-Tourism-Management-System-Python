from tkinter import *
from tkinter import ttk
from datetime import date, datetime
from tkinter import messagebox
from tkcalendar import *
from datetime import *
import time;
import sqlite3
import random
import os
import re


def mytime():
    clock=time.strftime(' %I:%M:%S %p \n%x')
    l1.config(text=clock)
    l1.after(1000,mytime)
def pickdob(event):
    global rcal,d_win1
    d_win1=Toplevel()
    d_win1.grab_set()
    d_win1.title('Calendar')
    d_win1.geometry('250x220+930+360')
    d_win1.resizable(False,False)
    rcal=Calendar(d_win1,selectmode='day',date_pattern='dd/mm/y')
    rcal.place(x=0,y=0)
    sb=Button(d_win1,text="Submit",padx=5,bd=1,bg='slate grey',font=('Georgia',8),width=10,command=grabdob)
    sb.place(x=80,y=190)

def grabdob():
    global ww
    today= date.today()
    y=today.year
    m=today.month
    d=today.day
    ww=f"{d}/{m}/{y}"
    d1=datetime.strptime(ww,"%d/%m/%Y")
    d2=datetime.strptime(rcal.get_date(),"%d/%m/%Y")
    result=d2-d1
    if result.days>0:
        d_win1.destroy()
        messagebox.showerror("Error","Please enter correct date !")
    elif result.days<0:
        txtrc.delete(0,END)
        txtrc.insert(0,rcal.get_date())
        d_win1.destroy

def pickdate(event):
    global cal,d_win
    d_win=Toplevel()
    d_win.grab_set()
    d_win.title('Calendar')
    d_win.geometry('250x220+930+360')
    d_win.resizable(False,False)
    cal=Calendar(d_win,selectmode='day',date_pattern='dd/mm/y')
    cal.place(x=0,y=0)
    sb=Button(d_win,text="Submit",padx=5,bd=1,bg='light blue',font=('Georgia',8),width=10,command=grabdate)
    sb.place(x=80,y=190)
def grabdate():
    global wox
    today=date.today()
    y=today.year
    m=today.month
    d=today.day
    wox=f"{d}/{m}/{y}"
    d1=datetime.strptime(wox,"%d/%m/%Y")
    d2=datetime.strptime(cal.get_date(),"%d/%m/%Y")
    result=d2-d1
    if result.days<0:
        d_win.destroy()
        messagebox.showerror("Error","Please enter correct date!")
    elif result.days>=0:
        txtcal.delete(0,END)
        txtcal.insert(0,cal.get_date())
        d_win.destroy()
def tradate(event):
    global ttcal,d_win2
    d_win2=Toplevel()
    d_win2.grab_set()
    d_win2.title('Calendar')
    d_win2.geometry('250x220+830+200')
    d_win2.resizable(False,False)


    ttcal=Calendar(d_win2,selectmode='day',date_pattern='dd/mm/y')
    ttcal.place(x=0,y=0)
    sb=Button(d_win2,text="Submit",padx=10,bd=1,bg='light blue',font=('Georgia',8),width=10,command=grabtradate)
    sb.place(x=80,y=190)
def grabtradate():
    global wox1
    today=date.today()
    y=today.year
    m=today.month
    d=today.day
    wox1=f"{d}/{m}/{y}"
    d1=datetime.strptime(wox1,"%d/%m/%Y")
    d2=datetime.strptime(ttcal.get_date(),"%d/%m/%Y")
    result=d2-d1
    if result.days<0:
        d_win2.destroy()
        messagebox.showerror("Error","Please enter correct date!")
    elif result.days>=0:
        txtcal2.delete(0,END)
        txtcal2.insert(0,ttcal.get_date())
        d_win2.destroy()

#=======================EXIT=======================#

def iexit():
    iexit=messagebox.askyesno("Confirmation",'Do you want to exit ?')
    if iexit>0:
        menu.destroy()
        conn.close()
        return
def adexit():
    adexit=messagebox.askyesno("Confirmation",'Do you want to exit ?')
    if adexit>0:
        admm.destroy()
        Loginform()
        return

#=====================BOOKING FUNCTIONS=================#

def validate_field(value, field_name, is_alpha=True, length_check=None):
    if not value:
        messagebox.showerror('Error', f'Please enter {field_name} !!!')
        return False
    if is_alpha and not value.isalpha():
        messagebox.showerror('Error', f'Please enter a valid {field_name} !!!')
        return False
    if length_check and len(value) != length_check:
        messagebox.showerror('Error', f'{field_name} should be {length_check} characters long!')
        return False
    return True

def validate_phone(tp):
    if len(tp) != 10 or not tp.isdigit():
        messagebox.showerror('Error', 'Please enter a valid Phone No !!!')
        return False
    return True


def validate_email(e):
    # Validate the email address using a regular expression
    if not e or not re.match(r"[^@]+@[^@]+\.[^@]+", e):
        return False
    return True

def validate_adhaar(adhaar):
    # Validate the Adhaar number (assuming it should be a 12-digit number)
    if not adhaar or len(adhaar) != 12 or not adhaar.isdigit():
        return False
    return True
def bk():
    agnn = [str(i) for i in range(18, 100)]  # List of valid ages (18-99)
    
    # Get values from the GUI (e.g., Tkinter inputs)
    idd = ID.get()
    fn = Firstname.get()
    mn = Midname.get()
    sn = Surname.get()
    ag = Age.get()
    gn = Gender.get()
    e = Email.get()
    tp = Telephone.get()
    ad = Adhaar.get()
    des = var2.get()  # Destination
    acc = var3.get()  # Accommodation
    prio = var5.get()  # Priority
    cal = tcal.get()  # Date
    pym = pay.get()  # Payment method
    trins = tra.get()  # Travel Insurance
    exlg = lug.get()
    # Extra Luggage


# Validation Functions
def validate_field(value, field_name, is_alpha=True):
    """General function to validate if field is alphabetical or numerical."""
    if is_alpha:
        if not value.isalpha():
            messagebox.showerror("Input Error", f"{field_name} must contain only letters.")
            return False
    else:
        if not value.isdigit():
            messagebox.showerror("Input Error", f"{field_name} must contain only numbers.")
            return False
    return True

def validate_phone(phone):
    """Validate phone number (must be 10 digits)."""
    if len(phone) != 10 or not phone.isdigit():
        messagebox.showerror("Input Error", "Phone number must be 10 digits.")
        return False
    return True

def validate_email(email):
    """Validate email format."""
    if '@' not in email or '.' not in email:
        messagebox.showerror("Input Error", "Please enter a valid email address.")
        return False
    return True

def validate_adhaar(adhaar):
    """Validate Adhaar number (must be 12 digits)."""
    if len(adhaar) != 12 or not adhaar.isdigit():
        messagebox.showerror("Input Error", "Adhaar number must be 12 digits.")
        return False
    return True

# Booking Function
def bk():
    # Get user input from the form
    idd = ID.get()
    fn = Firstname.get()
    mn = Midname.get()
    sn = Surname.get()
    ag = Age.get()
    gn = Gender.get()
    e = Email.get()
    tp = Telephone.get()
    ad = Adhaar.get()
    des = var2.get()  # Destination
    acc = var3.get()  # Accommodation
    prio = var5.get()  # Priority
    cal = tcal.get()  # Date
    pym = pay.get()  # Payment method
    trins = tra.get()  # Travel Insurance
    exlg = lug.get()  # Extra Luggage

    # Validate fields
    if not validate_field(fn, 'Firstname') or not validate_field(sn, 'Surname') or \
       not validate_field(ag, 'Age', is_alpha=False) or not validate_field(gn, 'Gender') or \
       not validate_phone(tp) or not validate_email(e) or \
       not validate_adhaar(ad) or des == '' or acc == '' or prio == '' or \
       cal == 'dd/mm/yyyy' or pym == '':
        messagebox.showerror("Input Error", "Please check all fields and try again.")
        return  # Stops execution if any validation fails
    
    # Check if phone number is already registered
    chk = conn.execute('SELECT PHONE FROM newbook WHERE PHONE=?', (tp,))
    if chk.fetchone():
        messagebox.showerror('Error', 'This Phone number is already registered!')
        return

    # Full name for the customer
    nam = f"{fn} {mn} {sn}" if mn else f"{fn} {sn}"

    # Travel Insurance and Extra Luggage values
    tr = 'YES' if trins == 1 else 'NO'
    lg = 'YES' if exlg == 1 else 'NO'

    # Confirm the booking
    bookcon = messagebox.askyesno("Confirmation", 'Do you want to Book ?')
    if not bookcon:
        return

    # Insert into newbook table
    conn.execute('''INSERT INTO newbook(ID, NAME, PHONE, AGE, GEN, EMAIL, ADH, DEST, ACC, PRIO, DT, PMODE, INS, EXLUG)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''',
                 (idd, nam, tp, ag, gn, e, ad, des, acc, prio, cal, pym, tr, lg))
    conn.commit()

    # Calculate total cost
    dest_prices = {
        'Chennai': 500, 'Kanyakumari': 750, 'Mahabalipuram': 600, 'Ooty': 900,
        'Kodaikanal': 850, 'Madurai': 200, 'Kanchipuram': 300, 'Rameshwaram': 700,
        'Coimbatore': 650, 'Vellore': 400
    }
    dis = dest_prices.get(des, 0)

    pr = 0
    if prio == 'Standard':
        pr = int(dis * 3.5 * int(acc))  # Calculate price for Standard priority
    elif prio == 'Executive':
        pr = int(dis * 4.5 * int(acc))  # Calculate price for Executive priority

    exx = int(pr * 0.1) if exlg == 1 else 0  # Extra luggage cost
    tot = pr + exx  # Total cost
    inn = int(tot * 0.95) if trins == 1 else int(tot * 0.99)  # Discounted cost

    # Insert payment details into pays table
    conn.execute('''INSERT INTO pays(PHONE, DIST, TRACOST, LUGCOST, TOTCOST, DISCOST)
                    VALUES (?, ?, ?, ?, ?, ?)''',
                 (tp, str(dis), str(pr), str(exx), str(tot), str(inn)))
    conn.commit()

    messagebox.showinfo('Booking Successful', f"Total cost: {tot}\nDiscounted cost: {inn}")

# Reset Function
def bookreset():
    ID.set("")
    Firstname.set("")
    Midname.set("")
    Surname.set("")
    Age.set("")
    Gender.set("")
    Telephone.set("")
    Email.set("")
    Adhaar.set("")
    tcal.set("")
    tra.set(0)
    lug.set(0)
    pay.set("")
    var1.set("")
    var2.set("")
    var3.set("")
    var5.set("")
    cboGender.current(0)
    cboDeparture.current(0)
    cboDestination.current(0)
    cboAccomodation.current(1)
    cboPriority.current(0)
    txtcal.delete(0, END)
    txtcal.insert(0, 'dd/mm/yyyy')

# Tkinter GUI for Booking
def booking():
    global book
    book = Tk()
    book.title("Travel Booking System")
    book.geometry("1281x700+0+0")
    book.resizable(False, False)
    book.configure(background='black')

    global ID,Firstname, Midname, Surname, Age, Gender, Telephone, Email, Adhaar, tcal, tra, lug, pay, var1, var2, var3, var5

    ID = StringVar()
    Firstname = StringVar()
    Midname = StringVar()
    Surname = StringVar()
    Age = StringVar()
    Gender = StringVar()
    Telephone = StringVar()
    Adhaar = StringVar()
    Email = StringVar()
    tcal = StringVar()
    tra = IntVar()
    lug = IntVar()
    pay = StringVar()
    var1 = StringVar()
    var2 = StringVar()
    var3 = StringVar()
    var5 = StringVar()

    # Customer Name Frame
    CustomerName = LabelFrame(book, bd=10, width=480, height=330, font=('arial', 12, 'bold'), text='Customer Name', relief=RIDGE)
    CustomerName.place(x=150, y=150)

    # Travel Details Frame
    TravelFrame = LabelFrame(book, bd=10, width=420, height=330, font=('arial', 12, 'bold'), text='Travel Details', relief=RIDGE)
    TravelFrame.place(x=650, y=150)

    # Generate ID function
    def generate_id():
        random_number = random.randint(100, 999)
        ID = f"{random_number}"  # Assign the random ID to the StringVar
        txtID.insert(0, ID)  # Insert the generated ID into the Entry widget

    # Customer Inputs
    lblID = Label(CustomerName, font=('arial', 14, 'bold'), text="ID", bd=7)
    lblID.grid(row=0, column=0, sticky=W)
    global txtID
    txtID = Entry(CustomerName, font=('arial', 14), textvariable=ID, bd=7, insertwidth=1, justify=LEFT)
    txtID.grid(row=0, column=1)
    generate_id()

    lblFirstname = Label(CustomerName, font=('arial', 14, 'bold'), text="Firstname", bd=7)
    lblFirstname.grid(row=1, column=0, sticky=W)
    txtFirstname = Entry(CustomerName, font=('arial', 14), textvariable=Firstname, bd=7, insertwidth=1, justify=LEFT)
    txtFirstname.grid(row=1, column=1)

    lblMidname = Label(CustomerName, font=('arial', 14, 'bold'), text="Midname", bd=7)
    lblMidname.grid(row=2, column=0, sticky=W)
    txtMidname = Entry(CustomerName, font=('arial', 14), textvariable=Midname, bd=7, insertwidth=1, justify=LEFT)
    txtMidname.grid(row=2, column=1)

    lblSurname = Label(CustomerName, font=('arial', 14, 'bold'), text="Surname", bd=7)
    lblSurname.grid(row=3, column=0, sticky=W)
    txtSurname = Entry(CustomerName, font=('arial', 14), textvariable=Surname, bd=7, insertwidth=1, justify=LEFT)
    txtSurname.grid(row=3, column=1)

    lblAge = Label(CustomerName, font=('arial', 14, 'bold'), text="Age", bd=7)
    lblAge.grid(row=4, column=0, sticky=W)
    txtAge = Entry(CustomerName, font=('arial', 14), textvariable=Age, bd=7, insertwidth=1, justify=LEFT)
    txtAge.grid(row=4, column=1)

    lblGender = Label(CustomerName, font=('arial', 14, 'bold'), text="Gender", bd=7)
    lblGender.grid(row=5, column=0, sticky=W)
    cboGender = ttk.Combobox(CustomerName, textvariable=Gender, state='readonly', font=('arial', 14), width=19)
    cboGender['value'] = ('', 'Male', 'Female', 'Other')
    cboGender.current(0)
    cboGender.grid(row=5, column=1)

    lblTelephone = Label(CustomerName, font=('arial', 14, 'bold'), text="Phone No", bd=7)
    lblTelephone.grid(row=6, column=0, sticky=W)
    txtTelephone = Entry(CustomerName, font=('arial', 14), textvariable=Telephone, bd=7, insertwidth=1, justify=LEFT)
    txtTelephone.grid(row=6, column=1)

    lblEmail = Label(CustomerName, font=('arial', 14, 'bold'), text="Email", bd=7)
    lblEmail.grid(row=7, column=0, sticky=W)
    txtEmail = Entry(CustomerName, font=('arial', 14), textvariable=Email, bd=7, insertwidth=1, justify=LEFT)
    txtEmail.grid(row=7, column=1)

    lblAdhaar = Label(CustomerName, font=('arial', 14, 'bold'), text="Adhaar No", bd=7)
    lblAdhaar.grid(row=8, column=0, sticky=W)
    txtAdhaar = Entry(CustomerName, font=('arial', 14), textvariable=Adhaar, bd=7, insertwidth=1, justify=LEFT)
    txtAdhaar.grid(row=8, column=1)


#=========================== TRAVEL INFORMATION ==========================#

    lblDeparture=Label(TravelFrame,font=('arial',14,'bold'),text="Departure",bd=7)
    lblDeparture.grid(row=0,column=0,sticky=W)
    global cboDeparture
    cboDeparture=ttk.Combobox(TravelFrame,textvariable=var1,state='readonly',font=('arial',14),width=19)
    cboDeparture['value']=('Manamadurai')
    cboDeparture.current(0)
    cboDeparture.grid(row=0,column=1)

    lblDestination=Label(TravelFrame,font=('arial',14,'bold'),text="Destination",bd=7)
    lblDestination.grid(row=1,column=0,sticky=W)
    global cboDestination
    cboDestination=ttk.Combobox(TravelFrame,textvariable=var2, state='readonly',font=('arial',14),width=19)
    cboDestination['value']=('','Chennai','Kanyakumari','Mahabalipuram','Ooty','Kodaikanal','Madurai','Kanchipuram','Rameshwaram','Coimbatore','Vellore')
    cboDestination.current()
    cboDestination.grid(row=1,column=1)

    lblAccomodation = Label(TravelFrame, font=('arial', 14, 'bold'), text="Accomodation", bd=7)
    lblAccomodation.grid(row=2, column=0, sticky=W)
    global cboAccomodation
    cboAccomodation = ttk.Combobox(TravelFrame, textvariable=var3, state='readonly', font=('arial', 14), width=19)
    cboAccomodation['value'] = ('1', '2', '3', '4', '5')  # Default accommodation options (no empty value)
    cboAccomodation.current(0)  # Default to '1'
    cboAccomodation.grid(row=2, column=1)

    lblPriority=Label(TravelFrame,font=('arial',14,'bold'),text="Priority",bd=7)
    lblPriority.grid(row=3,column=0,sticky=W)
    global cboPriority
    cboPriority=ttk.Combobox(TravelFrame,textvariable=var5,state='readonly',font=('arial',14),width=19)
    cboPriority['value']=('','Standard','Executive')
    cboPriority.current(0)
    cboPriority.grid(row=3,column=1)

#=================================== IMPORTANT INFO ===================================#

    lblcal=Label(TravelFrame,font=('arial',14,'bold'),text="Select Date",bd=7)
    lblcal.grid(row=4,column=0,sticky=W)
    global txtcal
    txtcal=Entry(TravelFrame,font=('arial',14),textvariable=tcal,bd=7,insertwidth=1,justify=LEFT)
    txtcal.grid(row=4,column=1)
    txtcal.insert(0,'dd/mm/yyyy')
    txtcal.bind("<1>",pickdate)

    lblpay=Label(TravelFrame,font=('arial',14,'bold'),text='Payment Method',bd=7)
    lblpay.grid(row=5,column=0,sticky=W)
    global cbopay
    cbopay=ttk.Combobox(TravelFrame,textvariable=pay,state='readonly',font=('arial',14),width=19)
    cbopay['value']=('','NetBanking','UPI','Cash')
    cbopay.current(0)
    cbopay.grid(row=5,column=1)

    global chkTravelling_Insurance
    chkTravelling_Insurance=Checkbutton(TravelFrame,text="Travelling Insurance",variable=tra,onvalue=1,offvalue=0,font=('arial',16,'bold')).grid(row=6,column=0,sticky=W)
    global chkLuggauge
    chkLuggauge=Checkbutton(TravelFrame,text="Export Luggauge",variable=lug,onvalue=1,offvalue=0,font=('arial',16,'bold')).grid(row=7,column=0,sticky=W)

#==================================== BUTTONS ==============================#

    btnbook=Button(book,padx=20,bd=7,bg='#4CBB17',font=('arial',12,'bold'),width=3,text='Book',command=bk).place(x=500,y=600)
    btnReset=Button(book,padx=20,bd=7,bg='yellow',font=('arial',12,'bold'),width=3,text='Reset',command=bookreset).place(x=600,y=600)
    btnExit=Button(book,padx=20,bd=7,bg='#FF0022',font=('arial',12,'bold'),width=3,text='Back',command=bookexit).place(x=700,y=600)
    book.mainloop()
    return
def bookexit():
    conn.execute('DELETE FROM pays WHERE TOTCOST="0";')
    conn.commit()
    book.destroy()
    selectmenu()

#================================= PRINT NOTEPAD ==============================================#

import sqlite3
import os
from tkinter import messagebox

def print_details():
    global txttele
    ask = messagebox.askquestion("showinfo", "Do you want to print details?")
    XO=''
    
    # Get values from the GUI or wherever you're collecting them
    tel = Tele.get()  # Assuming 'Tele' is a Tkinter entry widget
    trc = trcl.get()  # Assuming 'trcl' is a Tkinter entry widget

    # Parameterized SQL queries
    qu = "SELECT * FROM newbook WHERE PHONE=? AND DT=?"
    tc = "SELECT DIST, DISCOST FROM pays WHERE PHONE=?"
    
    # Execute queries with parameters
    cursor = conn.execute(qu, (tel, trc))  # Passing parameters separately
    cursor1 = conn.execute(tc, (tel,))     # Passing parameters separately
    
    # Fetch the data
    data = cursor.fetchall()
    data1 = cursor1.fetchall()

    # Writing the results to a file
    with open("print.txt", "w") as frob:
        frob.writelines(("-" * 40) + "TRAVEL DETAILS" + ("-" * 40) + "\n\n")
        frob.flush()
        frob.writelines(("-" * 99) + "\n")
        frob.flush()

        Ist = ["Id", "Name", "Phone no", "Age", "Gender", "Email Id", "Adhaar No", "Destination", "Accomodation", "Priority", "Date of Travel", "Payment mode", "Travel Insurance", "Export Luggage"]
        pq = ["Distance", "You have to Pay"]

        if ask == 'yes':
            # Write personal and travel details to the file
            for i in data:
                for a in range(len(Ist)):
                    frob.writelines(Ist[a] + '-' + str(i[a]) + "\n")
                    frob.flush()

            for j in data1:
                frob.writelines(pq[0] + '-' + str(j[0]) + ' km' + "\n")
                frob.flush()
                frob.writelines(pq[1] + '-' + 'Rs.' + str(j[1]) + "\n\n")
                frob.flush()
                
            frob.flush()
            frob.writelines("-" * 42 + "THANK YOU " + "-" * 42 + '\n')
            frob.flush()
            frob.writelines(("-" * 99) + "\n")
            frob.flush()

        # Open the file with the default viewer
        os.startfile("print.txt", "open")



def invexit():
    inv.destroy()
    selectmenu()

def printing():
    ask = messagebox.askyesno("Showinfo", "Do you want to print receipt?")
    tel = Tele.get()
    tcheck = tel.isdigit()
    trc = trcl.get()

    # Use parameterized queries for better security
    cur = conn.execute("SELECT * FROM pays WHERE PHONE=?", (tel,))
    cursor = conn.execute("SELECT * FROM newbook WHERE PHONE=? AND DT=?", (tel, trc))
    cursor1 = conn.execute("SELECT DIST, TRACOST, LUGCOST, TOTCOST, DISCOST FROM pays WHERE PHONE=?", (tel,))

    op = ["Id:", "Name:", "Phone no.:", "Age:", "Gender:", "Email Id:", "Adhaar No:", "Destination:", "Accommodation:", "Priority:", "Date of Travel:", "Payment mode:", "Travel Insurance:", "Export Luggage:"]
    pq = ["Distance:", "Travel Cost:", "Luggage Charge:", "Total Cost:", "You have to Pay:"]

    if ask>0:
        if tel == '' or trc == 'dd/mm/yyyy':
            messagebox.showerror("Error", "Please fill the empty fields!")
        elif tcheck==False or len(tel) != 10:
            messagebox.showerror("Error", "Please enter a valid phone number!")
        elif cur.fetchone():
            Label(frame2, text=(" " * 20 + "Travel Bill" + " " * 20), fg="#000000", font=("Arial", 15, "bold")).place(x=600, y=260)
            z = 320
            for i in range(len(op)):
                global listlab
                listlab = Label(frame2, text=op[i], fg="#1434A4", font=("Arial", 10, "bold")).place(x=250, y=z)
                z = z + 20

            zz = 320
            for x in cursor:
                for j in range(len(x)):
                    global dblab
                    dblab = Label(frame2, text=x[j], fg="black", font=("Arial", 10, "bold")).place(x=400, y=zz)
                    zz = zz + 20

            dblab = Label(frame2, text='|\n|\n|\n|\n|', fg="black", font=("Arial", 40)).place(x=650, y=300)
            y = 320
            for i in range(len(pq) - 1):
                global tralab
                tralab = Label(frame2, text=pq[i], fg="#1434A4", font=("Arial", 10, "bold")).place(x=740, y=y)
                y = y + 20

            tralab = Label(frame2, text=pq[4], fg="#1434A4", font=("Arial", 12, "bold")).place(x=740, y=540)
            yy = 340
            for x in cursor1:
                global dbtralab
                dbtralab = Label(frame2, text=str(x[0]) + ' km', fg="black", font=("Arial", 10, "bold")).place(x=900, y=320)
                for j in range(1, len(x) - 1):
                    dbtralab = Label(frame2, text='Rs.' + str(x[j]), fg="black", font=("Arial", 10, "bold")).place(x=900, y=yy)
                    yy = yy + 20
                dbtralab = Label(frame2, text=('-' * 80), fg="black", font=("Arial", 10)).place(x=700, y=500)
                dbtralab = Label(frame2, text='Rs.' + str(x[4]), fg="black", font=("Arial", 12, "bold")).place(x=900, y=540)

            messagebox.showinfo("Congratulations", "Bill has been printed!")

    else:
        messagebox.showerror("Error", "Phone no. or date is not matching!")

def invoice():
    global inv
    inv = Tk()
    inv.title("Select")
    inv.geometry("1300x660+20+10")
    inv.resizable(False, False)
    inv.configure(background="white")

    global Tele
    global trcl
    Tele = StringVar()
    trcl = StringVar()

    global frame1
    frame1 = Frame(inv, width=1300, height=660, bg='#b6d0e2', relief=RIDGE, bd=10).place(x=0, y=0)
    global frame2
    frame2 = Frame(frame1, width=1280, height=400, relief=RIDGE, bd=10).place(x=10, y=250)

    Top = Label(frame1, text="Printing Bill", bg="#1434A4", font=("Arial", 30, "bold"), bd=20)
    Top.place(x=500, y=10)

    lbltele = Label(frame1, font=('Arial', 14, 'bold'), bg='#b6d0e2', text="Enter\nPhone No.", bd=7)
    lbltele.place(x=200, y=150)

    txttele = Entry(frame1, font=('Arial', 12, 'bold'), textvariable=Tele, bd=5, insertwidth=1, justify=LEFT)
    txttele.place(x=330, y=162)

    lblcal = Label(frame1, font=('Arial', 14, 'bold'), bg='#b6d0e2', text="Enter Date", bd=7)
    lblcal.place(x=550, y=155)

    global txtcal2
    txtcal2=Entry(frame1,font=('arial',12,),textvariable=trcl,bd=5,insertwidth=1,justify=LEFT)
    txtcal2.place(x=670,y=162)
    txtcal2.insert(0,'dd/mm/yyyy')
    txtcal2.bind("<1>",tradate)
    
    phne = Button(frame1, padx=20, bd=7, bg='#0096ff', font=('Arial', 10, 'bold'), width=3, text='Enter', command=printing).place(x=900, y=160)
    prn = Button(frame2, padx=20, bd=5, bg='yellow', font=('Arial', 10, 'bold'), width=3, text='Print', command=print_details).place(x=1204, y=610)

    exbtn = Button(inv, text="Back", width=4, height=1, fg="red", font=("Georgia", 12), padx=5, bd=5, command=invexit).place(x=10, y=10)

def ibook():
    menu.destroy()
    booking()
def menutoinvo():
    menu.destroy()
    invoice()
def seldele(ab):
    ab.destroy()
    booking()
    return
def dele(ab):
    ab.destroy()
    locview()
    return

#=============================== WINDOW LOCATION ===================================#

def chennai():
    loc.destroy()
    ch=Tk()
    ch.title("Chennai")
    ch.geometry("1200x650+0+0")
    ch.resizable(False,False)
    ch.configure(background="#87ceeb")
    Label(ch,text='Chennai',bg='#87ceeb',fg='black',font=('Bahnschrift',30,'bold','underline')).place(x=550,y=0)
    Label(ch,text="Chennai, on the Bay of Bengal in eastern India,\nis the capital of the state of Tamil Nadu.\nThe city is home to Fort St. George, built in 1644 and now a museum\nshowcasing the city’s roots as a British military garrison\nand East India Company trading outpost, when it was called Madras.\nReligious sites include Kapaleeshwarar Temple, adorned with carved\nand painted gods, and St. Mary’s, a 17th-century Anglican church.",bg='#87ceeb',fg='black',font=('Bahnschrift',14,'bold')).place(x=550,y=150)
    Label(ch,text='BEST HOTEL NEARBY',bg='#87ceeb',fg='black',font=('Bahnschrift',13,'bold','underline')).place(x=680,y=400)
    Label(ch,text='Friendlystay-An Home Stay And Elite\n Palette-The Slate Hotel \n Hotel Park Elanza',bg='#87ceeb',fg='black',font=('Bahnschrift',12,'bold')).place(x=640,y=430)
    photo=PhotoImage(file="Chennai.png")
    sub=photo.subsample(1,1)
    label=Label(ch,image=sub)
    label.image=sub
    label.place(x=40,y=90)

    exbtn=Button(ch,text="Back",width=3,height=1,bg='red',fg="black",font=("Georgia",12),padx=5,bd=5,command=lambda:dele(ch)).place(x=0,y=0)
    return

def kanyakumari():
    loc.destroy()
    kk=Tk()
    kk.title("Kanyakumari")
    kk.geometry("1200x650+0+0")
    kk.resizable(False,False)
    kk.configure(background="#CCFF2F")
    Label(kk,text='Kanyakumari',bg='#CCFF2F',fg='black',font=('Bahnschrift',30,'bold','underline')).place(x=550,y=0)
    Label(kk,text="Kanyakumari is a coastal town in the state of Tamil Nadu\non India's southern tip. Jutting into the Laccadive Sea,\nthe town was known as Cape Comorin during British rule\nand is popular for watching sunrise and sunset over the ocean.\nIt's also a noted pilgrimage site thanks to its Bagavathi Amman Temple,\ndedicated to a consort of Shiva, and its Our Lady of Ransom Church,\na center of Indian Catholicism.",bg='#CCFF2F',fg='black',font=('Bahnschrift',13,'bold')).place(x=550,y=150)
    Label(kk,text='BEST HOTEL NEARBY',bg='#CCFF2F',fg='black',font=('Bahnschrift',13,'bold','underline')).place(x=730,y=400)
    Label(kk,text='Hotel Samudra\nHotel AR Residency\nHotel Skyark',bg='#CCFF2F',fg='black',font=('Bahnschrift',12,'bold')).place(x=740,y=430)
    photo=PhotoImage(file="Kanyakumari.png")
    sub=photo.subsample(1,1)
    label=Label(kk,image=sub)
    label.image=sub
    label.place(x=40,y=90)

    exbtn=Button(kk,text="Back",width=3,height=1,bg='red',fg="black",font=("Georgia",12),padx=5,bd=5,command=lambda:dele(kk)).place(x=0,y=0)
    return

def mahabalipuram():
    loc.destroy()
    mbp=Tk()
    mbp.title("Mahabalipuram")
    mbp.geometry('1200x670+50+0')
    mbp.resizable(False,False)
    mbp.configure(background='#e3963e')
    Label(mbp,text='Mahabalipuram',bg='#e3963e',fg='black',font=('Bahnschrift',30,'bold','underline')).place(x=550,y=0)
    Label(mbp,text='Mamallapuram, or Mahabalipuram, is a town on a strip of\nland between the Bay of Bengal and the Great Salt Lake,\nin the south Indian state of Tamil Nadu.\nIt’s known for its temples and monuments built\nby the Pallava dynasty in the 7th and 8th centuries.',bg='#e3963e',fg='black',font=('Bahnschrift',15,'bold')).place(x=600,y=250)
    Label(mbp,text='BEST HOTEL NEARBY',bg='#e3963e',fg='black',font=('Bahnschrift',14,'bold','underline')).place(x=720,y=450)
    Label(mbp,text='Daphne Hotel\nThiru Pavilion Retreat\nBay Treasure',bg='#e3963e',fg='black',font=('Bahnschrift',13,'bold')).place(x=720,y=480)
    photo=PhotoImage(file="Mahabalipuram.png")
    sub=photo.subsample(1,1)
    label=Label(mbp,image=sub)
    label.image=sub
    label.place(x=40,y=90)

    exbtn=Button(mbp,text="Back",width=3,height=1,bg='red',fg="black",font=("Georgia",12),padx=5,bd=5,command=lambda:dele(mbp)).place(x=0,y=0)
    return

def ooty():
    loc.destroy()
    ot=Tk()
    ot.title("Ooty")
    ot.geometry('1200x670+0+0')
    ot.resizable(False,False)
    ot.configure(background="#90ee90")
    Label(ot,text='Ooty',bg='#90ee90',fg='black',font=('Bahnschrift',30,'bold','underline')).pack(side=TOP)
    Label(ot,text="Ooty (short for Udhagamandalam) is a resort town\nin the Western Ghats mountains, in southern India's Tamil Nadu state.\nFounded as a British Raj summer resort,\nit retains a working steam railway line.\nOther reminders of its colonial past include Stone House,\na 19th-century residence, and the circa-1829 St. Stephen’s Church.\nIts 55-acre Government Botanical Garden\nlies on the slopes of Doddabetta Peak.",bg='#90ee90',fg='black',font=('Bahnschrift',14,'bold')).place(x=550,y=150)
    Label(ot,text='BEST HOTEL NEARBY',bg='#90ee90',fg='black',font=('Bahnschrift',13,'bold','underline')).place(x=730,y=400)
    Label(ot,text='Hotel Silver Oak\nHotel Khems\nLance Silver Falls Resorts',bg='#90ee90',fg='black',font=('Bahnschrift',12,'bold')).place(x=710,y=430)
    photo=PhotoImage(file="Ooty.png")
    sub=photo.subsample(1,1)
    label=Label(ot,image=sub)
    label.image=sub
    label.place(x=40,y=90)

    exbtn=Button(ot,text="Back",width=3,height=1,bg='red',fg="black",font=("Georgia",12),padx=5,bd=5,command=lambda:dele(ot)).place(x=0,y=0)
    return

def kodaikanal():
    loc.destroy()
    kd=Tk()
    kd.title("Kodaikanal")
    kd.geometry('1250x670+0+0')
    kd.resizable(False,False)
    kd.configure(background='#b6d0e2')
    Label(kd,text='Kodaikanal',bg='#b6d0e2',fg='black',font=('Bahnschrift',30,'bold','underline')).pack(side=TOP)
    Label(kd,text='Kodaikanal is a hill town in the\nsouthern Indian state of Tamil Nadu.\nIt’s set in an area of granite cliffs,\nforested valleys, lakes, waterfalls and grassy hills.\nAt 2,000 meters above sea level, the town centers around man-made,\nstar-shaped Kodaikanal Lake, bordered by evergreen forest.',bg='#b6d0e2',fg='black',font=('Bahnschrift',14,'bold')).place(x=600,y=200)
    Label(kd,text='BEST HOTEL NEARBY',bg='#b6d0e2',fg='black',font=('Bahnschrift',13,'bold','underline')).place(x=700,y=450)
    Label(kd,text='Flghr Pc Residency\nCloud Walk\nJC Residency Kodaikanai',bg='#b6d0e2',fg='black',font=('Bahnschrift',12,'bold')).place(x=710,y=480)
    photo=PhotoImage(file="Kodaikanal.png")
    sub=photo.subsample(1,1)
    label=Label(kd,image=sub)
    label.image=sub
    label.place(x=40,y=90)

    exbtn=Button(kd,text="Back",width=3,height=1,bg='red',fg="black",font=("Georgia",12),padx=5,bd=5,command=lambda:dele(kd)).place(x=0,y=0)
    return

def madurai():
    loc.destroy()
    md=Tk()
    md.title("Madurai")
    md.geometry('1250x670+0+0')
    md.resizable(False,False)
    md.configure(background="#3BDBA0")
    Label(md,text='Madurai',bg='#3BDBA0',fg='black',font=('Bahnschrift',30,'bold','underline')).pack(side=TOP)
    Label(md,text='Madurai is an energetic, ancient city on the Vaigai River\nin the South Indian state of Tamil Nadu.\nIts skyline is dominated by the 14 colorful\ngopurams (gateway towers) of Meenakshi Amman Temple.\nCovered in bright carvings of Hindu gods,\nthe Dravidian-style temple is a major pilgrimage site.\nMillions attend the processions and ceremonies of April\nChithirai Festival celebrating Meenakshi and Lord Vishnu.',bg='#3BDBA0',fg='black',font=('Bahnschrift',14,'bold')).place(x=600,y=150)
    Label(md,text='BEST HOTEL NEARBY',bg='#3BDBA0',fg='black',font=('Bahnschrift',13,'bold','underline')).place(x=745,y=450)
    Label(md,text='Hotel Vijay\nHotel Temple View\nHotel Lotus',bg='#3BDBA0',fg='black',font=('Bahnschrift',12,'bold')).place(x=750,y=480)
    photo=PhotoImage(file="Madurai.png")
    sub=photo.subsample(1,1)
    label=Label(md,image=sub)
    label.image=sub
    label.place(x=40,y=90)

    exbtn=Button(md,text="Back",width=3,height=1,bg='red',fg="black",font=("Georgia",12),padx=5,bd=5,command=lambda:dele(md)).place(x=0,y=0)
    return

def kanchipuram():
    loc.destroy()
    kp=Tk()
    kp.title("Kanchipuram")
    kp.geometry('1250x670+0+0')
    kp.resizable(False,False)
    kp.configure(background='#FF2FB1')
    Label(kp,text='Kanchipuram',bg='#FF2FB1',fg='black',font=('Bahnschrift',30,'bold','underline')).pack(side=TOP)
    Label(kp,text='Kanchipuram, also known as Kanchi, is an\nancient city in southern India’s Tamil Nadu state.\nConsidered a holy pilgrimage site by Hindus,\nit is home to many temples. The 8th-century Kailasanathar Temple,\ndedicated to Lord Shiva, is a vast complex with intricate sandstone carvings.\nUlagalanda Perumal Temple houses a huge\nstatue of Lord Vishnu. A mango tree in the Ekambareswarar\nTemple courtyard is thought to be sacred.',bg='#FF2FB1',fg='black',font=('Bahnschrift',14,'bold')).place(x=550,y=150)
    Label(kp,text='BEST HOTEL NEARBY',bg='#FF2FB1',fg='black',font=('Bahnschrift',14,'bold','underline')).place(x=780,y=450)
    Label(kp,text='Hotel SSK GrandKanchipuram\nMM Legacy Kanchipuram\nTCS Residency',bg='#FF2FB1',fg='black',font=('Bahnschrift',12,'bold')).place(x=760,y=480)
    photo=PhotoImage(file="Kanchipuram.png")
    sub=photo.subsample(1,1)
    label=Label(kp,image=sub)
    label.image=sub
    label.place(x=40,y=90)

    exbtn=Button(kp,text="Back",width=3,height=1,bg='red',fg="black",font=("Georgia",12),padx=5,bd=5,command=lambda:dele(kp)).place(x=0,y=0)
    return

def rameshwaram():
    loc.destroy()
    rw=Tk()
    rw.title("Rameshwaram")
    rw.geometry('1250x670+0+0')
    rw.resizable(False,False)
    rw.configure(background="#B055ED")
    Label(rw,text='Rameshwaram',bg='#B055ED',fg='black',font=('Bahnschrift',30,'bold','underline')).place(x=530,y=0)
    Label(rw,text='Rameswaram is a town on Pamban Island,\nin the southeast Indian state of Tamil Nadu.\nIt’s known for Ramanathaswamy Temple,\na Hindu pilgrimage site with ornate corridors,\nhuge sculpted pillars and sacred water tanks.\nDevotees bathe in the waters of Agni Theertham,\noff the beach east of the temple.',bg='#B055ED',fg='black',font=('Bahnschrift',14,'bold')).place(x=650,y=150)
    Label(rw,text='BEST HOTEL NEARBY',bg='#B055ED',fg='black',font=('Bahnschrift',12,'bold','underline')).place(x=750,y=450)
    Label(rw,text='Hotel Aalayam\nHotel Island Star\nHotel Balaji',bg='#B055ED',fg='black',font=('Bahnschrift',12,'bold')).place(x=760,y=480)
    photo=PhotoImage(file="Rameshwaram.png")
    sub=photo.subsample(1,1)
    label=Label(rw,image=sub)
    label.image=sub
    label.place(x=40,y=90)

    exbtn=Button(rw,text="Back",width=3,height=1,bg='red',fg="black",font=("Georgia",12),padx=5,bd=5,command=lambda:dele(rw)).place(x=0,y=0)
    return    

def coimbatore():
    loc.destroy()
    cb=Tk()
    cb.title("Coimbatore")
    cb.geometry('1250x670+0+0')
    cb.resizable(False,False)
    cb.configure(background="#DDE320")
    Label(cb,text='Coimbatore',bg='#DDE320',fg='black',font=('Bahnschrift',30,'bold','underline')).place(x=560,y=0)
    Label(cb,text='Coimbatore is a city in the south Indian\nstate of Tamil Nadu. To the northwest is the centuries-old,\nDravidian-style Arulmigu Subramaniyaswami Temple, Marudamalai.\nThe colorful and intricately carved\nArulmigu Patteeswarar Swamy Temple lies southeast of here.\nIn the center, the Gass Forest Museum has a huge collection\nof preserved animals and tree trunks.\nSoutheast, birds and butterflies inhabit Singanallur Lake.',bg='#DDE320',fg='black',font=('Bahnschrift',13,'bold')).place(x=650,y=150)
    Label(cb,text='BEST HOTEL NEARBY',bg='#DDE320',fg='black',font=('Bahnschrift',14,'bold','underline')).place(x=770,y=450)
    Label(cb,text='Hotel Vilvah\nCrystal Lake Suites\nHotel City Tower',bg='#DDE320',fg='black',font=('Bahnschrift',12,'bold')).place(x=790,y=480)
    photo=PhotoImage(file="Coimbatore.png")
    sub=photo.subsample(1,1)
    label=Label(cb,image=sub)
    label.image=sub
    label.place(x=40,y=90)

    exbtn=Button(cb,text="Back",width=3,height=1,bg='red',fg="black",font=("Georgia",12),padx=5,bd=5,command=lambda:dele(cb)).place(x=0,y=0)
    return

def vellore():
    loc.destroy()
    vl=Tk()
    vl.title("Vellore")
    vl.geometry('1250x670+50+0')
    vl.resizable(False,False)
    vl.configure(background='#466DF5')
    Label(vl,text='Vellore',bg='#466DF5',fg='black',font=('Bahnschrift',30,'bold','underline')).place(x=560,y=0)
    Label(vl,text='Vellore is a city in the state of Tamil Nadu,\nin southern India. It is known for 16th-century Vellore Fort,\nwith its imposing granite walls and surrounding moat.\nInside the fort, the Jalakandeswarar Temple\nfeatures many ornate sculptures.\nNearby, the Government Museum has prehistoric relics\nand natural history displays.\nBy the Palar River, the Muthu Mandapam memorial\nhouses the tomb of a Tamil leader.',bg='#466DF5',fg='black',font=('Bahnschrift',13,'bold')).place(x=650,y=150)
    Label(vl,text='BEST HOTEL NEARBY',bg='#466DF5',fg='black',font=('Bahnschrift',14,'bold','underline')).place(x=770,y=450)
    Label(vl,text='Hotel Benzz Park Vellore\nFabHotel Prince Park\nHotel Royal Grande',bg='#466DF5',fg='black',font=('Bahnschrift',12,'bold')).place(x=770,y=480)
    photo=PhotoImage(file="Vellore.png")
    sub=photo.subsample(1,1)
    label=Label(vl,image=sub)
    label.image=sub
    label.place(x=40,y=90)

    exbtn=Button(vl,text="Back",width=3,height=1,bg='red',fg="black",font=("Georgia",12),padx=5,bd=5,command=lambda:dele(vl)).place(x=0,y=0)
    return


#=========================== OPEN MAP =================================#

def ldele(ab):
    ab.destroy()
    selectmenu()
    return

def locview():
    global loc
    loc=Tk()
    loc.title("Location")
    loc.geometry('1200x690+50+10')
    loc.resizable(False,False)
    loc.configure(background='#F5E139')
    ltitle=Label(loc,text='Click the location to view',bg='#F5E139',fg='black',font=('Georgia',25,'bold','underline')).pack(side=TOP)
    photo2=PhotoImage(file="Tamilnadu.png")
    sub=photo2.subsample(1,1)
    label1=Label(loc,image=sub)
    label1.image=sub
    label1.place(x=350,y=50)
    ch=Button(loc,text="Chennai",fg="black",bg='white',font=("Arial",8),border=0,cursor='hand2',command=chennai).place(x=760,y=95)
    kk=Button(loc,text="Kanyakumari",fg="black",bg='white',font=("Arial",8),border=0,cursor='hand2',command=kanyakumari).place(x=490,y=600)
    mbp=Button(loc,text="Mahabalipuram",fg="black",bg='white',font=("Arial",8),border=0,cursor='hand2',command=mahabalipuram).place(x=725,y=150)
    ot=Button(loc,text="Ooty",fg="black",bg='white',font=("Arial",8),border=0,cursor='hand2',command=ooty).place(x=430,y=280)
    kd=Button(loc,text="Kodaikanal",fg="black",bg='white',font=("Arial",8),border=0,cursor='hand2',command=kodaikanal).place(x=510,y=400)
    md=Button(loc,text="Madurai",fg="black",bg='white',font=("Arial",8),border=0,cursor='hand2',command=madurai).place(x=550,y=445)
    kp=Button(loc,text="Kanchipuram",fg="black",bg='white',font=("Arial",8),border=0,cursor='hand2',command=kanchipuram).place(x=705,y=110)
    rw=Button(loc,text="Rsmeshwaram",fg="black",bg='white',font=("Arial",8),border=0,cursor='hand2',command=rameshwaram).place(x=550,y=500)
    cb=Button(loc,text="Coimbatore",fg="black",bg='white',font=("Arial",8),border=0,cursor='hand2',command=coimbatore).place(x=470,y=330)
    vl=Button(loc,text="Vellore",fg="black",bg='white',font=("Arial",8),border=0,cursor='hand2',command=vellore).place(x=645,y=130)
    exbtn=Button(loc,text="Back",width=5,height=1,fg="black",bg="red",font=("Georgia",12),padx=5,bd=5,command=lambda:ldele(loc)).place(x=0,y=0)
    Label(loc,text='*These are the top 10 tourist places\nin the state of Tamil Nadu',bg='#F5E139',fg='black',font=('arial',10,'bold')).place(x=920,y=200)
    Button(loc,text="Want to see our Packages ?",width=20,bg='#F5E139',cursor='hand2',fg='#4E73D9',command=tourpckges,font=("Arial",11,'underline'),bd=0).place(x=940,y=250)
    exbtn=Button(loc,text="Back",width=5,height=1,fg="black",bg="red",font=("Georgia",12),padx=5,bd=5,command=lambda:ldele(loc)).place(x=0,y=0)
    return

def locyesno():
    menu.destroy()
    locview()


#====================== TOUR PACKAGES ===========================#
def booke():
    tpk.destroy()
    booking()

def menutotour():
    menu.destroy()
    tourpckges()

def tourtomenu():
    tpk.destroy()
    selectmenu()

#def tourtobook():
    #tpk.destroy()
    #booking()

def tourpckges():
    global tpk
    tpk=Tk()
    tpk.title("Welcome")
    tpk.geometry("1200x600+0+0")
    tpk["bg"]='#FFF8DC'
    tpk.resizable(False,False)

    Label(tpk,text='Our Travel Packages',bg='#FFF8DC',fg='#000080',font=('Bahnschrift',30,'bold')).pack(side=TOP)

    style1=ttk.Style(tpk)
    style1.theme_use('clam')
    style1.configure("Heading",font=('Bahnschrift',12),background="light blue",foreground="black")
    tree=ttk.Treeview(tpk,height=10)
    tree['columns']=('Destination','Standard(per head)','Executive(per head)')
    tree['show']='headings'
    widt=[200,250,250]


    for cn,wid in zip(tree['columns'],widt):
        tree.heading(cn,text=cn)
        tree.column(cn,minwidth=wid,width=wid,anchor="center")
        dest=['Chennai','Kanyakumari','Mahabalipuram','Ooty','Kodaikanal','Madurai','Kanchipuram','Rameshwaram','Coimbatore','Vellore']
        stcost=[2709,428,1912,684,1409,974,3149,633,2763,2745]
        ecost=[3865,575,2847,878,2876,1505,4094,987,3784,4876]
        for i in range(len(dest)):
            tree.insert('','end',text='',values=(dest[i],str(float(stcost[i])),str(float(ecost[i]))))
        tree.place(relx=0.5,rely=0.4,anchor="center")
        Label(tpk,text='*All values are in INR',bg='#FFF8DC',fg='black',font=('arial',10,'bold')).place(x=400,y=400)
        Label(tpk,text='**Luggage cost excluded',bg='#FFF8DC',fg='black',font=('arial',10,'bold')).place(x=600,y=400)
        Button(tpk,text="Want to Book Now ?",width=20,bg='#FFF8DC',cursor='hand2',fg='#57a1f8',command=booke,font=("Arial",10),bd=0).place(x=500,y=450)
        exbutton=Button(tpk,text="Back",command=tourtomenu,width=5,height=1,bg='red',fg='#000000',font=("Georgia",10),padx=5,bd=3).place(x=0,y=0)

def selectmenu():
    global menu
    menu=Tk()
    menu.title("Welcome")
    menu.geometry("1285x690+0+0")
    menu["bg"]='orange'
    menu.resizable(False,False)


    topframe=Frame(menu,width=1285,height=80,bg='white',relief=RIDGE,bd=10).place(x=0,y=0)
    frame1=Frame(menu,width=1190,height=550,bg='white',relief=RIDGE,bd=10).place(x=50,y=80)
    photo=PhotoImage(file="tnview.png")
    sub1=photo.subsample(1,1)
    label1=Label(frame1,image=sub1)
    label1.place(x=54,y=83)
    wel=Label(topframe,text='Tamil Nadu Travel Management System',bg='white',fg='blue',font=('Bahnschrift',28,'bold')).place(x=300,y=12)
    loc=Button(frame1,text="Locations",width=12,height=2,bg="#4BC983",fg="white",command=locyesno,font=("Georgia",12,"bold"),padx=15,bd=5).place(x=580,y=200)
    pckg=Button(frame1,text="Travel Packages",width=12,height=2,bg="#4BC983",fg="white",command=menutotour,font=("Georgia",12,"bold"),padx=15,bd=5).place(x=580,y=300)
    book=Button(frame1,text="New Booking",width=12,height=2,bg="#4BC983",fg="white",command=ibook,font=("Georgia",12,"bold"),padx=15,bd=5).place(x=580,y=400)
    getinv=Button(frame1,text="Get Invoice",width=12,height=2,bg="#4BC983",fg="white",command=menutoinvo,font=("Georgia",12,"bold"),padx=15,bd=5).place(x=580,y=500)
    exbutton=Button(frame1,text="Exit",command=iexit,width=3,height=1,bg='yellow',fg="#000000",font=("Georgia",10),padx=8,bd=2).place(x=1187,y=85)
    global l1
    l1=Label(menu,font=('Airal',12,'bold'),bg='white')
    l1.place(x=10,y=15)
    mytime()
    menu.mainloop()

#=============================== ADMIN MENU ====================================#

def Adele(ab):
    Adele=messagebox.askyesno("Confirmation",'Do you want to exit ?')
    if Adele>0:
        ab.destroy()
        addmenu()
        return


def payprint():
    ask = messagebox.askquestion("showinfo", "Do you want to print details?")
    xo=""
    
    # Correct SQL query
    qu = "SELECT NAME, DEST, ACC, DT, DIST, DISCOST from newbook, pays WHERE newbook.PHONE = pays.PHONE"
    cursor = conn.execute(qu)
    data = cursor.fetchall()

    # Open the file to write
    with open("payprint.txt", 'w') as frob:
        frob.writelines(("-" * 50) + "PAYMENT DETAILS" + ("-" * 50) + "\n\n")
        frob.flush()
        frob.writelines(("-" * 150) + "\n")
        frob.flush()

        # Column headers
        l = ["Name", "Destination", "Accomodation", "Date of Travel", "Distance", "Payment"]
        frob.writelines('{0:<30}{1:<20}{2:<20}{3:<25}{4:<20}{5:<15}\n'.format(l[0], l[1], l[2], l[3], l[4], l[5]))
        frob.flush()

        frob.writelines(("-" * 150) + "\n")
        frob.flush()

        if ask == 'yes':
            for i in data:
                # Write data rows
                frob.writelines('{0:<30}{1:<20}{2:<20}{3:<25}{4:<20}{5:<15}\n'.format(i[0], i[1], i[2], i[3], i[4], 'Rs.' + str(i[5])))
                frob.flush()

        frob.writelines(("-" * 150) + "\n")
        frob.flush()

    # Open the file with default application (e.g., Notepad)
    os.startfile("payprint.txt", "open")

def traprint():
    ask = messagebox.askquestion("showinfo", "Do you want to print details?")
    xo = ""
    qu = ("SELECT * from newbook")
    cursor = conn.execute(qu)
    data = cursor.fetchall()

    # Open file to write details
    with open("travelprint.txt", 'w') as frob:
        frob.writelines(("-" * 70) + "LOGIN DETAILS" + ("-" * 70) + "\n\n")
        frob.flush()
        frob.writelines(("-"*180)+"\n")
        frob.flush()
        
        
        # Writing the headers
        l = ["Id", "Name", "Phone no.", "Age", "Gender", "Email Id", "Adhaar No.", "Destination", "Accomodation", 
             "Priority", "Date of Travel", "Payment mode"]
        frob.writelines("{0:<8}{1:<25}{2:<15}{3:<5}{4:<8}{5:<20}{6:<15}{7:<15}{8:<15}{9:<10}{10:<15}{11:<15}\n".format(l[0], l[1], l[2], l[3], l[4], 
                                                                                       l[5], l[6], l[7], l[8], l[9], l[10], l[11]))
        frob.flush()
        
        # Writing a separator line
        frob.writelines(("-" * 180) + "\n")
        frob.flush()
        
        # If user chooses 'yes' to print details
        if ask == 'yes':
            for i in data:
                frob.writelines("{0:<8}{1:<25}{2:<15}{3:<5}{4:<8}{5:<20}{6:<15}{7:<15}{8:<15}{9:<10}{10:<15}{11:<15}\n".format(i[0], i[1], i[2], i[3], i[4],
                                                                                            i[5], i[6], i[7], i[8], i[9], i[10], i[11]))
                frob.flush()
        
        # Writing a final separator line
        frob.writelines(("-" * 180) + "\n")
        frob.flush()

    # Correct method to open the file with the default application (e.g., Notepad)
    os.startfile("travelprint.txt", "open")


def lodata():
    admm.destroy()
    global lo
    lo=Tk()
    lo.title("Show Details")
    lo.geometry("1200x650+20+20")
    lo["bg"]='grey'
    lo.resizable(False,False)
    frame1=Frame(lo,width=1200,height=650,bg='#F2E891',relief=RIDGE,bd=8).place(x=0,y=0)
    Label(lo,text='LOGIN DATABASE',bg='#F2E891',fg='blue',font=('Bahnschrift',25,'bold','underline')).place(x=500,y=12)
    cursor=conn.execute('SELECT * from uslogin')
    style1=ttk.Style(lo)
    style1.theme_use('alt')
    style1.configure("Heading",font=('Bahnschrift',10),background="red",foreground="Blue")
    tree=ttk.Treeview(lo,height=10)
    tree['columns']=('Id','Fullname','Username','Password','Phone no.','Email','Gender','Date of Birth')
    tree['show']='headings'
    widt=[30,100,100,80,150,200,50,100]
    for cn,wid in zip(tree['columns'],widt):
        tree.heading(cn,text=cn)
        tree.column(cn,minwidth=wid,width=wid,anchor="center")
    r = 0
    for i in cursor:
        if len(i)>=8:
            tree.insert('', 'end', text='', values=(i[0], i[1], i[2], i[3], i[4], i[5], i[6], i[7]))
            r=r+1
        else:
            values=tuple(i) + ('',) * (8 - len(i))
            tree.insert('','end', text='', values=values)

    tree.place(relx=0.5, rely=0.65, anchor="center")


    exbtn=Button(lo,text="Back",width=3,height=1,bg='red',fg="black",font=("Georgia",12),padx=5,command=lambda:Adele(lo)).place(x=8,y=8)

def shodata():
    admm.destroy()  # Assuming admm is the root window or another window

    global sd
    sd = Tk()
    sd.title("Show Details")
    sd.geometry("1200x650+20+20")
    sd["bg"] = 'grey'
    sd.resizable(False, False)

    frame1 = Frame(sd, width=1200, height=650, bg='#F2E891', relief=RIDGE, bd=8).place(x=0, y=0)
    Label(sd, text='TRAVEL DATABASE', bg='#F2E891', fg='blue', font=('Bahnschrift', 25, 'bold', 'underline')).place(x=500, y=12)

    cursor = conn.execute('SELECT * from newbook')

    style2 = ttk.Style(sd)
    style2.theme_use('alt')
    style2.configure("Heading", font=('Bahnschrift', 10), background="red", foreground="Blue")

    tree = ttk.Treeview(sd, height=10)
    tree['columns'] = ("ID", "Name", "Phone no.", "Age", "Gender", "Email Id", "Adhaar No.", "Destination", "Accomodation", "Priority", "Date of Travel", "Payment mode", "Travel Insurance", "Export Luggage")
    tree['show'] = 'headings'

    widt = [30, 100, 80, 30, 50, 150, 80, 80, 80, 60, 100, 80, 100, 90]
    for cn, wid in zip(tree['columns'], widt):
        tree.heading(cn, text=cn)
        tree.column(cn, minwidth=wid, width=wid, anchor="center")
    r=0

    for i in cursor:
        # Check if the tuple i has at least 14 elements
        if len(i) >= 14:
            # If it has 14 elements, insert them into the tree
            tree.insert('', 'end', text='', values=(i[0], i[1], i[2], i[3], i[4], i[5], i[6], i[7], i[8], i[9], i[10], i[11], i[12], i[13]))
            r+=1
        else:
            # If it has fewer than 14 elements, pad the tuple with empty strings (or any placeholder you prefer)
            values = tuple(i) + ('',) * (14 - len(i))  # Pad with empty strings
            tree.insert('', 'end', text='', values=values)

    # Place the tree widget
    tree.place(relx=0.5, rely=0.65, anchor="center")

    # Create the "Back" button
    exbtn = Button(sd, text="Back", width=3, height=1, bg='red', fg="black", font=("Georgia", 12), padx=5, command=lambda: Adele(sd)).place(x=8, y=8)

    # Create the "Print" button
    tragdet = Button(sd, text="Print", width=10, height=1, bg='yellow', fg="black", font=("Arial", 14), padx=5, command=traprint).place(x=550, y=200)

def paydata():
    admm.destroy()
    global pd
    pd=Tk()
    pd.title("Show Details")
    pd.geometry("1200x650+20+20")
    pd["bg"]='grey'
    pd.resizable(False,False)
    frame1=Frame(pd,width=1200,height=650,bg='#F2E891',relief=RIDGE,bd=8).place(x=0,y=0)
    Label(pd,text='PAYMENT DATABASE',bg='#F2E891',fg='blue',font=('Bahnschrift',25,'bold','underline')).place(x=500,y=12)
    cursor=conn.execute('SELECT NAME,DEST,ACC,DT,DIST,TOTCOST from newbook,pays WHERE newbook.PHONE=pays.PHONE')
    style2=ttk.Style(pd)
    style2.theme_use('alt')
    style2.configure("Heading",font=('Bahnschrift',10),background="red",foreground="Blue")
    tree=ttk.Treeview(pd,height=10)
    tree['columns']=("Name","Destination","Accomodation","Date of Travel","Distance","Payment")
    tree['show']='headings'
    widt=[100,100,100,100,100,80,80]
    for cn,wid in zip(tree['columns'],widt):
        tree.heading(cn,text=cn)
        tree.column(cn,minwidth=wid,width=wid,anchor="center")
    r=0
    for i in cursor:
        tree.insert('','end',text='',values=(i[0],i[1],i[2],i[3],i[4],i[5]))
        r=r+1
    tree.place(relx=0.5,rely=0.65,anchor="center")
    exbtn=Button(pd,text="Back",width=3,height=1,bg='red',fg="black",font=("Georgia",12),padx=5,command=lambda:Adele(pd)).place(x=8,y=8)
    pgdet=Button(pd,text="Print",width=10,height=1,bg='yellow',fg="black",font=("Arial",14),padx=5,command=payprint).place(x=550,y=200)

def addmenu():
    global admm
    admm=Tk()
    admm.title("Welcome")
    admm.geometry("1300x680+0+0")
    admm["bg"]='orange'
    admm.resizable(False,False)
    topframe=Frame(admm,width=1300,height=80,bg='white',relief=RIDGE,bd=10).place(x=0,y=0)
    frame1=Frame(admm,width=1212,height=572,bg='#A7C7E7',relief=RIDGE,bd=10).place(x=50,y=80)
    photo=PhotoImage(file="")
    sub1= photo.subsample(1,1)
    label1=Label(admm,image=sub1)
    label1.place(x=53,y=83)


    wel=Label(topframe,text='TAMIL NADU MANAGEMENT SYSTEM',bg='white',fg='green yellow',font=('Bahnschrift',28,'bold')).place(x=300,y=15)
    Label(topframe,text='ADMIN PAGE',fg='#D8BFD8',bg='#0040AA',font=('Arial',25,'bold')).place(x=550,y=150)
    deta=Button(frame1,text="Travel History",width=12,height=2,bg='#6E260E',fg="white",command=shodata,font=("Georgia",12,"bold"),padx=15,bd=5).place(x=580,y=350)
    ideta=Button(frame1,text="Login Details",width=12,height=2,bg='#6E260E',fg="white",command=lodata,font=("Georgia",12,"bold"),padx=15,bd=5).place(x=580,y=250)
    pdeta=Button(frame1,text="Payment History",width=12,height=2,bg='#6E260E',fg="white",command=paydata,font=("Georgia",12,"bold"),padx=15,bd=5).place(x=580,y=450)
    exbutton=Button(topframe,text="Exit",width=3,height=1,bg='red',fg="#000000",command=adexit,font=("Georgia",10),padx=5).place(x=1212,y=85)
    global l1
    l1=Label(admm,font=('Arial',12,'bold'),bg='white')
    l1.place(x=10,y=15)
    mytime()
    admm.mainloop()
    
def regtologin():
    reg_screen.destroy()
    Loginform()
