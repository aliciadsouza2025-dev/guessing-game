import streamlit as st
import random
import time

st.title("🐹 Whack-a-Mole (Simple Version)")

# Initialize session state
if "mole_position" not in st.session_state:
    st.session_state.mole_position = None
if "score" not in st.session_state:
    st.session_state.score = 0

cols = 3  # 3x3 grid
total_cells = cols * cols

# Start/reset game
if st.button("Start Game"):
    st.session_state.score = 0
    st.session_state.mole_position = random.randint(0, total_cells - 1)

st.write(f"**Score:** {st.session_state.score}")

# Create grid of buttons
for i in range(cols):
    row = st.columns(cols)
    for j in range(cols):
        idx = i * cols + j
        label = "🐹" if idx == st.session_state.mole_position else " "
        
        if row[j].button(label, key=f"btn{idx}"):
            # If user clicked mole → score +1
            if idx == st.session_state.mole_position:
                st.session_state.score += 1
                # Move mole to new position
                st.session_state.mole_position = random.randint(0, total_cells - 1)
            else:
                st.warning("Miss!")

st.write("Click the mole as fast as you can!")
