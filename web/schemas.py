
# web/schemas.py
from pydantic import BaseModel
from typing import Optional


class RunRequest(BaseModel):
    environment: str = "test"
    testcase: Optional[str] = None  # 可以传 test_login.py 或 testcase/test_login.py


class RunResponse(BaseModel):
    message: str
    command: str
    allure_report: str
