import PyPDF2
import os
import re
import json


def write_text_files():
    if not os.path.exists(os.path.join(os.getcwd(), 'files')):
        print("path not found")
    else:
        input_path = os.path.join(os.getcwd(), 'files')
        output_path = os.path.join(os.getcwd(), 'text_files')

        for i in os.listdir(input_path):
            pdf = PyPDF2.PdfFileReader(os.path.join(input_path, i.split('.')[0] + '.pdf'))
            file_path = os.path.join(output_path, i.split('.')[0] + '.txt')
            if os.path.exists(file_path):
                os.remove(file_path)
            with open(file_path, 'w') as f:
                total_page = pdf.getNumPages()
                for page in range(total_page):
                    text = pdf.getPage(page).extractText()
                    text = re.sub('\n', ' ', text)
                    text = re.sub(r'\s+', ' ', text)
                    f.write(text)


def clean(val):
    num = re.findall(r'([-\d,.]+)', val)
    num = ''.join(num).replace(',', '')
    if val.strip() == '%':
        num = 0
    num = float(num)
    if '%' not in val and 'BN' in val:
        num *= 1000
    return num


def parser():
    data_lst = []
    if not os.path.exists(os.path.join(os.getcwd(), 'files')):
        print("path not found")
    else:
        path = os.path.join(os.getcwd(), 'text_files')

        for i in os.listdir(path):
            file_path = os.path.join(path, i)
            with open(file_path, 'r') as f:
                text = f.read()
            data = {}
            parse_first_page(text, data)
            parse_second_page(text, data)
            print(json.dumps(data))
            data_lst.append(data)
    return data_lst


def parse_first_page(text, data):
    data['country_name'] = re.findall(r'new\s*jobs\s(.+?)\sKey', text)[0]
    reg = re.compile(r"""s pendVisitor s pend([-\d.]+%)\s*([-\d.]+%)\s*([-\d.]+%)\s*([\d,]+.\d)([\d,]+.\d)\s*([\d.-]+%[A-Z]+)\s*([\d.,]+[A-Z]+)\s*([\d.,]+[A-Z]+)\s*([\d.\w-]+%)\s*([-A-Z]+\s[,\d.]+[\sA-Z]+)\s*([\d.,]+[A-Z]+)\s*([\d.,]+[A-Z]+)\s*([\d.\w-]+%)\s*\((.*?)\)\s*\((.*?)\)\s*([-A-Z]+\s*[\d.,]+\s*[a-zA-Z]+).*?2021""")
    res = re.findall(reg, text)
    if not res:
        reg = re.compile(r"""s pendVisitor s pend([-\d.]+%)\s*([-\d.]+%)\s*([-\d.]+%)\s*([\d,]+.\d)([\d,]+.\d)\s*([\d.-]+%[A-Z]+)\s*([\d.,]+[A-Z]+)\s*([\d.,]+[A-Z]+)\s*([\d.\w-]+%)\s*([-A-Z]+\s[,\d.]+[\sA-Z]+)\s*([\d.,]+[A-Z]+)\s*([\d.,]+[A-Z]+)\s*([\d.\w-]+%)\s*([-A-Z]+\s*[\d.,]+\s*[a-zA-Z]+).*?2021""")
        res = re.findall(reg, text)

    vals = res[0]
    data['change_2020'] = {'tt_gdp_per': clean(vals[0])}
    data['2019'] = {'cntb_to_gdp_per': clean(vals[1])}
    data['2020'] = {'cntb_to_gdp_per': clean(vals[2])}
    data['2019']['cntb_to_emp'] = clean(vals[3])
    data['2020']['cntb_to_emp'] = clean(vals[4])
    data['change_2020']['emp_per'] = clean(vals[5])
    data['2019']['int_vstr_spend'] = clean(vals[6])
    data['2020']['int_vstr_spend'] = clean(vals[7])
    data['change_2020']['int_vstr_spend_per'] = clean(vals[8])
    data['change_2020']['int_vstr_spend_usd'] = clean(vals[9])
    data['2019']['dm_vstr_spend'] = clean(vals[10])
    data['2020']['dm_vstr_spend'] = clean(vals[11])
    data['change_2020']['dm_vstr_spend_per'] = clean(vals[12])
    if len(vals) == 14:
        data['2019']['int_vstr_spend_usd'] = clean(vals[6])
        data['2020']['int_vstr_spend_usd'] = clean(vals[7])
        data['2019']['dm_vstr_spend_usd'] = clean(vals[11])
        data['2020']['dm_vstr_spend_usd'] = clean(vals[12])
        data['change_2020']['dm_vstr_spend_usd'] = clean(vals[13])
    else:
        data['2019']['dm_vstr_spend_usd'] = clean(vals[13])
        data['2020']['dm_vstr_spend_usd'] = clean(vals[14])
        data['change_2020']['dm_vstr_spend_usd'] = clean(vals[15])

    reg = re.compile(r"""Impact Total T&T GDP =\s*([A-Z]+[\d.,]+\w?\w?)\s*\((.*?)\)""")
    res = re.findall(reg, text)
    if not res:
        reg = re.compile(r"""Impact Total T&T GDP =\s*([A-Z]+[\d.,]+\w?\w?)""")
        res = re.findall(reg, text)

    vals = res[0]
    if isinstance(vals, str):
        vals = [vals]
    data['2019']['tt_gdp'] = clean(vals[0])
    data['currency'] = re.findall(r'([A-Z]+)', vals[0].strip())[0]
    data['2019']['tt_gdp_usd'] = clean(vals[1]) if len(vals) > 1 else clean(vals[0])

    reg = re.compile(r"""2020Total T&T GDP =\s*([A-Z]+[\d.,]+\w?\w?)\s*\((.*?)\)""")
    res = re.findall(reg, text)
    if not res:
        reg = re.compile(r"""2020Total T&T GDP =\s*([A-Z]+[\d.,]+\w?\w?)""")
        res = re.findall(reg, text)

    vals = res[0]
    if isinstance(vals, str):
        vals = [vals]
    data['2020']['tt_gdp'] = clean(vals[0])
    data['2020']['tt_gdp_usd'] = clean(vals[1]) if len(vals) > 1 else clean(vals[0])

    reg = re.compile(r'\(([\d.\s]+%)\s*of\s*total\s*employment')
    res = re.findall(reg, text)
    data['2019']['per_of_total_emp'] = clean(res[0])
    data['2020']['per_of_total_emp'] = clean(res[1])

    reg = re.compile(r"([\d.\s]+%)\s*of\s*total\s*exports\s*\((.*?)\)")
    res = re.findall(reg, text)
    if res:
        data['2019']['int_vstr_spend_export_per'] = clean(res[0][0])
        data['2019']['int_vstr_spend_usd'] = clean(res[0][1])
        data['2020']['int_vstr_spend_export_per'] = clean(res[1][0])
        data['2020']['int_vstr_spend_usd'] = clean(res[1][1])
    else:
        reg = re.compile(r"([\d.\s]+%)\s*of\s*total\s*exports")
        res = re.findall(reg, text)
        data['2019']['int_vstr_spend_export_per'] = clean(res[0])
        data['2020']['int_vstr_spend_export_per'] = clean(res[1])

    reg = re.compile(r"Change \s*in\s*international\s*visitor\s*spend:\s*([\d.,-]+)")
    res = re.findall(reg, text)
    data['change_2020']['jobs_lost'] = clean(res[0])

    res = re.findall(r"([\d.,-]+%)\s*real\s*economy\s*GDP", text)
    data['change_2020']['total_gdp'] = clean(res[0])


def parse_second_page(text, data):
    reg = re.compile(r"""Business\s*Spending:\s*International\s*Spending:\s*([.,\w\s]+)\s*\(([\d.]*%)\)\s*([.,\w\s]+)\s*\(([\d.]*%)\)\s*([.,\w\s]+)\s*\(([\d.]*%)\)\s*([.,\w\s]+)\s*\(([\d.]*%)\)\s*([.,\w\s]+)\s*\(([\d.]*%)\)\s*([.,\w\s]+)\s*\(([\d.]*%)\)\s*([.,\w\s]+)\s*\(([\d.]*%)\)\s*([.,\w\s]+)\s*\(([\d.]*%)\)\s*""")
    res = re.findall(reg, text)
    vals = res[0]

    data['2019']['leisure_spend_usd'] = clean(vals[0])
    data['2019']['leisure_spend_usd_per'] = clean(vals[1])
    data['2019']['business_spend_usd'] = clean(vals[2])
    data['2019']['business_spend_usd_per'] = clean(vals[3])
    data['2020']['leisure_spend_usd'] = clean(vals[4])
    data['2020']['leisure_spend_usd_per'] = clean(vals[5])
    data['2020']['business_spend_usd'] = clean(vals[6])
    data['2020']['business_spend_usd_per'] = clean(vals[7])
    data['2019']['dm_vstr_spend_per'] = clean(vals[9])
    data['2019']['int_vstr_spend_per'] = clean(vals[11])
    data['2019']['dm_vstr_spend_per'] = clean(vals[13])
    data['2019']['int_vstr_spend_per'] = clean(vals[15])

    if data['country_name'].strip().title() in ('Other Oceanic States', 'Tajikistan', 'Chad'):
        return

    reg = re.compile(r"""2019\s*1\.([^\d]+)\s*([\d.]*%)\s*\d\.([^\d]+)\s*([\d.]*%)\s*\d\.([^\d]+)\s*([\d.]*%)\s*\d\.([^\d]+)\s*([\d.]*%)\s*\d\.([^\d]+)\s*([\d.]*%)\s*\d\.([^\d]+)\s*([\d.]*%)\s*\d\.([^\d]+)\s*([\d.]*%)\s*\d\.([^\d]+)\s*([\d.]*%)\s*\d\.([^\d]+)\s*([\d.]*%)\s*\d\.([^\d]+)\s*([\d.]*%)\s*\d\.([^\d]+)\s*([\d.]*%)\s*\d\.([^\d]+)\s*([\d.]*%)\s*\d\.([^\d]+)\s*([\d.]*%)\s*\d\.([^\d]+)\s*([\d.]*%)\s*\d\.([^\d]+)\s*([\d.]*%)\s*\d\.([^\d]+)\s*([\d.]*%)\s*\d\.([^\d]+)\s*([\d.]*%)\s*\d\.([^\d]+)\s*([\d.]*%)\s*\d\.([^\d]+)\s*([\d.]*%)\s*\d\.([^\d]+)\s*([\d.]*%)\s*(Rest\s*of\sS*world)\s*([\d.]*%)\s*(Rest\s*of\sS*world)\s*([\d.]*%)\s*(Rest\s*of\sS*world)\s*([\d.]*%)\s*(Rest\s*of\sS*world)\s*([\d.]*%)\s*""")
    res = re.findall(reg, text)
    vals = res[0]

    data['2019']['arrivals'] = {vals[i].strip(): clean(vals[i+1])for i in range(0, 10, 2)}
    data['2019']['departures'] = {vals[i].strip(): clean(vals[i+1])for i in range(10, 20, 2)}
    data['2020']['arrivals'] = {vals[i].strip(): clean(vals[i+1]) for i in range(20, 30, 2)}
    data['2020']['departures'] = {vals[i].strip(): clean(vals[i+1]) for i in range(30, 40, 2)}
    data['2019']['arrivals'][vals[40].strip()] = clean(vals[41])
    data['2019']['departures'][vals[42].strip()] = clean(vals[43])
    data['2020']['arrivals'][vals[44].strip()] = clean(vals[45])
    data['2020']['departures'][vals[46].strip()] = clean(vals[47])


def main():
    # write_text_files()
    data_lst = parser()
    with open('latest_data.json', 'w') as f:
        f.write(json.dumps(data_lst))


if __name__ == '__main__':
    main()
