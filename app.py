import streamlit as st

st.title("Arithmetic Sequence Generator")

st.write("""
This app lists the numbers of an arithmetic sequence based on your inputs:
- **First term**: The first number in the sequence.
- **Common difference**: The number added to each term to get the next.
- **Number of terms**: How many numbers to show.
""")

first_term = st.number_input("First Term (a₁)", value=1)
common_diff = st.number_input("Common Difference (d)", value=1)
num_terms = st.number_input("Number of Terms (n)", min_value=1, value=5, step=1)

if st.button("Generate Sequence"):
    sequence = [first_term + i * common_diff for i in range(int(num_terms))]
    st.write("**Arithmetic Sequence:**")
    st.write(sequence)