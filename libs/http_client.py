import os
import json
import time
import logging
import requests
import allure
from libs.logger import logger


LOG_DIR = "logs"
os.makedirs(LOG_DIR, exist_ok=True)

# 日志配置
logging.basicConfig(
    level=logging.INFO,
    filename=os.path.join(LOG_DIR, "http.log"),
    format="%(asctime)s [%(levelname)s] %(message)s"
)

class HttpClient:
    def __init__(self, host, token=None):
        self.host = host
        self.session = requests.Session()
        self.token = token

    def set_token(self, token):
        """用于登录后动态更新 Token"""
        self.token = token

    def request(self, method, url, **kwargs):
        """
        通用请求方法
        method: GET / POST / PUT / DELETE
        url: '/api/login'
        kwargs: params / json / data / files ...
        """
        full_url = self.host + url

        # -----------------------
        # 构建 headers
        # -----------------------
        headers = kwargs.pop("headers", {})
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"


        method = method.upper()
        # ============================
        # Allure 请求附件记录
        # ============================
        allure.attach(full_url, "Request URL", allure.attachment_type.TEXT)
        allure.attach(method, "Request Method", allure.attachment_type.TEXT)
        allure.attach(json.dumps(headers, ensure_ascii=False, indent=2),
                      "Request Headers", allure.attachment_type.JSON)

        if "json" in kwargs:
            allure.attach(json.dumps(kwargs["json"], ensure_ascii=False, indent=2),
                          "Request JSON", allure.attachment_type.JSON)

        if "data" in kwargs:
            allure.attach(str(kwargs["data"]), "Request Data", allure.attachment_type.TEXT)

        # -----------------------
        # 日志（请求前）
        # -----------------------

        logger.info(f"HTTP {method} {full_url}")
        logger.info(f"Headers: {headers}")
        logger.info(f"Payload: {kwargs}")


        # -----------------------
        # 发起请求
        # -----------------------

        res = self.session.request(
            method,
            full_url,
            headers=headers,
            **kwargs
        )
        # ============================
        # Allure 响应记录
        # ============================
        try:
            resp_body = res.json()
            allure.attach(json.dumps(resp_body, ensure_ascii=False, indent=2),
                          "Response JSON", allure.attachment_type.JSON)
        except:
            allure.attach(res.text, "Response Text", allure.attachment_type.TEXT)

        # 日志
        logger.info(f"Response: {res.status_code} {res.text}")

        return res
