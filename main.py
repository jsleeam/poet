

#from langchain_openai import OpenAI
# llm = OpenAI ( 
#     model="gpt-4o-mini",
#     temperature=0
# )
# result = llm.invoke("내가 좋아하는 동물은")
# print(result)

#from dotenv import load_dotenv
#load_dotenv()
#from langchain_openai import ChatOpenAI
#수정
from langchain.chat_models import init_chat_model
import streamlit as st

# chat_model = ChatOpenAI (
#      model="gpt-4o-mini",
#      temperature=0
#  )

chat_model = init_chat_model("gpt-4o-mini", model_provider="openai")


#content = "나비"

#result = chat_model.invoke(content + "에 대한 시를 써줘")
#print(result.content)



# st.title('_Streamlit_ is :blue[cool] :sunglasses:')

st.title('인공지능 시인')

content = st.text_input('시의 주제를 제시해주세요')

if st.button("시 작성 요청하기"):
    with st.spinner("시 작성 중 ..."):
        result = chat_model.invoke(content + "에 대한 시를 써줘")
        st.write(result.content)


# result = chat_model.invoke(content + "에 대한 시를 써줘")
# st.write("시의 주제는", title)
# print(result)