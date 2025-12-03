import streamlit as st
import random

st.title("🎯 Number Guessing Game")

# Initialize the random number and attempts
if "secret" not in st.session_state:
    st.session_state.secret = random.randint(1, 100)
if "attempts" not in st.session_state:
    st.session_state.attempts = 0

st.write("I'm thinking of a number between **1 and 100**. Can you guess it?")

guess = st.number_input("Enter your guess:", min_value=1, max_value=100, step=1)

if st.button("Guess"):
    st.session_state.attempts += 1

    if guess < st.session_state.secret:
        st.warning("Too low! Try a higher number.")
    elif guess > st.session_state.secret:
        st.warning("Too high! Try a lower number.")
    else:
        st.success(f"🎉 Correct! The number was {st.session_state.secret}.")
        st.success(f"You guessed it in {st.session_state.attempts} attempts!")

        if st.button("Play Again"):
            st.session_state.secret = random.randint(1, 100)
            st.session_state.attempts = 0
            st.experimental_rerun()
