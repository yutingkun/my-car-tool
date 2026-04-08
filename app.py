import streamlit as st
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time

# 网页标题和图标
st.set_page_config(page_title="车型图片批量提取器", page_icon="🚗")

st.title("🚗 易车车型图片批量提取")
st.caption("输入车型名称，自动获取易车网搜索结果的第一张主图")

# 侧边栏：输入区域
with st.sidebar:
    st.header("配置")
    input_text = st.text_area("请输入车型列表（每行一个）", placeholder="例如：\n速腾\n迈腾\n帕萨特", height=200)
    start_btn = st.button("开始批量抓取", type="primary")

# 抓取逻辑
def get_car_data(car_name):
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    
    # 模拟真实浏览器
    driver = webdriver.Chrome(options=options)
    try:
        url = f"https://so.yiche.com/msearch/all?keywords={car_name}"
        driver.get(url)
        time.sleep(2) # 等待加载
        
        # 定位图片
        img_element = driver.find_element(By.CSS_SELECTOR, ".search-result-list-item-main-img img")
        img_url = img_element.get_attribute("src")
        return img_url
    except:
        return None
    finally:
        driver.quit()

# 界面展示
if start_btn and input_text:
    cars = [c.strip() for c in input_text.split('\n') if c.strip()]
    
    if not cars:
        st.warning("请输入车型名称")
    else:
        st.info(f"正在处理 {len(cars)} 个车型，请稍候...")
        
        # 创建多列布局显示图片
        cols = st.columns(3) 
        
        for index, car in enumerate(cars):
            with cols[index % 3]:
                with st.spinner(f"正在抓取 {car}..."):
                    img_url = get_car_data(car)
                    if img_url:
                        st.image(img_url, caption=car, use_container_width=True)
                    else:
                        st.error(f"❌ {car} 未找到图片")
        
        st.success("全部任务已完成！")
elif start_btn:
    st.error("请输入车型名称后再点击开始")