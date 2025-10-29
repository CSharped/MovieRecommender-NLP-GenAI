import streamlit as st
import pandas as pd
import requests


# build a simple UI for searching movies by description
st.title("Movie Recommender System")
description = st.text_area("Enter a movie description to get recommendations:")
if st.button("Get Recommendations"):
    if description:
        try:
            response = requests.post(
                "http://localhost:5000/recommend",
                json={"description": description},
                timeout=100,
            )
        except Exception as e:
            st.error(f"Request error: {e}")
        else:
            if response.status_code == 200:
                data = response.json()

                # normalize the response into a list of recommendations
                if isinstance(data, dict):
                    # common wrappers
                    if "recommendations" in data and isinstance(data["recommendations"], list):
                        recommendations = data["recommendations"]
                    elif "results" in data and isinstance(data["results"], list):
                        recommendations = data["results"]
                    else:
                        # single object -> wrap
                        recommendations = [data]
                elif isinstance(data, list):
                    recommendations = data
                else:
                    recommendations = [data]

                if not recommendations:
                    st.info("No recommendations returned.")
                else:
                    # create a DataFrame and display a subset of useful columns if present
                    df = pd.DataFrame(recommendations)
                    # normalize column names: remove accidental whitespace
                    df.columns = df.columns.str.strip()
                    # show available columns to help debugging why some expected columns
                    
                    preferred_cols = [
                        "title",
                        "summary",
                        "score",
                        "crew",                       
                        "genre",                        
                        "orig_lang",
                        
                        
                        
                    ]
                    cols = [c for c in preferred_cols if c in df.columns]

                    st.write("Recommendations:")
                    # if none of the preferred columns exist, show full dataframe so user can inspect
                    if cols:
                        st.dataframe(df[cols],hide_index=True, use_container_width=True)
                    else:
                        st.info("None of the preferred columns were found in the response — showing all columns below.")
                        st.dataframe(df)

                    # if some preferred columns are missing, list them (helpful for debugging)
                    missing = [c for c in preferred_cols if c not in df.columns]
                    if missing:
                        st.warning(f"Some expected columns are missing from the response: {missing}")

                 

            else:
                st.error(f"Error: {response.status_code} - {response.text}")
    else:
        st.warning("Please enter a movie description.")

