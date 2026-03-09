import streamlit as st



def main():
    st.title("Swapping between Tournament and Farming setups")
    st.write("Check each item as you reconfigure each part of your tower")

    # Creating a dictionary to store the state of each checkbox
    items = [
        "Bot preset",
        "Card preset",
        "Damage Slider",
        "Guardians",
        "Lab ranges",
        "Modules",
        "Workshop Respec"
    ]
    # Store the checkbox states
    selections = []
    
    st.subheader("Settings Toggle")
    for item in items:
        # Append the True/False value of each checkbox to our list
        status = st.checkbox(item)
        selections.append(status)

    st.divider()

    # Check if all items in the list are True
    if all(selections):
        st.balloons() # Optional: Adds a little celebration effect
        st.success("✨ Swap complete")
    else:
        # Optional: Show a progress bar based on how many are checked
        progress = sum(selections) / len(items)
        st.progress(progress, text="Checking all items...")

if __name__ == "__main__":
    main()