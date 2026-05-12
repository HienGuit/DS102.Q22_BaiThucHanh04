# Wine Quality Classification: NumPy From Scratch

Dự án này thực hiện phân loại chất lượng rượu vang bằng cách cài đặt các thuật toán **Decision Tree** (Cây quyết định) và **Random Forest** (Rừng ngẫu nhiên) hoàn toàn từ đầu bằng thư viện **NumPy**.

## 📌 Giới thiệu
Mục tiêu của dự án là hiểu rõ cơ chế hoạt động của các mô hình học máy dựa trên cây thông qua việc tự lập trình các logic cốt lõi như tính Entropy, Information Gain, và Feature Bagging. Dự án sử dụng bộ dữ liệu **Wine Quality** để dự đoán điểm chất lượng rượu dựa trên các bài kiểm tra hóa lý.

## 📂 Cấu trúc dự án
```text
wine_quality_project/
│
├── data/                        # Chứa bộ dữ liệu gốc (.csv, .names)
├── src/                         # Mã nguồn thuật toán (Decision Tree, Random Forest)
│   ├── __init__.py
│   ├── decision_tree.py
│   └── random_forest.py
├── utils/                       # Công cụ hỗ trợ (Data Loader)
│   ├── __init__.py
│   └── data_loader.py
├── notebooks/                   # Thử nghiệm và đánh giá mô hình
│   └── assignments.ipynb
├── requirements.txt             # Danh sách thư viện cần thiết
└── README.md                    # Hướng dẫn dự án
