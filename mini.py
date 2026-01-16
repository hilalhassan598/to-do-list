import pymysql
from prettytable import PrettyTable
def connection():
    return pymysql.connect(
        host='localhost',
        user='root',
        password='123456',
        database='testdb',
        cursorclass=pymysql.cursors.Cursor
    )

def add_task():
    con=connection()
    cur=con.cursor()
    q='INSERT INTO tasks(task,priority,status) VALUES(%s,%s,%s)'
    task_name=input('Enter Task Name:')
    task_prio=''
    task_status='pending'
    print('--CHOOSE PRIORITY--')
    print('1.High 2.Medium 3.Low')
    n=int(input('Enter Your Choice:'))
    if n==1:
        task_prio='high'
    elif n==2:
        task_prio='medium'
    elif n==3:
        task_prio='low'
    else:
        print('Invalid Option')
        return
    v=(task_name,task_prio,task_status)
    cur.execute(q,v)
    con.commit()
    cur.close()
    con.close()
def completed_task():
    con=connection()
    cur=con.cursor()
    q='select * from tasks'
    table=PrettyTable()
    table.field_names=['ID','TASK','PRIORITY','STATUS']
    cur.execute(q)
    for i in cur.fetchall():
        table.add_row([i[0],i[1],i[2],i[3]])
    print(table)
    com_id=int(input('Enter The Id To Update the Status:'))
    com_stat=''
    print('--CHOOSE STATUS--')
    print('1.Completed 2.Pending')
    n=int(input('Enter Your Choice:'))
    if n==1:
        com_stat='completed'
    elif n==2:
        com_stat='pending'
    else:
        print('Invalid Option')
        return
    qu='select id from tasks where id=%s'
    va=(com_id,)
    cur.execute(qu,va)
    if not cur.fetchone():
        print('Invalid ID')
        cur.close()
        con.close()
        return
    que='update tasks set status=%s where id=%s'
    val=(com_stat,com_id)
    cur.execute(que,val)
    print('UPDATED')
    con.commit()
    cur.close()
    con.close()
def show_task():
    # con = connection()
    # cur = con.cursor()

    # q = "SELECT * FROM tasks"
    # table = PrettyTable()
    # table.field_names = ['ID','TASK','PRIORITY','STATUS']

    # cur.execute(q)
    # rows = cur.fetchall()

    # for row in rows:
    #     table.add_row(row)

    # print(table)
    # cur.close()
    # con.close()


    con = connection()
    cur = con.cursor()
    q = "SELECT * FROM tasks ORDER BY FIELD(priority,'high','medium','low')"
    table = PrettyTable()
    table.field_names = ['ID','TASK','PRIORITY','STATUS']
    cur.execute(q)
    for i in cur.fetchall():
        table.add_row([i[0], i[1], i[2], i[3]])
    print(table)
    cur.close()
    con.close()
def delete_task():
    con=connection()
    cur=con.cursor()
    del_id=int(input('Enter The ID To Delete The Task:'))
    que='select status from tasks where id=%s'
    cur.execute(que,(del_id,))
    result=cur.fetchone()
    if not result:
        print('Id Does Not Exist')
        cur.close()
        con.close()
        return
    status=result[0]
    if status=='pending':
        print('Task Is Not Completed')
        cur.close()
        con.close()
        return
    q='delete from tasks where id=%s'
    v=(del_id,)
    #Delte Only if not Pending 
    cur.execute(q,v)
    con.commit()
    cur.close()
    con.close()
def menu():
    while True:
        print('\n--TO DO tasks--')
        print('1.Add Task\n2.Update Task Status\n3.Show Task\n4.Delete Task\n5.Exit')
        # print('Enter Your Choice:')
        n=int(input('Enter Your Choice:').strip())
        if n==1:
            add_task()
        elif n==2:
            completed_task()
        elif n==3:
            show_task()
        elif n==4:
            delete_task()
        elif n==5:
            break
        else:
            print('Invalid Choice')
menu()


