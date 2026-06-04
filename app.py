import streamlit as st
import time
import random

# --- CẤU HÌNH TRANG ---
st.set_page_config(
    page_title="Hệ thống Cảnh báo Đột quỵ Chủ động AI",
    page_icon="🧠",
    layout="wide"
)

# --- KHỞI TẠO STATE MACHINE (QUẢN LÝ TRẠNG THÁI) ---
if 'phase' not in st.session_state:
    st.session_state.phase = 0  # Bắt đầu từ Phase 0
if 'rsrs' not in st.session_state:
    st.session_state.rsrs = 0
if 'response_chain_step' not in st.session_state:
    st.session_state.response_chain_step = None
if 'logs' not in st.session_state:
    st.session_state.logs = []

def add_log(message):
    current_time = time.strftime("%H:%M:%S", time.localtime())
    st.session_state.logs.insert(0, f"[{current_time}] {message}")

# --- GIAO DIỆN CHÍNH ---
st.title("🧠 Hệ Thống Giám Sát & Cảnh Báo Đột Quỵ Chủ Động")
st.caption("Bản Demo kiểm thử luồng User Flow (Passive Monitoring to Automated Response)")

# --- SIDEBAR: KHU VỰC ĐIỀU KHIỂN DEMO (MÔ PHỎNG CẢM BIẾN) ---
st.sidebar.header("🎛️ Bảng Điều Khiển Giả Lập AI")

if st.session_state.phase >= 1:
    st.sidebar.subheader("Mô phỏng tín hiệu từ 4 kênh:")
    
    # 1. Kênh Khuôn mặt
    face_asymmetry = st.sidebar.slider("Độ bất đối xứng khuôn mặt (%)", 0, 100, 10, help="Mô phỏng khi ông Minh mở khóa máy hoặc selfie")
    # 2. Kênh Giọng nói
    voice_issue = st.sidebar.checkbox("Phát hiện nói khó, nói ngọng đột ngột")
    # 3. Kênh Vận động
    motion_status = st.sidebar.selectbox("Trạng thái vận động", ["Bình thường", "Đi khập khiễng / Mất thăng bằng", "Phát hiện TÉ NGÃ đột ngột"])
    # 4. Kênh Tương tác
    touch_issue = st.sidebar.checkbox("Tốc độ gõ giảm đột ngột + Nhiều lỗi chính tả")

    # --- THUẬT TOÁN FUSION MODEL (TÍNH RSRS GIẢ LẬP) ---
    base_risk = 15 # Giả lập tuổi tác và tiền sử bệnh lý
    face_score = face_asymmetry * 0.4
    voice_score = 30 if voice_issue else 0
    touch_score = 20 if touch_issue else 0
    
    if motion_status == "Đi khập khiễng / Mất thăng bằng":
        motion_score = 35
    elif motion_status == "Phát hiện TÉ NGÃ đột ngột":
        motion_score = 65
    else:
        motion_score = 0

    # Tổng hợp điểm RSRS
    calculated_rsrs = int(base_risk + face_score + voice_score + motion_score + touch_score)
    st.session_state.rsrs = min(calculated_rsrs, 100) # Giới hạn max 100
else:
    st.session_state.rsrs = 0

# --- NỘI DUNG CHÍNH QUA CÁC GIAI ĐOẠN ---

# ----------------------------------------------------
# PHASE 0: THIẾT LẬP BAN ĐẦU
# ----------------------------------------------------
if st.session_state.phase == 0:
    st.header("🟥 Giai đoạn 0: Thiết lập ban đầu (Chỉ một lần)")
    st.info("Ứng dụng được cài đặt trên điện thoại của ông Minh. Hệ thống yêu cầu cấp các quyền truy cập chạy nền.")
    
    col1, col2 = st.columns(2)
    with col1:
        st.checkbox("📷 Quyền Camera (Chỉ mở khi Face ID / Xác minh khẩn cấp)", value=True, disabled=True)
        st.checkbox("🎙️ Quyền Micro (Chỉ thu âm cuộc gọi / Ghi âm khẩn cấp)", value=True, disabled=True)
    with col2:
        st.checkbox("🏃 Cảm biến chuyển động (Luôn bật phân tích dáng đi, té ngã)", value=True, disabled=True)
        st.checkbox("🔔 Quyền thông báo và chạy ngầm 24/7", value=True, disabled=True)
        
    if st.button("Kích hoạt Hệ thống & Thu thập dữ liệu nền (Baseline)"):
        st.session_state.phase = 1
        add_log("Hệ thống được kích hoạt thành công. Bắt đầu thu thập dữ liệu baseline.")
        st.rerun()

# ----------------------------------------------------
# PHASE 1 & 2 & 3: GIÁM SÁT VÀ PHÂN TẦNG NGUY CƠ
# ----------------------------------------------------
elif st.session_state.phase in [1, 2, 3]:
    st.header("🟩 Giai đoạn 1 & 2: Thu thập dữ liệu nền và Giám sát thụ động 24/7")
    
    # Hiển thị dữ liệu Baseline (Dấu vân tay thần kinh)
    with st.expander("📊 Xem Dữ liệu nền (Baseline) đã học của ông Minh"):
        st.markdown("""
        | Hành động tự nhiên | Dữ liệu thu được | Mục đích | Status |
        |---|---|---|---|
        | Mở khóa bằng khuôn mặt | Ảnh khuôn mặt | Học nét mặt cân xứng khi nghỉ, cười | ✅ Đã lưu |
        | Gọi điện cho người thân | Giọng nói | Học âm sắc, tốc độ, cách phát âm bình thường | ✅ Đã lưu |
        | Đi bộ mang điện thoại | Gia tốc, con quay hồi chuyển | Học dáng đi, thăng bằng | ✅ Đã lưu |
        | Gõ phím, vuốt màn hình | Tương tác chạm | Học tốc độ, lực nhấn, kiểu cử động ngón tay | ✅ Đã lưu |
        """)
        st.caption("AI đã tính toán các giá trị trung bình và độ lệch chuẩn để tạo 'Dấu vân tay thần kinh'.")

    st.markdown("---")
    st.header("📈 Giai đoạn 3: Phân tích tổng hợp và Phân tầng nguy cơ")
    
    # Hiển thị Điểm RSRS hiện tại
    rsrs = st.session_state.rsrs
    
    if rsrs < 30:
        color = "green"
        status_text = "AN TOÀN (Hệ thống tiếp tục giám sát âm thầm)"
        st.success(f"### Điểm RSRS Hiện Tại: {rsrs} -> VÙNG XANH: {status_text}")
    elif 30 <= rsrs < 70:
        color = "orange"
        status_text = "CÓ DẤU HIỆU NHẸ / KHÔNG CHẮC CHẮN (Tăng cường giám sát)"
        st.warning(f"### Điểm RSRS Hiện Tại: {rsrs} -> VÙNG VÀNG: {status_text}")
        
        # Thử kích hoạt bài kiểm tra nhẹ
        st.markdown("> **🔔 Bài kiểm tra nhẹ từ hệ thống:** Hệ thống vừa gửi một thông báo rung nhẹ kèm câu hỏi.")
        col_test1, col_test2 = st.columns(2)
        with col_test1:
            if st.button("👍 Ông Minh bấm nút 'Tôi ổn'"):
                add_log("Ông Minh phản hồi bài kiểm tra: 'Tôi ổn'. RSRS giảm xuống.")
                st.info("Hệ thống ghi nhận trạng thái bình thường mệt mỏi thoáng qua.")
        with col_test2:
            st.caption("(Nếu ông Minh không phản hồi hoặc phản hồi bất thường, điểm RSRS sẽ tiếp tục tăng lên)")
            
    else:
        color = "red"
        status_text = "NGUY CƠ CAO ĐỘT QUỴ HOẶC TÉ NGÃ"
        st.error(f"### Điểm RSRS Hiện Tại: {rsrs} -> VÙNG ĐỎ: {status_text}")
        st.markdown("⚠️ **Hệ thống tự động kích hoạt Chuỗi phản ứng tự động (Phase 4) ngay lập tức!**")
        if st.button("🚀 Kích hoạt Chuỗi Phản Ứng Khẩn Cấp"):
            st.session_state.phase = 4
            st.session_state.response_chain_step = 4.1
            add_log("RSRS vượt ngưỡng 70. Kích hoạt Chuỗi phản ứng tự động.")
            st.rerun()

# ----------------------------------------------------
# PHASE 4: CHUỖI PHẢN ỨNG TỰ ĐỘNG
# ----------------------------------------------------
elif st.session_state.phase == 4:
    st.header("🚨 Giai đoạn 4: Chuỗi phản ứng tự động (RSRS ≥ 70)")
    st.warning("Đây là trái tim của hệ thống, hoạt động hoàn toàn tự động không phụ thuộc vào người thân.")

    # Mô phỏng Tiến trình thời gian
    if st.session_state.response_chain_step == 4.1:
        st.subheader("⏱️ Bước 4.1 & 4.2: Cảnh báo nội bộ & Tổng đài vào cuộc (0 - 30 giây)")
        
        col_phone, col_relat = st.columns(2)
        with col_phone:
            st.markdown("""
            <div style="background-color:#fff3cd; padding:20px; border-radius:10px; border-left:5px solid #ffc107; color:black">
                <h4>📱 Màn hình điện thoại Ông Minh:</h4>
                <p style="font-size:20px; font-weight:bold; color:red; text-align:center;">
                    "Ông Minh ơi, ông có ổn không?<br>Hãy chạm vào màn hình hoặc nói 'Tôi ổn'."
                </p>
                <p style="color:gray; text-align:center;">(Điện thoại đang phát ra âm thanh cảnh báo nhẹ nhàng)</p>
            </div>
            """, unsafe_allow_html=True)
            
        with col_relat:
            st.markdown("""
            <div style="background-color:#f8d7da; padding:20px; border-radius:10px; border-left:5px solid #dc3545; color:black">
                <h4>📨 Thông báo gửi tới Người Thân (SMS / App):</h4>
                <p><b>Nội dung:</b> "Nghi ngờ đột quỵ ở bố. Hệ thống đang xác minh. Nếu không ai phản hồi, sẽ tự động gọi cấp cứu sau 60 giây."</p>
                <p style="color:green;">ℹ️ Người thân có thể bấm can thiệp nếu cần thiết.</p>
            </div>
            """, unsafe_allow_html=True)
            
        st.markdown("---")
        st.markdown("### 🎛️ Các kịch bản có thể xảy ra tại giây thứ 60:")
        
        c1, c2, c3 = st.columns(3)
        with c1:
            if st.button("🟢 Ông Minh bấm hoặc nói 'Tôi ổn'"):
                add_log("Hủy cảnh báo khẩn cấp: Ông Minh xác nhận 'Tôi ổn'.")
                st.session_state.phase = 2
                st.rerun()
        with c2:
            if st.button("🧑‍⚕️ Tổng đài viên gọi điện xác nhận NGUY CƠ THẬT"):
                add_log("Tổng đài viên kiểm tra dữ liệu, xác nhận nguy cơ thật. Bỏ qua thời gian chờ.")
                st.session_state.response_chain_step = 4.3
                st.rerun()
        with c3:
            if st.button("⏳ Hết 60 giây - HOÀN TOÀN KHÔNG PHẢN HỒI"):
                add_log("Hết 60 giây. Không nhận được phản hồi từ bất kỳ ai.")
                st.session_state.response_chain_step = 4.3
                st.rerun()

    elif st.session_state.response_chain_step == 4.3:
        st.subheader("⏱️ Bước 4.3: Quyết định cuối cùng (Giây thứ 60 hoặc Xác minh sớm)")
        st.error("🚨 HỆ THỐNG TỰ ĐỘNG GỌI CẤP CỨU ĐẾN TRUNG TÂM ĐỘT QUỴ GẦN NHẤT!")
        
        # Giả lập gói dữ liệu y tế gửi đi
        st.text_area(
            label="📦 Gói dữ liệu và ghi chú y tế tự động gửi tới Bệnh Viện / Xe Cấp Cứu:",
            value=f"""[CẢNH BÁO TỰ ĐỘNG - CHƯA CÓ XÁC NHẬN CON NGƯỜI]
Bệnh nhân: Ông Minh
Vị trí: 10.7626° N, 106.6602° E (Định vị GPS thời gian thực)
Độ tin cậy AI: {random.randint(88, 96)}%
Chỉ số bất thường:
- Lệch cơ mặt (Face asymmetry): {st.session_state.rsrs}% nguy cơ.
- Trạng thái vận động khẩn cấp: Ghi nhận tín hiệu nghi vấn từ cảm biến nền.
Tiền sử bệnh lý kèm theo: [Dữ liệu hồ sơ bệnh án tích hợp]
Khuyến nghị điều phối: Chuẩn bị ekip xử lý Đột quỵ / Chấn thương sọ não do té ngã.""",
            height=200
        )
        
        if st.button("Tiến tới Giai đoạn 5: Theo dõi chuyến xe"):
            st.session_state.phase = 5
            add_log("Xe cấp cứu đã được điều động thành công.")
            st.rerun()

# ----------------------------------------------------
# PHASE 5: THEO DÕI VÀ KẾT THÚC
# ----------------------------------------------------
elif st.session_state.phase == 5:
    st.header("🏁 Giai đoạn 5: Theo dõi và Kết thúc")
    
    col_ui, col_map = st.columns([1, 1])
    with col_ui:
        st.markdown("""
        <div style="background-color:#cce5ff; padding:30px; border-radius:10px; text-align:center; color:black">
            <h2 style="color:#004085;">🚑 Xe cấp cứu đang đến</h2>
            <p style="font-size:18px;">Xin ông hãy giữ bình tĩnh. Người thân của ông đã được cập nhật lộ trình xe cứu thương theo thời gian thực.</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.success("✅ Toàn bộ sự kiện đã được lưu vào nhật ký y tế điện tử của bệnh nhân.")
        
        if st.button("🔄 Reset hệ thống về trạng thái Giám sát ban đầu"):
            st.session_state.phase = 2
            st.session_state.rsrs = 0
            st.session_state.response_chain_step = None
            add_log("Hệ thống reset về trạng thái theo dõi thông thường.")
            st.rerun()
            
    with col_map:
        st.markdown("🗺️ **Bản đồ định vị thời gian thực (Mô phỏng vị trí xe cấp cứu và bệnh nhân)**")
        # Điền tọa độ giả lập TP.HCM để hiển thị bản đồ trực quan
        map_data = {"lat": [10.7626], "lon": [106.6602]}
        st.map(map_data)

# --- PANEL PHỤ: NHẬT KÝ HỆ THỐNG TRONG THỜI GIAN THỰC ---
st.markdown("---")
st.subheader("📜 Nhật ký hệ thống theo thời gian thực (System Logs)")
for log in st.session_state.logs:
    st.text(log)