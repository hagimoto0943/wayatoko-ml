"""
エリア定義（東京23区）。

既存の weather/areas/tokyo/area_data.py から移植。
各区の名前と緯度経度を管理する。
"""

# エリアID → 日本語名
AREA_NAMES: dict[str, str] = {
    "chiyoda_ku": "千代田区",
    "chuo_ku": "中央区",
    "minato_ku": "港区",
    "shinjuku_ku": "新宿区",
    "bunkyo_ku": "文京区",
    "taito_ku": "台東区",
    "sumida_ku": "墨田区",
    "koto_ku": "江東区",
    "shinagawa_ku": "品川区",
    "meguro_ku": "目黒区",
    "ota_ku": "大田区",
    "setagaya_ku": "世田谷区",
    "shibuya_ku": "渋谷区",
    "nakano_ku": "中野区",
    "suginami_ku": "杉並区",
    "toshima_ku": "豊島区",
    "kita_ku": "北区",
    "arakawa_ku": "荒川区",
    "itabashi_ku": "板橋区",
    "nerima_ku": "練馬区",
    "adachi_ku": "足立区",
    "katsushika_ku": "葛飾区",
    "edogawa_ku": "江戸川区",
}

# エリアID → (緯度, 経度)
AREA_COORDINATES: dict[str, tuple[float, float]] = {
    "chiyoda_ku": (35.6940, 139.7536),
    "chuo_ku": (35.6707, 139.7722),
    "minato_ku": (35.6585, 139.7514),
    "shinjuku_ku": (35.6938, 139.7036),
    "bunkyo_ku": (35.7081, 139.7521),
    "taito_ku": (35.7126, 139.7800),
    "sumida_ku": (35.7107, 139.8015),
    "koto_ku": (35.6727, 139.8171),
    "shinagawa_ku": (35.6088, 139.7309),
    "meguro_ku": (35.6413, 139.6981),
    "ota_ku": (35.5613, 139.7160),
    "setagaya_ku": (35.6461, 139.6530),
    "shibuya_ku": (35.6640, 139.6982),
    "nakano_ku": (35.7077, 139.6637),
    "suginami_ku": (35.6995, 139.6364),
    "toshima_ku": (35.7263, 139.7168),
    "kita_ku": (35.7528, 139.7376),
    "arakawa_ku": (35.7364, 139.7834),
    "itabashi_ku": (35.7516, 139.7093),
    "nerima_ku": (35.7354, 139.6519),
    "adachi_ku": (35.7748, 139.8045),
    "katsushika_ku": (35.7431, 139.8474),
    "edogawa_ku": (35.7068, 139.8683),
}
