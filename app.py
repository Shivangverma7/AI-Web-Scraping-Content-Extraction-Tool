import streamlit as st
import os
from langchain_community.document_loaders import SeleniumURLLoader, WebBaseLoader, UnstructuredURLLoader


#USER AGENTS

USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:128.0) Gecko/20100101 Firefox/128.0",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.6478.182 Safari/537.36",
    "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1",
    "Mozilla/5.0 (Linux; Android 14; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36"
]


#Streamlit UI

#sidebar
st.sidebar.title("Select Scraper")
scraper_choice =st.sidebar.selectbox("Choose Scraper",("Unstructured Loader","Selenium Loader","WebBase Loader"))
u_agent = st.sidebar.selectbox("Choose Agent",USER_AGENTS)

#Set environment USER_AGENT to avoid terminal warning
os.environ["USER_AGENT"] = u_agent

#main window
st.set_page_config(page_title = "AI Web Scraper", layout ='wide')
st.title("AI Web Scraper")
url =st.text_input("Enter a Website URL:")

if st.button("Scrape Site"):
    with st.spinner("Scraping the website..wait few secs"):
        if not url:
            st.error("Please enter a valid URL")
        else:
            try:
                docs =[]

                if scraper_choice == "Unstructured Loader":
                    loader = UnstructuredURLLoader(urls =[url], headers={"User-Agent": u_agent})
                    docs = loader.load()
                
                elif scraper_choice == "Selenium Loader":
                    loader = SeleniumURLLoader(urls =[url],headless=False, browser='chrome')
                    docs = loader.load()
                
                elif scraper_choice == "WebBase Loader":
                    loader = WebBaseLoader(url,header_template = {"User-Agent": u_agent})
                    docs = loader.load()

                #showing Output
                if docs:
                    full_text ="\n\n".join([doc.page_content for doc in docs])

                    #Snippet Preview
                    st.subheader(" Snippet Preview:")
                    st.write(full_text[:1000]+ ("..." if len(full_text) > 1000 else ""))

                    #view All + Copy
                    st.subheader("All Content:")
                    with st.expander("Click to view full text"):
                        st.text_area("Scraped Text", full_text, height=400)
                        st.download_button(" Copy/Download the Text", full_text, file_name="scraped_content.txt")

                else:
                    st.warning("⚠️ No content extracted. please try another scraper or user-agent.")
            
            except Exception as e:
                st.error(f" X Error: {str(e)}")

