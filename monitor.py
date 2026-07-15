import time

from storage import load_data


def summarize(records):
    status_counts = {}
    for r in records:
        status = r.get("status", "UNKNOWN")
        status_counts[status] = status_counts.get(status, 0) + 1
    return status_counts


def print_snapshot(records):
    print(f"\n[{time.strftime('%Y-%m-%d %H:%M:%S')}] 데이터 건수: {len(records)}건")
    counts = summarize(records)
    if not counts:
        print("표시할 데이터가 없습니다.")
        return
    for status, count in counts.items():
        print(f"  {status:<12} {count}건")

    print(f"\n{'ID':<6}{'상태':<12}{'상세'}")
    for r in records:
        rid = r.get("id", "-")
        status = r.get("status", "UNKNOWN")
        detail = {k: v for k, v in r.items() if k not in ("id", "status")}
        print(f"{rid:<6}{status:<12}{detail}")


def watch(interval_sec):
    print(f"{interval_sec}초 간격으로 자동 새로고침합니다. Ctrl+C로 중단하세요.")
    try:
        while True:
            print_snapshot(load_data())
            time.sleep(interval_sec)
    except KeyboardInterrupt:
        print("\n자동 새로고침을 중단했습니다.")
