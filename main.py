import streamlit as st
import pandas as pd

# PAGE
st.set_page_config(
    page_title="IMDb Dashboard",
    page_icon="🎬",
    layout="wide"
)

# LOAD CSV
df = pd.read_csv("output/imdb_movies.csv")

# SIDEBAR
st.sidebar.title("🔍 Filters")

search = st.sidebar.text_input(
    "Search Movie"
)

year = st.sidebar.text_input(
    "Search Year"
)

rank = st.sidebar.text_input(
    "Search Rank"
)

# FILTERS
if search:
    df = df[
        df["Title"].str.contains(
            search,
            case=False
        )
    ]

if year:
    df = df[
        df["Year"].astype(str).str.contains(
            year
        )
    ]

if rank:
    try:
        df = df.iloc[[int(rank)-1]]
    except:
        st.sidebar.error("Invalid Rank")

# CSS
st.markdown("""
<style>

.stApp{
background:linear-gradient(
to right,#0f2027,#203a43,#2c5364);
color:white;
}

.card{
background:rgba(255,255,255,0.08);
padding:20px;
border-radius:20px;
margin-bottom:20px;
transition:0.3s;
}

.card:hover{
transform:scale(1.02);
box-shadow:0px 0px 20px #f5c518;
}

.rank{
font-size:40px;
font-weight:bold;
color:#f5c518;
}

.title{
font-size:28px;
font-weight:bold;
color:white;
}

.rating{
font-size:20px;
color:#00ff99;
font-weight:bold;
}

</style>
""", unsafe_allow_html=True)

# TITLE
st.title("🎬 IMDb Premium Dashboard")

st.write("Top Rated Movies")

# METRICS
c1, c2, c3 = st.columns(3)

c1.metric("Movies", len(df))
c2.metric("Top Rating", df["IMDb Rating"].max())
c3.metric("Status", "Online")

st.divider()

# MOVIES
for _, row in df.iterrows():

    with st.expander(
        f"#{row.name + 1} 🎬 {row['Title']}"
    ):

        st.markdown(f"""
        <div class="card">

        <div class="rank">
        #{row.name + 1}
        </div>

        <div class="title">
        {row['Title']}
        </div>

        <br>

        <div class="rating">
        ⭐ IMDb Rating:
        {row['IMDb Rating']}
        </div>

        <br>

        📅 Release Year:
        {row['Year']}

        </div>
        """, unsafe_allow_html=True)

# FOOTER
st.divider()

st.caption(
    "Made with ❤️ using Streamlit"
)