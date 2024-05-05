import streamlit as st
import csv

def show_feedback_form():
    st.title("SRIDOC Feedback Form")

    st.write("We value your feedback! Please take a moment to share your thoughts with us.")

    # Feedback form fields
    feedback = st.text_area("Your Feedback", placeholder="Enter your feedback here...")

    rating = st.selectbox("Rate your experience", options=[1, 2, 3, 4, 5])

    name = st.text_input("Your Name", placeholder="Enter your name")

    email = st.text_input("Your Email", placeholder="Enter your email address")

    # Submit button
    if st.button("Submit Feedback"):
        submit_feedback(feedback, rating, name, email)

def submit_feedback(feedback, rating, name, email):
    # Create a new row with feedback data
    row = [feedback, rating, name, email]
    
    # Get the file path for 'feedbacks.csv'
    file_path = 'feedbacks.csv'
    
    # Open the file in append mode (create a new file if it doesn't exist)
    with open(file_path, 'a', newline='') as csvfile:
        writer = csv.writer(csvfile)
        
        # If the file is new (no header row), write the header row
        if csvfile.tell() == 0:
            writer.writerow(['Feedback', 'Rating', 'Name', 'Email'])
        
        # Write the new feedback row
        writer.writerow(row)
    st.success("Thank you for your feedback!")

if __name__ == "__main__":
    show_feedback_form()
