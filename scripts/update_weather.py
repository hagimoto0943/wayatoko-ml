"""
天気キャッシュ更新エントリポイント。

使い方:
  # 1回だけ実行
  python scripts/update_weather.py --once

  # 常駐ループ（デフォルト: 10分間隔）
  python scripts/update_weather.py
"""

import argparse

from app.weather.scheduler import update_all_areas, run_loop


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--once", action="store_true", help="1回だけ実行して終了")
    args = parser.parse_args()

    if args.once:
        count = update_all_areas()
        print(f"Done. Updated {count} areas.")
    else:
        run_loop()
