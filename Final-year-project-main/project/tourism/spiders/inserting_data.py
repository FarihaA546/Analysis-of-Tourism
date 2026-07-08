import json
import database_latest

def getting_countyrInfo():

    country_info = []
    cursor = 1000
    for x, i in enumerate(data, cursor):
        info=(x,i['country_name'],i['change_2020']['total_gdp'])
        country_info.append(info)
    obj.adding_Data("country_info",country_info,3)
    country_info.clear()


def getting_gdpData():
    country_gdp=[]
    cursor=1000
    row_number=0
    for x,i in enumerate(data,cursor):
        a_data=(row_number,x,i['2019']['tt_gdp'],i['2019']['tt_gdp_usd'],i['2019']['cntb_to_gdp_per'],2019)
        b_data=(row_number,x, i['2020']['tt_gdp'],i['2020']['tt_gdp_usd'],i['2020']['cntb_to_gdp_per'],2020)
        country_gdp.append(a_data)
        country_gdp.append(b_data)

    obj.adding_Data("GDP_contribution",country_gdp,6)

def getting_visitoresData():
    visitors=[]
    cursor = 1000
    row_number=0
    for x, i in enumerate(data, cursor):
        a_data = (row_number,x, i['2019']['int_vstr_spend'], i['2019']['int_vstr_spend_usd'], i['2019']['int_vstr_spend_export_per'],i['2019']['dm_vstr_spend'],i['2019']['dm_vstr_spend_usd'], 2019)
        b_data = (row_number,x, i['2020']['int_vstr_spend'], i['2020']['int_vstr_spend_usd'], i['2020']['int_vstr_spend_export_per'],i['2019']['dm_vstr_spend'],i['2019']['dm_vstr_spend_usd'], 2020)
        visitors.append(a_data)
        visitors.append(b_data)

    obj.adding_Data("Visitors_impact",visitors,8)

def getting_employmentData():
    employee = []
    cursor = 1000
    row_number=0
    for x, i in enumerate(data, cursor):
        a_data = (row_number,x, i['2019']['cntb_to_emp'],i['2019']['per_of_total_emp'], 2019)
        b_data = (row_number,x, i['2020']['cntb_to_emp'], i['2020']['per_of_total_emp'],2020)
        employee.append(a_data)
        employee.append(b_data)
    obj.adding_Data("Employment_contribution",employee,5)

def getting_leisureBusinessData():
    info = []
    cursor = 1000
    row_number=0
    for x, i in enumerate(data, cursor):
        a_data = (row_number,x, i['2019']['leisure_spend_usd'],i['2019']['business_spend_usd'], 2019)
        b_data = (row_number,x, i['2020']['leisure_spend_usd'], i['2020']['business_spend_usd'],2020)
        info.append(a_data)
        info.append(b_data)
    obj.adding_Data("Leisure_business_spending",info,5)

def getting_globalData():
    global_data=[]
    global_data.append((2019,9170,10.4,334.0))
    global_data.append((2020, 4671, 5.5, 272.0))
    obj.adding_Data("Global_data",global_data,4)

def getting_arrivalsData():
    row_number=0
    arrivals=[]
    cursor = 1000
    for x, i in enumerate(data, cursor):
        if 'arrivals' in i['2019']:
            t=i['2019']['arrivals']
            l1=list(t.keys())
            l2=list(t.values())
            for j in range(len(l1)):
                a_data = (row_number,x, l1[j], l2[j], 2019)
                arrivals.append(a_data)
        if 'arrivals' in i['2020']:
            t=i['2020']['arrivals']
            l1=list(t.keys())
            l2=list(t.values())
            for j in range(len(l1)):
                a_data = (row_number,x, l1[j], l2[j], 2020)
                arrivals.append(a_data)
    obj.adding_Data("Arrivals",arrivals,5)



def getting_departuresData():
    row_number=0
    departures = []
    cursor = 1000
    for x, i in enumerate(data, cursor):
        if 'departures' in i['2019']:
            t = i['2019']['departures']
            l1 = list(t.keys())
            l2 = list(t.values())
            for j in range(len(l1)):
                a_data = (row_number,x, l1[j], l2[j], 2019)
                departures.append(a_data)
        if 'departures' in i['2020']:
            t = i['2020']['departures']
            l1 = list(t.keys())
            l2 = list(t.values())
            for j in range(len(l1)):
                a_data = (row_number,x, l1[j], l2[j], 2020)
                departures.append(a_data)
    obj.adding_Data("Departures",departures,5)





if __name__=="__main__":
    obj = database_latest.creating_db()
    obj.create_table()
    file = open('latest_data.json', 'r')
    data = json.load(file)
    getting_countyrInfo()
    getting_gdpData()
    getting_visitoresData()
    getting_employmentData()
    getting_leisureBusinessData()
    getting_globalData()
    getting_arrivalsData()
    getting_departuresData()