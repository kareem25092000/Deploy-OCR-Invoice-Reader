import streamlit as st
import base64
from PIL import Image
from importnb import Notebook

with Notebook():
    from Notebooks.ocr_extraction import visualize_tax_per_item, get_invoice_data

st.set_page_config(page_title="OCR invoice extraction", layout="centered")

st.title("🖼️ OCR Invoice Extraction")

# 🔹 Upload image
uploaded_file = st.file_uploader("Upload an invoice image", type=["png", "jpg", "jpeg"])

if uploaded_file:
    try:
        # Show image
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image", use_container_width=True)

        # 🔹 Convert to Base64
        image_bytes = uploaded_file.getvalue()
        base64_str = base64.b64encode(image_bytes).decode("utf-8")

        # 🔹 OCR extraction using Base64
        output = get_invoice_data(base64_str)

        # Show structured output
        st.subheader("📦 Extracted Data")
        st.json(output.model_dump() if hasattr(output, "model_dump") else output.dict())

        # Visualization
        fig = visualize_tax_per_item(output)
        st.subheader("📊 Tax Visualization")
        st.pyplot(fig, clear_figure=True)

    except Exception as e:
        st.error(f"Error: {e}")