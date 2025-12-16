# web/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .runners import run_pytest, get_allure_report_url,list_testcases
from .schemas import RunRequest, RunResponse

app = FastAPI(title="API 自动化测试平台")

# 允许跨域（方便前端访问）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.post("/run", response_model=RunResponse)
def run_testcase(req: RunRequest):
    """
    执行 pytest
    """
    result = run_pytest(req)
    report_url = get_allure_report_url()
    return RunResponse(message="执行完成", allure_report=report_url, **result)


@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/testcases")
def get_testcase_list():
    """
    自动扫描 testcase 目录，返回所有测试文件
    """
    return {"files": list_testcases()}


# if __name__ == '__main__':
#     # Initialize and start scheduler
#
#
#     app.run(debug=True, host='127.0.0.1', port=8000)
