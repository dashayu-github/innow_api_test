import yaml
import os

def read_yaml(file_name):
    """
    读取yaml文件
    :param file_name:要读取的yaml文件名
    :return: 返回字典类型
    """
    path=os.path.join(os.path.dirname(__file__),"../data",file_name)
    with open(path,'r',encoding="utf-8") as f:
        return yaml.safe_load(f)


