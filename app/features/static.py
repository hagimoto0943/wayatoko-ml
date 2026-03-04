"""
静的特徴量。

1回取得して使い回す特徴量:
- エリア別店舗密度・ジャンル構成
- 人口密度・年齢層分布（国勢調査）
- オフィス密度（国土交通省）
- 駅乗降客数（各鉄道会社公開データ）

MVPでは data/static/ 配下の CSV から読み込む。
将来的にはスクレイピングや API 経由で定期更新。
"""


def get_static_features(area_id: str) -> list[float]:
    """
    area_id に対応する静的特徴量を返す。

    TODO: CSV から実データを読み込む実装に置き換える
    """
    # placeholder: 全エリア同一値
    return [
        0.0,  # store_density: 店舗密度
        0.0,  # population_density: 人口密度
        0.0,  # office_density: オフィス密度
        0.0,  # station_passengers: 駅乗降客数
    ]
