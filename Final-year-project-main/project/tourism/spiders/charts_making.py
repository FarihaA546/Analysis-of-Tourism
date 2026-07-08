import matplotlib.pyplot as plt
import numpy as np
import database_old
import database_latest
import pandas as pd
import os
import shutil

if os.path.exists(os.path.join(os.getcwd(), 'graphs')):
     dir = os.path.join(os.getcwd(), 'graphs')
     shutil.rmtree(dir)
path = os.path.join(os.getcwd(), 'graphs')
os.mkdir(path)

def old_data_plot():
    obj=database_old.Old_db()
    result=obj.reading_data()

    for i in result:
        year = list(range(1995, 2019))
        value = list(i[-3:2:-1])
        df = pd.DataFrame({'year': year,
                       'GDP': value})
        ax = df.plot(kind='line',x='year',y='GDP',marker='o')
        plt.title(i[1])
        plt.savefig(os.path.join(path, i[1] + '_hist.jpg'))
        plt.close()


def gdp_data_plot(result):
    a=[]
    for i in result:
        g_data=obj2.reading_Data("GDP_contribution",i[0])
        e_data=obj2.reading_Data("Employment_contribution",i[0])
        data_19=[g_data[0][2],g_data[0][3],e_data[0][2]*100]
        data_20=[g_data[1][2],g_data[1][3],e_data[1][2]*100]
        index=['GDP(local)','GDP (USD)','Jobs number']
        df = pd.DataFrame({'2019': data_19,
                           '2020': data_20}, index=index)
        ax = df.plot.bar(rot=0, width=0.2)
        plt.title(i[1])
        plt.savefig(os.path.join(path, i[1] + '_gdp.jpg'))
        plt.close()
def lb_data_plot(result):
    for i in result:
        lb_data=obj2.reading_Data("Leisure_business_spending",i[0])
        if lb_data!=[]:
            for j in range(2):
                data = [lb_data[j][3] , lb_data[j][4] ]
                index = ['Leisure spending', 'Business spending']
                plt.pie(data, labels=index,autopct='%1.2f%%')
                plt.title(i[1] + " " + str(lb_data[j][4]))

                plt.savefig(os.path.join(path, i[1] + '_employment'+str(lb_data[j][4]) + '.jpg'))
                plt.close()

def comparison():
    object = database_old.Old_db()
    old_data=object.reading_data()
    obj = database_latest.creating_db()
    for i in old_data:
        new_data = obj.reading_onlyGDP(i[1])
        if new_data!=[]:
            x = [i[4] * 1000, i[3]*1000]
            y = [new_data[0][1], new_data[1][1]]
            index=[2019,2020]
            df = pd.DataFrame({'Expected': x,
                               'Actual': y}, index=index)
            ax = df.plot.bar(rot=0, width=0.2)
            plt.title(i[1]+" Tourism Contribution in GDP")
            plt.savefig(os.path.join(path, i[1] + '_comparison'+ '.jpg'))
            plt.close()

def arrivals_plot(result):
    x = []
    y = []
    for i in result:
        data=obj2.reading_arrivals(i[0],2019)
        if data!=[]:
            for j in data:
               x.append(j[0])
               y.append(j[1])
            plt.pie(y, labels=x, autopct='%1.2f%%')
            plt.title(i[1] + " Arrivals" + " 2019")
            x.clear()
            y.clear()
            plt.savefig(os.path.join(path, i[1] + '_arrivals_2019' + '.jpg'))
            plt.close()

        data = obj2.reading_arrivals(i[0], 2020)
        if data!=[]:
            for j in data:
                x.append(j[0])
                y.append(j[1])
            plt.pie(y, labels=x, autopct='%1.2f%%')
            plt.title(i[1] + " Arrivals" + " 2020")
            x.clear()
            y.clear()
            plt.savefig(os.path.join(path, i[1] + '_arrivals_2020' + '.jpg'))
            plt.close()



if __name__=='__main__':
    obj2 = database_latest.creating_db()
    result = obj2.reading_ID()
    old_data_plot()
    gdp_data_plot(result)
    lb_data_plot(result)
    comparison()
    arrivals_plot(result)









