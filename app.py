import streamlit as st
import requests

TEXT_API_URL = "http://127.0.0.1:8000/chat"
IMAGE_API_URL = "http://127.0.0.1:8000/chat/image"

st.set_page_config(page_title="Multimodal Chatbot", layout="centered")

st.title("🤖 Multimodal Chatbot")
st.caption("Text powered by Gemini")

# ----------------------------
# Chat history
# ----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ----------------------------
# Image upload
# ----------------------------
uploaded_image = st.file_uploader(
    "Upload an image (optional)",
    type=["jpg", "jpeg", "png"]
)

# ----------------------------
# Display chat history
# ----------------------------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ----------------------------
# User input
# ----------------------------
user_input = st.chat_input("Ask something...")

if user_input:
    # Show user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )
    with st.chat_message("user"):
        st.markdown(user_input)

    # ----------------------------
    # Assistant response
    # ----------------------------
    with st.chat_message("assistant"):
        try:
            # TEMPORARY IMAGE DISABLE (API QUOTA SAFETY)
            if uploaded_image:
                reply = "⚠️ Image analysis is temporarily disabled due to API quota limits."

            else:
                # TEXT-ONLY CHAT
                response = requests.post(
                    TEXT_API_URL,
                    json={"message": user_input},
                    timeout=60
                )

                if response.status_code == 200:
                    data = response.json()
                    reply = data.get("answer", "⚠️ No answer returned")
                else:
                    reply = f"❌ Backend error: {response.text}"

        except Exception as e:
            reply = f"❌ Request failed: {e}"

        st.markdown(reply)

    # Save assistant reply
    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )
