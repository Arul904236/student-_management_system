import streamlit as st
import sqlite3
from datetime import datetime
from io import BytesIO
conn=sqlite3.connect("student.db",check_same_thread=False)
curs=conn.cursor()
curs.execute("""CREATE TABLE IF NOT EXISTS student(
             sid INTEGER PRIMARY KEY AUTOINCREMENT,
             sname TEXT,
             phno TEXT,
             dob TEXT,
             gender TEXT,
             address TEXT,
             photo BLOB)""")
conn.commit()
st.markdown("""
<style>
       .stApp{background-color:yellow;}
       .stTextInput input{color:white;background-color:black;}
       .stNumberInput input{background-color:orange;}
       .stTextArea textarea{background-color:red;}
</style>""",unsafe_allow_html=True)
def login():
    user_name=st.text_input('user_name:')
    password=st.text_input('password',type='password')
    login=st.button('LOGIN',type='primary')
    if login:
        if user_name=='admin' and password=='Admin@123':
            st.session_state.is_logged=True
            st.success('login successful')
            st.rerun()
        else:
             st.error("incorrect user name and password")
def add():
    name=st.text_input('enter the name:')
    phno=st.number_input('enter the password:',min_value=0)
    dob=st.date_input('enter the DOB:')
    gender=st.radio('enter the gender:',['male','female'])
    address=st.text_area('enter the addres:')
    photo=st.file_uploader('upload the photo',type=['jpg','png'])
    insert=st.button('INSERT',type='primary')
    
    if insert:
           photo_binary=photo.read() 
    else:
        photo_binary=None

    if insert:
           curs.execute("INSERT INTO student(sname,phno,dob,gender,address,photo) VALUES(?,?,?,?,?,?)",(name, phno, dob, gender, address, photo_binary))
           conn.commit()
           st.success("student added successfully")
    
   
              
def display():
    data=curs.execute("select *from student").fetchall()
    header=['SID',"NAME",'PHNO','DOB','GENDER','ADDRESS','PHOTO']
    st.write(header)
    for row in data:
        c1,c2,c3,c4,c5,c6,c7=st.columns(7)
        c1.write(row[0])
        c2.write(row[1])
        c3.write(row[2])
        c4.write(row[3])
        c5.write(row[4])
        c6.write(row[5])
        if row[6]:
             c7.image(row[6])
        else:
             c7.write("No Photo")
def remove():
    id=st.number_input('enter the id to delete')
    if st.button("DELETE"):
          query="delete from student where sid=?"
          curs.execute(query,(id,))
          conn.commit()
          st.success("student removed")
def update():
      sid=st.number_input("enter the student ID to update",min_value=1)
      if st.button("FETCH"):
         record=curs.execute("SELECT * FROM student WHERE sid=?",(sid,)).fetchone()
         if record:
            st.session_state.update_date=record
         else:
            st.error("student not found")
if "update_date" in st.session_state:
     data=st.session_state.update_date
     name=st.text_input("name",value=data[1])
     phno=st.text_input("phno",value=data[2])
     dob=st.date_input("dob",value=data[3])
     gender=st.radio("gender",["male","female"],index=0 if data[4]=="male"else 1)
     address=st.text_area("Address",value=data[5])
     new_photo=st.file_uploader("New phto(optional",type=["jpg","png"])
     if st.button("UPDATE"):
          if new_photo:
               photo_binary=new_photo.read()  
          else:
               photo_binary=data[6]   
          curs.execute("""
                       UPDATE student
                       SET sname=?,phno=?,dob=?,gender=?,address=?,photo=?
                       WHERE sid=?""",(name,phno,dob,gender,address,photo_binary,data[0]))
          conn.commit()
          st.success("student update successfully")
if "is_logged" not in st.session_state:
     st.session_state.is_logged=False
if st.session_state.is_logged:
        menu=['add the student','remove the student','update the student','display the student']
        option=st.radio('CHOOSE',menu)
        if option=='add the student':
                 add()
        elif option=='display the student':
                display()
        elif option=='remove the student':
                remove()
        else:
              update()
           
else:
         login()




       

