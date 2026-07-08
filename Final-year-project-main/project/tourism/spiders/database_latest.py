import mysql.connector


class creating_db(object):
    def __init__(self):
        self.creat_connection()
    def creat_connection(self):
        self.conn = mysql.connector.connect(
        host='localhost',
        user='root',
        passwd='godisgreat.544',
        database='tourism')
        self.cur = self.conn.cursor()

    def create_table(self):
        self.cur.execute('''DROP TABLE IF EXISTS country_info,GDP_contribution,Visitors_impact,Leisure_business_spending,Employment_contribution,Global_data,Arrivals,Departures''')
        query= ['''create table country_info
                       (ID Int Primary Key Not Null auto_increment,country Text Not null,total_gdp_chng float) ENGINE=InnoDB auto_increment=1000;''',
                '''create table GDP_contribution
                        (ID Int Primary Key Not Null auto_increment,country_ID int not null,amount_loc_curr float(20,6),amount_USD float(20,6),pct_contribution float(6,3),data_year year)ENGINE=InnoDB auto_increment=1;''',
                '''create table Visitors_impact
                        (ID Int Primary Key Not Null auto_increment,country_ID int not null,IS_local float(20,6),IS_USD float(20,6),I_pct_of_exports float(6,3),Dom_local float(20,6),Dom_USD float(20,6),data_year year)ENGINE=InnoDB auto_increment=1;''',
                '''create table Leisure_business_spending
                        (ID Int Primary Key Not Null auto_increment,country_ID int not null,leisure_spending float(13,5),business_spending float(13,5),data_year year)ENGINE=InnoDB auto_increment=1;''',
                '''Create table Employment_contribution
                        (ID Int primary key not null auto_increment,country_ID int not null,jobs_number float(13,5),pct_total_employment float(6,3),data_year year)ENGINE=InnoDB auto_increment=1;''',
                '''create table Global_data
                        (data_year year not null primary key,GDP_amount float(13,5),GDP_percentage float(6,3),Employment_number float(13,5))''',
                '''create table Arrivals
                        (Id Int Primary key Not Null auto_increment,country_ID Int not null,arrivals_from text,arrivals_per float(6,3),data_year year)ENGINE=InnoDB auto_increment=1;''',
                '''create table Departures
                        (Id Int Primary key Not Null auto_increment,country_ID Int not null,departure_to text,departure_per float(6,3),data_year year)ENGINE=InnoDB auto_increment=1;'''
                ]
        for i in query:
            self.cur.execute(i)
        self.conn.commit()

    def adding_Data(self,table,data,col):
        q = f'''insert into {table}() values({",".join(["%s"] * col)})'''
        self.cur.executemany(q, data)
        self.conn.commit()

    def reading_ID(self):
        q = (f'''select * from country_info''')
        self.cur.execute(q)
        result = self.cur.fetchall()
        return result
    def reading_Data(self,table,id):
        q = (f'''select * from {table} where country_ID={id}''')

        self.cur.execute(q)
        result = self.cur.fetchall()
        return result
    def reading_onlyGDP(self,n):
        q =f'''select amount_loc_curr,amount_USD  from GDP_contribution join country_info on GDP_contribution.country_ID=country_info.ID and country_info.country=%s'''
        self.cur.execute(q,(n,))
        result = self.cur.fetchall()
        return result
    def reading_arrivals(self,id,year):
        q = f'''select arrivals_from,arrivals_per from Arrivals where country_ID={id} and data_year={year}'''
        self.cur.execute(q)
        result = self.cur.fetchall()
        return result



