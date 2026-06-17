import json
import os

import streamlit as st

from analyzer import analyze_feedback

from executive_summary import generate_summary


st.title(
    "AI Customer Experience Intelligence Engine"
)

feedback = st.text_area(
    "Paste Customer Feedback"
)


if st.button("Analyze Feedback"):

    if feedback:

        result = analyze_feedback(
            feedback
        )

        st.json(result)

        filename = "feedback_history.json"

        if os.path.exists(filename):

            with open(
                filename,
                "r",
                encoding="utf-8"
            ) as file:

                history = json.load(file)

        else:

            history = []

        history.append(result)

        with open(
            filename,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                history,
                file,
                indent=4
            )

        st.success(
            "Analysis Saved"
        )


if st.button(
    "Generate Executive Summary"
):

    summary = generate_summary()

    st.markdown(summary)