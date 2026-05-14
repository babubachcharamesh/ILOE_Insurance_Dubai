# 🛡️ ILOE Insurance UAE | The Definitive Guide 2026

Welcome to the **ILOE Insurance UAE** interactive guide—a comprehensive, beautiful, and dynamic digital platform designed to help residents of the UAE navigate the Involuntary Loss of Employment (ILOE) scheme. Built on Streamlit, this application features glassmorphism aesthetics, neon accents, interactive charts, and data-driven insights.

## ✨ Features

- **🏠 Home & Overview**: A snapshot of the ILOE framework, recent statistics, and how the insurance pool operates.
- **📜 History & Legislation**: An interactive timeline showcasing the genesis of the scheme from 2020 through the active enforcement era of 2026.
- **📊 Premium Calculator**: A smart, auto-calculating module to evaluate your tier, monthly premium, VAT, and maximum coverage payout.
- **✅ Eligibility Wizard**: A dynamic logic assessment tool to determine if you are legally mandated, exempt, or conditional under ILOE regulations.
- **📑 Claims Process**: A visual pipeline and interactive checklist for the claims process—from day one of termination to final payment.
- **⚖️ Compliance & Penalties**: A tool to calculate any potential late fines or penalties for missing premium payments.
- **🌍 Global Comparison**: Radar charts and comparative analyses highlighting how the UAE ILOE scheme stands out globally.
- **🔮 Future Roadmap**: A dynamic progress tracker outlining the vision for ILOE from 2026 to 2030, including AI-driven claims and platform integration.
- **📚 Legal Framework Deep Dive**: Direct exploration of Decree-Law 13/2022, Cabinet Resolution 97, and other relevant policies.

## 🛠️ Technology Stack

- **[Streamlit](https://streamlit.io/)**: For the main UI, routing, and interactivity.
- **[Plotly](https://plotly.com/python/)**: For complex interactive data visualization (Radar charts, Gantt timelines, Scatter flows).
- **[Pandas](https://pandas.pydata.org/)**: For robust data manipulation and formatting of matrices.
- **Vanilla CSS**: Extensively customized using `st.markdown(unsafe_allow_html=True)` to create a stunning glassmorphism/neon look with micro-animations.

## 🚀 Running Locally

You can run this application locally using either `pip` or `uv`.

1. **Clone the repository**:
   ```bash
   git clone <your-repo-url>
   cd ILOE_Insurance_Dubai
   ```

2. **Install dependencies**:
   Using `pip`:
   ```bash
   pip install -r requirements.txt
   ```
   Or using `uv`:
   ```bash
   uv pip install -r requirements.txt
   ```

3. **Run the Streamlit app**:
   ```bash
   streamlit run main.py
   ```
   *The application will launch in your default web browser at `http://localhost:8501`.*

## 🌐 Deploying to Streamlit Community Cloud

This repository is pre-configured and ready to be deployed on [Streamlit Community Cloud](https://streamlit.io/cloud).

### Deployment Steps:

1. **Push your code to GitHub**:
   Ensure all files (including `main.py`, `requirements.txt`, and this `README.md`) are pushed to a public or private GitHub repository.

2. **Connect to Streamlit**:
   - Go to [share.streamlit.io](https://share.streamlit.io/) and log in with your GitHub account.
   - Click on **New app**.

3. **Configure the App**:
   - **Repository**: Select your `ILOE_Insurance_Dubai` repository.
   - **Branch**: Typically `main` or `master`.
   - **Main file path**: Enter `main.py`.

4. **Deploy**:
   - Click **Deploy!**
   - Streamlit will automatically read the `requirements.txt` file, provision the environment, install `pandas` and `plotly`, and launch your application.

## 💡 Important Notes
- **UI Architecture**: The application extensively utilizes customized HTML and CSS. You will notice `unsafe_allow_html=True` parameters throughout `main.py`—these are necessary to render the advanced animations and glassmorphic designs.
- **Disclaimer**: This app is designed for educational purposes and is not a substitute for official legal or financial advice from MOHRE.

---

*Developed for the UAE community.*
