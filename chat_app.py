
import streamlit as st


# Generate simulated assistant responses
def generate_response(message):

    message = message.lower()

    if "hello" in message or "hi" in message:
        return "Hello! Welcome to the AI Chat Application. How can I help you?"

    elif "artificial intelligence" in message or "what is ai" in message:
        return (
            "Artificial Intelligence (AI) is a technology "
            "that enables computers to perform tasks that "
            "normally require human intelligence."
        )

    elif "python" in message:
        return (
            "Python is a popular programming language "
            "used in AI, machine learning, web development "
            "and data analysis."
        )

    elif "how are you" in message:
        return "I'm doing great! Thank you for asking."

    elif "bye" in message:
        return "Goodbye! Thank you for chatting with me."

    else:
        return (
            "Thank you for your message! "
            "I'm a simulated assistant and I'm still learning."
        )


# Page configuration
st.set_page_config(
    page_title="AI Chat Application",
    page_icon="🤖",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}

.title {
    text-align: center;
    color: #2563eb;
    font-size: 36px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    color: #64748b;
    font-size: 16px;
}

.stButton button {
    background-color: #2563eb;
    color: white;
    border-radius: 8px;
    border: none;
}

</style>
""", unsafe_allow_html=True)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Application heading
st.markdown(
    '<div class="title">🤖 AI Chat Application</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your Simple AI Conversation Assistant</div>',
    unsafe_allow_html=True
)

st.divider()

# Sidebar
st.sidebar.title("⚙️ Settings")
st.sidebar.info("InternCircle Module 03")

if st.sidebar.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

st.sidebar.caption("Python + Streamlit")

# Display conversation
st.subheader("💬 Conversation")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])


# User input
user_message = st.chat_input("Type your message here...")

if user_message:

    # Validate empty messages
    if not user_message.strip():
        st.warning("Please enter a valid message.")

    # Validate message length
    elif len(user_message) > 200:
        st.error("Message is too long. Maximum 200 characters allowed.")

    else:
        try:
            # Save user message
            st.session_state.messages.append({
                "role": "user",
                "content": user_message
            })

            # Simulated assistant response
            assistant_response = generate_response(user_message)

            # Save assistant response
            st.session_state.messages.append({
                "role": "assistant",
                "content": assistant_response
            })

            st.rerun()

        except Exception as error:
            st.error(f"An unexpected error occurred: {error}")


st.divider()

st.caption("Developed for InternCircle | Module 03")
