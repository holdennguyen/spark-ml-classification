# 🚀 Dự Án Phân Loại Dữ Liệu Spark ML

Một minh chứng sạch sẽ, sẵn sàng cho sản xuất về phân loại dữ liệu machine learning sử dụng Apache Spark.

**🇻🇳 Tiếng Việt | 🇺🇸 [English](README.md)**

## 🎯 Bắt Đầu Nhanh

```bash
# Demo một lệnh
./run_demo.sh
```

## ✨ Dự Án Này Thể Hiện

- **Pipeline ML Hoàn Chỉnh**: Tạo dữ liệu → Kỹ thuật đặc trưng → Huấn luyện mô hình → Đánh giá
- **Tích Hợp Apache Spark**: Xử lý phân tán cho big data
- **Sẵn Sàng Sản Xuất**: Code sạch, xử lý lỗi, và quản lý tài nguyên đúng cách
- **Giáo Dục**: Quy trình từng bước với tài liệu toàn diện

## 📁 Cấu Trúc Dự Án & Chức Năng File

```
spark-ml-classification/
├── README.md              # 📖 Hướng dẫn dự án hoàn chỉnh (English)
├── README_VI.md           # 🇻🇳 Hướng dẫn dự án hoàn chỉnh (Tiếng Việt)
├── requirements.txt       # 📦 Dependencies cần thiết (3 packages)
├── setup.sh              # 🔧 Script thiết lập môi trường
├── run_demo.sh           # 🚀 Launcher demo một click
├── spark_demo.py         # 🤖 Script demo chính (pipeline ML hoàn chỉnh)
├── .gitignore            # 🚫 Quy tắc Git ignore
├── docs/                 # 📚 Tài liệu chi tiết
│   ├── DEMO_GUIDE.md     # 🎯 Giải thích demo từng bước
│   └── PROJECT_DETAILS.md # 📊 Chi tiết dự án toàn diện
├── data/                 # 📊 Dữ liệu mẫu được tạo
├── models/               # 🧠 Mô hình ML đã huấn luyện
└── output/               # 📈 Kết quả và dự đoán
```

### 📋 Chức Năng File & Thư Mục

| File/Thư Mục | Mục Đích | Khi Nào Sử Dụng |
|---------------|----------|-----------------|
| **README.md** | Hướng dẫn dự án hoàn chỉnh | Bắt đầu, hiểu dự án |
| **README_VI.md** | Phiên bản tiếng Việt | Người dùng Việt Nam |
| **spark_demo.py** | Script pipeline ML chính | Chạy demo hoàn chỉnh |
| **run_demo.sh** | Launcher một click | Thực thi demo nhanh |
| **setup.sh** | Thiết lập môi trường | Thiết lập lần đầu |
| **requirements.txt** | Dependencies Python | Cài đặt packages |
| **docs/** | Tài liệu chi tiết | Học chi tiết, xử lý sự cố |
| **data/** | Datasets mẫu | Dữ liệu đầu vào cho pipeline ML |
| **models/** | Mô hình đã huấn luyện | Mô hình ML đã lưu để tái sử dụng |
| **output/** | Kết quả & dự đoán | Outputs và metrics được tạo |

## 🚀 Cách Sử Dụng

### Tùy Chọn 1: Demo Một Click (Khuyến Nghị)
```bash
./run_demo.sh
```

### Tùy Chọn 2: Từng Bước
```bash
# Thiết lập môi trường
./setup.sh

# Chạy demo
python spark_demo.py
```

### Tùy Chọn 3: Thiết Lập Thủ Công
```bash
# Tạo virtual environment
python3 -m venv venv
source venv/bin/activate

# Cài đặt dependencies
pip install -r requirements.txt

# Chạy demo
python spark_demo.py
```

## 📊 Demo Thực Hiện

### 1. Tạo Dữ Liệu
- Tạo 100 mẫu tổng hợp cho phân loại nhị phân
- 4 đặc trưng mỗi mẫu với sự phân tách lớp rõ ràng
- Tự động lưu vào `data/sample_data.csv`

### 2. Xử Lý Spark
- Khởi tạo Spark session 4.0.0
- Tải dữ liệu vào DataFrame phân tán
- Tự động xử lý kiểu dữ liệu

### 3. Kỹ Thuật Đặc Trưng
- Kết hợp đặc trưng thành vectors sẵn sàng cho ML
- Chuẩn hóa đặc trưng để tối ưu hiệu suất
- Chuẩn bị dữ liệu cho machine learning

### 4. Huấn Luyện Mô Hình
- Huấn luyện classifier Logistic Regression
- Sử dụng chia train/test 80/20
- Đạt độ chính xác cao trên dữ liệu tổng hợp

### 5. Kết Quả & Output
- Lưu mô hình đã huấn luyện vào thư mục `models/`
- Tạo dự đoán vào `output/predictions.csv`
- Cung cấp metrics hiệu suất toàn diện

## 📈 Kết Quả Mong Đợi

```
🚀 Spark ML Classification Demo
==================================================
📊 Creating sample classification dataset...
✅ Created dataset with 100 samples
   - Class 0: 50 samples
   - Class 1: 50 samples

🔥 Starting Spark session...
✅ Spark 4.0.0 started successfully

📥 Loading data into Spark...
✅ Loaded 100 rows with 5 columns

🤖 Training Logistic Regression model...
✅ Model training completed!

📈 Evaluating model performance...
✅ Model Accuracy: 1.0000 (100.0%)

💾 Saving results...
✅ Model saved to models/logistic_regression_model
✅ Predictions saved to output/predictions.csv

🎉 Demo completed successfully!
```

## 🔍 Tính Năng Chính

### Đơn Giản
- **Script đơn**: `spark_demo.py` chứa mọi thứ
- **Dependencies tối thiểu**: Chỉ 3 packages cần thiết
- **Output rõ ràng**: Tiến trình từng bước với emoji
- **Tự chứa**: Không cần dữ liệu bên ngoài hoặc thiết lập phức tạp

### Mạnh Mẽ
- **Xử lý lỗi**: Thất bại và phục hồi nhẹ nhàng
- **Quản lý file**: Tự động dọn dẹp và bảo vệ ghi đè
- **Cô lập môi trường**: Thiết lập virtual environment
- **Dọn dẹp tài nguyên**: Quản lý Spark session đúng cách

### Giá Trị Giáo Dục
- **Quy trình từng bước**: Tiến trình rõ ràng qua workflow ML
- **Tài liệu toàn diện**: Nhiều cấp độ hướng dẫn
- **Tùy chỉnh dễ dàng**: Thay đổi tham số đơn giản
- **Patterns sản xuất**: Thực hành ML thực tế

## 🎯 Trường Hợp Sử Dụng

### Cho Sinh Viên
- Học cơ bản Apache Spark
- Hiểu workflow pipeline ML
- Thực hành với code thực tế, hoạt động
- Xem quy trình ML end-to-end

### Cho Nhà Phát Triển
- Thiết lập Spark ML nhanh
- Template sẵn sàng sản xuất
- Dễ tùy chỉnh và mở rộng
- Code sạch, có thể bảo trì

### Cho Trình Diễn
- Trình bày khách hàng
- Phỏng vấn kỹ thuật
- Đào tạo nhóm
- Proof of concept

## 🔧 Điểm Tùy Chỉnh

### Thay Đổi Dễ Dàng
```python
# Thay đổi kích thước dataset
n_samples = 200  # Mặc định: 100

# Thay đổi loại mô hình
from pyspark.ml.classification import RandomForestClassifier
rf = RandomForestClassifier(featuresCol="scaled_features", labelCol="target")

# Thêm đặc trưng
'feature5': float(features[i, 4]),
'feature6': float(features[i, 5]),
```

### Tùy Chỉnh Nâng Cao
- **Dữ liệu thực**: Thay thế dữ liệu tổng hợp bằng file CSV
- **Nhiều thuật toán**: So sánh các mô hình ML khác nhau
- **Cross-validation**: Thêm validation k-fold
- **Tuning hyperparameter**: Tối ưu tham số mô hình

## 🛠️ Yêu Cầu

- Python 3.8+
- Apache Spark 3.4+
- pandas, numpy

## 📚 Tìm Hiểu Thêm

- [docs/DEMO_GUIDE.md](docs/DEMO_GUIDE.md) - Giải thích chi tiết từng bước
- [docs/PROJECT_DETAILS.md](docs/PROJECT_DETAILS.md) - Chi tiết dự án toàn diện
- [Tài liệu Apache Spark](https://spark.apache.org/docs/latest/)
- [Hướng dẫn PySpark ML](https://spark.apache.org/docs/latest/ml-guide.html)

## 🚀 Bước Tiếp Theo

### Ngay Lập Tức
1. Chạy demo: `./run_demo.sh`
2. Khám phá files và kết quả được tạo
3. Sửa đổi tham số và thử nghiệm
4. Thử các thuật toán ML khác

### Nâng Cao
1. Sử dụng datasets thực tế
2. Triển khai nhiều thuật toán
3. Thêm so sánh mô hình
4. Deploy sản xuất

## 🎉 Chỉ Số Thành Công

- ✅ **Thời gian thiết lập**: < 2 phút
- ✅ **Thời gian chạy demo**: < 1 phút
- ✅ **Tỷ lệ thành công**: 100% (với thiết lập đúng)
- ✅ **Tạo file**: Tất cả outputs được tạo thành công
- ✅ **Xử lý lỗi**: Thất bại và phục hồi nhẹ nhàng
- ✅ **Tài liệu**: Hoàn chỉnh và rõ ràng

## 🌟 Tại Sao Chọn Dự Án Này?

### 1. **Sạch Sẽ & Tập Trung**
- Loại bỏ độ phức tạp không cần thiết
- Script demo đơn lẻ, tập trung
- Dependencies tối thiểu
- Code rõ ràng, dễ đọc

### 2. **Sẵn Sàng Sản Xuất**
- Xử lý lỗi đúng cách
- Quản lý file
- Dọn dẹp tài nguyên
- Cấu trúc chuyên nghiệp

### 3. **Giáo Dục**
- Giải thích từng bước
- Nhiều cấp độ tài liệu
- Dễ hiểu
- Dễ sửa đổi

### 4. **Thực Thi Một Lệnh**
- `./run_demo.sh` làm mọi thứ
- Thiết lập môi trường tự động
- Cài đặt dependencies
- Thực thi demo

## 🎓 Học Tập & Phát Triển

### Khái Niệm Chính
- **Apache Spark**: Framework xử lý dữ liệu phân tán
- **Machine Learning**: Học máy và phân loại dữ liệu
- **Pipeline**: Quy trình xử lý dữ liệu tự động
- **Feature Engineering**: Kỹ thuật đặc trưng

### Kỹ Năng Phát Triển
- Lập trình Python với Spark
- Xây dựng pipeline ML
- Xử lý dữ liệu lớn
- Tối ưu hóa hiệu suất

### Ứng Dụng Thực Tế
- Phân loại email spam
- Dự đoán khách hàng
- Phân tích rủi ro tài chính
- Chẩn đoán y tế

---

## 🎯 Sẵn Sàng Demo!

Dự án này thể hiện một workflow Spark ML hoàn chỉnh, chất lượng sản xuất trong một định dạng sạch sẽ, giáo dục. Hoàn hảo để học tập, trình diễn và xây dựng!

**🚀 Bắt đầu với `./run_demo.sh`**

---

## 📞 Hỗ Trợ & Đóng Góp

### Báo Cáo Lỗi
Nếu bạn gặp vấn đề, vui lòng tạo issue trên GitHub repository.

### Đóng Góp
Chúng tôi hoan nghênh mọi đóng góp! Vui lòng:
1. Fork repository
2. Tạo feature branch
3. Commit changes
4. Tạo Pull Request

### Liên Hệ
- **Email**: [your-email@example.com]
- **GitHub**: [your-github-username]
- **LinkedIn**: [your-linkedin-profile]

---

**🇻🇳 Phiên bản tiếng Việt - Dự án Spark ML Classification**
