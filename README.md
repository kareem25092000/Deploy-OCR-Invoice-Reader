# 📄 Deploy OCR Invoice Reader

This project builds an **OCR-powered system** to extract structured data from invoices using multimodal inputs (image + text). It leverages few-shot prompting to improve extraction quality, uses **Pydantic** for structured outputs, and provides visual analytics for invoice item-level taxes.

---

## 🎯 Project Goals

* Develop an **OCR Invoice Reader** supporting multimodal input (image and text)
* Use few-shot learning examples to improve extraction accuracy
* Structure extracted data using **Pydantic models**
* Extract all information from the invoice items table:

  * item name
  * quantity
  * unit price
  * tax amount
  * total
* Generate a bar plot visualizing tax amount per item
* Build a simple interactive UI using Streamlit

---

## 🧠 Features

* 🖼️ Upload invoice images
* 🤖 OCR-based structured extraction
* 📦 Structured output using Pydantic
* 📊 Tax-per-item visualization
* ⚡ Simple Streamlit UI

---

## ⚙️ Setup Instructions

### 1. Create environment variables

Create a `.env` file in the root directory:

```env
GOOGLE_API_KEY=your_gemini_api_key_here
```

### 2. Run the application

```bash
streamlit run app.py
```

---

## 🧪 Notes

* You can modify the model inside `Notebooks/ocr_extraction.ipynb`
* Ensure your API key is valid for Gemini access
* Supports multimodal OCR extraction pipeline

