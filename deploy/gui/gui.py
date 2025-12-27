import streamlit as st
from models_load import predict_text


page_bg_img = '''
<style>
body {
background-image: url("https://images.unsplash.com/photo-1542281286-9e0a16bb7366");
background-size: cover;
}
</style>
'''



# Set the title of the web page
st.title("Arabic Checker")
st.markdown(page_bg_img, unsafe_allow_html=True)
with st.sidebar: 
    st.image(r'deploy\models_weights\7fbae8fd0e53bdb0136b0664a6059964.png')
    st.title('Arabic text Check')
    st.info('This application is originally developed from the Rnn learning model.')

# Add a text input field
text_input = st.text_input("Enter Arabic text:", "")
# Function to check if the input contains Arabic characters
def is_arabic(text):
    arabic_letters = set("ابتثجحخدذرزسشصضطظعغفقكلمنهوي")
    return any(char in arabic_letters for char in text)

# Check if the button is clicked
if st.button("Check"):
    if is_arabic(text_input):
    
        st.write(predict_text(text_input))
    else:
        st.write("The input does not contain Arabic characters.")
