import streamlit as st
from app.ai.req_to_ai import GeminiReq
from datetime import datetime
import time

model_ai = GeminiReq("gemini-1.0-pro")


class MainWindow:
    def create_gui(self):
        st.set_page_config(
            page_title="AI Assistant Pro",
            page_icon="🤖",
            layout="centered",
            initial_sidebar_state="collapsed"
        )

        st.markdown("""
        <style>
        .stApp {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        }

        .main-title {
            text-align: center;
            color: white;
            padding: 1.5rem;
            margin-bottom: 2rem;
            background: rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(10px);
            border-radius: 15px;
            box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
            border: 1px solid rgba(255, 255, 255, 0.18);
        }

        .chat-container {
            background: rgba(255, 255, 255, 0.95);
            border-radius: 20px;
            padding: 20px;
            box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
            backdrop-filter: blur(4px);
            border: 1px solid rgba(255, 255, 255, 0.18);
            height: 60vh;
            overflow-y: auto;
            margin-bottom: 20px;
        }

        .user-message {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 12px 18px;
            border-radius: 20px 20px 5px 20px;
            margin: 10px 0;
            max-width: 80%;
            float: right;
            clear: both;
            box-shadow: 0 4px 15px 0 rgba(102, 126, 234, 0.25);
            animation: slideInRight 0.3s ease;
        }

        .assistant-message {
            background: white;
            color: #333;
            padding: 12px 18px;
            border-radius: 20px 20px 20px 5px;
            margin: 10px 0;
            max-width: 80%;
            float: left;
            clear: both;
            box-shadow: 0 4px 15px 0 rgba(0, 0, 0, 0.1);
            animation: slideInLeft 0.3s ease;
        }

        .message-time {
            font-size: 0.7rem;
            opacity: 0.7;
            margin-top: 5px;
        }

        .user-time {
            text-align: right;
            color: rgba(255, 255, 255, 0.8);
        }

        .assistant-time {
            color: #999;
        }

        @keyframes slideInRight {
            from {
                transform: translateX(100%);
                opacity: 0;
            }
            to {
                transform: translateX(0);
                opacity: 1;
            }
        }

        @keyframes slideInLeft {
            from {
                transform: translateX(-100%);
                opacity: 0;
            }
            to {
                transform: translateX(0);
                opacity: 1;
            }
        }

        .clear-button {
            background: rgba(255, 255, 255, 0.2);
            color: white;
            border: 1px solid rgba(255, 255, 255, 0.3);
            border-radius: 10px;
            padding: 5px 15px;
            cursor: pointer;
            transition: all 0.3s ease;
        }

        .clear-button:hover {
            background: rgba(255, 255, 255, 0.3);
            transform: scale(1.05);
        }

        .typing-indicator {
            background: white;
            padding: 12px 18px;
            border-radius: 20px 20px 20px 5px;
            margin: 10px 0;
            max-width: 100px;
            float: left;
            clear: both;
            box-shadow: 0 4px 15px 0 rgba(0, 0, 0, 0.1);
        }

        .typing-dot {
            display: inline-block;
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: #999;
            margin: 0 2px;
            animation: typing 1.4s infinite ease-in-out;
        }

        .typing-dot:nth-child(1) { animation-delay: 0s; }
        .typing-dot:nth-child(2) { animation-delay: 0.2s; }
        .typing-dot:nth-child(3) { animation-delay: 0.4s; }

        @keyframes typing {
            0%, 60%, 100% { transform: translateY(0); }
            30% { transform: translateY(-10px); }
        }

        .stChatInput {
            border-radius: 10px;
            border: none;
            box-shadow: 0 4px 15px 0 rgba(0, 0, 0, 0.1);
        }

        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        </style>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="main-title">
            <h1>🤖 AI Assistant Pro</h1>
            <p style="opacity: 0.8;">Gemini AI</p>
        </div>
        """, unsafe_allow_html=True)

        if "messages" not in st.session_state:
            st.session_state.messages = []
            st.session_state.messages.append({
                "role": "assistant",
                "content": "Hello, I am smart assistant.",
                "time": datetime.now().strftime("%H:%M")
            })

        col1, col2, col3 = st.columns([6, 1, 1])
        with col2:
            if st.button("🗑️", help="Clear history"):
                st.session_state.messages = [{
                    "role": "assistant",
                    "content": "Hello, I am smart assistant.",
                    "time": datetime.now().strftime("%H:%M")
                }]
                st.rerun()

        with col3:
            if st.button("⚙️", help="Settings"):
                st.session_state.show_settings = not st.session_state.get("show_settings", False)

        chat_html = '<div class="chat-container">'

        for msg in st.session_state.messages:
            if msg["role"] == "user":
                chat_html += f"""
                <div class="user-message">
                    {msg["content"]}
                    <div class="message-time user-time">{msg.get('time', datetime.now().strftime("%H:%M"))}</div>
                </div>
                """
            else:
                chat_html += f"""
                <div class="assistant-message">
                    {msg["content"]}
                    <div class="message-time assistant-time">{msg.get('time', datetime.now().strftime("%H:%M"))}</div>
                </div>
                """

        chat_html += '</div>'
        st.markdown(chat_html, unsafe_allow_html=True)

        prompt = st.chat_input("Write message...")

        if prompt and prompt.strip():
            current_time = datetime.now().strftime("%H:%M")
            st.session_state.messages.append({
                "role": "user",
                "content": prompt,
                "time": current_time
            })

            with st.spinner("Thinking..."):
                time.sleep(1)
                response = model_ai.get_response(prompt)

            st.session_state.messages.append({
                "role": "assistant",
                "content": response,
                "time": datetime.now().strftime("%H:%M")
            })

            st.rerun()

        st.markdown("""
        <div style="text-align: center; color: rgba(255,255,255,0.6); font-size: 0.8rem; margin-top: 20px;">
            Powered by Gemini AI
        </div>
        """, unsafe_allow_html=True)