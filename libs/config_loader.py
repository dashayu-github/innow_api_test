import os
import yaml

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

def load_yaml(path):
    with open(path, encoding="utf8") as f:
        return yaml.safe_load(f)


def get_config(env: str = None):
    env_path = os.path.join(BASE_DIR, "config", "env.yaml")
    env_info = load_yaml(env_path)

    # 优先使用 pytest --env 传入的环境
    current_env = env or env_info.get("env", "qa")

    cfg_path = os.path.join(BASE_DIR, "config", f"{current_env}.yaml")
    return load_yaml(cfg_path)
