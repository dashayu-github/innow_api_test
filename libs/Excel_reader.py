#
# import pandas as pd
import os
#
# import csv
# from typing import Iterator, Dict
#
#
# def read_excel(file_name):
#     path = os.path.join(os.path.dirname(__file__),"../data",file_name)
#     df = pd.read_excel(path, converters={'password': str,"status":str})
#     return df.to_dict(orient='records')
#
#
# print(read_excel("新增国家用例.xlsx"))

import openpyxl

def load_excel(path, sheet_name=None):
    """
    读取 Excel 并转换为 list[dict]
    - 第一行：字段名
    - 后续行：数据
    """
    path = os.path.join(os.path.dirname(__file__),"../data",path)
    wb = openpyxl.load_workbook(path)
    sheet = wb[sheet_name] if sheet_name else wb.active

    rows = list(sheet.rows)
    headers = [cell.value for cell in rows[0]]

    data_list = []
    for row in rows[1:]:
        values = [cell.value for cell in row]
        data_list.append(dict(zip(headers, values)))

    return data_list


