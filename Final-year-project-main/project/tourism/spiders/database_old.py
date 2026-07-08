import mysql.connector


class Old_db(object):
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
        self.cur.execute(
            '''DROP TABLE IF EXISTS old_data''')
        query = '''create table old_data
                            (ID Int Primary key not null auto_increment,country text,country_id text,d_2020 float(10,4),d_2019 float(10,4),d_2018 float(10,4),d_2017 float(10,4),d_2016 float(10,4)
                            ,d_2015 float(10,4),d_2014 float(10,4),d_2013 float(10,4),d_2012 float(10,4),d_2011 float(10,4),d_2010 float(10,4),d_2009 float(10,4)
                            ,d_2008 float(10,4),d_2007 float(10,4),d_2006 float(10,4),d_2005 float(10,4),d_2004 float(10,4),d_2003 float(10,4),d_2002 float(10,4),
                            d_2001 float(10,4),d_2000 float(10,4),d_1999 float(10,4),d_1998 float(10,4),d_1997 float(10,4),d_1996 float(10,4),d_1995 float(10,4))ENGINE=InnoDB auto_increment=1;'''

        self.cur.execute(query)
        self.conn.commit()

    def adding_data(self, data):
        q = (f'''insert into old_data() values({",".join(["%s"] * 29)})''')
        self.cur.executemany(q, data)
        self.conn.commit()
    def reading_data(self):
        q=(f'''select * from old_data''')
        self.cur.execute(q)
        result=self.cur.fetchall()
        return result


