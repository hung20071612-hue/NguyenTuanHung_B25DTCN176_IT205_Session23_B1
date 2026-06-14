from datetime import datetime

from utilsp.file_helper import create_log_dir
from corep.geo_calculator import calculate_distance
from corep.time_estimator import predict_eta, DATETIME_FORMAT


shipments = [
    {
        "id": "TRK-001",
        "from_lat": 21.0285, "from_lon": 105.8542,   
        "to_lat": 10.8231,   "to_lon": 106.6297,      
        "depart": "2026-06-10 08:00:00",
        "deadline": "2026-06-11 12:00:00",
    },
    {
        "id": "TRK-002",
        "from_lat": 21.0285, "from_lon": 105.8542,   
        "to_lat": 16.0544,   "to_lon": 108.2022,      
        "depart": "2026-06-10 09:30:00",
        "deadline": "2026-06-10 15:00:00",
    },
]

print("====== HỆ THỐNG ĐIỀU PHỐI RIKKEI LOGISTICS =======")

LOG_DIR = "logs"
create_log_dir(LOG_DIR)
print(f"[INFO] Khởi tạo hệ thống lưu trữ log hành trình... Thành công.")
print("---------------------------------------------------------------------------")

for shipment in shipments:
    distance = calculate_distance(
        shipment["from_lat"], shipment["from_lon"],
        shipment["to_lat"],   shipment["to_lon"]
    )

    eta = predict_eta(shipment["depart"], distance_km=distance, speed=60)

    deadline = datetime.strptime(shipment["deadline"], DATETIME_FORMAT)
    if eta <= deadline:
        status = "🟢 AN TOÀN (Kịp tiến độ trước deadline)"
    else:
        status = f"🔴 CẢNH BÁO (Trễ hạn! Deadline yêu cầu lúc {deadline.strftime('%H:%M:%S')})"

    print(f"\n[CHUYẾN XE {shipment['id']}]")
    print(f" + Khoảng cách vận chuyển: {distance:.2f} km")
    print(f" + Thời gian khởi hành   : {shipment['depart']}")
    print(f" + Dự kiến cập bến (ETA) : {eta.strftime(DATETIME_FORMAT)}")
    print(f" + Trạng thái            : {status}")

print("========================================================")