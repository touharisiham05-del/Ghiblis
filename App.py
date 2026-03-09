import streamlit as st
import replicate
import os

# إعدادات واجهة الموقع (ستايل جيبلي)
st.set_page_config(page_title="Ghibli Anime AI", page_icon="🎨")

st.markdown("""
    <style>
    .main { background-color: #f0f8ff; }
    .stButton>button { background-color: #4CAF50; color: white; border-radius: 20px; width: 100%; }
    </style>
    """, unsafe_allow_html=True)

st.title("🎨 محول الأنمي بأسلوب ستوديو جيبلي")
st.subheader("حول فيديوهاتك لروائع سينمائية يابانية مجاناً")

# مدخل مفتاح الـ API (سأعلمك كيف تخفيه لاحقاً للأمان)
api_key = st.sidebar.text_input("أدخل مفتاح Replicate API الخاص بك", type="password")

if api_key:
    os.environ["REPLICATE_API_TOKEN"] = api_key
    client = replicate.Client(api_token=api_key)

    uploaded_file = st.file_uploader("ارفع الفيديو هنا (MP4/MOV)", type=["mp4", "mov"])

    if uploaded_file:
        st.info("💡 نصيحة: فيديوهات الطبيعة والحركة الواضحة تعطي أفضل نتائج جيبلي.")
        
        # رابط الكابتشا الخاص بك
        captcha_url = "رابط_الكابتشا_الخاص_بك_هنا" 
        
        if st.button("تحويل الآن (يتطلب تحقق أمني)"):
            st.markdown(f'### [⚠️ اضغط هنا لإتمام اختبار الروبوت لبدء التحويل]({captcha_url})')
            
            with st.spinner("جاري الرسم بأسلوب جيبلي... قد يستغرق الأمر 60 ثانية"):
                try:
                    # تشغيل نموذج AnimateDiff بستايل جيبلي
                    output = replicate.run(
                        "lucataco/animate-diff:beecf595",
                        input={
                            "video": uploaded_file,
                            "prompt": "Studio Ghibli style, soft pastel colors, cinematic lighting, high quality, hand-drawn aesthetic, Hayao Miyazaki masterpiece",
                            "guidance_scale": 7.5
                        }
                    )
                    st.success("✅ تم التحويل بنجاح!")
                    st.video(output)
                    st.balloons()
                except Exception as e:
                    st.error(f"حدث خطأ: {e}")
else:
    st.warning("يرجى إدخال مفتاح الـ API في القائمة الجانبية للبدء.")
