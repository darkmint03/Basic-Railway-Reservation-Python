import mysql.connector as sql
conn=sql.connect(host='localhost',user='root',password='123456',database='SAYYAM_HHW_Railway_Reservation')
c1=conn.cursor()
def station_addition():
    station_code=input("Enter the New Station Code(XYZ00):\n")
    station_name=input("Enter the Station Name:\n")
    try:
        c1.execute("INSERT INTO STATIONS VALUES(%s,%s);",(station_code,station_name))
        print("Station Added Successfully")
        conn.commit()
    except Exception as e:
        print(e,"Error Occured")
        conn.rollback()

def train_addition():
    train_code=input("Enter the Train Code(00000):\n")
    train_type=input("Enter the Train Type:\n(Vande Bharat,Shatabdi,Duronto,Rajdhani,Local)\n")
    try:
        c1.execute("INSERT INTO TRAINS VALUES(%s,%s);",(train_code,train_type))
        print("Train Added Successfully")
        conn.commit()
    except Exception as e:
        print(e,"Error Occured")
        conn.rollback()
    for i in range(1,51,1):
        c1.execute("INSERT INTO SEAT_AVAILABILITY VALUES(%s,%s,'A','A','A','A');",(train_code,i))
        conn.commit()
    for x in ['SL','1AC','2AC','3AC']:
        if x=='SL':
            fare=500
        elif x=='1AC':
            fare=3200
        elif x=='2AC':
            fare=2000
        elif x=='3AC':
            fare=1100
        c1.execute("INSERT into TRAIN_CLASSES values (%s,%s,%s,%s)",(train_code,x,50,fare))
    conn.commit()

def route_addition():
    route_id=input("Enter the Route ID(ABC00XYZ):\n")
    train_code=input("Enter the Train Code(00000):\n")
    station_code=input("Enter the Station Code(XYZ00):\n")
    arr_time=input("Enter the Arrival Time(HH:MM:SS):\n")
    dep_time=input("Enter the Departure Time(HH:MM:SS):\n")
    stop_no=int(input("Enter the Stop No. of Train at the Station:\n"))
    distance=int(input("Enter the Distance covered by the Train at Stop:\n"))
    day=int(input("Enter the Journey Day no:\n"))
    try:
        c1.execute("INSERT INTO ROUTES VALUES(%s,%s,%s,%s,%s,%s,%s,%s);",(route_id,train_code,station_code,arr_time,dep_time,stop_no,distance,day))
        print("Route Added Successfully")
        conn.commit()
    except Exception as e:
        print(e,"Error Occured")
        conn.rollback()

ans3=input('''Are you a new user?:(y/n)''')
admin_password='specialcase'
if ans3 in ['y','Y']:
    admin_password='specialcase'
    passcheck=False
    username=input("Enter the New Username:\n")
    while passcheck==False:
        password=input("Enter the Password:\n")
        confpass=input("Re-enter the Password to Confirm:\n")
        if password==confpass:
            passcheck=True
        else:
            print("Password does not match, try again....")
            continue
    acc_type='PUBLIC'
    admin_ans=input("Is this a admin user:(y/n)\n")
    if admin_ans in ['y','Y']:
        ans2=False
        while ans2==False:
            try_admin_pass=input("Enter the Admin Password:\n")
            if try_admin_pass==admin_password:
                acc_type='ADMIN'
                ans2=True
            else:
                ans1=input("The password does not match,\nDo you want to try again:(y/n)\n")
                if ans1 in ['y','Y']:
                    continue
                elif ans1 in ['n','N']:
                    ans2=True

    try:
        c1.execute("insert into USERS (USERNAME,PASSWORD,USER_TYPE) values(%s,%s,%s)",(username,confpass,acc_type))
        print("User Registered")
        conn.commit()
    except:
        print("Error Occured")
        conn.rollback()

#Login Page
user_found=False
while user_found==False:
    username=input("Enter the username:\n")
    password=input("Enter the password:\n")
    c1.execute("SELECT * FROM USERS WHERE USERNAME=%s AND PASSWORD=%s;",(username,password))
    records=c1.fetchone()
    if records==None:
        print("No User found")
        ans1=input("Do you want to try again:(y/n)")
        if ans1 in ['y','Y']:
            continue
        else:
            break
    else:
        user_found=True
        user_id=records[0]

if records[3]=='ADMIN':
    admin_access=True
elif records[3]=='PUBLIC':
    admin_access=False

#Admin Functions(INSERT, UPDATE, DISPLAY, DELETE, SEARCH)
if user_found==True and admin_access==True:
    ans2='y'
    while ans2 in ['y','Y']:
        operation=input('''Enter the correspondiong no. to use operations:
1.Insert
2.Update
3.Display
4.Delete
5.Search\n''')
        if operation=='1':
            operation2=input('''Enter the corresponding no. to use operations:
1.Station Addition
2.Train Addition
3.Route Addition\n''')
            if operation2=='1':
                station_addition()
            elif operation2=='2':
                train_addition()
            elif operation2=='3':
                route_addition()
        elif operation=='2':
            update_table=input("Enter the Table Name to Update:\n")
            c1.execute(f"SELECT * FROM {update_table};")
            records=c1.fetchall()
            for i in records:
                print(i)
            update_field=input("Enter the Field to Update:\n")
            prim_field=input("Enter the Primary Key Field:\n")
            update_value=input("Enter the Value to Update:\n")
            prim_value=input("Enter the Primary Key Value:\n")
            c1.execute(f"DESC {update_table};")
            for i in c1.fetchall():
                if i[0]==update_field and i[1]=='int':
                    update_value=int(update_value)
                elif i[0]==update_field and i[1] in 'varchar':
                    update_value=f"\'{update_value}\'"
                elif i[0]==prim_field and i[1] in 'varchar':
                    prim_value=f"\'{prim_value}\'"
                elif i[0]==prim_field and i[1]=='int':
                    prim_value=int(prim_value)
            try:
                c1.execute(f"UPDATE {update_table} SET {update_field}={update_value} WHERE {prim_field}={prim_value};")
                conn.commit()
                print("Value Updated")
            except Exception as e:
                print(e,"Error Occured")
                conn.rollback()

        elif operation=='3':
            c1.execute("show tables;")
            for i in c1.fetchall():
                print(i)
            disp_table=input("Enter the Table to Display Data:\n")
            disp_field=input("Enter the Field to Display or '*' for all:\n")
            if disp_field=='*':
                c1.execute(f"SELECT * FROM {disp_table};")
                for i in c1.fetchall():
                    print(i)
            else:
                c1.execute(f"SELECT {disp_field} FROM {disp_table};")
                for i in c1.fetchall():
                    print(i)
        elif operation=='4':
            del_table=input("Enter the Table to Delete Data from:\n")
            del_field=input("Enter the Field to select records to delete:\n")
            del_value=input("Enter the Value of Field of the record to delete or put '*' for all records:\n")
            if del_value=='*':
                try:
                    c1.execute(f"DELETE FROM {del_table};")
                    print("Data Deleted")
                    conn.commit()
                except Exception as e:
                    print(e,"Error Occured")
                    conn.rollback()
            else:
                c1.execute(f"DESC {update_table};")
                for i in c1.fetchall():
                    if i[0]==del_field and i[1]=='int':
                        del_value=int(del_value)
                    elif i[0]==del_field and i[1] in 'varchar':
                        del_value=f"\'{del_value}\'"
                try:
                    c1.execute(f"DELETE FROM {del_table} WHERE {del_field}={del_value};",(del_table,del_field,del_value))
                    print("Data Deleted")
                    conn.commit()
                except Exception as e:
                    print(e,"Error Occured")
                    conn.rollback()
        elif operation=='5':
            search_table=input("Enter the Table Name to Search:\n")
            c1.execute(f"DESC {search_table};")
            for i in c1.fetchall():
                print(i[0])
            search_field=input("Enter the Field from above to Search:\n")
            search_value=input("Enter the Value you want to Search:\n")
            c1.execute(f"SELECT * FROM {search_table} WHERE {search_field}=\'{search_value}\';")
            records=c1.fetchall()
            if len(records)==0:
                print("No Records Found")
            else:
                print(len(records),"Records Found")
                for i in records:
                    print(i)
        ans2=input("Do you want to continue(y/n):\n")
#Public Functions
if user_found==True and admin_access==False:
    ans5='y'
    while ans5 in ['y','Y']:
        operation3=input('''Enter the correspondiong no. to use operations:
1.New Booking
2.Cancel Booking
3.Check Booking Details\n''')
        if operation3=='1':
            c1.execute("select station_name from stations;")
            stations_list=c1.fetchall()
            for i in stations_list:
                print(i)
            start_station=input("Enter the Departure Station Exact Name:\n")
            end_station=input("Enter the Destination Station Exact Name:\n")
            journey_date=input("Enter the Journey Date(YYYY-MM-DD):\n")
            seat_class=input("Enter the Seat Class(SL,1AC,2AC,3AC):\n")
            query='''SELECT r1.TRAIN_CODE,r1.STATION_CODE,r2.STATION_CODE from ROUTES r1,
            ROUTES r2,STATIONS s1,STATIONS s2 WHERE
            r1.TRAIN_CODE=r2.TRAIN_CODE and
            r1.STATION_CODE=s1.STATION_CODE and
            r2.STATION_CODE=s2.STATION_CODE and
            s1.STATION_NAME=%s and
            s2.STATION_NAME=%s and
            r1.STOP_NO<r2.STOP_NO;'''
            c1.execute(query,(start_station,end_station))
            route=c1.fetchone()
            if route==None:
                print("No Route Found")
                break
            train_code=route[0]
            c1.execute('''SELECT BASE_FARE,TOTAL_SEATS FROM TRAIN_CLASSES WHERE TRAIN_CODE=%s AND CLASS_TYPE=%s''',(train_code, seat_class))
            class_detail=c1.fetchone()

            if class_detail==None or class_detail[1]==0:
                print("The mentioned class type is not available on this route.")
            base_fare=class_detail[0]
            total_seats=class_detail[1]
            ans4=int(input("Enter the no. people u want to book for:\n"))
            total_fare=float(base_fare)*ans4

            insert_booking='''INSERT INTO BOOKINGS(USER_ID,TRAIN_CODE,JOURNEY_DATE,BOOKING_STATUS,TOTAL_FARE)
            VALUES (%s,%s,%s,'BOOKED',%s)'''
            c1.execute(insert_booking,(user_id,train_code,journey_date,total_fare))
            conn.commit()

            c1.execute(f"SELECT MAX(PNR_NO) FROM BOOKINGS WHERE USER_ID={user_id} AND TRAIN_CODE='{train_code}'")
            new_pnr = c1.fetchone()[0]

            for i in range(1,ans4+1,1):
                print("Entering Details of passenger no.",i)
                query_avail=f"SELECT S_NO FROM SEAT_AVAILABILITY WHERE TRAIN_CODE=\'{train_code}\' AND {seat_class}='A' ORDER BY S_NO ASC"
                c1.execute(query_avail)

                avail_seats=c1.fetchall()
                avail_seat_row=avail_seats[0]
                    
                if len(avail_seats)==0:
                    print("Booking Failed: No vacant seats available for this class selection.")
                    break    
                assigned_s_no=avail_seat_row[0]
                seat_code=f"{seat_class}-{assigned_s_no}" #SL-001
                    
                p_name=input("Enter Passenger Name:\n")
                p_age=int(input("Enter Passenger Age:\n"))
                p_gen=input("Enter Passenger Gender (M/F):\n")

                insert_passenger='''INSERT INTO passengers (PNR_NO, NAME, AGE, GEN, SEAT_NO) VALUES (%s,%s,%s,%s,%s)'''
                c1.execute(insert_passenger,(new_pnr,p_name,p_age,p_gen,seat_code))
                    
                update_query=f'''UPDATE seat_availability SET {seat_class}='B' WHERE TRAIN_CODE=%s AND S_NO=%s'''
                c1.execute(update_query,(train_code, assigned_s_no))
                    
                conn.commit()
                print("Booking Confirmed Successfully!")
                print(f"Generated PNR: {new_pnr}\nAssigned Seat: {seat_code}\n")
            print(f"\nTotal Fare: Rs. {total_fare}\n")
        elif operation3=='2':
            pnr_input=input("Enter your PNR No. to cancel booking:\n")     
            query_booking='''SELECT b.TRAIN_CODE,p.SEAT_NO,b.BOOKING_STATUS,p.NAME 
                FROM bookings b,passengers p WHERE b.PNR_NO=p.PNR_NO
                AND b.PNR_NO=%s'''
            c1.execute(query_booking,(pnr_input,))
            booking_data = c1.fetchone()
            
            if not booking_data:
                print("No booking found with the provided PNR.\n")
            train_code=booking_data[0] 
            seat_no=booking_data[1]
            status=booking_data[2]
            name=booking_data[3]
            
            if status=='CANCELLED':
                print("This ticket has already been processed for cancellation.\n")
                
            class_type,s_no_str=seat_no.split('-')#SL-005
            c1.execute("UPDATE bookings SET BOOKING_STATUS='CANCELLED' WHERE PNR_NO=%s",(pnr_input,))
            c1.execute(f"DELETE FROM PASSENGERS WHERE pnr_no={pnr_input}")
            conn.commit()

            
            query_update=f'''
                UPDATE seat_availability 
                SET {class_type}='A'
                WHERE TRAIN_CODE=%s AND S_NO=%s'''
            c1.execute(query_update,(train_code,s_no_str))
            
            conn.commit()
            print(f"PNR {pnr_input} successfully cancelled. Seat {seat_no} is now available for other passengers.")

        elif operation3=='3':
            pnr_input=int(input("Enter PNR Number to fetch details: \n"))
            
            query='''SELECT b.PNR_NO,b.USER_ID,b.TRAIN_CODE,t.TRAIN_TYPE, 
                b.JOURNEY_DATE,b.BOOKING_STATUS,b.TOTAL_FARE,
                p.NAME,p.AGE,p.GEN,p.SEAT_NO
                FROM bookings b,passengers p,trains t WHERE b.PNR_NO=p.PNR_NO AND b.TRAIN_CODE = t.TRAIN_CODE
                AND b.PNR_NO=%s'''
            
            c1.execute(query,(pnr_input,))
            rows=c1.fetchall()
            
            if len(rows)>0:
                first_row=rows[0]
                print("========================================")
                print("         JOURNEY TICKET RECEIPT         ")
                print("========================================")
                print(f" PNR Number      : {first_row[0]}")
                print(f" Account User ID : {first_row[1]}")
                print(f" Train Code/Type : {first_row[2]} ({first_row[3]})")
                print(f" Journey Date    : {first_row[4]}")
                print(f" Status          : {first_row[5]}")
                print("----------------------------------------")
                print("          PASSENGER DETAILS             ")
                print("----------------------------------------")

                for row in rows:
                    print(f"Name:{row[7]}|Age/Gen:{row[8]}/{row[9]}|Seat:{row[10]}")
                
                print("----------------------------------------")
                print(f" Total Paid Fare : Rs. {first_row[6]}")
                print("========================================")
            else:
                print("No records found matching that PNR")
    ans5=input("Do you want to continue(y/n):")
conn.commit()
conn.close()
