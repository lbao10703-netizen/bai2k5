import streamlit as st
import pandas as pd
# data:
data = {
    'Thời gian': ['12-05-2023', '26-05-2023', '30-05-2023', '10-06-2023', '25-06-2023'],
    'Nội dung': ['Phù! Cuối cùng cũng thi xong rồi.',
                 'KQ tốt nha.',
                 'Hẹn gặp lại các bạn sau hè',
                 'Nước xanh quá!',
                 'Huhu, cao qua minh muon ve'],
    'Địa điểm': ['Hà Nội', 'Hà Nội', 'Hà Nội', 'Nha Trang', 'Sơn La'],
    'Cảm xúc': [
        '\U0001F62E',
        '\U0001F970',
        '\U0001F60A',
        '\U0001F973',
        '\U0001F631'
    ]
}
# ghi vào file csv:
df = pd.DataFrame(data)
df.to_csv(path_or_buf='bai5.2.csv', index=False, encoding='utf-8-sig')
# in lên màn hình
st.dataframe(pd.read_csv('bai5.2.csv'))
