import streamlit as st
from google import genai
client=genai.Client(
    api_key=st.secrets["GOOGLE_API_KEY"]
    )
#HEADER-----------------------------------------------
st.set_page_config(
    page_title=" AI CAREER MENTOR ",
    page_icon="🤖",
    layout="wide"
)
#LEFTBAR-------------------------------------------------
st.sidebar.title(" AI CAREER MENTOR ")
st.sidebar.write("Version 1.0")
st.sidebar.write("Developed by VIGNESH SARAVANAN R")
#TITLE--------------------------------------------------
st.title(" AI CAREER MENTOR ")
st.write("Welcome to your personal AI career Guide!")
#USER INPUT---------------------------------------------
name = st.text_input(" 🙋‍♂️ ENTER YOUR NAME")
education = st.selectbox(
    "🎓 SELECT YOUR EDUCATION" ,
   ["B.E","M.E","B.Tech","M.Tech","B.Sc","M.Sc","BCA","MCA"]
)
year=st.select_slider(
    "CURRENT YEAR",
    ["1ST YEAR","2ND YEAR","3RD  YEAR","4TH YEAR","GRADUATE"]
    )
email=st.text_input(" 📩 ENTER YOUR EMAIL")
skills=st.multiselect(
    " 🖱️ SKILLS YOU KNOW",
    ["PYTHON","SQL","EXCEL","POWERBI","MACHINE LEARNING","NUMPY&PANDAS","TABLEAU","TENSORFLOW","GENERTAIVE AI","LLMs"]
    )
career = st.pills (
    " 🎯 DREAM CAREER",
    ["DATA SCIENCE","DATA ANALYST","ML ENGINEER","AI ENGINEER"]
    )
resume = st.file_uploader(
    "UPLOAD YOUR RESUME",
    type = ["pdf"]
    )
#sumit--------------------------------------------------------------------
if st.button("Sumit"):
#validate--------------------------------  
    if name.strip() =="":
        st.error("PLEASE ENTER YOUR NAME ")
        st.stop()
    if email.strip()==(""):
        st.error("PLESE ENTER YOUR EMAIL")
        st.stop()
    if career.strip()==(""):
        st.error("PLEASE ENTER YOUR DREAM CAREER")
        st.stop()
    st.success("DETAILS SUBMITTED SUCCESSFULLY")
#score 
    score = 0
    if "PYTHON" in skills :
        score +=20
    if "SQL" in skills:
        score +=20
    if "MACHINE LEARNING" in skills:
        score += 20
    if "TENSORFLOW" in skills:
        score += 20
    if "GENERTAIVE AI" in skills :
        score +=20
    if "LLMs" in skills:
        score += 15
    if "EXCEL" in skills :
        score += 10
    if "POWERBI" in skills :
        score += 10
    if "TABLEAU" in skills :
        score += 10
    if education :
        score += 10
    if "NUMPY&PANDAS" in skills:
        score += 10
    score = min (score,100)
    
#DETAILS GIVEN-------------#DASH---------------------------------------------------------------------------------------------
    st.subheader("CAREER DASHBOARD")
    col1 , col2 , col3 = st.columns(3)
    with col1 :
        st.metric("READINESS SCORE",f"{score}/100")
    with col2 :
        st.metric("SKILLS SELECTED",len(skills))
    with col3 :
        st.metric("DREAM CAREER ",career)
    st.write(" EXCELLENT! YOUR ARE ON RIGHT TRACK .KEEP BUILDING PROJECTS AND LEARN MORE SKILLS .")
    st.write("LETS WAIT FOR YOUR RECOMMENDATION")
    #GEN AI IMPORT
    prompt=f"""
    you are an AI CAREER MENTOR.
    NAME :{name}
    EDUCATION :{education}
    SKILLS:{skills}
    DREAM CAREER :{career}
    create a personalized learning roadmap.
    include:
    1.skills to learn
    2.projects to build
    3.certification
    4.interview preperation
    5.expected salery for fresher with modern design
    """
    try:
        response=client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
        st.success("✅GEMINI CONNECTED SUCCESSFULLY")
        st.write(response.text)
    except Exception as e:
        st.error(f"Error :{e}")

    

    st.write("ENJOY THE PROCESS SOMETHING BIG IS WAITING FOR YOU")
#FOOTER-----------------------------------------------------------------
st.markdown(".......")
st.caption("< 2026 AI CAREER MENTOR | BUILD WITH PYTHON AND STREAMLIT BY #VIGNESH SARAVANAN R# ")

    
