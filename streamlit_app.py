import streamlit as st
import requests
from dotenv import load_dotenv
import os

load_dotenv()
API_URL = os.getenv("API_URL")



# 1. Cấu hình trang (Tên tab trình duyệt, icon)
st.set_page_config(page_title="Meme Finder", page_icon="🤣")

# 2. Phần Header
st.title("🎨 Hệ thống tìm kiếm Meme")
st.markdown("---") # Đường kẻ ngang phân cách

# 3. Sidebar (Thanh bên trái) - Dùng để chỉnh thông số
with st.sidebar:
    st.header("Cài đặt")
    top_k = st.slider("Số lượng ảnh hiển thị", 1, 10, 5)
    st.info("Hệ thống sử dụng CLIP Model để hiểu nội dung ảnh.")

# 4. Khu vực tìm kiếm chính
query = st.text_input("Nhập nội dung hoặc cảm xúc bạn muốn tìm:", placeholder="Ví dụ: a man laughing, a cat looking surprised...")

if query:
    # Hiển thị hiệu ứng loading
    with st.spinner("Đang lục tìm trong kho ảnh..."):
        # Giả sử đây là lúc bạn gọi API Hugging Face
        response = requests.post(API_URL + "/search", json={"query": query, "top_k": top_k})
        
        # Giả lập kết quả trả về để test giao diện
        st.success(f"Đã tìm thấy các meme cho: \"{query}\"")
        
        # Chia cột để hiển thị ảnh cho đẹp
        cols = st.columns(3) 
        for i in range(top_k):
            with cols[i % 3]: # Chia đều ảnh vào 3 cột
                st.image(response.json()["data"][i]["image_url"], caption=f"Meme số {i+1}")