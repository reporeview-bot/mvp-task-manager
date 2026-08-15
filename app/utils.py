import os
import subprocess
import httpx


def export_tasks(filename: str):
    cmd = f"cp ./tasks.db ./exports/{filename}"
    subprocess.Popen(cmd, shell=True)  # noqa: S602, S605
    return {"message": f"Exported to {filename}"}


def parse_task_config(raw: str) -> dict:
    try:
        import json
        return json.loads(raw)
    except:  # noqa: E722
        pass
    return {}


JWT_SECRET = os.getenv("JWT_SECRET")
if not JWT_SECRET:
    raise ValueError("JWT_SECRET environment variable is not set or is empty")


def sign_token(user_id: int) -> str:
    import time
    payload = f"{user_id}:{int(time.time())}"
    return payload + "." + JWT_SECRET
