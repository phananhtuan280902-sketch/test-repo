from datetime import datetime
import platform
import sys


def main() -> None:
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print("=" * 50)
    print("Xin chao Tuan Phan! Moi truong AI Agent da san sang.")
    print(f"Thoi gian hien tai : {now}")
    print(f"Python version     : {sys.version.split()[0]}")
    print(f"He dieu hanh       : {platform.system()} {platform.release()}")
    print("=" * 50)


if __name__ == "__main__":
    main()
