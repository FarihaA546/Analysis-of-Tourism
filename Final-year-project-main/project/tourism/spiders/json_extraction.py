import json
import database_old
from urllib import request


def old_json_parse():
    with request.urlopen('https://tcdata360-backend.worldbank.org/api/v1/data?indicators%5B%5D=24650') as response:
        source = response.read()
        all_data = json.loads(source)
        f = open('old_data.json', 'w')
        json.dump(all_data, f, indent=4)
    country_info = all_data['countries']
    country_name = [i['name'] for i in country_info]
    country_id = [i['id'] for i in country_info]
    country_data = all_data['data']
    inde = 0
    result = []

    for index,i in enumerate(country_data,inde):
        data= (index+1, country_name[index], country_id[index])+(tuple((((list(i.values())[1])[0])['values']).values().__reversed__())[8:])
        result.append(data)
    obj=database_old.Old_db()
    obj.create_table()
    obj.adding_data(result)

if __name__ == '__main__':
    old_json_parse()
