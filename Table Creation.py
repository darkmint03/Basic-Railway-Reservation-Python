import mysql.connector as sql
conn=sql.connect(host='localhost',user='root',password='123456')
c1=conn.cursor()

#Database Creation
c1.execute("create database IF NOT EXISTS SAYYAM_HHW_Railway_Reservation;")
print("Database Created")

c1.execute('use SAYYAM_HHW_Railway_Reservation;')

#Users Table Creation
c1.execute('''create table IF NOT EXISTS USERS(USER_ID INT(3) AUTO_INCREMENT PRIMARY KEY,
USERNAME VARCHAR(16) NOT NULL,
PASSWORD VARCHAR(16) NOT NULL,
USER_TYPE ENUM('ADMIN','PUBLIC') default'PUBLIC' NOT NULL);''')

print("\'Users\' Table Created")

#Stations Table Creation
c1.execute('''create table IF NOT EXISTS STATIONS(STATION_CODE VARCHAR(5) PRIMARY KEY,
STATION_NAME VARCHAR(16) NOT NULL);''')
print("\'Stations\' Table Created")

#Trains Table Creation
c1.execute('''create table IF NOT EXISTS TRAINS(TRAIN_CODE VARCHAR(5) PRIMARY KEY,
TRAIN_TYPE ENUM('VANDE BHARAT','SHATABDI','DURONTO','RAJDHANI','LOCAL') NOT NULL);''')
print("\'Trains\' Table Created")

#Train Classes Table Creation
c1.execute('''create table IF NOT EXISTS TRAIN_CLASSES(TRAIN_CODE VARCHAR(5) REFERENCES TRAINS(TRAIN_CODE),
CLASS_TYPE ENUM('SL','1AC','2AC','3AC') NOT NULL,
TOTAL_SEATS INT(4) NOT NULL,
BASE_FARE DECIMAL(8,2) NOT NULL);''')
print("\'Train Classes\' Table Created")

#Routes Table Creation
c1.execute('''create table IF NOT EXISTS ROUTES(ROUTE_ID VARCHAR(5) PRIMARY KEY,
TRAIN_CODE VARCHAR(5) REFERENCES TRAINS(TRAIN_CODE),
STATION_CODE VARCHAR(5) REFERENCES STATIONS(STATION_CODE),
ARR_TIME TIME NOT NULL,
DEP_TIME TIME NOT NULL,
STOP_NO INT(3) NOT NULL,
DISTANCE INT(6) NOT NULL);''')
print("\'Routes\' Table Created")

#Bookings Table Creation
c1.execute('''create table IF NOT EXISTS BOOKINGS(PNR_NO INT(6) PRIMARY KEY AUTO_INCREMENT,
USER_ID INT(3) REFERENCES USERS(USER_ID),
TRAIN_CODE VARCHAR(5) REFERENCES TRAINS(TRAIN_CODE),
JOURNEY_DATE DATE NOT NULL,
BOOKING_STATUS ENUM('BOOKED','CANCELLED') NOT NULL,
TOTAL_FARE DECIMAL(8,2) NOT NULL);''')
print("\'Bookings\' Table Created")

#Passengers Table Creation
c1.execute('''create table IF NOT EXISTS PASSENGERS(PASSENGER_ID INT(4) AUTO_INCREMENT PRIMARY KEY,
PNR_NO INT(6) REFERENCES BOOKINGS(PNR_NO),
NAME VARCHAR(18) NOT NULL,
AGE INT(3) NOT NULL,
GEN ENUM('M','F') NOT NULL,
SEAT_NO VARCHAR(6) NOT NULL UNIQUE);''')
print("\'Passengers\' Table Created")

#Seat-Availability Table Creation
c1.execute('''create table IF NOT EXISTS SEAT_AVAILABILITY(TRAIN_CODE VARCHAR(5) REFERENCES TRAINS(TRAIN_CODE),
S_NO CHAR(3) NOT NULL,
SL ENUM('A','B') NOT NULL,
1AC ENUM('A','B') NOT NULL,
2AC ENUM('A','B') NOT NULL,
3AC ENUM('A','B') NOT NULL);''')
print("\'Seats_Availability\' Table Created")

conn.commit()
conn.close()