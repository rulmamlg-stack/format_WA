import streamlit as st
import datetime

st.title("Daily Stock Report Generator")

# Input utama
date = st.date_input("Tanggal Report", datetime.date.today())
storage = st.text_input("Storage/Transit", "MT Banjarmasin & IBC Tank", key="storage")
grade = st.text_input("Grade", "B40", key="grade")
location = st.text_input("Location", "Banjarmasin", key="location")

stock_awal = st.number_input("Stock Awal (liter)", value=9136, step=100, key="stock_awal")
stock_masuk = st.number_input("Stock Masuk (liter)", value=112000, step=100, key="stock_masuk")
stock_keluar = st.number_input("Stock Keluar (liter)", value=112000, step=100, key="stock_keluar")

# Rincian Masuk
st.subheader("Rincian Stock Masuk")
rincian_masuk = []
jml_masuk = st.number_input("Jumlah jenis stock masuk", min_value=0, value=1, key="jml_masuk")
for i in range(jml_masuk):
    nama = st.text_input(f"Nama masuk {i+1}", f"HRS {i+1}", key=f"masuk_{i}_nama")
    qty = st.number_input(f"Qty masuk {i+1}", value=112000 if i==0 else 0, step=100, key=f"masuk_{i}_qty")
    rincian_masuk.append((nama, qty))

# Rincian Keluar
st.subheader("Rincian Stock Keluar")
rincian_keluar = []
jml_keluar = st.number_input("Jumlah jenis stock keluar", min_value=0, value=1, key="jml_keluar")
for i in range(jml_keluar):
    nama = st.text_input(f"Nama keluar {i+1}", f"HRS {i+1}", key=f"keluar_{i}_nama")
    qty = st.number_input(f"Qty keluar {i+1}", value=112000 if i==0 else 0, step=100, key=f"keluar_{i}_qty")
    rincian_keluar.append((nama, qty))

# Hitung stock akhir
stock_akhir = stock_awal + stock_masuk - stock_keluar

# Note (multiline)
note = st.text_area("Note", height=200, key="note")

# Tombol Generate
if st.button("Generate Report"):

    def fmt(label, value, width=20, num_width=12, unit="liter"):
        # label left, numeric value right-aligned (with thousand separator)
        return f"{label.ljust(width)}: {str(value).rjust(num_width)} {unit}"

    lines = []
    # ===== Kop Report =====  (format persis seperti yang kamu minta)
    lines.append("DAILY STOCK REPORT")
    lines.append(f"{'Storage/Transit'.ljust(15)}: {storage}")
    lines.append(f"{'Grade'.ljust(15)}: {grade}")
    lines.append(f"{'Location'.ljust(15)}: {location}")
    lines.append(f"{'Date'.ljust(15)}: {date.strftime('%B %d, %Y')}")
    lines.append("")

    # ===== Body =====
    lines.append(fmt("Stock Awal", f"{stock_awal:,}"))
    lines.append(fmt("Stock Masuk", f"{stock_masuk:,}"))
    for nama, qty in rincian_masuk:
        lines.append(f"  - {nama.ljust(18)}: {str(f'{qty:,}').rjust(12)} liter")
    lines.append(fmt("Stock Keluar", f"{stock_keluar:,}"))
    for nama, qty in rincian_keluar:
        lines.append(f"  - {nama.ljust(18)}: {str(f'{qty:,}').rjust(12)} liter")
    lines.append(fmt("Stock Akhir", f"{stock_akhir:,}"))
    lines.append("")
    lines.append("Note :")
    # preserve note lines (keep indent if user types it)
    if note.strip() == "":
        lines.append("-")
    else:
        for nline in note.splitlines():
            lines.append(nline)

    # Bungkus dengan triple backticks biar WA pakai monospace
    hasil = "```\n" + "\n".join(lines) + "\n```"

    # Preview (textarea) — user bisa lihat sebelum download
    st.text_area("Preview Report (copy/download & kirim ke WA)", hasil, height=420)

    # Download TXT rapi
    fname = f"daily_stock_report_{date.strftime('%Y-%m-%d')}.txt"
    st.download_button(
        label="Download Report TXT",
        data=hasil.encode("utf-8"),
        file_name=fname,
        mime="text/plain"
    )
