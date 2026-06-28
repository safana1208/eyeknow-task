import json
import os
import streamlit as st


PREDICTIONS_FILE = "predictions.json"
RESULTS_FILE = "results.json"


def load_predictions():
    with open(PREDICTIONS_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def load_results():
    if not os.path.exists(RESULTS_FILE):
        return []

    with open(RESULTS_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_results(results):
    with open(RESULTS_FILE, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=2)


def update_result(image_id, label):
    results = load_results()

    results = [item for item in results if item["id"] != image_id]

    results.append({
        "id": image_id,
        "label": label
    })

    save_results(results)


predictions = load_predictions()

if "index" not in st.session_state:
    st.session_state.index = 0

current = predictions[st.session_state.index]
def count_reviewed():
    results = load_results()
    reviewed_ids = {item["id"] for item in results}
    return len(reviewed_ids)

st.title("AI Prediction Review Tool")


st.write(f"Image {st.session_state.index + 1} of {len(predictions)}")
reviewed_count = count_reviewed()
st.write(f"Reviewed: {reviewed_count} / {len(predictions)}")
st.progress(reviewed_count / len(predictions))

def get_current_selection(image_id):
    results = load_results()

    for item in results:
        if item["id"] == image_id:
            return item["label"]

    return None

st.image(current["image"], use_container_width=True)

st.write(f"Prediction: **{current['prediction']}**")
st.write(f"Confidence: **{current['confidence'] * 100:.0f}%**")

current_selection = get_current_selection(current["id"])

st.subheader("Current Selection")

if current_selection is None:
    st.write("Not reviewed yet")
elif current_selection == "accept":
    st.success("Accept✅")
elif current_selection == "reject":
    st.error("Reject❌")
elif current_selection == "unsure":
    st.warning("Unsure❓")
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("Accept"):
        update_result(current["id"], "accept")
        st.success("Saved: accept")

with col2:
    if st.button("Reject"):
        update_result(current["id"], "reject")
        st.success("Saved: reject")

with col3:
    if st.button("Unsure"):
        update_result(current["id"], "unsure")
        st.success("Saved: unsure")

nav1, nav2 = st.columns(2)

with nav1:
    if st.button("Previous") and st.session_state.index > 0:
        st.session_state.index -= 1
        st.rerun()

with nav2:
    if st.button("Next") and st.session_state.index < len(predictions) - 1:
        st.session_state.index += 1
        st.rerun()