import streamlit as st
import re
import pandas as pd

def educational_hub():
    st.title("Educational Hub (Expanded Awareness)")

    st.header("Homograph Attack Section")
    st.write("Explain how hackers use 'look-alike' characters. Show bankofamerica.com vs. bаnkofamerica.com.")
    if st.button("Reveal Punycode"):
        st.write("The second one is actually xn--bnkofamerica-64g.com.")

    st.header("Character Deception Section")
    st.write("Show how I (Capital I) and l (Lowercase L) are swapped (e.g., G00gle.com using zeros or PayPaI.com using a capital I).")

    st.header("The 'Subdomain Trick' Section")
    st.write("Explain how hdfc.security-login.com is NOT hdfc.com. Explain that the real domain is always the part right before the .com.")

def url_security_scanner():
    st.title("URL Security Scanner (Hardcoded Backend)")

    url = st.text_input("Enter a URL to check:")

    if url:
        warnings = []
        rules_failed = []

        # Rule 1: Missing HTTPS
        if 'https' not in url:
            warnings.append("⚠️ INSECURE CONNECTION: This site does not use encryption (SSL). Real banks always use HTTPS.")
            rules_failed.append("Missing HTTPS")

        # Rule 2: IP Address detected
        # e.g., 122.11.1.1
        if re.search(r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b', url):
            warnings.append("⚠️ IP ADDRESS DETECTED: Banks use registered names (like https://www.google.com/url?sa=E&source=gmail&q=hdfc.com), not raw numbers. This is a huge red flag.")
            rules_failed.append("IP Address detected")

        # Rule 3: The @ Symbol
        if '@' in url:
            warnings.append("⚠️ REDIRECTION TRAP: The @ symbol is used to hide the real destination. Your browser might be ignoring the first half of this link.")
            rules_failed.append("The @ Symbol")

        # Rule 4: URL Shorteners
        shorteners = ['bit.ly', 'tinyurl', 't.co', 'rb.gy']
        if any(shortener in url for shortener in shorteners):
            warnings.append("⚠️ HIDDEN LINK: This URL uses a shortener to hide where it is really going. Banks never hide their links.")
            rules_failed.append("URL Shorteners")

        # Rule 5: Keyword Phishing
        keywords = ['verify', 'kyc', 'bonus', 'points', 'blocked', 'suspended']
        if any(keyword in url.lower() for keyword in keywords):
            warnings.append("⚠️ URGENCY TRIGGER: This link uses high-pressure words commonly used to panic victims into clicking.")
            rules_failed.append("Keyword Phishing")

        # Rule 6: Excessive Subdomains
        if url.count('.') > 3:
            warnings.append("⚠️ COMPLEX SUBDOMAIN: Multiple layers of subdomains are often used to mimic a real brand name (e.g., https://www.google.com/search?q=bank.com.secure.login).")
            rules_failed.append("Excessive Subdomains")

        # Rule 7: Extreme Length
        if len(url) > 75:
            warnings.append("⚠️ SUSPICIOUS LENGTH: Most legitimate banking URLs are short and direct. Extra-long URLs often hide malicious code.")
            rules_failed.append("Extreme Length")

        # Final Output Logic
        num_flags = len(warnings)

        if num_flags <= 1:
            st.success("Low Risk")
        elif num_flags <= 3:
            st.warning("Caution")
        else:
            st.error("High Danger: Potential Phishing")

        if warnings:
            df = pd.DataFrame({
                "Rule": rules_failed,
                "Warning Message": warnings
            })
            st.table(df)

def main():
    st.sidebar.title("Navigation")
    page = st.sidebar.radio("Go to", ['Educational Hub', 'URL Security Scanner'])

    if page == 'Educational Hub':
        educational_hub()
    else:
        url_security_scanner()

if __name__ == "__main__":
    main()
