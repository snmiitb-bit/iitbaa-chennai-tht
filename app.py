import os
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="IITBAA Chennai - Temple Heritage Trail",
    page_icon="🛕",
    layout="wide",
)

# ---------------------------------------------------------
# DATA PERSISTENCE HELPER (Simple CSV backend)
# ---------------------------------------------------------
GUESTBOOK_FILE = "guestbook.csv"


def load_guestbook():
  if os.path.exists(GUESTBOOK_FILE):
    return pd.read_csv(GUESTBOOK_FILE)
  else:
    return pd.DataFrame(columns=["Name", "Batch/Dept", "Smile", "Comment", "Date"])


def save_guestbook(name, batch, smile, comment):
  df = load_guestbook()
  new_entry = pd.DataFrame([{
      "Name": name,
      "Batch/Dept": batch,
      "Smile": smile,
      "Comment": comment,
      "Date": pd.Timestamp.now().strftime("%Y-%m-%d %H:%M"),
  }])
  df = pd.concat([new_entry, df], ignore_index=True)
  df.to_csv(GUESTBOOK_FILE, index=False)


# ---------------------------------------------------------
# LOGOS DISPLAY SECTION (Centered)
# ---------------------------------------------------------
col_left, col_logo1, col_logo2, col_right = st.columns([1, 2, 2, 1])

with col_logo1:
  try:
    st.image("iitbaa_logo.png", width=180)
  except FileNotFoundError:
    st.write("IITBAA Logo missing")

with col_logo2:
  try:
    st.image("sj_logo.png", width=180)
  except FileNotFoundError:
    st.write("25 Years Logo missing")

st.markdown("<hr style='margin: 10px 0;'>", unsafe_allow_html=True)

# Title & Intro
st.title("🛕 IITBAA Chennai Chapter: Temple Heritage Trail")
st.markdown(
    "Discover ancient to modern temples across Tamil Nadu through the eyes"
    " and travels of fellow alumni."
)

# Tabs for Navigation (Added Guestbook Tab)
tab1, tab2, tab3 = st.tabs(
    ["🗺️ Explore Trail", "✍️ Submit a Visit", "💬 Visitors Guestbook"]
)

# ---------------------------------------------------------
# TAB 1: EXPLORE VISITS
# ---------------------------------------------------------
with tab1:
  st.subheader("Alumni Heritage Directory")

  data = pd.DataFrame({
      "Temple Name": [
          "Brihadeeswarar Temple",
          "Shore Temple",
          "Meenakshi Amman Temple",
      ],
      "Location": ["Thanjavur", "Mahabalipuram", "Madurai"],
      "Era": ["Chola (Grand Structural)", "Pallava (Rock-Cut)", "Nayak Era"],
      "Visited By": [
          "Anand R. (Batch '05)",
          "Priya S. (Batch '12)",
          "Karthik M. (Batch '98)",
      ],
      "lat": [10.7828, 12.6167, 9.9195],
      "lon": [79.1318, 80.1917, 78.1194],
  })

  selected_era = st.selectbox(
      "Filter by Architectural Era", ["All"] + list(data["Era"].unique())
  )
  if selected_era != "All":
    data = data[data["Era"] == selected_era]

  st.markdown("### Temple Map")
  st.map(data[["lat", "lon"]])

  st.markdown("### Recent Logged Visits")
  for index, row in data.iterrows():
    with st.container():
      cols = st.columns([3, 1])
      with cols[0]:
        st.markdown(f"### {row['Temple Name']} ({row['Location']})")
        st.markdown(f"**Era:** {row['Era']}")
        st.markdown(f"_Contributed by:_ {row['Visited By']}")
      with cols[1]:
        if st.button("View Details", key=f"btn_{index}"):
          st.info(
              "Here you can display photos, personal anecdotes, and travel"
              " tips!"
          )
      st.divider()

# ---------------------------------------------------------
# TAB 2: SUBMISSION FORM
# ---------------------------------------------------------
with tab2:
  st.subheader("Log Your Temple Visit")
  st.markdown("Help build the alumni repository by sharing your recent trip.")

  with st.form("temple_form", clear_on_submit=True):
    col1, col2 = st.columns(2)
    with col1:
      alum_name = st.text_input("Your Name & Batch/Dept")
      temple_name = st.text_input("Temple Name")
      location = st.text_input("District / Town")
    with col2:
      era = st.selectbox(
          "Architectural Era",
          [
              "Pallava (Rock-Cut/Monolithic)",
              "Chola (Structural/Grand)",
              "Pandya / Nayak",
              "Modern / Memorial",
          ],
      )
      lat = st.number_input("Latitude (approx.)", value=11.1271)
      lon = st.number_input("Longitude (approx.)", value=78.6569)

    story = st.text_area(
        "Your Experience / Architectural Note / Tips for Travelers"
    )
    uploaded_photo = st.file_uploader(
        "Upload a photo (Temple or Selfie)", type=["jpg", "png", "jpeg"]
    )

    submitted = st.form_submit_button("Submit to Chapter Trail")

    if submitted:
      if alum_name and temple_name:
        st.success(
            "Thank you! Your temple submission has been added to the alumni"
            " trail."
        )
      else:
        st.warning("Please fill in at least your name and the temple name.")

# ---------------------------------------------------------
# TAB 3: VISITORS GUESTBOOK (Smiles & Comments)
# ---------------------------------------------------------
with tab3:
  st.subheader("Visitors' Wall & Guestbook")
  st.markdown(
      "Left a smile or shared your thoughts about the IITBAA Temple Heritage"
      " initiative!"
  )

  # Guestbook Submission Form
  with st.form("guestbook_form", clear_on_submit=True):
    gb_name = st.text_input("Your Name")
    gb_batch = st.text_input("Batch / Department / Connection")
    gb_smile = st.select_slider(
        "Leave a Smile / Reaction",
        options=["😊 Good", "😃 Great", "🌟 Awesome", "❤️ Loved It!", "🛕 Inspiring"],
    )
    gb_comment = st.text_area("Your Comments / Message to the Chapter")

    gb_submitted = st.form_submit_button("Post to Guestbook")

    if gb_submitted:
      if gb_name and gb_comment:
        save_guestbook(gb_name, gb_batch, gb_smile, gb_comment)
        st.success(
            "Thank you for sharing your smile and note with the community!"
        )
        st.rerun()
      else:
        st.warning("Please provide your name and a comment.")

  st.divider()
  st.markdown("### Recent Visitor Notes")

  # Display Guestbook Entries
  gb_data = load_guestbook()
  if gb_data.empty:
    st.info(
        "No guestbook comments yet. Be the first alum to leave a message and a"
        " smile!"
    )
  else:
    for _, row in gb_data.iterrows():
      with st.container():
        st.markdown(
            f"**{row['Name']}** ({row['Batch/Dept']}) — *{row['Smile']}*"
        )
        st.markdown(f"> {row['Comment']}")
        st.caption(f"Posted on: {row['Date']}")
        st.write("---")