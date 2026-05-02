import streamlit as st
import google.generativeai as genai

# --- Setup Webpage Style ---
st.set_page_config(page_title="My AI Bot", page_icon="🤖")

# --- CUSTOM CSS INJECTION ---
st.markdown("""
<style>
    /* Change the main background color */
    .stApp {
        background-color: #0e1117;
    }
    
    /* Style the main title */
    h1 {
        color: #00ff99;
        font-family: 'Courier New', Courier, monospace;
        text-align: center;
    }
    
    /* Make the chat input box look sleeker */
    .stChatInput {
        border-radius: 20px !important;
        border: 2px solid #00ff99 !important;
    }
</style>
""", unsafe_allow_html=True)

st.title("ISH AI")

# --- Setup Google AI ---
# REPLACE WITH YOUR REAL SECURE API KEY
GOOGLE_API_KEY = st.secrets["AIzaSyA5XXVnB8AKnR_mOO_OhMwmIZqCzIFSQNg"]
genai.configure(api_key=GOOGLE_API_KEY)

# Store the AI chat session in Streamlit's memory so it remembers the conversation
if "chat_session" not in st.session_state:
    model = genai.GenerativeModel('gemini-2.5-flash')
    st.session_state.chat_session = model.start_chat(history=[])

# Store the messages to display them on the screen
if "history" not in st.session_state:
    st.session_state.history = []

# --- Display the Chat Interface ---
# 1. Draw all past messages on the screen
for msg in st.session_state.history:
    with st.chat_message(msg["role"]):
        st.markdown(msg["text"])

# 2. Input box for new messages at the bottom of the screen
user_input = st.chat_input("Say something to the AI...")

if user_input:
    # Draw the user's message immediately
    with st.chat_message("user"):
        st.markdown(user_input)
    
    # Save user message to history
    st.session_state.history.append({"role": "user", "text": user_input})

    # Send it to Google's AI and wait for response
    response = st.session_state.chat_session.send_message(user_input)

    # Draw the AI's response
    with st.chat_message("assistant"):
        st.markdown(response.text)
        
    # Save AI response to history
    st.session_state.history.append({"role": "assistant", "text": response.text})
