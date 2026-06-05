import streamlit as st

st.title("Bunny Counter")

# Wrong approach:
# The variable is reset to 0 every time Streamlit reruns the script.
# Because of that, the counter gets stuck at 0 or 1.
#
# count = 0
# if st.button("Click me"):
#     count += 1
# st.write(count)

if "counter" not in st.session_state:
    st.session_state.counter = 0

if "bunnies" not in st.session_state:
    st.session_state.bunnies = []

if st.button("Add Bunny"):
    st.session_state.counter += 1
    st.session_state.bunnies.append("bunny.png")

if st.button("Reset"):
    st.session_state.counter = 0
    st.session_state.bunnies = []

st.write(f"Bunny count: {st.session_state.counter}")

cols_per_row = 5

for row_start in range(0, len(st.session_state.bunnies), cols_per_row):
    cols = st.columns(cols_per_row)
    
    for column_place in range(cols_per_row):
        bunny_number = row_start + column_place
	
        if bunny_number < len(st.session_state.bunnies):
            with cols[column_place]:
                st.image(st.session_state.bunnies[bunny_number])
