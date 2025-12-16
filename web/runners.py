# web/runners.py
import subprocess
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
TESTCASE_DIR = os.path.join(BASE_DIR, "testcase")
ALLURE_RESULT = os.path.join(BASE_DIR, "allure-results")
ALLURE_REPORT = os.path.join(BASE_DIR, "allure-report")


def run_pytest(req):
    """
    执行 pytest，并生成 allure 结果
    """
    env = req.environment
    testcase = req.testcase

    cmd = [
        "pytest", TESTCASE_DIR,
        "-s",
        f"--env={env}",
        "--alluredir", ALLURE_RESULT
    ]

    if testcase:
        # 指定执行 xx.py 或具体用例
        cmd[1] = testcase

    print("执行命令：", " ".join(cmd))

    subprocess.run(cmd, cwd=BASE_DIR, shell=True)

    return {"command": " ".join(cmd)}


def get_allure_report_url():
    """
    返回 Allure 报告访问 URL（前端用）
    """
    return "http://localhost:8000/allure"

def list_testcases():
    testcase_path = TESTCASE_DIR
    items = []

    for root, dirs, files in os.walk(testcase_path):
        for f in files:
            if f.startswith("test_") and f.endswith(".py"):
                rel = os.path.join(root, f).replace(TESTCASE_DIR, "testcase")
                items.append(rel)

    return items
