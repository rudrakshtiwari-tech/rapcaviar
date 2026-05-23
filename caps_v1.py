from tkinter import *
from tkinter.ttk import *
import tkmacosx as tkm 
from PIL import Image, ImageTk
root = Tk()
root.geometry(f"{root.winfo_screenwidth()}x{root.winfo_screenheight()}+0+0")

root.title("Capstone")
root.resizable(True, True)
f1=Frame(root)
f2=Frame(root)
f3=Frame(root)
f4=Frame(root)
f5=Frame(root)

for frame in (f1, f2, f3, f4, f5):
    frame.place(x=0, y=0, relwidth=1, relheight=1)

def show_frame(frame):
    frame.tkraise()

def start():
    show_frame(f2)



def next():
    combo_value = combo.get()

    if combo_value == "Drake":
        show_frame(f3)

    elif combo_value == "PARTYNEXTDOOR":
        show_frame(f4)

    elif combo_value == "J Cole":
        show_frame(f5)

def submit():
    score=0

    if a1.get()=="Aubrey Drake Graham":
        score +=10
    if a2.get()=="Degrassi":
        score+=10
    if a3.get()=="OVO Sound":
        score+=10
    if a4.get()=="Raptors":
        score+=10
    if a5.get()=="May 15":
        score +=10
    msg = "Score: " +str(score)
    ans1.config(text=msg)
    sub.config(state=DISABLED)

def go_back():
  show_frame(f2)

# Load image 
img = Image.open("Drake Iceamn.jpg") # or bg.png
bg_img = ImageTk.PhotoImage(img)

# Background label inside frame
bg_label = Label(f1, image=bg_img)
bg_label.place(x=15, y=0, relwidth=1, relheight=1)
#f1

lab1=Label(f1,text="Rap Caviar", font = ("Zapfino", 55, 'bold'))
lab1.place(x=100, y=150)

start_btn=tkm.Button(f1,text="Start", font = ("Chalkduster", 40), command=start)
start_btn.place(x=200, y=450)

#f2
img1 = Image.open("pnd.jpg") 
img1=img1.resize((450,350))
bg_img1 = ImageTk.PhotoImage(img1)

lab2=Label(f2,text="Choose your favorite artist", font = ("Chalkduster", 30, "bold"))
lab2.pack(pady=40)
lab3=Label(f2, image=bg_img1)
lab3.pack(pady=10)
combo=Combobox(f2, state='readonly')
combo["values"]=["Drake", "PARTYNEXTDOOR", "J Cole"]
combo.current(0)
combo.pack()

next_btn=tkm.Button(f2,text="Next", font = ("Chalkduster", 15), command=next)
next_btn.pack(pady=10)

#f3
'''
img2 = Image.open("Drake.png") 
img2=img2.resize((450,350))
bg_img2 = ImageTk.PhotoImage(img2)
labimg2=Label(f3, image=bg_img2)
labimg2.pack(pady=10)
'''

a1=StringVar()
a2=StringVar()
a3=StringVar()
a4=StringVar()
a5=StringVar()
f3_l1=Label(f3, text="1. What is Drake’s real full name?")
q1_o1=Radiobutton(f3,text="Aubrey Drake Smith", variable = a1, value="Aubrey Drake Smith")
q1_o2=Radiobutton(f3,text="Aubrey Drake Graham", variable = a1, value="Aubrey Drake Graham")
q1_o3=Radiobutton(f3,text="Drake Aubrey Graham", variable = a1, value="Drake Aubrey Graham")
q1_o4=Radiobutton(f3,text="Aubrey Graham Jr.", variable = a1, value="Aubrey Graham Jr.")
f3_l1.pack(pady=10)

q1_o1.pack(padx=10)
q1_o2.pack(padx=10)
q1_o3.pack(padx=10)
q1_o4.pack(padx=7)


f3_l2=Label(f3, text=" 2.⁠ ⁠Which TV show made Drake famous before music?")
q2_o1=Radiobutton(f3,text="Euphoria", variable = a2, value="Euphoria")
q2_o2=Radiobutton(f3,text="Degrassi", variable = a2, value="Degrassi")
q2_o3=Radiobutton(f3,text="Riverdale", variable = a2, value="Riverdale")
q2_o4=Radiobutton(f3,text="Skins", variable = a2, value="Skins")
f3_l2.pack(pady=10)

q2_o1.pack()
q2_o2.pack()
q2_o3.pack()
q2_o4.pack()

f3_l3=Label(f3, text=" 3.⁠ ⁠What is the name of Drake's record label?")
q3_o1=Radiobutton(f3,text="TDE", variable = a3, value="TDE")
q3_o2=Radiobutton(f3,text="OVO Sound", variable = a3, value="OVO Sound")
q3_o3=Radiobutton(f3,text="XO", variable = a3, value="XO")
q3_o4=Radiobutton(f3,text="Dreamville", variable = a3, value="Dreamville")
f3_l3.pack(pady=10)

q3_o1.pack()
q3_o2.pack()
q3_o3.pack()
q3_o4.pack()

f3_l4=Label(f3, text=" 4.Which NBA team is Drake associated with?")
q4_o1=Radiobutton(f3,text="Lakers", variable = a4, value="Lakers")
q4_o2=Radiobutton(f3,text="Bulls", variable = a4, value="Bulls")
q4_o3=Radiobutton(f3,text="Raptors", variable = a4, value="Raptors")
q4_o4=Radiobutton(f3,text="Knicks", variable = a4, value="Knicks")
f3_l4.pack(pady=10)

q4_o1.pack()
q4_o2.pack()
q4_o3.pack()
q4_o4.pack()

f3_l5=Label(f3, text=" 5.What date in 2026 is Drake's album Iceman dropping?")
q5_o1=Radiobutton(f3,text="May 27", variable = a5, value="May 27")
q5_o2=Radiobutton(f3,text="July 6", variable = a5, value="July 6")
q5_o3=Radiobutton(f3,text="June 10", variable = a5, value="June 10")
q5_o4=Radiobutton(f3,text="May 15", variable = a5, value="May 15")
f3_l5.pack(pady=10)

q5_o1.pack()
q5_o2.pack()
q5_o3.pack()
q5_o4.pack()

sub=Button(f3, text = "Submit", width=20, command = submit)
sub.pack(ipady=10)
sub_back=Button(f3, text = "Go Back", width=20, command = go_back)
sub_back.pack(ipady=10)

ans1=Label(f3)
ans1.pack()


#f4
def submit1():
    score=0

    if a11.get()=="Jahron Brathwaite":
        score +=10
    if a12.get()=="2014":
        score+=10
    if a13.get()=="OVO Sound":
        score+=10
    if a14.get()=="Canadian":
        score+=10
    if a15.get()=="R&B":
        score +=10
    msg = "Score: " +str(score)
    ans1a.config(text=msg)
    sub1.config(state=DISABLED)

def go_back1():
    show_frame(f2)

a11=StringVar()
a12=StringVar()
a13=StringVar()
a14=StringVar()
a15=StringVar()
f3_l1a=Label(f4, text="1. What is PND's real full name?")
q1_o1a=Radiobutton(f4,text="Jahron Brathwaite", variable = a11, value="Jahron Brathwaite")
q1_o2a=Radiobutton(f4,text="Jamal Brathwaite", variable = a11, value="Jamal Brathwaite")
q1_o3a=Radiobutton(f4,text="John Brathwaite", variable = a11, value="John Brathwaite")
q1_o4a=Radiobutton(f4,text="James Brathwaite", variable = a11, value="James Brathwaite")
f3_l1a.pack(pady=10)

q1_o1a.pack(padx=10)
q1_o2a.pack(padx=10)
q1_o3a.pack(padx=10)
q1_o4a.pack(padx=7)


f3_l2a=Label(f4, text=" 2.⁠ When did his debut projeact release?")
q2_o1a=Radiobutton(f4,text="2012", variable = a12, value="2012")
q2_o2a=Radiobutton(f4,text="2013", variable = a12, value="2013")
q2_o3a=Radiobutton(f4,text="2014", variable = a12, value="2014")
q2_o4a=Radiobutton(f4,text="2015", variable = a12, value="2015")
f3_l2a.pack(pady=10)

q2_o1a.pack()
q2_o2a.pack()
q2_o3a.pack()
q2_o4a.pack()

f3_l3a=Label(f4, text=" 3.⁠ ⁠What record label is he signed to?")
q3_o1a=Radiobutton(f4,text="TDE", variable = a13, value="TDE")
q3_o2a=Radiobutton(f4,text="OVO Sound", variable = a13, value="OVO Sound")
q3_o3a=Radiobutton(f4,text="XO", variable = a13, value="XO")
q3_o4a=Radiobutton(f4,text="Dreamville", variable = a13, value="Dreamville")
f3_l3a.pack(pady=10)

q3_o1a.pack()
q3_o2a.pack()
q3_o3a.pack()
q3_o4a.pack()

f3_l4a=Label(f4, text=" 4.What is his nationality?")
q4_o1a=Radiobutton(f4,text="American", variable = a14, value="American")
q4_o2a=Radiobutton(f4,text="British", variable = a14, value="British")
q4_o3a=Radiobutton(f4,text="Jamaican", variable = a14, value="Jamaican")
q4_o4a=Radiobutton(f4,text="Canadian", variable = a14, value="Canadian")
f3_l4a.pack(pady=10)

q4_o1a.pack()
q4_o2a.pack()
q4_o3a.pack()
q4_o4a.pack()

f3_l5a=Label(f4, text=" 5.What is his main genre?")
q5_o1a=Radiobutton(f4,text="Rock", variable = a15, value="Rock")
q5_o2a=Radiobutton(f4,text="R&B", variable = a15, value="R&B")
q5_o3a=Radiobutton(f4,text="Drill", variable = a15, value="Drill")
q5_o4a=Radiobutton(f4,text="EDM", variable = a15, value="EDM")
f3_l5a.pack(pady=10)

q5_o1a.pack()
q5_o2a.pack()
q5_o3a.pack()
q5_o4a.pack()

sub1=Button(f4, text = "Submit", width=20, command = submit1)
sub1.pack(ipady=10)
sub_1back=Button(f4, text = "Go Back", width=20, command = go_back1)
sub_1back.pack(ipady=10)

ans1a=Label(f4)
ans1a.pack()

#f5
def submit2():
    score=0

    if a21.get()=="Jermaine Cole":
        score +=10
    if a22.get()=="Cole World: The Sideline Story":
        score+=10
    if a23.get()=="St John's":
        score+=10
    if a24.get()=="Dreamville":
        score+=10
    if a25.get()=="4 Your Eyez Only":
        score +=10
    msg = "Score: " +str(score)
    ans1b.config(text=msg)
    sub2.config(state=DISABLED)

def go_back2():
    show_frame(f2)

a21=StringVar()
a22=StringVar()
a23=StringVar()
a24=StringVar()
a25=StringVar()
f3_l1a=Label(f5, text="1. What is J Cole's real full name?")
q1_o1a=Radiobutton(f5,text="Jermaine Cole", variable = a21, value="Jermaine Cole")
q1_o2a=Radiobutton(f5,text="James Colde", variable = a21, value="James Cole")
q1_o3a=Radiobutton(f5,text="John Cole", variable = a21, value="John Cole")
q1_o4a=Radiobutton(f5,text="Jamal Cole", variable = a21, value="Jamal Cole")
f3_l1a.pack(pady=10)

q1_o1a.pack(padx=10)
q1_o2a.pack(padx=10)
q1_o3a.pack(padx=10)
q1_o4a.pack(padx=7)


f3_l2a=Label(f5, text=" 2.⁠ What was his debut album?")
q2_o1a=Radiobutton(f5,text="Born Sinner", variable = a22, value="Born Sinner")
q2_o2a=Radiobutton(f5,text="2014 FHD", variable = a22, value="2014 FHD")
q2_o3a=Radiobutton(f5,text="Cole World: The Sideline Story", variable = a22, value="Cole World: The Sideline Story")
q2_o4a=Radiobutton(f5,text="KOD", variable = a22, value="KOD")
f3_l2a.pack(pady=10)

q2_o1a.pack()
q2_o2a.pack()
q2_o3a.pack()
q2_o4a.pack()

f3_l3a=Label(f5, text=" 3.⁠ ⁠Which university did he attend?")
q3_o1a=Radiobutton(f5,text="Harvard", variable = a23, value="Harvard")
q3_o2a=Radiobutton(f5,text="NYU", variable = a23, value="NYU")
q3_o3a=Radiobutton(f5,text="St John's", variable = a23, value="St John's")
q3_o4a=Radiobutton(f5,text="UCLA", variable = a23, value="UCLA")
f3_l3a.pack(pady=10)

q3_o1a.pack()
q3_o2a.pack()
q3_o3a.pack()
q3_o4a.pack()

f3_l4a=Label(f5, text=" 4.His label is?")
q4_o1a=Radiobutton(f5,text="TDE", variable = a24, value="TDE")
q4_o2a=Radiobutton(f5,text="Dreamville", variable = a24, value="Dreamville")
q4_o3a=Radiobutton(f5,text="XO", variable = a24, value="XO")
q4_o4a=Radiobutton(f5,text="OVO", variable = a24, value="OVO")
f3_l4a.pack(pady=10)

q4_o1a.pack()
q4_o2a.pack()
q4_o3a.pack()
q4_o4a.pack()

f3_l5a=Label(f5, text=" 5.Which album has no features?")
q5_o1a=Radiobutton(f5,text="KOD", variable = a25, value="KOD")
q5_o2a=Radiobutton(f5,text="Born Sinner", variable = a25, value="Born Sinner")
q5_o3a=Radiobutton(f5,text="4 Your Eyez Only", variable = a25, value="4 Your Eyez Only")
q5_o4a=Radiobutton(f5,text="The Off Season", variable = a25, value="The Off Season")
f3_l5a.pack(pady=10)

q5_o1a.pack()
q5_o2a.pack()
q5_o3a.pack()
q5_o4a.pack()

sub2=Button(f5, text = "Submit", width=20, command = submit2)
sub2.pack(ipady=10)
sub_1back=Button(f5, text = "Go Back", width=20, command = go_back2)
sub_1back.pack(ipady=10)

ans1b=Label(f5)
ans1b.pack()

show_frame(f1)

mainloop()