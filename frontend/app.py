import streamlit as st
import requests

API_URL = "https://schemasync-ai.onrender.com"

st.set_page_config(
    page_title="SchemaSync AI",
    page_icon="🔄"
)

st.title("SchemaSync AI")
st.subheader("WISA to EIP Worker Reconciliation")

if "worker_data" not in st.session_state:
    st.session_state.worker_data = None

worker_id = st.text_input("Enter Worker ID")

if st.button("Fetch Worker Details"):

    st.session_state.worker_data = None

    if not worker_id.isdigit():
        st.error("Please enter a valid Worker ID")

    else:
        try:
            response = requests.get(
                f"{API_URL}/workers/{worker_id}",
                timeout=10
            )

            if response.status_code == 200:
                st.session_state.worker_data = response.json()

            else:
                st.error(response.json().get("detail", "Request failed"))

        except requests.RequestException:
            st.error("Unable to connect to the backend")

if st.session_state.worker_data is not None:

    worker = st.session_state.worker_data

    if str(worker["workerId"]) == worker_id:

        st.success("Worker retrieved successfully")

        st.write("Worker Name:", worker["workerName"])
        st.write("EIP ID:", worker["employeeId"])
        st.write("Skill:", worker["trade"])
        st.write("Vendor:", worker["vendorName"])

        st.subheader("Generated EIP JSON")
        st.json(worker)

        approved = st.checkbox(
            "I have verified the worker information",
            key=f"approval_{worker_id}"
        )

        if st.button("Push to EIP", disabled=not approved):

            try:
                response = requests.post(
                    f"{API_URL}/workers/push",
                    json=worker,
                    timeout=10
                )

                if response.status_code == 200:
                    result = response.json()
                    st.success(result["message"])
                else:
                    st.error("EIP submission failed")

            except requests.RequestException:
                st.error("Unable to connect to the backend")