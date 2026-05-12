import pandas as pd
import os

def load_wine_data(wine_type='red', data_dir='../data'):
    """
    Tải dữ liệu Wine Quality từ thư mục data.
    
    Tham số:
    - wine_type (str): 'red' cho rượu vang đỏ, 'white' cho rượu vang trắng.
    - data_dir (str): Đường dẫn tới thư mục chứa dữ liệu.
    
    Trả về:
    - X (numpy array): Ma trận đặc trưng (features).
    - y (numpy array): Nhãn (quality).
    """
    if wine_type not in ['red', 'white']:
        raise ValueError("wine_type phải là 'red' hoặc 'white'")
        
    file_name = f'winequality-{wine_type}.csv'
    file_path = os.path.join(data_dir, file_name)
    
    # Đọc dữ liệu, lưu ý dấy phân cách là dấu chấm phẩy ';'
    df = pd.read_csv(file_path, sep=';')
    
    X = df.drop('quality', axis=1).values
    y = df['quality'].values
    
    return X, y