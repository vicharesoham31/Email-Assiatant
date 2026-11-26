# Import the required libraries
from google import genai
import streamlit as st


# Connect Python with Gemini
client = genai.Client()


# Take email input from the user
email_text = st.text_area("\nEnter your email:\n")


if st.button("Improve Email"):
    # Create a prompt for Gemini
    prompt = f"""
    Improve the following email.

    Instructions:
    - Correct grammar and spelling.
    - Improve sentence structure.
    - Make the email clear and professional.
    - Keep the original meaning.
    - Return only the improved email.


    Email:
    {email_text}
    """

    # Send the prompt to Gemini
    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )

    # Display the improved email
    st.subheader("\nImproved Email:\n")
    st.write(response.text)

