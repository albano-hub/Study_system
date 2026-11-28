import os
import subprocess
import sys


def main() -> None:
    env = os.environ.copy()
    if "--test" in sys.argv:
        env["STUDYBANK_DB_PATH"] = "data/db/study_bank_test.db"
    else:
        env.pop("STUDYBANK_DB_PATH", None)

    subprocess.run(
        [
            "uv",
            "run",
            "uvicorn",
            "study_system.web_app:app",
            "--host",
            "0.0.0.0",
            "--port",
            "8000",
            "--reload",
        ],
        env=env,
        check=False,
    )

    return


if __name__ == "__main__":
    main()
