from flet import*
import sqlite3

conn = sqlite3.connect("data.db",check_same_thread=False)
cursor=conn.cursor()
cursor.execute(""" CREATE TABLE IF NOT EXISTS student(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               st_name TEXT,
               st_acm REAL,
               st_smv REAL,
               st_opt REAL,
               st_ts REAL,
               st_dev REAL,
               st_re REAL,
               st_tp_smv REAL,
               st_tp_re REAL,
               st_tp_acm REAL,
               st_tp_opt REAL,
               st_tp_ts REAL,
               st_tp_python REAL

               )


""")
conn.commit()

def main(page:Page):
    page.title='علاماتي'
    page.scroll='auto'
    page.window.top = 1
    page.window.left= 960
    page.window.width= 390
    page.window.height = 740
    page.window.icon="cal.ico"
    page.theme_mode = ThemeMode.LIGHT


    tab_name='student'
    cou = f'SELECT COUNT(*) FROM {tab_name}'
    cursor.execute(cou)
    result=cursor.fetchone()
    row_count=result[0]
        




    def add(e):
        cursor.execute("INSERT INTO student(st_name,st_acm,st_smv,st_opt,st_ts,st_dev,st_re,st_tp_smv,st_tp_re,st_tp_acm,st_tp_opt,st_tp_ts,st_tp_python) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?) ", (ename.value,acmtext.value,smvtext.value,opttext.value,tstext.value,devtext.value,retext.value,tpsmvtext.value,tpretext.value,tpopttext.value,tpacmtext.value,tptstext.value,tppythontext.value))
        conn.commit()
        
    moy_list = ListView(expand=True , padding=10)
    def show(e):
        moy_list.controls.clear()
        c=conn.cursor()
        c.execute("SELECT * FROM student")
        res=c.fetchall()
        print(res)
    



        if not res == "":
            key = ['id','st_name' ,'st_acm','st_smv','st_opt','st_ts','st_dev','st_re','st_tp_smv','st_tp_re','st_tp_acm','st_tp_opt','st_tp_ts','st_tp_python']
            result = [dict(zip(key,values)) for values in res]
            for x in result:
                acm=x['st_acm']
                smv=x['st_smv']
                opt=x['st_opt']
                ts=x['st_ts']
                re=x['st_re']
                dev=x['st_dev']
                tp_smv=x['st_tp_smv']
                tp_re=x['st_tp_re']
                tp_acm=x['st_tp_acm']
                tp_opt=x['st_tp_opt']
                tp_ts=x['st_tp_ts']
                tp_python=x['st_tp_python']
                
                
                
                moy = (((acm+opt+ts)*2 + smv * 3 + re + dev + tp_smv + tp_re + tp_acm + tp_opt + tp_ts + tp_python) / 17)

                if moy >= 10:
                    m = Text('المعدل: ' + str(moy),color='black',text_align=TextAlign.RIGHT)
                    a = Text('ناجح 😁',color='black',text_align=TextAlign.CENTER)
                else:
                    m = Text('المعدل: ' + str(moy),text_align=TextAlign.RIGHT)
                    a = Text('كفات 😞',color='black',text_align=TextAlign.CENTER)

                card=Card(
                    color=Colors.GREEN_400,
                    content=Container(
                     Column(
                        controls=[
                            Text(
                                'name : ' + x['st_name'],
                                text_align=TextAlign.RIGHT
                            ),

                            
                            Row(
                                controls=[m],
                                alignment=MainAxisAlignment.CENTER
                            ),

                            
                            Row(
                                controls=[a],
                                alignment=MainAxisAlignment.CENTER
                            ),

                            IconButton(
                                icon=Icons.DELETE,
                                icon_color=Colors.RED,
                                on_click=lambda e, did=x['id']: delet_ilem(did)
                            )
                        ],
                        spacing=6
                            )

                        
                        
                            
                      
                    ),
                    elevation=10
                )
                moy_list.controls.append(card)
                
            page.update()

    def delet_ilem(delete):
        conn=sqlite3.connect("data.db")
        c=conn.execute("DELETE FROM student WHERE id = ?", (delete,))
        conn.commit()
        conn.close()
        show(None)

                
    
    

    
    def switch_theme(e):
        page.theme_mode=ThemeMode.DARK if page.theme_mode == ThemeMode.LIGHT else ThemeMode.LIGHT
        page.update()
    Theme_switch = Switch( 
        label='الوضع الليلي',
        on_change = switch_theme,
        active_color = Colors.GREEN_400
    )
###############name###################
    ename=TextField(
        label="الإسم",
        width=300,
        color="black",
        bgcolor="white",
        tooltip="أدخل إسمك",
        rtl=True,
        icon=Icons.PEOPLE
    )
##########################################
##################marks###################
    marktext=Text("علامات الطالب",size=21,width=FontWeight.BOLD,font_family='arial')

    acmtext=TextField(
        label= "acm ",
        width=90,
        color="black",
        bgcolor="white",
        tooltip="أدخل إسمك",
        rtl=True,
    )
    smvtext=TextField(
        label= "smv",
        width=90,
        color="black",
        bgcolor="white",
        tooltip="أدخل إسمك",
        rtl=True,
    )
    opttext=TextField(
        label= "optimization",
        width=90,
        color="black",
        bgcolor="white",
        tooltip="أدخل إسمك",
        rtl=True,
    )
    tstext=TextField(
        label= "ts",
        width=90,
        color="black",
        bgcolor="white",
        tooltip="أدخل إسمك",
        rtl=True,
    )
    devtext=TextField(
        label= "dev_w",
        width=90,
        color="black",
        bgcolor="white",
        tooltip="أدخل إسمك",
        rtl=True,
    )
    retext=TextField(
        label= "reaseau",
        width=90,
        color="black",
        bgcolor="white",
        tooltip="أدخل إسمك",
        rtl=True,
    )
    tpsmvtext=TextField(
        label= "tp_smv",
        width=90,
        color="black",
        bgcolor="white",
        tooltip="أدخل إسمك",
        rtl=True,
    )
    tpretext=TextField(
        label= "tp_re",
        width=90,
        color="black",
        bgcolor="white",
        tooltip="أدخل إسمك",
        rtl=True,
    )
    tpopttext=TextField(
        label= "tp_optimization",
        width=90,
        color="black",
        bgcolor="white",
        tooltip="أدخل إسمك",
        rtl=True,
    )
    tpacmtext=TextField(
        label= "tp_acm",
        width=90,
        color="black",
        bgcolor="white",
        tooltip="أدخل إسمك",
        rtl=True,
    )
    tptstext=TextField(
        label= "tp_ts",
        width=90,
        color="black",
        bgcolor="white",
        tooltip="أدخل إسمك",
        rtl=True,
    )
    tppythontext=TextField(
        label= "tp_python",
        width=90,
        color="black",
        bgcolor="white",
        tooltip="أدخل إسمك",
        rtl=True,
    )
    
#####################################################################
    add_btn=ElevatedButton(
        'إضافة طالب جديد',
        width=150,
        style=ButtonStyle(bgcolor='blue',color='white'),
        icon=Icons.ADD,
        on_click=add
    )
    list_btn=ElevatedButton(
        'عرض الطلاب',
        width=100,
        style=ButtonStyle(bgcolor='blue',color='white'),
        on_click=show
    )

    page.add(
        Row([
            
            Image(src="calculator.gif",width=280),
            Theme_switch
        ],alignment=MainAxisAlignment.CENTER,wrap=True),
        Row([
            Text("أضف علاماتك",size=25,width=FontWeight.BOLD,font_family='arial'),
        ],alignment=MainAxisAlignment.CENTER),
        Row([
            Text(" عدد الطلاب المسجلين : ",size=25,width=FontWeight.BOLD,font_family='arial',color='blue'),
            Text(row_count,size=25,width=FontWeight.BOLD,font_family='arial'),
            
        ],alignment=MainAxisAlignment.CENTER,rtl=True),
        Row([
            ename,
        ],alignment=MainAxisAlignment.START,rtl=True),
        
        Row([
            marktext,
        ],alignment=MainAxisAlignment.CENTER,rtl=True),
        Row([
            acmtext,
            smvtext,
            opttext,

        ],alignment=MainAxisAlignment.CENTER,),
        Row([
            tstext,
            devtext,
            retext

        ],alignment=MainAxisAlignment.CENTER),
        Row([
            tpsmvtext,
            tpretext,
            tpopttext

        ],alignment=MainAxisAlignment.CENTER),
        Row([
            tpacmtext,
            tptstext,
            tppythontext

        ],alignment=MainAxisAlignment.CENTER),
        Row([
            add_btn,
            list_btn
        ],alignment=MainAxisAlignment.CENTER),
        moy_list,
        
        
        
    )

    page.update()
app(main)