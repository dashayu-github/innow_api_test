import allure


from api.withdraw_config_api import withdrawConfigApi

from libs.http_client import HttpClient

from  libs.json_assert import JsonAssert

class withdrawConfigService:
    def __init__(self,client: HttpClient):
        self.api = withdrawConfigApi(client)

    def get_routes(self):
        return self.api.get_routes().json()

    def get_country_list(self):
        """
        获取已新增的国家列表
        :return:
        """
        res=self.api.get_country_list()

        return res.json()

    @allure.step("业务流程：查询已新增得国家→删除{name}国家")
    def country_delete(self,name):
        """
         删除已新增的国家操作
        :param id:
        :return:
        """
        expect = {} #预期结果
        res=self.api.get_country_list().json()
        JsonAssert.assert_json(res,{"data[*].name":f"contains:{name}",
                                    "status":"200"}) #判断是否已经有该国家

        data =[ i for i in res.get("data") if name in i.values()]  #遍历到要删除的国家数据

        id=data[0].get("id") #获取到要删除国家的ID

        body ={"id":id}
        res=self.api.country_delete(body).json()
        JsonAssert.assert_json(res,{"status":"200"})
        res=self.api.get_country_list().json()
        JsonAssert.assert_json(res, {"data[*].name": f"not:contains:{name}", #国家不在列表里说明删除成功
                                     "status": "200"})

        expect["status"]="200"
        return expect

    @allure.step("业务流程：新增{name}国家→查询已新增得国家")
    def country_add(self,name,country,code,status):
        """
        新增国家操作
        :param name:
        :param country:
        :param code:
        :param status:
        :return:
        """
        expect ={}
        body ={"name": name, "country": country, "code": code, "status": status, "point_expire_days": None}
        res=self.api.country_add(body).json()
        if res.get("status") != "200":
            expect["status"] = res.get("status")
            return expect
        res=self.api.get_country_list().json()
        if len([ i for i in res.get("data") if name in i.values()]) == 0:
            return res.json()
        expect["status"]=res.get("status")
        return expect

    @allure.step("业务流程：查询{nation}国家，有 {merchant} 服务商")
    def select_merchant(self,nation,merchant):
        """
        新增服务商操作
        :param nation: 国家
        :param merchant: 服务商名称
        :return:
        """
        expect = {}
        res=self.api.get_country_list().json()
        data=[ i for i in res.get("data") if nation in i.values()]
        if len(data) ==0:
            expect["status"] = "401" #国家不存在
            expect["merchant"] = f"{nation}国家不存在"
            return expect
        nation_ID=data[0].get("id") #拿到国家ID
        body ={"id":nation_ID}
        res=self.api.channel_list(body).json()
        if res.get("status") != "200":
            expect["status"]= res.get("status")
            expect["merchant"] = f"{nation}国家查询服务商失败"
            return expect
        data =[ i for i in res.get("data") if merchant in i.values()]
        if len(data) ==0:
            expect["status"] = "401"
            expect["merchant"] = f"{merchant}<服务商商不存在>"
            return expect
        expect["status"]=res.get("status")
        return expect


    @allure.step("业务流程：{nation}国家，新增 {merchant} 服务商")
    def add_merchant(self,nation,merchant):
        """
        新增服务商
        :param nation: 国家
        :param merchant: 服务商名称
        :return:
        """
        expect = {}

        res =self.api.get_country_list().json()
        data= [i for i in res.get("data") if nation in i.values()]
        if len(data) ==0:
            expect["status"] = "401"
            expect["merchant"] = f"{nation}国家不存在>"
            return expect
        nation_ID=data[0].get("id")
        res =self.api.channel_config_list().json()
        if res.get("status") != "200":
            expect["status"]= "401"
            expect["merchant"] = f" 服务商查询失败"
            return expect
        data = res.get("data").get("items")

        if  len(data)==0:
            expect["status"] = "402"
            expect["merchant"] = f"{merchant} 服务商未配置先新增服务商操作"
            return expect

        body = {"channelCode": data[0].get("code"), #服务商code
                "channelId":  data[0].get("id"), #服务商ID
                "regionId":  nation_ID, #国家ID
                "status": 2, #2启用装
                "channelName": data[0].get("name")} #服务商名称
        res =self.api.channel_add_or_edit(body).json()
        if res.get("status") != "200":
             expect["status"]= "401"
             expect["merchant"] = f"{nation}国家新增{merchant}服务商失败"
             return expect
        expect["status"]=res.get("status")
        return expect



    def channel_config_list(self):
        """
        获取已配置的服务商代码
        :return:
        """
        res=self.api.channel_config_list()
        return res.json()

    def channel_add_or_edit(self,channelCode,channelId,regionId,status,channelName,id=None):
        """
        新增服务商操作
        :param channelCode:
        :param channelId:
        :param regionId:
        :param status:
        :param channelName:
        :param id:
        :return:
        """
        body ={"channelCode":channelCode,
                  "channelId":channelId,
                  "regionId":regionId,
                  "status":status,
                  "channelName":channelName}

        if id != None: #如果ID不为空就是编辑修改操作
            body =  body["id"]=id

        return self.api.channel_add_or_edit(body)



