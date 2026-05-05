import streamlit as st
import requests
from bs4 import BeautifulSoup
from groq import Groq
import os

# --- INITIALIZATION ---
# Add your Groq API key here (Starts with 'gsk_')
client = Groq(api_key="REMOVED_FOR_SECURITY")

st.set_page_config(page_title="Rufus Twin", page_icon="🛒", layout="centered")

# --- HELPER FUNCTIONS ---
def scrape_amazon_product(url):
    """Scrapes basic product details from an Amazon URL."""
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'Accept-Language': 'en-US, en;q=0.5'
    }
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Extract Title
        title_element = soup.find(id='productTitle')
        title = title_element.get_text(strip=True) if title_element else "Unknown Product"
        
        # Extract Bullet Points
        feature_bullets = soup.find(id='feature-bullets')
        bullets = []
        if feature_bullets:
            for li in feature_bullets.find_all('li'):
                text = li.get_text(strip=True)
                if text:
                    bullets.append(text)
        
        product_context = f"Product Title: {title}\n\nFeatures:\n" + "\n".join(bullets)
        return product_context
        
    except Exception as e:
        return f"Error scraping product: {str(e)}"

# --- UI & STATE MANAGEMENT ---
st.title("🛒 Rufus Twin: AI Shopping Assistant")
st.markdown("Paste an Amazon URL below to ask questions about the product!")

if "messages" not in st.session_state:
    st.session_state.messages = []
if "product_context" not in st.session_state:
    st.session_state.product_context = ""

with st.form("url_form"):
    product_url = st.text_input("Amazon Product URL:")
    submitted = st.form_submit_button("Analyze Product")
    
    if submitted and product_url:
        with st.spinner("Analyzing listing..."):
            context = scrape_amazon_product(product_url)
            st.session_state.product_context = context
            st.session_state.messages = [] 
            st.success("Product analyzed! Ask me anything about it.")

if st.session_state.product_context:
    with st.expander("View Scraped Context"):
        st.write(st.session_state.product_context)

# --- CHAT INTERFACE ---
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("E.g., Is this good for seniors?"):
    if not st.session_state.product_context:
        st.warning("Please analyze a product URL first!")
    else:
        st.chat_message("user").markdown(prompt)
        st.session_state.messages.append({"role": "user", "content": prompt})

        system_prompt = f"""You are Rufus, an expert, helpful Amazon shopping assistant. 
        Use the following product details to answer the user's question accurately. 
        If the answer isn't in the details, use your general knowledge but clarify it's not explicitly stated on the listing.
        
        PRODUCT DETAILS:
        {st.session_state.product_context}
        """

        api_messages = [{"role": "system", "content": system_prompt}]
        api_messages.extend([{"role": m["role"], "content": m["content"]} for m in st.session_state.messages])

        with st.chat_message("assistant"):
            message_placeholder = st.empty()
            with st.spinner("Thinking (at lightning speed)..."):
                # Swapped to Groq's Llama 3 model
                response = client.chat.completions.create(
                    model="llama-3.1-8b-instant",
                    messages=api_messages,
                )
                full_response = response.choices[0].message.content
                message_placeholder.markdown(full_response)
        
        st.session_state.messages.append({"role": "assistant", "content": full_response})