import streamlit as st

# 페이지 제목
st.title("🚚 배송비 안내 및 결제 시스템")
st.write("정기 회원 여부와 주문 금액을 입력하면 총 결제 금액을 계산합니다.")

# 구분선
st.divider()

# 1. 사용자 입력 받기
# 라디오 버튼을 사용하여 y/n 선택
member = st.radio(
    "정기 회원입니까?",
    ('예 (y)', '아니오 (n)')
)

# 숫자 입력창 (기본값 0, 1000원 단위 증감)
total = st.number_input('주문 금액은 얼마입니까?', min_value=0, step=1000)

# 2. 로직 처리 및 결과 출력
if st.button('결제 금액 계산하기'):
    shipping_fee = 0
    
    if member == '예 (y)':
        st.success('✅ 정기회원으로 배송비가 면제됩니다.')
        shipping_fee = 0
    else:
        st.info('ℹ️ 배송비 3,000원이 부과됩니다.')
        shipping_fee = 3000
        
    final_amount = total + shipping_fee
    
    # 결과 강조 출력
    st.subheader(f'💰 총 결제 금액은 {final_amount:,}원 입니다.')