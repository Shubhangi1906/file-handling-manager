from pathlib import Path
import streamlit as st

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="File Handling Manager",
    page_icon="📁",
    layout="wide"
)

# -----------------------------
# Custom CSS
# -----------------------------
st.markdown(
    """
    <style>
    .main {
        background-color: #f5f7fb;
    }

    .title {
        font-size: 42px;
        font-weight: 800;
        color: #1f2937;
        margin-bottom: 0px;
    }

    .subtitle {
        font-size: 18px;
        color: #6b7280;
        margin-bottom: 30px;
    }

    .card {
        background-color: white;
        padding: 25px;
        border-radius: 18px;
        box-shadow: 0 6px 18px rgba(0,0,0,0.08);
        border: 1px solid #e5e7eb;
        margin-bottom: 20px;
    }

    .metric-card {
        background: linear-gradient(135deg, #2563eb, #7c3aed);
        padding: 22px;
        border-radius: 18px;
        color: white;
        text-align: center;
        box-shadow: 0 6px 18px rgba(0,0,0,0.12);
    }

    .metric-number {
        font-size: 34px;
        font-weight: 800;
    }

    .metric-label {
        font-size: 15px;
        opacity: 0.9;
    }

    .success-box {
        padding: 14px;
        background-color: #dcfce7;
        color: #166534;
        border-radius: 12px;
        border: 1px solid #86efac;
        font-weight: 600;
    }

    .danger-box {
        padding: 14px;
        background-color: #fee2e2;
        color: #991b1b;
        border-radius: 12px;
        border: 1px solid #fecaca;
        font-weight: 600;
    }

    .info-box {
        padding: 14px;
        background-color: #dbeafe;
        color: #1e40af;
        border-radius: 12px;
        border: 1px solid #93c5fd;
        font-weight: 600;
    }

    div.stButton > button {
        width: 100%;
        border-radius: 12px;
        height: 45px;
        font-weight: 700;
        border: none;
        background: linear-gradient(135deg, #2563eb, #7c3aed);
        color: white;
    }

    div.stButton > button:hover {
        background: linear-gradient(135deg, #1d4ed8, #6d28d9);
        color: white;
        border: none;
    }

    textarea {
        border-radius: 12px !important;
    }

    input {
        border-radius: 12px !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# -----------------------------
# Helper Functions
# -----------------------------
BASE_DIR = Path("managed_files")
BASE_DIR.mkdir(exist_ok=True)


def safe_path(filename: str) -> Path:
    """
    Keeps all files inside managed_files folder.
    Prevents accidental access to system files.
    """
    filename = filename.strip()
    return BASE_DIR / filename


def get_files():
    return [file.name for file in BASE_DIR.iterdir() if file.is_file()]


def show_message(message, message_type="success"):
    if message_type == "success":
        st.markdown(f"<div class='success-box'>{message}</div>", unsafe_allow_html=True)
    elif message_type == "danger":
        st.markdown(f"<div class='danger-box'>{message}</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='info-box'>{message}</div>", unsafe_allow_html=True)


# -----------------------------
# Header
# -----------------------------
st.markdown("<div class='title'>📁 File Handling Manager</div>", unsafe_allow_html=True)
st.markdown(
    "<div class='subtitle'>A clean Streamlit app to create, read, update, rename, and delete text files using Python.</div>",
    unsafe_allow_html=True
)

# -----------------------------
# Dashboard Metrics
# -----------------------------
files = get_files()

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-number">{len(files)}</div>
            <div class="metric-label">Total Files</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col2:
    total_size = sum((BASE_DIR / file).stat().st_size for file in files)
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-number">{total_size}</div>
            <div class="metric-label">Total Size in Bytes</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col3:
    st.markdown(
        """
        <div class="metric-card">
            <div class="metric-number">CRUD</div>
            <div class="metric-label">Create, Read, Update, Delete</div>
        </div>
        """,
        unsafe_allow_html=True
    )

st.write("")

# -----------------------------
# Main Layout
# -----------------------------
left_col, right_col = st.columns([1.1, 1])

with left_col:
    st.markdown("<div class='card'>", unsafe_allow_html=True)

    st.subheader("Choose an Operation")

    operation = st.selectbox(
        "Select what you want to do",
        [
            "Create File",
            "Read File",
            "Append Content",
            "Overwrite Content",
            "Rename File",
            "Delete File"
        ]
    )

    st.markdown("</div>", unsafe_allow_html=True)

    # -----------------------------
    # Create File
    # -----------------------------
    if operation == "Create File":
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.subheader("Create a New File")

        filename = st.text_input("Enter file name", placeholder="example.txt")
        content = st.text_area("Write file content", placeholder="Type your content here...", height=180)

        if st.button("Create File"):
            if not filename:
                show_message("Please enter a file name.", "danger")
            else:
                path = safe_path(filename)

                if path.exists():
                    show_message("A file with this name already exists.", "danger")
                else:
                    path.write_text(content, encoding="utf-8")
                    show_message(f"File '{filename}' created successfully.", "success")
                    st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)

    # -----------------------------
    # Read File
    # -----------------------------
    elif operation == "Read File":
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.subheader("Read File Content")

        if files:
            filename = st.selectbox("Select a file", files)

            if st.button("Read File"):
                path = safe_path(filename)
                content = path.read_text(encoding="utf-8")

                st.markdown("### File Preview")
                st.code(content, language="text")
        else:
            show_message("No files available to read.", "info")

        st.markdown("</div>", unsafe_allow_html=True)

    # -----------------------------
    # Append Content
    # -----------------------------
    elif operation == "Append Content":
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.subheader("Append Content to File")

        if files:
            filename = st.selectbox("Select a file", files)
            new_content = st.text_area("Content to append", placeholder="Write content to add...", height=160)

            if st.button("Append Content"):
                if not new_content:
                    show_message("Please enter content to append.", "danger")
                else:
                    path = safe_path(filename)

                    with open(path, "a", encoding="utf-8") as file:
                        file.write("\n" + new_content)

                    show_message(f"Content appended to '{filename}' successfully.", "success")
        else:
            show_message("No files available to update.", "info")

        st.markdown("</div>", unsafe_allow_html=True)

    # -----------------------------
    # Overwrite Content
    # -----------------------------
    elif operation == "Overwrite Content":
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.subheader("Overwrite File Content")

        if files:
            filename = st.selectbox("Select a file", files)
            new_content = st.text_area("New content", placeholder="This will replace old content...", height=160)

            if st.button("Overwrite File"):
                path = safe_path(filename)
                path.write_text(new_content, encoding="utf-8")
                show_message(f"'{filename}' overwritten successfully.", "success")
        else:
            show_message("No files available to overwrite.", "info")

        st.markdown("</div>", unsafe_allow_html=True)

    # -----------------------------
    # Rename File
    # -----------------------------
    elif operation == "Rename File":
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.subheader("Rename File")

        if files:
            old_filename = st.selectbox("Select a file", files)
            new_filename = st.text_input("Enter new file name", placeholder="new_example.txt")

            if st.button("Rename File"):
                if not new_filename:
                    show_message("Please enter the new file name.", "danger")
                else:
                    old_path = safe_path(old_filename)
                    new_path = safe_path(new_filename)

                    if new_path.exists():
                        show_message("A file with the new name already exists.", "danger")
                    else:
                        old_path.rename(new_path)
                        show_message(f"'{old_filename}' renamed to '{new_filename}'.", "success")
                        st.rerun()
        else:
            show_message("No files available to rename.", "info")

        st.markdown("</div>", unsafe_allow_html=True)

    # -----------------------------
    # Delete File
    # -----------------------------
    elif operation == "Delete File":
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.subheader("Delete File")

        if files:
            filename = st.selectbox("Select a file", files)

            st.warning("This action cannot be undone.")

            confirm = st.checkbox("I understand and want to delete this file")

            if st.button("Delete File"):
                if confirm:
                    path = safe_path(filename)
                    path.unlink()
                    show_message(f"'{filename}' deleted successfully.", "success")
                    st.rerun()
                else:
                    show_message("Please confirm before deleting the file.", "danger")
        else:
            show_message("No files available to delete.", "info")

        st.markdown("</div>", unsafe_allow_html=True)

# -----------------------------
# Right Side File Explorer
# -----------------------------
with right_col:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("File Explorer")

    files = get_files()

    if files:
        selected_file = st.selectbox("Preview file", files, key="preview_file")
        selected_path = safe_path(selected_file)

        file_size = selected_path.stat().st_size
        file_content = selected_path.read_text(encoding="utf-8")

        st.markdown(f"**File Name:** `{selected_file}`")
        st.markdown(f"**File Size:** `{file_size} bytes`")

        st.markdown("### Preview")
        st.text_area(
            "File content",
            file_content,
            height=260,
            disabled=True
        )
    else:
        show_message("No files found. Create your first file.", "info")

    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("About This Project")

    st.write(
        """
        This project demonstrates basic file handling operations in Python 
        with a modern Streamlit user interface.
        """
    )

    st.write(
        """
        It is useful for beginners learning Python file operations, CRUD logic, 
        and simple UI development using Streamlit.
        """
    )

    st.markdown("</div>", unsafe_allow_html=True)
