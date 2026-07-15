import sys

from storage import load_data
from monitor import print_snapshot, watch


def show_menu():
    print("\n===== Data Monitor POC =====")
    print("[1] 현재 상태 조회 (1회)")
    print("[2] 자동 새로고침 시작")
    print("[0] 종료")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stdin.reconfigure(encoding="utf-8")

    while True:
        show_menu()
        choice = input("선택 > ").strip()
        if choice == "1":
            print_snapshot(load_data())
        elif choice == "2":
            interval = input("새로고침 간격(초) > ").strip()
            watch(int(interval) if interval.isdigit() else 3)
        elif choice == "0":
            print("종료합니다.")
            break
        else:
            print("잘못된 선택입니다.")


if __name__ == "__main__":
    main()
